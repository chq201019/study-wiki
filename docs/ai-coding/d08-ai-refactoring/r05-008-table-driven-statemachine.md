---
title: "表驱动状态机重构——面向LwIP/TCP的操作与验收"
description: "把嵌套 switch/if 状态机改为表驱动，增加可测性与非法转移保护；结合 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI)…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d08", "AI 辅助重构与迁移", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 768 UDP · https://www.rfc-editor.org/rfc/rfc768.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 表驱动状态机重构——面向LwIP/TCP的操作与验收

「表驱动状态机重构——面向LwIP/TCP的操作与验收」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D08-new-008）。本页按表驱动状态机重构组织：验收命令为 `grep -n 'case .*STATE' src/ -r`，通过标准为「转移表 100% 覆盖测试」，核验日期 2026-12-16；算例口径种子 8848 示例：帧长 96 B、CRC16=0xF590、RSSI -88 dBm、退避 8 s、输入约 768 token/输出约 328 token（示例单价折算 USD 0.000624）。

## 场景事实卡：表驱动状态机重构——面向LwIP…（D08-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D08-new-008 |
| 主题焦点 | 把嵌套 switch/if 状态机改为表驱动，增加可测性与非法转移保护；结合 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII)… · 记录 D08-new-008 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D08-new-008 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D08-new-008 |
| 主验证命令 | `grep -n 'case .*STATE' src/ -r` · 记录 D08-new-008 |
| 验收指标 | 转移表 100% 覆盖测试 · 记录 D08-new-008 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D08-new-008 |

## 关键字段与命令速查表：表驱动状态机重构——面向LwIP…（D08-new-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D08-new-008） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8848 示例：帧长 96 B、CRC16=0xF590、RSSI -88 dBm、退避 8 s、输入约 768 token/输出约 328 token（示例单价折算 USD 0.000624） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D08-new-008 的版本、链接与复查周期 |

## 事实与参数记录（D08-new-008）

- **事实 1：** 状态转移表列为 (当前状态, 事件, 条件, 下一状态, 动作)，集中可读。（D08-new-008）
- **事实 2：** 非法转移显式记录并保持原状态，禁止静默忽略。（D08-new-008）
- **事实 3：** 动作函数保持幂等与有界耗时，进入/退出动作成对。（D08-new-008）
- **事实 4：** 状态机与业务解耦，可在主机跑模型测试覆盖全部转移。（D08-new-008）
- **事实 5：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D08-new-008）
- **事实 6：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D08-new-008）
- **事实 7：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D08-new-008）
- **事实 8：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D08-new-008）
- **事实 9：** 把嵌套 switch/if 状态机改为表驱动，增加可测性与非法转移保护：本页采用 LwIP/TCP 协议栈与 Socket 排错作为落地对象，示例值均标注条件（D08-new-008）
- **事实 10：** 种子 8848 示例：帧长 96 B、CRC16=0xF590、RSSI -88 dBm、退避 8 s、输入约 768 token/输出约 328 token（示例单价折算 USD 0.000624）（D08-new-008）

## 场景拆解与适用边界：表驱动状态机重构——面向LwIP…（D08-new-008）

页面 D08-new-008 以 LwIP/TCP 协议栈与 Socket 排错为中心，不做范围外改动；主线表驱动状态机重构，种子 8848 示例：帧长 96 B、CRC16=0xF590、RSSI -88 dBm、退避 8 s、输入约 768 token/输出约 328 token（示例单价折算 USD 0.000624）。（记录 S8848-9979/1） 每条结论都对应 lwIP 2.1.x 官方文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D08-new-008）。（记录 S8848-9979/2）

记录 D08-new-008 的关键前提：典型故障现象：大包发送卡住/半包解析错；对应 S8848-9979 的证据文件。在 D08-new-008 的证据表中补一行：日志样例：W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3（编号 S8848-9979）。检查 D08-new-008 时不要漏掉：动作函数有副作用不可重入；把它对应到编号 S8848-9979 的命令输出。

面向 LwIP/TCP 协议栈与 Socket 排错的交叉验证：转移表 100% 覆盖测试，与 S8848-9979 对应的日志/抓包时间窗一并归档（D08-new-008）。在 LwIP/TCP 协议栈与 Socket 排错任务里，替换原 switch 并加运行时断言，随后用 D08-new-008/S8848-9979 的记录对照预期。示例值核对行（D08-new-008 / S8848-9979）：96 B、CRC16=0xF590、-88 dBm、退避 8 s、token 768/328、费用 USD 0.000624（补充：见「表驱动状态机重构——面向LwIP/TCP的操作与验收」）。

执行顺序采用单变量：先记录基线 `grep -n 'case .*STATE' src/ -r`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「表驱动状态机重构——面向LwIP/TCP的操作与验收」）。（记录 S8848-9979/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S8848-9979/4）

工作底稿里应保留这一条：非法转移显式记录并保持原状态，禁止静默忽略。（D08-new-008）（D08-new-008 / S8848-9979）。从风险控制角度，状态机与业务解耦，可在主机跑模型测试覆盖全部转移。（D08-new-008）；在 D08-new-008 中把它写成失败注入或回归用例（S8848-9979）。将 TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D08-new-008） 列为 D08-new-008 的必填证据（编号 S8848-9979）。示例值核对行（D08-new-008 / S8848-9979）：96 B、CRC16=0xF590、-88 dBm、退避 8 s、token 768/328、费用 USD 0.000624（补充：见「表驱动状态机重构——面向LwIP/TCP的操作与验收」）。

本页 D08-new-008 处理「表驱动状态机重构——面向LwIP/TCP的操作与验收」，对象锁定为 LwIP/TCP 协议栈与 Socket 排错，方法以表驱动状态机重构为主线，先固定种子 8848 示例：帧长 96 B、CRC16=0xF590、RSSI -88 dBm、退避 8 s、输入约 768 token/输出约 328 token（示例单价折算 USD 0.000624）。（记录 S8848-9979/5） 记录 D08-new-008/S8848-9979 的示例参数：96 B 帧、0xF590 校验、-88 dBm、8 s 退避、768/328 token（USD 0.000624）。完成后把本页 D08-new-008 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S8848-9979/6）

记录 D08-new-008 的关键前提：LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D08-new-008）；对应 S8848-9979 的证据文件。执行表驱动状态机重构时注意：种子 8848 示例：帧长 96 B、CRC16=0xF590、RSSI -88 dBm、退避 8 s、输入约 768 token/输出约 328 token（示例单价折算 USD 0.000624）（D08-new-008）；最终由 D08-new-008 的清单核验（S8848-9979）。现场核对项（D08-new-008）：LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK，同时保留 S8848-9979 的原始输出。

## 核心操作要点（8 条）（D08-new-008）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `grep -n 'case .*STATE' src/ -r` 的退出码/摘要，再决定是否修改配置或代码。记录 D08-new-008：对象 LwIP/TCP 协议栈与 Socket 排错，方法表驱动状态机重构，验收命令 `grep -n 'case .*STATE' src/ -r`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 table-driven-statemachine，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 8848 示例：帧长 96 B、CRC16=0xF590、RSSI -88 dBm、退避 8 s、输入约 768 token/输出约 328 token（示例单价折算 USD 0.000624）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 8848 示例：帧长 96 B、CRC16=0xF590、RSSI -88 dBm、退避 8 s、输入约 768 token/输出约 328 token（示例单价折算 USD 0.000624） 仅用于说明计算口径。核验口径 D08-new-008：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D08-new-008：先执行 `grep -n 'case .*STATE' src/ -r` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D08-new-008）：转移表 100% 覆盖测试；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D08-new-008）：表遗漏转移导致卡死；次级风险动作函数有副作用不可重入。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 8848 示例：帧长 96 B、CRC16=0xF590、RSSI -88 dBm、退避 8 s、输入约 768 token/输出约 328 token（示例单价折算 USD 0.000624） 记录。边界记录（D08-new-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D08-new-008）：下次重跑 `grep -n 'case .*STATE' src/ -r`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D08-new-008）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与表驱动状态机重构的路径改写后执行，输出与版本需保存到证据目录（记录 D08-new-008）。

```bash
grep -n 'case .*STATE' src/ -r
pytest tests/state_machine -q
idf.py monitor
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
# 证据保存与校验：种子 8848 示例：帧长 96 B、CRC16=0xF590、RSSI -88 dBm、退避 8 s、输入约 768 token/输出约 328 token（示例单价折算 USD 0.000624）
sha256sum evidence_D08-new-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D08-new-008）

```json
{
  "topic": "table-driven-statemachine",
  "domain": "lwip-tcp",
  "steps": [
    "导出当前状态/事件清单与迁移。",
    "定义转移表与动作函数。"
  ],
  "checks": [
    "转移表 100% 覆盖测试",
    "非法转移有日志与断言",
    "动作有界耗时"
  ],
  "source": "lwIP 2.1.x 官方文档",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D08-new-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「表驱动状态机重构——面向LwIP/TCP的操作与验收」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「表驱动状态机重构——面向LwIP/TCP的操作与验收」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「表驱动状态机重构——面向LwIP/TCP的操作与验收」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「表驱动状态机重构——面向LwIP/TCP的操作与验收」核对：转移表 100% 覆盖测试 | 是否满足「转移表 100% 覆盖测试」 | 命令 `grep -n 'case .*STATE' src/ -r` 输出/日志 | 通过 / 需复核（D08-new-008） |
| 检查维度 5 | 「表驱动状态机重构——面向LwIP/TCP的操作与验收」核对：非法转移有日志与断言 | 是否满足「非法转移有日志与断言」 | 命令 `grep -n 'case .*STATE' src/ -r` 输出/日志 | 通过 / 需复核（D08-new-008） |

## 成本与时间口径（D08-new-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 768 token / 输出约 328 token | 按示例单价折算 USD 0.000624；种子 8848 示例：帧长 96 B、CRC16=0xF590、RSSI -88 dBm、退避 8 s、输入约 768 token/输出约 328 token（示例单价折算 USD 0.000624） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -88 dBm，帧长 96 B，CRC16=0xF590 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D08-new-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D08-new-008）

- **误区 1：** 把「表遗漏转移导致卡死」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D08-new-008）。纠正：动作函数有副作用不可重入（记录 D08-new-008）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D08-new-008）。纠正：进入/退出未成对（记录 D08-new-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖动作函数有副作用不可重入，必须保留失败输出与 diff（D08-new-008）。纠正：非法事件未记录（记录 D08-new-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8848 示例：帧长 96 B、CRC16=0xF590、RSSI -88 dBm、退避 8 s、输入约 768 token/输出约 328 token（示例单价折算 USD 0.000624） 仅作口径说明，上板需仪器与环境记录（D08-new-008）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D08-new-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D08-new-008）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D08-new-008）。

## 验收核对表（D08-new-008）

- [ ] 转移表 100% 覆盖测试（D08-new-008）
- [ ] 非法转移有日志与断言（D08-new-008）
- [ ] 动作有界耗时（D08-new-008）
- [ ] 状态序列可由日志重建（D08-new-008）
- [ ] 10% 丢包下重连/重试成功（D08-new-008）
- [ ] 任意分片下协议解析 100% 通过（D08-new-008）
- [ ] 已保存 `grep -n 'case .*STATE' src/ -r` 的原始输出、退出码与版本/日期（2026-12-16）（D08-new-008）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D08-new-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D08-new-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D08-new-008）

## 关联阅读（D08-new-008）

- 配套深化页：[r05-deepen-008-table-driven-statemachine-routing-context.md](r05-deepen-008-table-driven-statemachine-routing-context.md)
- 同模块关联：[r05-005-sync-to-event-loop.md](r05-005-sync-to-event-loop.md)
- 跨模块阅读 D11：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 跨模块入口（D13）：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)

## 来源与访问日期（D08-new-008）

以下来源用于「表驱动状态机重构——面向LwIP/TCP的操作与验收」 口径核对（记录 D08-new-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-008）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-008）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-008）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-008）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-008）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-new-008）

---

**上一篇**：[MQTT 3.1.1/5 over TLS 联网与重连场景下的硬件抽象层与驱动解耦](./r05-007-hal-abstraction.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：网络配置外置与校验（OTA 升级）](./r05-009-config-externalize.md)
