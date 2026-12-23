---
title: "上下文分层与预算模板：LwIP/TCP 协议栈与 Socket 排错调试任务单"
description: "上下文分层与预算在 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets）场景的落地：任务书…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "lwip-tcp", "topic/tcp", "topic/network"]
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

# 上下文分层与预算模板：LwIP/TCP 协议栈与 Socket 排错调试任务单

「上下文分层与预算模板：LwIP/TCP 协议栈与 Socket 排错调试任务单」不假设读者已记住手册细节，因此把对象「LwIP/TCP 协议栈与 Socket 排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-new-009）。本页按上下文分层与预算组织：验收命令为 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，通过标准为「列出常驻规则并压缩成要点清单（补充：见「上下文分层与预算模板：LwIP/TCP 协议栈与 Socket 排错调试任务单」）。」，核验日期 2026-12-16；算例口径种子 2891 示例：帧长 19 B、CRC16=0x41DB、RSSI -71 dBm、退避 2 s、输入约 411 token/输出约 131 token（示例单价折算 USD 0.00028）。

## 场景事实卡：上下文分层与预算模板：LwIP/TCP…（D02-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LwIP/TCP 协议栈与 Socket 排错 · 记录 D02-new-009 |
| 主题焦点 | 上下文分层与预算在 LwIP/TCP 协议栈与 Socket 排错（ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux… · 记录 D02-new-009 |
| 关键参数/锚点 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… · 记录 D02-new-009 |
| 寄存器/环境/约束 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… · 记录 D02-new-009 |
| 主验证命令 | `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` · 记录 D02-new-009 |
| 验收指标 | 列出常驻规则并压缩成要点清单。· 记录 D02-new-009 |
| 适用版本/核验日期 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux…；核验日期：2026-12-16 · 记录 D02-new-009 |

## 现场速查卡：上下文分层与预算模板：LwIP/TCP…（D02-new-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | ESP32-S3 LwIP 2.1.x / STM32G4+LAN8720 (RMII) / STM32G4+W5500 (SPI) / Linux sockets | 页面对象 LwIP/TCP（D02-new-009） |
| 关键参数与范围 | IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时；示例窗口 8192 B、示例 rcvbuf 4096 B | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | W5500 SPI SCK/MISO/MOSI/SCSn、INTn、RSTn；LAN8720 RMII TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK/MDIO/MDC；50 MHz 时钟 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap ; tshark -r tcp.pcap -Y 'tcp.analysis.retransmission \|\| tcp.analysis.zero_window' ; ss -tanp \|… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | E (14200) tcp: esp_transport_read: sock=54 select timeout=1000 ; W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3 ; E (16200) lwip: mem_malloc: could not allocate… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | 串口日志 + Wireshark 抓 TCP 流 + ss -tanp + 弱网 tc netem（delay/loss/duplicate） + 断网注入 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2891 示例：帧长 19 B、CRC16=0x41DB、RSSI -71 dBm、退避 2 s、输入约 411 token/输出约 131 token（示例单价折算 USD 0.00028） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | lwip；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-new-009 的版本、链接与复查周期 |

## 事实与参数记录（D02-new-009）

- **事实 1：** 上下文分三层：常驻规则（项目约定/编码规范）、任务输入（需求/日志/抓包摘要）、按需证据（手册章节/源码片段）。（D02-new-009）
- **事实 2：** 给路径与行号区间优于粘贴整文件；单次任务建议把 60% 预算留给源码与日志证据，20% 给规则，20% 留输出。（D02-new-009）
- **事实 3：** 长日志先按时间窗与关键字过滤，重复行聚合计数，保留首尾各 20 行与错误上下文。（D02-new-009）
- **事实 4：** 上下文接近上限时先做摘要/检查点文件，再开新会话，避免模型遗忘早期约束。（D02-new-009）
- **事实 5：** 抓包证据给字段摘要（tshark -T fields）而不是整段 hex dump，除非需要逐字节核对。（D02-new-009）
- **事实 6：** IPv4 MTU 1500 字节，TCP MSS = 1500 − 20(IPv4 头) − 20(TCP 头) = 1460 字节；IPv6 下 MSS 为 1440。（D02-new-009）
- **事实 7：** TCP 建立连接为三次握手 SYN → SYN-ACK → ACK；关闭为四次挥手 FIN/ACK，主动关闭方进入 TIME_WAIT（Linux 2MSL=60 s）。（D02-new-009）
- **事实 8：** recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D02-new-009）
- **事实 9：** LwIP 错误码：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15。（D02-new-009）
- **事实 10：** 种子 2891 示例：帧长 19 B、CRC16=0x41DB、RSSI -71 dBm、退避 2 s、输入约 411 token/输出约 131 token（示例单价折算 USD 0.00028）（D02-new-009）

## 场景拆解与工程边界：上下文分层与预算模板：LwIP/TCP…（D02-new-009）

面向 LwIP/TCP 协议栈与 Socket 排错的「上下文分层与预算模板：LwIP/TCP 协议栈与 Socket 排错调试任务单」（D02-new-009）：先列上下文分层与预算的输入/输出与判定阈值，再运行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 对照结果。（记录 S2891-6112/1） 团队复用时把本页的检查清单和模板放入 LwIP/TCP 协议栈与 Socket 排错的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S2891-6112/2）

把以下内容写入 D02-new-009 的复现记录：recv 返回 0 表示对端有序关闭；返回 -1 且 errno=EAGAIN/EWOULDBLOCK 表示非阻塞无数据或超时。（D02-new-009）（S2891-6112）。记录 D02-new-009 的关键前提：种子 2891 示例：帧长 19 B、CRC16=0x41DB、RSSI -71 dBm、退避 2 s、输入约 411 token/输出约 131 token（示例单价折算 USD 0.00028）（D02-new-009）；对应 S2891-6112 的证据文件。把以下内容写入 D02-new-009 的复现记录：LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8、ERR_ISCONN=-10、ERR_CONN=-11、ERR_ABRT=-13、ERR_RST=-14、ERR_CLSD=-15、ERR_ARG=-16；TCP flags SYN/FIN/RST/PSH/ACK（S2891-6112）。

在 LwIP/TCP 协议栈与 Socket 排错任务里，握手 RTT 1–50 ms；SYN 重传 1/2/4/8 s；Linux TIME_WAIT 2MSL=60 s；keepalive idle 7200 s 默认（Linux tcp_keepalive_time）可调；recv 超时示例 1000 ms，随后用 D02-new-009/S2891-6112 的记录对照预期。针对上下文分层与预算的落地：典型故障现象：connect 返回 -1 errno=11/ECONNREFUSED；把 D02-new-009 的判定结果写入 S2891-6112。编号 S2891-6112（D02-new-009）的算例条件：CRC16=0x41DB，帧长 19 B，信号 -71 dBm，重试退避 2 s，预算 411+131 token（USD 0.00028）。

若日志或抓包与预期不符，先复核 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8… 与版本信息，再调整假设（D02-new-009）（补充：见「上下文分层与预算模板：LwIP/TCP 协议栈与 Socket 排错调试任务单」）。（记录 S2891-6112/3） 本页算例/预算口径：种子 2891 示例：帧长 19 B、CRC16=0x41DB、RSSI -71 dBm、退避 2 s、输入约 411 token/输出约 131 token（示例单价折算 USD 0.00028）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S2891-6112/4）

将典型故障现象：大包发送卡住/半包解析错列为 D02-new-009 的必填证据（编号 S2891-6112）。另一条可核验信息：日志样例：W (15100) lwip: tcp_slowtmr: pcb 0x3fce1234 unacked=3；它决定 LwIP/TCP 协议栈与 Socket 排错的排错顺序与回退点（D02-new-009 / S2891-6112）（补充：见「上下文分层与预算模板：LwIP/TCP 协议栈与 Socket 排错调试任务单」）。具体到 D02-new-009：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳。对 D02-new-009 的预算口径（S2891-6112）：输入 411 token、输出 131 token、折算 USD 0.00028；伴随 0x41DB/19 B/-71 dBm/2 s 的复算参数。

页面 D02-new-009 面向需要交付结果的读者：核心是 LwIP/TCP 协议栈与 Socket 排错的上下文分层与预算，参数按 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 核对，种子 2891 示例：帧长 19 B、CRC16=0x41DB、RSSI -71 dBm、退避 2 s、输入约 411 token/输出约 131 token（示例单价折算 USD 0.00028）。（记录 S2891-6112/5） 记录 D02-new-009/S2891-6112 的示例参数：19 B 帧、0x41DB 校验、-71 dBm、2 s 退避、411/131 token（USD 0.00028）。完成后把本页 D02-new-009 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S2891-6112/6）

在 D02-new-009 的证据表中补一行：LwIP pbuf/socket 池配置过小或泄漏（编号 S2891-6112）。在执行记录中补充：列出常驻规则并压缩成要点清单，并由 D02-new-009 的验收清单核对（S2891-6112）。工作底稿里应保留这一条：估算 token（中文约 1 字≈0.6–1 token，英文/代码约 4 字符≈1 token）并留出输出余量（D02-new-009 / S2891-6112）（补充：见「上下文分层与预算模板：LwIP/TCP 协议栈与 Socket 排错调试任务单」）。

## 核心操作要点（8 条）（D02-new-009）

1. **范围与完成定义。** 「上下文分层与预算模板：LwIP/TCP 协议栈与 Socket 排错调试任务单」的第一约束是边界：对象 LwIP/TCP 协议栈与 Socket 排错，方法上下文分层与预算，禁止把示例值当实测，任何范围外优化另立任务。记录 D02-new-009：对象 LwIP/TCP 协议栈与 Socket 排错，方法上下文分层与预算，验收命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 context-budget-lwip-tcp，来源锚点 lwIP 2.1.x 官方文档，算例/预算种子 2891 示例：帧长 19 B、CRC16=0x41DB、RSSI -71 dBm、退避 2 s、输入约 411 token/输出约 131 token（示例单价折算 USD 0.00028）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 2891 示例：帧长 19 B、CRC16=0x41DB、RSSI -71 dBm、退避 2 s、输入约 411 token/输出约 131 token（示例单价折算 USD 0.00028） 仅用于说明计算口径。核验口径 D02-new-009：IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY、SO_KEEPALIVE；select/poll 超时…；寄存器/字段 LwIP error：ERR_MEM=-1、ERR_BUF=-2、ERR_TIMEOUT=-3、ERR_RTE=-4、ERR_INPROGRESS=-5、ERR_VAL=-6、ERR_WOULDBLOCK=-7、ERR_USE=-8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D02-new-009：先执行 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D02-new-009）：列出常驻规则并压缩成要点清单。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D02-new-009）：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳；次级风险未设置 recv/send 超时导致任务永久阻塞。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D02-new-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D02-new-009）：下次重跑 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D02-new-009）

以下命令按 LwIP/TCP 协议栈与 Socket 排错与上下文分层与预算的路径改写后执行，输出与版本需保存到证据目录（记录 D02-new-009）（补充：见「上下文分层与预算模板：LwIP/TCP 协议栈与 Socket 排错调试任务单」）。

```bash
tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap
tshark -r tcp.pcap -Y 'tcp.analysis.retransmission || tcp.analysis.zero_window'
ss -tanp | head -30
tc qdisc add dev eth0 root netem delay 200ms loss 5% duplicate 1%
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 2891 示例：帧长 19 B、CRC16=0x41DB、RSSI -71 dBm、退避 2 s、输入约 411 token/输出约 131 token（示例单价折算 USD 0.00028）
sha256sum evidence_D02-new-009.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-new-009）

```yaml
task_id: D02-new-009
objective: "上下文分层与预算模板：LwIP/TCP 协议栈与 Socket 排错调试任务单"
domain: "lwip-tcp"
method: "上下文分层与预算"
params: "IPv4 MTU 1500，TCP MSS 1460（IPv6 1440）；TCP 状态机；窗口/重传/超时；SO_RCVTIMEO、TCP_NODELAY…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "10% 丢包下重连/重试成功"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 检查维度对照（D02-new-009）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「上下文分层与预算模板：LwIP/TCP 协议栈与…」核对：connect 超时/拒绝 | 端口未监听、路由/ARP 未通或防火墙拒绝 | Wireshark 看 SYN/SYN-ACK/RST | SYN 有响应且三次握手完成 |
| 检查维度 2 | 「上下文分层与预算模板：LwIP/TCP 协议栈与…」核对：recv 半包/粘包 | 未按长度字段/分隔符组帧 | 抓包对比应用读取日志 | 解析器在任意分片下输出一致 |
| 检查维度 3 | 「上下文分层与预算模板：LwIP/TCP 协议栈与…」核对：吞吐低/卡顿 | 零窗口、重传或 Nagle 与小包叠加 | tshark zero_window/retransmission + 窗口值 | 无连续零窗口且重传 <1% |
| 检查维度 4 | 「上下文分层与预算模板：LwIP/TCP 协议栈与…」核对：列出常驻规则并压缩成要点清单。| 是否满足「列出常驻规则并压缩成要点清单。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D02-new-009） |
| 检查维度 5 | 「上下文分层与预算模板：LwIP/TCP 协议栈与…」核对：按时间窗裁剪日志/抓包并标注来源文件与行号。| 是否满足「按时间窗裁剪日志/抓包并标注来源文件与行号。」 | 命令 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w… | 通过 / 需复核（D02-new-009） |

## 时间窗口与预算（D02-new-009）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 411 token / 输出约 131 token | 按示例单价折算 USD 0.00028；种子 2891 示例：帧长 19 B、CRC16=0x41DB、RSSI -71 dBm、退避 2 s、输入约 411 token/输出约 131 token（示例单价折算 USD 0.00028） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -71 dBm，帧长 19 B，CRC16=0x41DB | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-new-009 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D02-new-009）

- **误区 1：** 把「把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-new-009）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D02-new-009）。
- **误区 2：** 未核对版本与来源就引用参数：lwIP 2.1.x 官方文档的适用版本/章节需与 LwIP/TCP 协议栈与 Socket 排错匹配（D02-new-009）。纠正：LwIP pbuf/socket 池配置过小或泄漏（记录 D02-new-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未设置 recv/send 超时导致任务永久阻塞，必须保留失败输出与 diff（D02-new-009）。纠正：TCP 未处理部分读/写与 EAGAIN（记录 D02-new-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2891 示例：帧长 19 B、CRC16=0x41DB、RSSI -71 dBm、退避 2 s、输入约 411 token/输出约 131 token（示例单价折算 USD 0.00028） 仅作口径说明，上板需仪器与环境记录（D02-new-009）。纠正：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳（记录 D02-new-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-new-009）。纠正：未设置 recv/send 超时导致任务永久阻塞（记录 D02-new-009）。

## 签字前检查（D02-new-009）

- [ ] 列出常驻规则并压缩成要点清单。（D02-new-009）
- [ ] 按时间窗裁剪日志/抓包并标注来源文件与行号。（D02-new-009）
- [ ] 估算 token（中文约 1 字≈0.6–1 token，英文/代码约 4 字符≈1 token）并留出输出余量。（D02-new-009）
- [ ] 长任务写检查点文件：已完成/待办/关键事实/下一步命令。（D02-new-009）
- [ ] 任务书含验收命令与禁止项（D02-new-009）
- [ ] 上下文先给路径/时间窗再看全文（D02-new-009）
- [ ] 已保存 `tcpdump -i any -nn -S -s0 'tcp port 8080' -w tcp.pcap` 的原始输出、退出码与版本/日期（2026-12-16）（D02-new-009）
- [ ] 已核对 lwIP 2.1.x 官方文档的适用版本/章节并标注来源（D02-new-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-new-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-new-009）

## 延伸阅读（D02-new-009）

- 配套深化页：[r05-deepen-009-context-budget-lwip-tcp-capture-perm.md](r05-deepen-009-context-budget-lwip-tcp-capture-perm.md)
- 同模块关联：[r05-021-injection-isolation-wifi-provision.md](r05-021-injection-isolation-wifi-provision.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与核验日期（D02-new-009）

以下来源用于「上下文分层与预算模板：LwIP/TCP 协议栈与 Socket…」 口径核对（记录 D02-new-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- lwIP 2.1.x 官方文档：[https://www.nongnu.org/lwip/2_1_x/index.html](https://www.nongnu.org/lwip/2_1_x/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-009）
- ESP-IDF LwIP 网络文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-009）
- RFC 791 IPv4：[https://www.rfc-editor.org/rfc/rfc791.html](https://www.rfc-editor.org/rfc/rfc791.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-009）
- RFC 768 UDP：[https://www.rfc-editor.org/rfc/rfc768.html](https://www.rfc-editor.org/rfc/rfc768.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-009）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-009）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-009）

---

**上一篇**：[围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南](./r05-008-context-budget-mqtt-tls.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wireshark/tcpdump 抓包与空口分析项目如何做上下文分层与预算](./r05-010-context-budget-packet-capture.md)
