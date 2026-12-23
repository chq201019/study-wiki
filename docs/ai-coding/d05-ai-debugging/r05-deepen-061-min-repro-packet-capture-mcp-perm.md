---
title: "深化：Wireshark/tcpdump 抓包与空口分析的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕「Wireshark/tcpdump 抓包与空口分析的最小可复现构建：AI 辅助调试实战」补充 Wireshark/tcpdump 抓包与空口分析的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "packet-capture", "topic/network", "topic/capture"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-061-min-repro-packet-capture.md"
sources:
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wireshark 显示过滤器参考 · https://www.wireshark.org/docs/dfref/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9112 HTTP/1.1 · https://www.rfc-editor.org/rfc/rfc9112.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wireshark/tcpdump 抓包与空口分析的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发

「深化：Wireshark/tcpdump 抓包与空口分析的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-061）。本页按最小可复现构建组织：验收命令为 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，通过标准为「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志（补充：见「深化：Wireshark/tcpdump 抓包与空口分析的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发」）。」，核验日期 2026-12-16；算例口径种子 1002 示例：帧长 50 B、CRC16=0x4ECA、RSSI -52 dBm、退避 4 s、输入约 1322 token/输出约 162 token（示例单价折算 USD 0.000591）。

## 输入与约束锚点：深化：Wireshark/tcpdump…（D05-deepen-061）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D05-deepen-061 |
| 主题焦点 | MCP 工具权限与数据外发：围绕「Wireshark/tcpdump 抓包与空口分析的最小可复现构建：AI 辅助调试实战」补充 Wireshark/tcpdump 抓包与空口分析的失败假设复盘、跨工具对照、弱网… · 记录 D05-deepen-061 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D05-deepen-061 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D05-deepen-061 |
| 主验证命令 | `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` · 记录 D05-deepen-061 |
| 验收指标 | 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。· 记录 D05-deepen-061 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D05-deepen-061 |

## 关键字段与命令速查表：深化：Wireshark/tcpdump…（D05-deepen-061）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D05-deepen-061） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1002 示例：帧长 50 B、CRC16=0x4ECA、RSSI -52 dBm、退避 4 s、输入约 1322 token/输出约 162 token（示例单价折算 USD 0.000591） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-061 的版本、链接与复查周期 |

## 具体事实（10 项）（D05-deepen-061）

- **事实 1：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D05-deepen-061）
- **事实 2：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D05-deepen-061）
- **事实 3：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D05-deepen-061）
- **事实 4：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D05-deepen-061）
- **事实 5：** TLS 流量只能看到 SNI（tls.handshake.extensions_server_name）与证书，应用数据需会话密钥（SSLKEYLOGFILE）才能解密。（D05-deepen-061）
- **事实 6：** 最小复现应同时固定硬件版本、固件 commit、SDK 版本、配置项、网络环境与输入数据五要素。（D05-deepen-061）
- **事实 7：** 把复现步骤压缩成单条可执行命令或脚本，任何人工前置步骤都会降低复现率。（D05-deepen-061）
- **事实 8：** 一次只保留一个变量（信道/SSID/断网时间/负载），去掉与故障无关的业务逻辑。（D05-deepen-061）
- **事实 9：** 记录复现率（如 10 次中 7 次）比「有时出现」更可验收，目标 ≥80%。（D05-deepen-061）
- **事实 10：** 种子 1002 示例：帧长 50 B、CRC16=0x4ECA、RSSI -52 dBm、退避 4 s、输入约 1322 token/输出约 162 token（示例单价折算 USD 0.000591）（D05-deepen-061）

## 场景说明与限制条件：深化：Wireshark/tcpdump…（D05-deepen-061）

面向 Wireshark/tcpdump 抓包与空口分析的「深化：Wireshark/tcpdump 抓包与空口分析的最小可复现构建：AI 辅助调试实战——MCP…」（D05-deepen-061）：先列最小可复现构建的输入/输出与判定阈值，再运行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 对照结果。（记录 S1002-4408/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S1002-4408/2）

把以下内容写入 D05-deepen-061 的复现记录：snaplen 截断导致应用层字段缺失（S1002-4408）。在 D05-deepen-061 的证据表中补一行：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志（编号 S1002-4408）。在 D05-deepen-061 的核查（编号 S1002-4408）中，连续运行 ≥10 次统计复现率，低于 80% 时继续收敛变量。

从风险控制角度，把最小复现目录、hex/elf 校验和与网络拓扑图归档到证据目录；在 D05-deepen-061 中把它写成失败注入或回归用例（S1002-4408）。另一条可核验信息：Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）（补充：见「深化：Wireshark/tcpdump 抓包与空口分析的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发」）。（D05-deepen-061）；它决定 Wireshark/tcpdump 抓包与空口分析的排错顺序与回退点（D05-deepen-061 / S1002-4408）（补充：见「深化：Wireshark/tcpdump 抓包与空口分析的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发」）。记录 D05-deepen-061/S1002-4408 的示例参数：50 B 帧、0x4ECA 校验、-52 dBm、4 s 退避、1322/162 token（USD 0.000591）。

如果 tcpdump 手册页的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「深化：Wireshark/tcpdump 抓包与空口分析的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发」）。（记录 S1002-4408/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S1002-4408/4）

把以下内容写入 D05-deepen-061 的复现记录：Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D05-deepen-061）（S1002-4408）。针对最小可复现构建的落地：最小复现应同时固定硬件版本、固件 commit、SDK 版本、配置项、网络环境与输入数据五要素（补充：见「深化：Wireshark/tcpdump 抓包与空口分析的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发」）。（D05-deepen-061）；把 D05-deepen-061 的判定结果写入 S1002-4408。复核 D05-deepen-061 时逐字确认：一次只保留一个变量（信道/SSID/断网时间/负载），去掉与故障无关的业务逻辑。（D05-deepen-061）（S1002-4408）。本页 S1002-4408 复算样例：0x4ECA（CRC16）、50 B 载荷、-52 dBm、4 s、1322/162 token、USD 0.000591，记录于 D05-deepen-061。

围绕「深化：Wireshark/tcpdump 抓包与空口分析的最小可复现构建：AI 辅助调试实战——MCP…」（记录 D05-deepen-061），工程对象是 Wireshark/tcpdump 抓包与空口分析，本轮用最小可复现构建把现象、证据与验收拆成可复跑步骤，种子 1002 示例：帧长 50 B、CRC16=0x4ECA、RSSI -52 dBm、退避 4 s、输入约 1322 token/输出约 162 token（示例单价折算 USD 0.000591）。（记录 S1002-4408/5） 记录 D05-deepen-061/S1002-4408 的示例参数：50 B 帧、0x4ECA 校验、-52 dBm、4 s 退避、1322/162 token（USD 0.000591）。本页 D05-deepen-061 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S1002-4408/6）

具体到 D05-deepen-061：种子 1002 示例：帧长 50 B、CRC16=0x4ECA、RSSI -52 dBm、退避 4 s、输入约 1322 token/输出约 162 token（示例单价折算 USD 0.000591）（D05-deepen-061）。把上述事实落到 Wireshark/tcpdump 抓包与空口分析场景：802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13 PINGRESP/14 DISCONNECT；TLS ContentType 22 Handshake/23 Application Data，最终以 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 输出复核（D05-deepen-061 / S1002-4408）。现场核对项（D05-deepen-061）：tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐，同时保留 S1002-4408 的原始输出。

## 关键结论与口径（8 条）（D05-deepen-061）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-deepen-061：对象 Wireshark/tcpdump 抓包与空口分析，方法最小可复现构建，验收命令 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 min-repro-packet-capture-mcp-perm，来源锚点 tcpdump 手册页，算例/预算种子 1002 示例：帧长 50 B、CRC16=0x4ECA、RSSI -52 dBm、退避 4 s、输入约 1322 token/输出约 162 token（示例单价折算 USD 0.000591）。
3. **事实参数与口径。** 引用官方来源 tcpdump 手册页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-deepen-061：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-deepen-061：先执行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-deepen-061）：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：未切换到 monitor mode 或信道不匹配；次级风险：过滤表达式把关键握手过滤掉。两者都应写成反例/失败注入并加入回归集。反例记录（D05-deepen-061）：未切换到 monitor mode 或信道不匹配；次级风险过滤表达式把关键握手过滤掉。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-deepen-061）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-deepen-061）：下次重跑 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，更新来源日期与遗留项清单。

## 可执行示例与模板（D05-deepen-061）

以下命令按 Wireshark/tcpdump 抓包与空口分析与最小可复现构建的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-061）（补充：见「深化：Wireshark/tcpdump 抓包与空口分析的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发」）。

```bash
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
sudo tcpdump -i wlan0 -nn -s0 -w wifi.pcap
sudo tcpdump -i any -nn -s0 -C 32 -W 8 -w mqtt-%Y%m%d.pcap 'tcp port 8883'
tshark -r mqtt.pcap -q -z io,stat,1,'tcp.analysis.retransmission'
# 最小可复现构建 记录：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 1002 示例：帧长 50 B、CRC16=0x4ECA、RSSI -52 dBm、退避 4 s、输入约 1322 token/输出约 162 token（示例单价折算 USD 0.000591）
sha256sum evidence_D05-deepen-061.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-061）

```text
# 观测点：tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐
# 假设 1：未切换到 monitor mode 或信道不匹配
# 假设 2：过滤表达式把关键握手过滤掉
# 预期日志样例：tcpdump: verbose output suppressed, use -v or -vv for full protocol decode
# 注入/回退：清空过滤表达式抓 100 包 → 采集证据 → 恢复环境
# 判定：抓包文件可被 tshark 解析且无丢包提示
# 方法要点：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。
```

## 记录与判定表（D05-deepen-061）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Wireshark/tcpdump…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「深化：Wireshark/tcpdump…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「深化：Wireshark/tcpdump…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「深化：Wireshark/tcpdump…」核对：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。| 是否满足「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D05-deepen-061） |
| 检查维度 5 | 「深化：Wireshark/tcpdump…」核对：写 run.sh：烧录指定 commit → 按固定顺序上电 →… | 是否满足「写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 →… | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D05-deepen-061） |

## token/重试预算表（D05-deepen-061）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1322 token / 输出约 162 token | 按示例单价折算 USD 0.000591；种子 1002 示例：帧长 50 B、CRC16=0x4ECA、RSSI -52 dBm、退避 4 s、输入约 1322 token/输出约 162 token（示例单价折算 USD 0.000591） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -52 dBm，帧长 50 B，CRC16=0x4ECA | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-061 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D05-deepen-061）

- **误区 1：** 把「未切换到 monitor mode 或信道不匹配」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-061）。纠正：过滤表达式把关键握手过滤掉（记录 D05-deepen-061）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D05-deepen-061）。纠正：snaplen 截断导致应用层字段缺失（记录 D05-deepen-061）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖过滤表达式把关键握手过滤掉，必须保留失败输出与 diff（D05-deepen-061）。纠正：复现依赖手工步骤或特定手机/路由器环境，换人即失效（记录 D05-deepen-061）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1002 示例：帧长 50 B、CRC16=0x4ECA、RSSI -52 dBm、退避 4 s、输入约 1322 token/输出约 162 token（示例单价折算 USD 0.000591） 仅作口径说明，上板需仪器与环境记录（D05-deepen-061）。纠正：未切换到 monitor mode 或信道不匹配（记录 D05-deepen-061）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-061）。纠正：过滤表达式把关键握手过滤掉（记录 D05-deepen-061）。

## 交付前自查（D05-deepen-061）

- [ ] 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。（D05-deepen-061）
- [ ] 写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。（D05-deepen-061）
- [ ] 连续运行 ≥10 次统计复现率，低于 80% 时继续收敛变量。（D05-deepen-061）
- [ ] 把最小复现目录、hex/elf 校验和与网络拓扑图归档到证据目录。（D05-deepen-061）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D05-deepen-061）
- [ ] 关键握手/重连序列完整呈现（D05-deepen-061）
- [ ] 已保存 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的原始输出、退出码与版本/日期（2026-12-16…（D05-deepen-061）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D05-deepen-061）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-061）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-061）

## 延伸阅读（D05-deepen-061）

- 基础页：[r05-061-min-repro-packet-capture.md](r05-061-min-repro-packet-capture.md)
- 同模块关联：[r05-deepen-038-fault-inject-coap-thread-routing-context.md](r05-deepen-038-fault-inject-coap-thread-routing-context.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-deepen-061）

以下来源用于「深化：Wireshark/tcpdump…」 口径核对（记录 D05-deepen-061），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：Wireshark/tcpdump 抓包与空口分析的最小可复现构建：AI 辅助调试实战——MCP 工具权限与数据外发」）。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-061）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-061）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-061）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-061）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-061）

---

**上一篇**：[面向LwIP/TCP的修复验证与回归防复发全流程——抓包/串口命令审批与沙箱](./r05-deepen-060-fix-regression-lwip-tcp-capture-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wireshark/tcpdump 抓包与空口分析：日志分级与断点调试排错手册——模型路由](./r05-deepen-062-logs-breakpoints-packet-capture-routing-context.md)
