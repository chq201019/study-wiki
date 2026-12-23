---
title: "深化：Wireshark/tcpdump 抓包与空口分析项目如何做上下文分层与预算——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕「Wireshark/tcpdump 抓包与空口分析项目如何做上下文分层与预算」补充 Wireshark/tcpdump 抓包与空口分析的失败样例、裁剪前后 token 对比、反例与团队复用清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "packet-capture", "topic/network", "topic/capture"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r05-010-context-budget-packet-capture.md"
sources:
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wireshark 显示过滤器参考 · https://www.wireshark.org/docs/dfref/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9112 HTTP/1.1 · https://www.rfc-editor.org/rfc/rfc9112.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wireshark/tcpdump 抓包与空口分析项目如何做上下文分层与预算——MCP 工具权限与数据外发

「深化：Wireshark/tcpdump 抓包与空口分析项目如何做上下文分层与预算——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-deepen-010）。本页按上下文分层与预算组织：验收命令为 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，通过标准为「列出常驻规则并压缩成要点清单（补充：见「深化：Wireshark/tcpdump 抓包与空口分析项目如何做上下文分层与预算——MCP 工具权限与数据外发」）。」，核验日期 2026-12-16；算例口径种子 3001 示例：帧长 9 B、CRC16=0x8BE9、RSSI -71 dBm、退避 2 s、输入约 521 token/输出约 241 token（示例单价折算 USD 0.000445）。

## 事实与参数锚点：深化：Wireshark/tcpdump…（D02-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D02-deepen-010 |
| 主题焦点 | MCP 工具权限与数据外发：围绕「Wireshark/tcpdump 抓包与空口分析项目如何做上下文分层与预算」补充 Wireshark/tcpdump 抓包与空口分析的失败样例、裁剪前后 token 对比… · 记录 D02-deepen-010 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D02-deepen-010 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D02-deepen-010 |
| 主验证命令 | `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` · 记录 D02-deepen-010 |
| 验收指标 | 列出常驻规则并压缩成要点清单。· 记录 D02-deepen-010 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D02-deepen-010 |

## 参数、时序与日志速查：深化：Wireshark/tcpdump…（D02-deepen-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D02-deepen-010） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3001 示例：帧长 9 B、CRC16=0x8BE9、RSSI -71 dBm、退避 2 s、输入约 521 token/输出约 241 token（示例单价折算 USD 0.000445） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-deepen-010 的版本、链接与复查周期 |

## 本页事实清单（D02-deepen-010）

- **事实 1：** 上下文分三层：常驻规则（项目约定/编码规范）、任务输入（需求/日志/抓包摘要）、按需证据（手册章节/源码片段）。（D02-deepen-010）
- **事实 2：** 给路径与行号区间优于粘贴整文件；单次任务建议把 60% 预算留给源码与日志证据，20% 给规则，20% 留输出。（D02-deepen-010）
- **事实 3：** 长日志先按时间窗与关键字过滤，重复行聚合计数，保留首尾各 20 行与错误上下文。（D02-deepen-010）
- **事实 4：** 上下文接近上限时先做摘要/检查点文件，再开新会话，避免模型遗忘早期约束。（D02-deepen-010）
- **事实 5：** 抓包证据给字段摘要（tshark -T fields）而不是整段 hex dump，除非需要逐字节核对。（D02-deepen-010）
- **事实 6：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D02-deepen-010）
- **事实 7：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D02-deepen-010）
- **事实 8：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D02-deepen-010）
- **事实 9：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D02-deepen-010）
- **事实 10：** 种子 3001 示例：帧长 9 B、CRC16=0x8BE9、RSSI -71 dBm、退避 2 s、输入约 521 token/输出约 241 token（示例单价折算 USD 0.000445）（D02-deepen-010）

## 场景拆解与工程边界：深化：Wireshark/tcpdump…（D02-deepen-010）

本页 D02-deepen-010 的讨论边界限定在 Wireshark/tcpdump 抓包与空口分析：不做无关 refactor，只围绕上下文分层与预算收集可验证证据，种子 3001 示例：帧长 9 B、CRC16=0x8BE9、RSSI -71 dBm、退避 2 s、输入约 521 token/输出约 241 token（示例单价折算 USD 0.000445）。（记录 S3001-7669/1） 每条结论都对应 tcpdump 手册页的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D02-deepen-010）。（记录 S3001-7669/2）

现场记录要点：tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件（补充：见「深化：Wireshark/tcpdump 抓包与空口分析项目如何做上下文分层与预算——MCP 工具权限与数据外发」）。（D02-deepen-010）；填写时附上 D02-deepen-010 与编号 S3001-7669。对 D02-deepen-010 而言，802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D02-deepen-010），这是后续判定与回归的依据（S3001-7669）。本页证据要求写明：种子 3001 示例：帧长 9 B、CRC16=0x8BE9、RSSI -71 dBm、退避 2 s、输入约 521 token/输出约 241 token（示例单价折算 USD 0.000445）（D02-deepen-010），并据此记录 S3001-7669。

针对上下文分层与预算的落地：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式；把 D02-deepen-010 的判定结果写入 S3001-7669。面向 Wireshark/tcpdump 抓包与空口分析，抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s；若偏差超阈值，按 D02-deepen-010 的步骤回退（S3001-7669）。记录 D02-deepen-010/S3001-7669 的示例参数：9 B 帧、0x8BE9 校验、-71 dBm、2 s 退避、521/241 token（USD 0.000445）（补充：见「深化：Wireshark/tcpdump 抓包与空口分析项目如何做上下文分层与预算——MCP 工具权限与数据外发」）。

事实依据来自 tcpdump 手册页与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…（补充：见「深化：Wireshark/tcpdump 抓包与空口分析项目如何做上下文分层与预算——MCP 工具权限与数据外发」）。（记录 S3001-7669/3） 记录 D02-deepen-010 的下一步：按 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 复跑并保存输出；若仍失败，把把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳写成最小反例。（记录 S3001-7669/4）

复核 D02-deepen-010 时逐字确认：典型故障现象：抓不到目标流量（接口/过滤/加密）（S3001-7669）。结合上下文分层与预算，典型故障现象：pcap 丢包（ring buffer 不足）；若与预期不符，按 S3001-7669 回到原始证据定位（D02-deepen-010）。记录 D02-deepen-010 的关键前提：日志样例：listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header)；对应 S3001-7669 的证据文件。记录 D02-deepen-010/S3001-7669 的示例参数：9 B 帧、0x8BE9 校验、-71 dBm、2 s 退避、521/241 token（USD 0.000445）（补充：见「深化：Wireshark/tcpdump 抓包与空口分析项目如何做上下文分层与预算——MCP 工具权限与数据外发」）。

页面 D02-deepen-010 以 Wireshark/tcpdump 抓包与空口分析为中心，不做范围外改动；主线上下文分层与预算，种子 3001 示例：帧长 9 B、CRC16=0x8BE9、RSSI -71 dBm、退避 2 s、输入约 521 token/输出约 241 token（示例单价折算 USD 0.000445）。（记录 S3001-7669/5） 本页 D02-deepen-010 的种子算例（S3001-7669）：帧长 9 B、CRC16=0x8BE9、RSSI -71 dBm、退避 2 s、输入约 521 token/输出约 241 token（USD 0.000445）。最终交付包含：证据包、命令记录、种子 3001 示例：帧长 9 B、CRC16=0x8BE9、RSSI -71 dBm、退避 2 s、输入约 521 token/输出约 241 token（示例单价折算 USD 0.000445） 的预算说明、风险清单与验收签字。（记录 S3001-7669/6）

记录 D02-deepen-010 的关键前提：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳；对应 S3001-7669 的证据文件。执行上下文分层与预算时注意：过滤表达式把关键握手过滤掉；最终由 D02-deepen-010 的清单核验（S3001-7669）。围绕 D02-deepen-010，列出常驻规则并压缩成要点清单；该条对应记录编号 S3001-7669。

## 关键要点（8 条）（D02-deepen-010）

1. **范围与完成定义。** 处理「深化：Wireshark/tcpdump 抓包与空口分析项目如何做上下文分层与预算——MCP…」时先固定完成定义：以 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 复跑并满足「列出常驻规则并压缩成要点清单。」，改动范围限定在 Wireshark/tcpdump 抓包与空口分析，不顺手修改无关模块。记录 D02-deepen-010：对象 Wireshark/tcpdump 抓包与空口分析，方法上下文分层与预算，验收命令 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`。
2. **输入证据与上下文。** 把 tcpdump 手册页的适用版本、章节与本地 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 context-budget-packet-capture-mcp-perm，来源锚点 tcpdump 手册页，算例/预算种子 3001 示例：帧长 9 B、CRC16=0x8BE9、RSSI -71 dBm、退避 2 s、输入约 521 token/输出约 241 token（示例单价折算 USD 0.000445）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3001 示例：帧长 9 B、CRC16=0x8BE9、RSSI -71 dBm、退避 2 s、输入约 521 token/输出约 241 token（示例单价折算 USD 0.000445） 仅用于说明计算口径。核验口径 D02-deepen-010：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D02-deepen-010：先执行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D02-deepen-010）：列出常驻规则并压缩成要点清单。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D02-deepen-010）：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳；次级风险未切换到 monitor mode 或信道不匹配。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D02-deepen-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D02-deepen-010）：下次重跑 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D02-deepen-010）

以下命令按 Wireshark/tcpdump 抓包与空口分析与上下文分层与预算的路径改写后执行，输出与版本需保存到证据目录（记录 D02-deepen-010）（补充：见「深化：Wireshark/tcpdump 抓包与空口分析项目如何做上下文分层与预算——MCP 工具权限与数据外发」）。

```bash
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
sudo tcpdump -i wlan0 -nn -s0 -w wifi.pcap
sudo tcpdump -i any -nn -s0 -C 32 -W 8 -w mqtt-%Y%m%d.pcap 'tcp port 8883'
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 3001 示例：帧长 9 B、CRC16=0x8BE9、RSSI -71 dBm、退避 2 s、输入约 521 token/输出约 241 token（示例单价折算 USD 0.000445）
sha256sum evidence_D02-deepen-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-deepen-010）

```yaml
task_id: D02-deepen-010
objective: "深化：Wireshark/tcpdump 抓包与空口分析项目如何做上下文分层与预算——MCP 工具权限与数据外发"
domain: "packet-capture"
method: "上下文分层与预算"
params: "snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "抓包文件可被 tshark 解析且无丢包提示"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 记录与判定表（D02-deepen-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Wireshark/tcpdump…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「深化：Wireshark/tcpdump…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「深化：Wireshark/tcpdump…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「深化：Wireshark/tcpdump…」核对：列出常驻规则并压缩成要点清单。| 是否满足「列出常驻规则并压缩成要点清单。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D02-deepen-010） |
| 检查维度 5 | 「深化：Wireshark/tcpdump…」核对：按时间窗裁剪日志/抓包并标注来源文件与行号。| 是否满足「按时间窗裁剪日志/抓包并标注来源文件与行号。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D02-deepen-010） |

## token/重试预算表（D02-deepen-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 521 token / 输出约 241 token | 按示例单价折算 USD 0.000445；种子 3001 示例：帧长 9 B、CRC16=0x8BE9、RSSI -71 dBm、退避 2 s、输入约 521 token/输出约 241 token（示例单价折算 USD 0.000445） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -71 dBm，帧长 9 B，CRC16=0x8BE9 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-deepen-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D02-deepen-010）

- **误区 1：** 把「把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-deepen-010）。纠正：未切换到 monitor mode 或信道不匹配（记录 D02-deepen-010）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D02-deepen-010）。纠正：过滤表达式把关键握手过滤掉（记录 D02-deepen-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未切换到 monitor mode 或信道不匹配，必须保留失败输出与 diff（D02-deepen-010）。纠正：snaplen 截断导致应用层字段缺失（记录 D02-deepen-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3001 示例：帧长 9 B、CRC16=0x8BE9、RSSI -71 dBm、退避 2 s、输入约 521 token/输出约 241 token（示例单价折算 USD 0.000445） 仅作口径说明，上板需仪器与环境记录（D02-deepen-010）。纠正：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳（记录 D02-deepen-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-deepen-010）。纠正：未切换到 monitor mode 或信道不匹配（记录 D02-deepen-010）。

## 放行检查（D02-deepen-010）

- [ ] 列出常驻规则并压缩成要点清单。（D02-deepen-010）
- [ ] 按时间窗裁剪日志/抓包并标注来源文件与行号。（D02-deepen-010）
- [ ] 估算 token（中文约 1 字≈0.6–1 token，英文/代码约 4 字符≈1 token）并留出输出余量。（D02-deepen-010）
- [ ] 长任务写检查点文件：已完成/待办/关键事实/下一步命令。（D02-deepen-010）
- [ ] 任务书含验收命令与禁止项（D02-deepen-010）
- [ ] 上下文先给路径/时间窗再看全文（D02-deepen-010）
- [ ] 已保存 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的原始输出、退出码与版本/日期（2026-12-16…（D02-deepen-010）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D02-deepen-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-deepen-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-deepen-010）

## 参考与互链（D02-deepen-010）

- 基础页：[r05-010-context-budget-packet-capture.md](r05-010-context-budget-packet-capture.md)
- 同模块关联：[r05-deepen-013-few-shot-mqtt-tls-audit-license.md](r05-deepen-013-few-shot-mqtt-tls-audit-license.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与访问日期（D02-deepen-010）

以下来源用于「深化：Wireshark/tcpdump…」 口径核对（记录 D02-deepen-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：Wireshark/tcpdump 抓包与空口分析项目如何做上下文分层与预算——MCP 工具权限与数据外发」）。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-010）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-010）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-010）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-010）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-010）

---

**上一篇**：[上下文分层与预算模板：LwIP/TCP 协议栈与 Socket 排错调试任务单——抓包/串](./r05-deepen-009-context-budget-lwip-tcp-capture-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Few-shot 与反例——面向Wi-Fi 配网的上下文与提示设计——模型路由、上下文窗口](./r05-deepen-011-few-shot-wifi-provision-routing-context.md)
