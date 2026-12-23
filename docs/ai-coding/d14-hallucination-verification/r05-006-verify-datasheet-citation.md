---
title: "数据手册引用核验：LwIP/TCP 实战"
description: "核验模型引用的数据手册章节/参数/电气条件是否真实存在且适用；结合 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) /…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "lwip-tcp", "topic/tcp", "topic/network"]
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

# 数据手册引用核验：LwIP/TCP 实战

「数据手册引用核验：LwIP/TCP 实战」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D14-new-006）。本页按数据手册引用核验组织：验收命令为 `pdftotext -layout datasheet.pdf - | grep -n 'Absolute Maximum\…`，通过标准为「文档/版本/章节可核对」，核验日期 2026-12-16；算例口径种子 4735 示例：帧长 63 B、CRC16=0xD0CF、RSSI -45 dBm、退避 1 s、输入约 855 token/输出约 535 token（示例单价折算 USD 0.000898）。

## 本页信息卡：数据手册引用核验：LwIP/TCP…（D14-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D14-new-006 |
| 主题焦点 | 核验模型引用的数据手册章节/参数/电气条件是否真实存在且适用；结合 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) /… · 记录 D14-new-006 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D14-new-006 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D14-new-006 |
| 主验证命令 | `pdftotext -layout datasheet.pdf - \| grep -n 'Absolute Maximum\…` · 记录 D14-new-006 |
| 验收指标 | 文档/版本/章节可核对 · 记录 D14-new-006 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D14-new-006 |

## 关键字段与命令速查表：数据手册引用核验：LwIP/TCP …（D14-new-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D14-new-006） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4735 示例：帧长 63 B、CRC16=0xD0CF、RSSI -45 dBm、退避 1 s、输入约 855 token/输出约 535 token（示例单价折算 USD 0.000898） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D14-new-006 的版本、链接与复查周期 |

## 10 条具体事实（D14-new-006）

- **事实 1：** 核对文档名、版本/日期、章节号/页码与参数单位/测试条件（如 TA=25°C）。（D14-new-006）
- **事实 2：** 典型值/最大值/最小值不可混用，工作范围与绝对最大额定值不可混用。（D14-new-006）
- **事实 3：** 引脚/封装差异需对齐具体后缀型号（如 STM32G474RET6 vs CCT6）。（D14-new-006）
- **事实 4：** 引用应可点击到官方 PDF 或本地存档，禁止编造章节号。（D14-new-006）
- **事实 5：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D14-new-006）
- **事实 6：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D14-new-006）
- **事实 7：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D14-new-006）
- **事实 8：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D14-new-006）
- **事实 9：** 核验模型引用的数据手册章节/参数/电气条件是否真实存在且适用：本页采用 LwIP/TCP 协议栈与 Socket 排错作为落地对象，示例值均标注条件（D14-new-006）
- **事实 10：** 种子 4735 示例：帧长 63 B、CRC16=0xD0CF、RSSI -45 dBm、退避 1 s、输入约 855 token/输出约 535 token（示例单价折算 USD 0.000898）（D14-new-006）

## 场景说明与限制条件：数据手册引用核验：LwIP/TCP…（D14-new-006）

本页 D14-new-006 的讨论边界限定在 LwIP/TCP 协议栈与 Socket 排错：不做无关 refactor，只围绕数据手册引用核验收集可验证证据，种子 4735 示例：帧长 63 B、CRC16=0xD0CF、RSSI -45 dBm、退避 1 s、输入约 855 token/输出约 535 token（示例单价折算 USD 0.000898）。（记录 S4735-1451/1） 执行顺序采用单变量：先记录基线 `pdftotext -layout datasheet.pdf - | grep -n 'Absolute Maximum\…`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S4735-1451/2）

现场核对项（D14-new-006）：要求给出文档与章节/表号，同时保留 S4735-1451 的原始输出。记录 D14-new-006 的关键前提：关键电气值用计算/实测条件交叉验证；对应 S4735-1451 的证据文件。对 D14-new-006 的验收而言，典型值/最大值/最小值不可混用，工作范围与绝对最大额定值不可混用。（D14-new-006）；核对通过后登记 S4735-1451。

针对数据手册引用核验的落地：引脚/封装差异需对齐具体后缀型号（如 STM32G474RET6 vs CCT6）。（D14-new-006）；把 D14-new-006 的判定结果写入 S4735-1451。面向 LwIP/TCP 协议栈与 Socket 排错，IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440（补充：见「数据手册引用核验：LwIP/TCP 实战」）。（D14-new-006）；若偏差超阈值，按 D14-new-006 的步骤回退（S4735-1451）。本页 D14-new-006 的种子算例（S4735-1451）：帧长 63 B、CRC16=0xD0CF、RSSI -45 dBm、退避 1 s、输入约 855 token/输出约 535 token（USD 0.000898）。

操作时先读 lwIP 2.1.x 官方文档的版本与章节，再对照本地 `pdftotext -layout datasheet.pdf - | grep -n 'Absolute Maximum\…` 输出；若结果不符，回到 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 检查配置差异（补充：见「数据手册引用核验：LwIP/TCP 实战」）。（记录 S4735-1451/3） 完成后把本页 D14-new-006 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S4735-1451/4）

围绕 D14-new-006，recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D14-new-006）；该条对应记录编号 S4735-1451。从风险控制角度，核验模型引用的数据手册章节/参数/电气条件是否真实存在且适用：本页采用 LwIP/TCP 协议栈与 Socket 排错作为落地对象，示例值均标注条件（D14-new-006）；在 D14-new-006 中把它写成失败注入或回归用例（S4735-1451）。记录 D14-new-006 的关键前提：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B；对应 S4735-1451 的证据文件。对 D14-new-006 的预算口径（S4735-1451）：输入 855 token、输出 535 token、折算 USD 0.000898；伴随 0xD0CF/63 B/-45 dBm/1 s 的复算参数。

阅读「数据手册引用核验：LwIP/TCP 实战」（D14-new-006）前先确认 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…，再按数据手册引用核验收集证据并运行 `pdftotext -layout datasheet.pdf - | grep -n 'Absolute Maximum\…`。（记录 S4735-1451/5） 本页 S4735-1451 复算样例：0xD0CF（CRC16）、63 B 载荷、-45 dBm、1 s、855/535 token、USD 0.000898，记录于 D14-new-006。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「数据手册引用核验：LwIP/TCP 实战」）。（记录 S4735-1451/6）

在 D14-new-006 的核查（编号 S4735-1451）中，握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms。执行数据手册引用核验时注意：典型故障现象：connect 返回 -1 errno=11/ECONNREFUSED；最终由 D14-new-006 的清单核验（S4735-1451）。围绕 D14-new-006，典型故障现象：大包发送卡住/半包解析错；该条对应记录编号 S4735-1451。

## 核心操作要点（8 条）（D14-new-006）

1. **范围与完成定义。** 处理「数据手册引用核验：LwIP/TCP 实战」时先固定完成定义：以 `pdftotext -layout datasheet.pdf - | grep -n 'Absolute Maximum\…` 复跑并满足「文档/版本/章节可核对」，改动范围限定在 LwIP/TCP 协议栈与 Socket 排错，不顺手修改无关模块。记录 D14-new-006：对象 LwIP/TCP 协议栈与 Socket 排错，方法数据手册引用核验，验收命令 `pdftotext -layout datasheet.pdf - | grep -n 'Absolute Maximum\…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 verify-datasheet-citation，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 4735 示例：帧长 63 B、CRC16=0xD0CF、RSSI -45 dBm、退避 1 s、输入约 855 token/输出约 535 token（示例单价折算 USD 0.000898）。
3. **事实参数与口径。** 引用官方来源 lwIP 2.1.x 官方文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D14-new-006：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D14-new-006：先执行 `pdftotext -layout datasheet.pdf - | grep -n 'Absolute Maximum\…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D14-new-006）：文档/版本/章节可核对；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：典型值当最大值用；次级风险：忽视温度/电压测试条件。两者都应写成反例/失败注入并加入回归集。反例记录（D14-new-006）：典型值当最大值用；次级风险忽视温度/电压测试条件。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D14-new-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D14-new-006）：下次重跑 `pdftotext -layout datasheet.pdf - | grep -n 'Absolute Maximum\…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D14-new-006）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与数据手册引用核验的路径改写后执行，输出与版本需保存到证据目录（记录 D14-new-006）。

```bash
pdftotext -layout datasheet.pdf - | grep -n 'Absolute Maximum\|Table 12' | head
sha256sum datasheet.pdf
curl -sI https://www.st.com/resource/en/datasheet/stm32g474re.pdf | head -3
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
# 证据保存与校验：种子 4735 示例：帧长 63 B、CRC16=0xD0CF、RSSI -45 dBm、退避 1 s、输入约 855 token/输出约 535 token（示例单价折算 USD 0.000898）
sha256sum evidence_D14-new-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D14-new-006）

```json
{
  "topic": "verify-datasheet-citation",
  "domain": "lwip-tcp",
  "steps": [
    "要求给出文档与章节/表号。",
    "打开官方 PDF/存档核对参数与条件。"
  ],
  "checks": [
    "文档/版本/章节可核对",
    "参数条件完整",
    "型号后缀匹配"
  ],
  "source": "lwIP 2.1.x 官方文档",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D14-new-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「数据手册引用核验：LwIP/TCP 实战」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「数据手册引用核验：LwIP/TCP 实战」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「数据手册引用核验：LwIP/TCP 实战」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「数据手册引用核验：LwIP/TCP 实战」核对：文档/版本/章节可核对 | 是否满足「文档/版本/章节可核对」 | 命令 `pdftotext -layout datasheet.pdf - \| grep -n… | 通过 / 需复核（D14-new-006） |
| 检查维度 5 | 「数据手册引用核验：LwIP/TCP 实战」核对：参数条件完整 | 是否满足「参数条件完整」 | 命令 `pdftotext -layout datasheet.pdf - \| grep -n… | 通过 / 需复核（D14-new-006） |

## 资源与成本口径（D14-new-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 855 token / 输出约 535 token | 按示例单价折算 USD 0.000898；种子 4735 示例：帧长 63 B、CRC16=0xD0CF、RSSI -45 dBm、退避 1 s、输入约 855 token/输出约 535 token（示例单价折算 USD 0.000898） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -45 dBm，帧长 63 B，CRC16=0xD0CF | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D14-new-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D14-new-006）

- **误区 1：** 把「典型值当最大值用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D14-new-006）。纠正：忽视温度/电压测试条件（记录 D14-new-006）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D14-new-006）。纠正：封装/后缀不同参数不同（记录 D14-new-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖忽视温度/电压测试条件，必须保留失败输出与 diff（D14-new-006）。纠正：编造不存在的章节（记录 D14-new-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4735 示例：帧长 63 B、CRC16=0xD0CF、RSSI -45 dBm、退避 1 s、输入约 855 token/输出约 535 token（示例单价折算 USD 0.000898） 仅作口径说明，上板需仪器与环境记录（D14-new-006）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D14-new-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D14-new-006）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D14-new-006）。

## 交付前自查（D14-new-006）

- [ ] 文档/版本/章节可核对（D14-new-006）
- [ ] 参数条件完整（D14-new-006）
- [ ] 型号后缀匹配（D14-new-006）
- [ ] 存档哈希记录（D14-new-006）
- [ ] 10% 丢包下重连/重试成功（D14-new-006）
- [ ] 任意分片下协议解析 100% 通过（D14-new-006）
- [ ] 已保存 `pdftotext -layout datasheet.pdf - | grep -n 'Absolute Maximum\…` 的原始输出、退出码与版本/日期（2026-12-16…（D14-new-006）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D14-new-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D14-new-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D14-new-006）

## 关联页面（D14-new-006）

- 配套深化页：[r05-deepen-006-verify-datasheet-citation-cross-tool.md](r05-deepen-006-verify-datasheet-citation-cross-tool.md)
- 同模块关联：[r05-007-verify-pcap-decode.md](r05-007-verify-pcap-decode.md)
- 跨模块阅读 D17：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D16）：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 跨模块入口（D19）：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)

## 来源与访问日期（D14-new-006）

以下来源用于「数据手册引用核验：LwIP/TCP 实战」 口径核对（记录 D14-new-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-006）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-006）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-006）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-006）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-006）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-006）

---

**上一篇**：[MQTT/TLS项目价格/版本/许可核验指南](./r05-005-verify-price-version.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[无线 OTA 升级、签名与回滚场景下的抓包解码核验](./r05-007-verify-pcap-decode.md)
