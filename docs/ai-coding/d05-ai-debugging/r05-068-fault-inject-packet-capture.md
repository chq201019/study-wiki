---
title: "Wireshark/tcpdump 抓包与空口分析：故障注入与边界复现排错手册"
description: "Wireshark/tcpdump 抓包与空口分析场景下的故障注入与边界复现：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "packet-capture", "topic/network", "topic/capture"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wireshark 显示过滤器参考 · https://www.wireshark.org/docs/dfref/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9112 HTTP/1.1 · https://www.rfc-editor.org/rfc/rfc9112.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wireshark/tcpdump 抓包与空口分析：故障注入与边界复现排错手册

「Wireshark/tcpdump 抓包与空口分析：故障注入与边界复现排错手册」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-068）。本页按故障注入与边界复现组织：验收命令为 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，通过标准为「定义注入矩阵：故障类型 × 强度 × 注入时刻（补充：见「Wireshark/tcpdump 抓包与空口分析：故障注入与边界复现排错手册」）。」，核验日期 2026-12-16；算例口径种子 1668 示例：帧长 116 B、CRC16=0xE544、RSSI -58 dBm、退避 8 s、输入约 588 token/输出约 348 token（示例单价折算 USD 0.000594）。

## 对象、参数与验收锚点：Wireshark/tcpdump…（D05-new-068）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D05-new-068 |
| 主题焦点 | Wireshark/tcpdump 抓包与空口分析场景下的故障注入与边界复现：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-068 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D05-new-068 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D05-new-068 |
| 主验证命令 | `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` · 记录 D05-new-068 |
| 验收指标 | 定义注入矩阵：故障类型 × 强度 × 注入时刻。· 记录 D05-new-068 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D05-new-068 |

## 协议参数与错误码速查：Wireshark/tcpdump…（D05-new-068）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D05-new-068） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1668 示例：帧长 116 B、CRC16=0xE544、RSSI -58 dBm、退避 8 s、输入约 588 token/输出约 348 token（示例单价折算 USD 0.000594） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-068 的版本、链接与复查周期 |

## 数据与来源事实（D05-new-068）

- **事实 1：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D05-new-068）
- **事实 2：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D05-new-068）
- **事实 3：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D05-new-068）
- **事实 4：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D05-new-068）
- **事实 5：** TLS 流量只能看到 SNI（tls.handshake.extensions_server_name）与证书，应用数据需会话密钥（SSLKEYLOGFILE）才能解密。（D05-new-068）
- **事实 6：** 故障注入清单涵盖断网、丢包、延迟、抖动、重复、乱序、断电、弱信号、错误凭据与服务器 5xx。（D05-new-068）
- **事实 7：** Linux 用 tc netem 注入弱网，嵌入式用可编程衰减器/屏蔽箱或软件丢包开关。（D05-new-068）
- **事实 8：** 注入强度按阶梯递增（丢包 1%→5%→10%），记录首次失效阈值而非只测极限。（D05-new-068）
- **事实 9：** 每次注入必须可一键恢复（tc qdisc del dev eth0 root），并确认恢复后功能自愈。（D05-new-068）
- **事实 10：** 种子 1668 示例：帧长 116 B、CRC16=0xE544、RSSI -58 dBm、退避 8 s、输入约 588 token/输出约 348 token（示例单价折算 USD 0.000594）（D05-new-068）

## 对象拆解与边界：Wireshark/tcpdump…（D05-new-068）

把「Wireshark/tcpdump 抓包与空口分析：故障注入与边界复现排错手册」当作一次可复跑的小工程（D05-new-068）：对象 Wireshark/tcpdump 抓包与空口分析，关键约束 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…，并用故障注入与边界复现固定变量。（记录 S1668-8208/1） 如果 tcpdump 手册页的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S1668-8208/2）

对 D05-new-068 而言，典型故障现象：pcap 丢包（ring buffer 不足），这是后续判定与回归的依据（S1668-8208）。现场记录要点：日志样例：listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header)；填写时附上 D05-new-068 与编号 S1668-8208。在 D05-new-068 的核查（编号 S1668-8208）中，未切换到 monitor mode 或信道不匹配。

另一条可核验信息：过滤表达式把关键握手过滤掉；它决定 Wireshark/tcpdump 抓包与空口分析的排错顺序与回退点（D05-new-068 / S1668-8208）。从风险控制角度，注入后未清理 qdisc/路由导致后续结果全部污染；只测单一故障不测叠加；在 D05-new-068 中把它写成失败注入或回归用例（S1668-8208）。对 D05-new-068 的预算口径（S1668-8208）：输入 588 token、输出 348 token、折算 USD 0.000594；伴随 0xE544/116 B/-58 dBm/8 s 的复算参数。

关键参数包括 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…，寄存器/协议字段涉及 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「Wireshark/tcpdump 抓包与空口分析：故障注入与边界复现排错手册」）。（记录 S1668-8208/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S1668-8208/4）

本页证据要求写明：记录基线指标后逐项注入并保存日志/抓包，并据此记录 S1668-8208。在执行记录中补充：修复后重复注入矩阵，确保全部通过并更新清单，并由 D05-new-068 的验收清单核对（S1668-8208）。在 D05-new-068 的证据表中补一行：Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D05-new-068）（编号 S1668-8208）。本页 S1668-8208 复算样例：0xE544（CRC16）、116 B 载荷、-58 dBm、8 s、588/348 token、USD 0.000594，记录于 D05-new-068。

页面 D05-new-068 以 Wireshark/tcpdump 抓包与空口分析为中心，不做范围外改动；主线故障注入与边界复现，种子 1668 示例：帧长 116 B、CRC16=0xE544、RSSI -58 dBm、退避 8 s、输入约 588 token/输出约 348 token（示例单价折算 USD 0.000594）。（记录 S1668-8208/5） 对 D05-new-068 的预算口径（S1668-8208）：输入 588 token、输出 348 token、折算 USD 0.000594；伴随 0xE544/116 B/-58 dBm/8 s 的复算参数。完成后把本页 D05-new-068 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S1668-8208/6）

将 Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D05-new-068） 列为 D05-new-068 的必填证据（编号 S1668-8208）。面向 Wireshark/tcpdump 抓包与空口分析的交叉验证：故障注入清单涵盖断网、丢包、延迟、抖动、重复、乱序、断电、弱信号、错误凭据与服务器 5xx。（D05-new-068），与 S1668-8208 对应的日志/抓包时间窗一并归档（D05-new-068）。复核 D05-new-068 时逐字确认：注入强度按阶梯递增（丢包 1%→5%→10%），记录首次失效阈值而非只测极限。（D05-new-068）（S1668-8208）。

## 核心操作要点（8 条）（D05-new-068）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-new-068：对象 Wireshark/tcpdump 抓包与空口分析，方法故障注入与边界复现，验收命令 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 fault-inject-packet-capture，来源锚点 tcpdump 手册页，算例/预算种子 1668 示例：帧长 116 B、CRC16=0xE544、RSSI -58 dBm、退避 8 s、输入约 588 token/输出约 348 token（示例单价折算 USD 0.000594）。
3. **事实参数与口径。** 参数与寄存器以 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8… 为准，写清单位、位宽与条件（如 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-new-068：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-new-068：先执行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-new-068）：定义注入矩阵：故障类型 × 强度 × 注入时刻。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-new-068）：未切换到 monitor mode 或信道不匹配；次级风险过滤表达式把关键握手过滤掉。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 1668 示例：帧长 116 B、CRC16=0xE544、RSSI -58 dBm、退避 8 s、输入约 588 token/输出约 348 token（示例单价折算 USD 0.000594） 记录。边界记录（D05-new-068）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-new-068）：下次重跑 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-new-068）

以下命令按 Wireshark/tcpdump 抓包与空口分析与故障注入与边界复现的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-068）（补充：见「Wireshark/tcpdump 抓包与空口分析：故障注入与边界复现排错手册」）。

```bash
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
sudo tcpdump -i wlan0 -nn -s0 -w wifi.pcap
sudo tcpdump -i any -nn -s0 -C 32 -W 8 -w mqtt-%Y%m%d.pcap 'tcp port 8883'
tshark -r mqtt.pcap -q -z io,stat,1,'tcp.analysis.retransmission'
# 故障注入与边界复现 记录：定义注入矩阵：故障类型 × 强度 × 注入时刻。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 1668 示例：帧长 116 B、CRC16=0xE544、RSSI -58 dBm、退避 8 s、输入约 588 token/输出约 348 token（示例单价折算 USD 0.000594）
sha256sum evidence_D05-new-068.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-068）

```text
# 观测点：tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐
# 假设 1：未切换到 monitor mode 或信道不匹配
# 假设 2：过滤表达式把关键握手过滤掉
# 预期日志样例：tcpdump: verbose output suppressed, use -v or -vv for full protocol decode
# 注入/回退：清空过滤表达式抓 100 包 → 采集证据 → 恢复环境
# 判定：抓包文件可被 tshark 解析且无丢包提示
# 方法要点：定义注入矩阵：故障类型 × 强度 × 注入时刻。；记录基线指标后逐项注入并保存日志/抓包。
```

## 记录与判定表（D05-new-068）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Wireshark/tcpdump 抓包与空口分析…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「Wireshark/tcpdump 抓包与空口分析…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「Wireshark/tcpdump 抓包与空口分析…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「Wireshark/tcpdump 抓包与空口分析…」核对：定义注入矩阵：故障类型 × 强度 × 注入时刻。| 是否满足「定义注入矩阵：故障类型 × 强度 × 注入时刻。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D05-new-068） |
| 检查维度 5 | 「Wireshark/tcpdump 抓包与空口分析…」核对：记录基线指标后逐项注入并保存日志/抓包。| 是否满足「记录基线指标后逐项注入并保存日志/抓包。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D05-new-068） |

## 预算、重试与时间口径（D05-new-068）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 588 token / 输出约 348 token | 按示例单价折算 USD 0.000594；种子 1668 示例：帧长 116 B、CRC16=0xE544、RSSI -58 dBm、退避 8 s、输入约 588 token/输出约 348 token（示例单价折算 USD 0.000594） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -58 dBm，帧长 116 B，CRC16=0xE544 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-068 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D05-new-068）

- **误区 1：** 把「未切换到 monitor mode 或信道不匹配」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-068）。纠正：过滤表达式把关键握手过滤掉（记录 D05-new-068）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D05-new-068）。纠正：snaplen 截断导致应用层字段缺失（记录 D05-new-068）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖过滤表达式把关键握手过滤掉，必须保留失败输出与 diff（D05-new-068）。纠正：注入后未清理 qdisc/路由导致后续结果全部污染；只测单一故障不测叠加（记录 D05-new-068）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1668 示例：帧长 116 B、CRC16=0xE544、RSSI -58 dBm、退避 8 s、输入约 588 token/输出约 348 token（示例单价折算 USD 0.000594） 仅作口径说明，上板需仪器与环境记录（D05-new-068）。纠正：未切换到 monitor mode 或信道不匹配（记录 D05-new-068）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-068）。纠正：过滤表达式把关键握手过滤掉（记录 D05-new-068）。

## 验收检查清单（D05-new-068）

- [ ] 定义注入矩阵：故障类型 × 强度 × 注入时刻。（D05-new-068）
- [ ] 记录基线指标后逐项注入并保存日志/抓包。（D05-new-068）
- [ ] 定位失效阈值与错误处理路径，验证超时/重试/回滚。（D05-new-068）
- [ ] 修复后重复注入矩阵，确保全部通过并更新清单。（D05-new-068）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D05-new-068）
- [ ] 关键握手/重连序列完整呈现（D05-new-068）
- [ ] 已保存 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的原始输出、退出码与版本/日期（2026-12-16…（D05-new-068）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D05-new-068）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-068）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-068）

## 相关条目（D05-new-068）

- 配套深化页：[r05-deepen-068-fault-inject-packet-capture-weaknet-stress.md](r05-deepen-068-fault-inject-packet-capture-weaknet-stress.md)
- 同模块关联：[r05-055-hypothesis-loop-lwip-tcp.md](r05-055-hypothesis-loop-lwip-tcp.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-new-068）

以下来源用于「Wireshark/tcpdump 抓包与空口分析…」 口径核对（记录 D05-new-068），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「Wireshark/tcpdump 抓包与空口分析：故障注入与边界复现排错手册」）。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-068）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-068）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-068）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-068）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-068）

---

**上一篇**：[Wireshark/tcpdump 抓包与空口分析的抓包与仪器协作取证：AI 辅助调试实战](./r05-067-instrument-capture-packet-capture.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[寄存器/配置差异对比：Wireshark/tcpdump 抓包与空口分析场景的操作与验收](./r05-069-register-diff-packet-capture.md)
