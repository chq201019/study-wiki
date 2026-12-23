---
title: "深化：围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南——版本升级回归"
description: "版本升级回归：围绕「围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南」补充 LwIP/TCP 协议栈与 Socket 排错的失败样例、裁剪前后 token 对比、反例与团队复用清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "lwip-tcp", "topic/tcp", "topic/network"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r05-014-few-shot-lwip-tcp.md"
sources:
  - "lwIP 2.1.x 官方文档 · https://www.nongnu.org/lwip/2_1_x/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF LwIP 网络文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 791 IPv4 · https://www.rfc-editor.org/rfc/rfc791.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 768 UDP · https://www.rfc-editor.org/rfc/rfc768.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南——版本升级回归

「深化：围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南——版本升级回归」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-deepen-014）。本页按 Few-shot 与反例组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「挑 2–3 个覆盖主要分支的真实（脱敏）样例（补充：见「深化：围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南——版本升级回归」）。」，核验日期 2026-12-16；算例口径种子 3389 示例：帧长 37 B、CRC16=0xFC2D、RSSI -74 dBm、退避 16 s、输入约 909 token/输出约 149 token（示例单价折算 USD 0.000451）。

## 对象、参数与验收锚点：深化：围绕LwIP/TCP 协议栈与…（D02-deepen-014）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D02-deepen-014 |
| 主题焦点 | 版本升级回归：围绕「围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南」补充 LwIP/TCP 协议栈与 Socket 排错的失败样例、裁剪前后 token 对比、反例与团队复用清单 · 记录 D02-deepen-014 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D02-deepen-014 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D02-deepen-014 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D02-deepen-014 |
| 验收指标 | 挑 2–3 个覆盖主要分支的真实（脱敏）样例。· 记录 D02-deepen-014 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D02-deepen-014 |

## 参数、时序与日志速查：深化：围绕LwIP/TCP 协议栈与…（D02-deepen-014）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D02-deepen-014） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3389 示例：帧长 37 B、CRC16=0xFC2D、RSSI -74 dBm、退避 16 s、输入约 909 token/输出约 149 token（示例单价折算 USD 0.000451） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-deepen-014 的版本、链接与复查周期 |

## 事实与参数记录（D02-deepen-014）

- **事实 1：** Few-shot 示例选 2–4 个高信息量样例即可，超过 5 个边际收益低且占用大量上下文。（D02-deepen-014）
- **事实 2：** 每个示例包含输入、期望输出与一句判定理由，格式必须与真实输出 schema 完全一致。（D02-deepen-014）
- **事实 3：** 反例（错误输出/日志）比正例更能约束模型避开常见错误，至少配 1 个反例。（D02-deepen-014）
- **事实 4：** 示例中不要包含真实密钥、客户数据或未脱敏 MAC/IP，使用替换标记并说明替换规则。（D02-deepen-014）
- **事实 5：** 示例顺序把最接近当前任务的放最后，并明确「按示例格式输出，不解释过程」。（D02-deepen-014）
- **事实 6：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D02-deepen-014）
- **事实 7：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D02-deepen-014）
- **事实 8：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D02-deepen-014）
- **事实 9：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D02-deepen-014）
- **事实 10：** 种子 3389 示例：帧长 37 B、CRC16=0xFC2D、RSSI -74 dBm、退避 16 s、输入约 909 token/输出约 149 token（示例单价折算 USD 0.000451）（D02-deepen-014）

## 场景拆解与适用边界：深化：围绕LwIP/TCP 协议栈与…（D02-deepen-014）

把「深化：围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南——版本升级回归」当作一次可复跑的小工程（D02-deepen-014）：对象 LwIP/TCP 协议栈与 Socket 排错，关键约束 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，并用 Few-shot 与反例固定变量。（记录 S3389-0905/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S3389-0905/2）

现场记录要点：每个示例包含输入、期望输出与一句判定理由，格式必须与真实输出 schema 完全一致。（D02-deepen-014）；填写时附上 D02-deepen-014 与编号 S3389-0905。检查 D02-deepen-014 时不要漏掉：示例中不要包含真实密钥、客户数据或未脱敏 MAC/IP，使用替换标记并说明替换规则。（D02-deepen-014）；把它对应到编号 S3389-0905 的命令输出。在 D02-deepen-014 的核查（编号 S3389-0905）中，IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D02-deepen-014）。

从风险控制角度，TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）（补充：见「深化：围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南——版本升级回归」）。（D02-deepen-014）；在 D02-deepen-014 中把它写成失败注入或回归用例（S3389-0905）（补充：见「深化：围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南——版本升级回归」）。从风险控制角度，LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D02-deepen-014）；在 D02-deepen-014 中把它写成失败注入或回归用例（S3389-0905）（补充：见「深化：围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南——版本升级回归」）。本页 S3389-0905 复算样例：0xFC2D（CRC16）、37 B 载荷、-74 dBm、16 s、909/149 token、USD 0.000451，记录于 D02-deepen-014。

如果 lwIP 2.1.x 官方文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「深化：围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南——版本升级回归」）。（记录 S3389-0905/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D02-deepen-014 记录不得只留结论。（记录 S3389-0905/4）

把以下内容写入 D02-deepen-014 的复现记录：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B（S3389-0905）。执行 Few-shot 与反例时注意：握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms；最终由 D02-deepen-014 的清单核验（S3389-0905）。现场记录要点：典型故障现象：connect 返回 -1 errno=11/ECONNREFUSED；填写时附上 D02-deepen-014 与编号 S3389-0905。本页 D02-deepen-014 的种子算例（S3389-0905）：帧长 37 B、CRC16=0xFC2D、RSSI -74 dBm、退避 16 s、输入约 909 token/输出约 149 token（USD 0.000451）。

D02-deepen-014 把「深化：围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南——版本升级回归」当作可验证工程：对象 LwIP/TCP 协议栈与 Socket 排错，方法 Few-shot 与反例，预算口径种子 3389 示例：帧长 37 B、CRC16=0xFC2D、RSSI -74 dBm、退避 16 s、输入约 909 token/输出约 149 token（示例单价折算 USD 0.000451）。（记录 S3389-0905/5） 本页 S3389-0905 复算样例：0xFC2D（CRC16）、37 B 载荷、-74 dBm、16 s、909/149 token、USD 0.000451，记录于 D02-deepen-014。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南——版本升级回归」）。（记录 S3389-0905/6）

具体到 D02-deepen-014：典型故障现象：大包发送卡住/半包解析错。结合 Few-shot 与反例，日志样例：W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3；若与预期不符，按 S3389-0905 回到原始证据定位（D02-deepen-014）。在 D02-deepen-014 的证据表中补一行：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算（编号 S3389-0905）。

## 落地步骤要点（8 条）（D02-deepen-014）

1. **范围与完成定义。** 处理「深化：围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南——版本升级回归」时先固定完成定义：以 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 复跑并满足「挑 2–3 个覆盖主要分支的真实（脱敏）样例。」，改动范围限定在 LwIP/TCP 协议栈与 Socket 排错，不顺手修改无关模块。记录 D02-deepen-014：对象 LwIP/TCP 协议栈与 Socket 排错，方法 Few-shot 与反例，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 few-shot-lwip-tcp-upgrade-regression，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 3389 示例：帧长 37 B、CRC16=0xFC2D、RSSI -74 dBm、退避 16 s、输入约 909 token/输出约 149 token（示例单价折算 USD 0.000451）。
3. **事实参数与口径。** 参数与寄存器以 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 为准，写清单位、位宽与条件（如 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…）；涉及写 1 清除/只读位需回读确认。核验口径 D02-deepen-014：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D02-deepen-014：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D02-deepen-014）：挑 2–3 个覆盖主要分支的真实（脱敏）样例。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D02-deepen-014）：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算；次级风险未设置 recv/send 超时导致任务永久阻塞。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D02-deepen-014）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D02-deepen-014）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D02-deepen-014）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与 Few-shot 与反例的路径改写后执行，输出与版本需保存到证据目录（记录 D02-deepen-014）（补充：见「深化：围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南——版本升级回归」）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 3389 示例：帧长 37 B、CRC16=0xFC2D、RSSI -74 dBm、退避 16 s、输入约 909 token/输出约 149 token（示例单价折算 USD 0.000451）
sha256sum evidence_D02-deepen-014.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-deepen-014）

```yaml
task_id: D02-deepen-014
objective: "深化：围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南——版本升级回归"
domain: "lwip-tcp"
method: "Few-shot 与反例"
params: "IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "10% 丢包下重连/重试成功"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 检查维度对照（D02-deepen-014）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：围绕LwIP/TCP 协议栈与 Socket…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「深化：围绕LwIP/TCP 协议栈与 Socket…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「深化：围绕LwIP/TCP 协议栈与 Socket…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「深化：围绕LwIP/TCP 协议栈与 Socket…」核对：挑 2–3 个覆盖主要分支的真实（脱敏）样例。| 是否满足「挑 2–3 个覆盖主要分支的真实（脱敏）样例。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D02-deepen-014） |
| 检查维度 5 | 「深化：围绕LwIP/TCP 协议栈与 Socket…」核对：构造 1 个典型错误输出反例并标注错因。| 是否满足「构造 1 个典型错误输出反例并标注错因。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D02-deepen-014） |

## 时间窗口与预算（D02-deepen-014）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 909 token / 输出约 149 token | 按示例单价折算 USD 0.000451；种子 3389 示例：帧长 37 B、CRC16=0xFC2D、RSSI -74 dBm、退避 16 s、输入约 909 token/输出约 149 token（示例单价折算 USD 0.000451） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -74 dBm，帧长 37 B，CRC16=0xFC2D | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-deepen-014 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D02-deepen-014）

- **误区 1：** 把「示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-deepen-014）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D02-deepen-014）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D02-deepen-014）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D02-deepen-014）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未设置 recv/send 超时导致任务永久阻塞，必须保留失败输出与 diff（D02-deepen-014）。纠正：TCP 未处理部分读/写与 EAGAIN（记录 D02-deepen-014）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3389 示例：帧长 37 B、CRC16=0xFC2D、RSSI -74 dBm、退避 16 s、输入约 909 token/输出约 149 token（示例单价折算 USD 0.000451） 仅作口径说明，上板需仪器与环境记录（D02-deepen-014）。纠正：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算（记录 D02-deepen-014）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-deepen-014）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D02-deepen-014）。

## 验收检查清单（D02-deepen-014）

- [ ] 挑 2–3 个覆盖主要分支的真实（脱敏）样例。（D02-deepen-014）
- [ ] 构造 1 个典型错误输出反例并标注错因。（D02-deepen-014）
- [ ] 统一输入输出格式与字段名。（D02-deepen-014）
- [ ] 在验收样例上测试格式遵循率与内容正确率。（D02-deepen-014）
- [ ] 任务书含验收命令与禁止项（D02-deepen-014）
- [ ] 上下文先给路径/时间窗再看全文（D02-deepen-014）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D02-deepen-014）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D02-deepen-014）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-deepen-014）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-deepen-014）

## 关联页面（D02-deepen-014）

- 基础页：[r05-014-few-shot-lwip-tcp.md](r05-014-few-shot-lwip-tcp.md)
- 同模块关联：[r05-deepen-025-injection-isolation-packet-capture-audit-license.md](r05-deepen-025-injection-isolation-packet-capture-audit-license.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与口径核对（D02-deepen-014）

以下来源用于「深化：围绕LwIP/TCP 协议栈与 Socket…」 口径核对（记录 D02-deepen-014），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-014）

---

**上一篇**：[Few-shot 与反例：MQTT 3.1.1/5 over TLS 联网与重连场景的可验](./r05-deepen-013-few-shot-mqtt-tls-audit-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Few-shot 与反例模板：Wireshark/tcpdump 抓包与空口分析调试任务单](./r05-deepen-015-few-shot-packet-capture-cross-tool.md)
