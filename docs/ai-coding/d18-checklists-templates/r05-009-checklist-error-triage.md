---
title: " 专题：错误码排错清单（抓包分析）"
description: "按层（物理/链路/网络/传输/应用/TLS）排查错误码的检查清单；结合 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer /…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "packet-capture", "topic/network", "topic/capture"]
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

# 专题：错误码排错清单（抓包分析）

「 专题：错误码排错清单（抓包分析）」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D18-new-009）。本页按错误码排错清单组织：验收命令为 `ip addr && ip route`，通过标准为「分层证据齐全」，核验日期 2026-12-16；算例口径种子 9062 示例：帧长 70 B、CRC16=0xAF86、RSSI -82 dBm、退避 4 s、输入约 982 token/输出约 542 token（示例单价折算 USD 0.000945）。

## 场景事实卡：专题：错误码排错清单（抓包分析）（D18-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D18-new-009 |
| 主题焦点 | 按层（物理/链路/网络/传输/应用/TLS）排查错误码的检查清单；结合 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k… · 记录 D18-new-009 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D18-new-009 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D18-new-009 |
| 主验证命令 | `ip addr && ip route` · 记录 D18-new-009 |
| 验收指标 | 分层证据齐全 · 记录 D18-new-009 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D18-new-009 |

## 协议字段与现象速查：专题：错误码排错清单（抓包分析）（D18-new-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D18-new-009） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9062 示例：帧长 70 B、CRC16=0xAF86、RSSI -82 dBm、退避 4 s、输入约 982 token/输出约 542 token（示例单价折算 USD 0.000945） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D18-new-009 的版本、链接与复查周期 |

## 数据与来源事实（D18-new-009）

- **事实 1：** 从下到上：供电/时钟/引脚→PHY/空口→IP/DHCP/DNS→TCP/UDP→TLS→应用协议。（D18-new-009）
- **事实 2：** 每层列出关键命令/日志与通过标准（如 ping 通、DNS rcode=0、TLS 握手成功）。（D18-new-009）
- **事实 3：** 记录每层证据与结论，避免跳层猜测。（D18-new-009）
- **事实 4：** 对不可重试错误（证书/鉴权）立即定位，不盲目重试。（D18-new-009）
- **事实 5：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D18-new-009）
- **事实 6：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D18-new-009）
- **事实 7：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D18-new-009）
- **事实 8：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D18-new-009）
- **事实 9：** 按层（物理/链路/网络/传输/应用/TLS）排查错误码的检查清单：本页采用 Wireshark/tcpdump 抓包与空口分析作为落地对象，示例值均标注条件（D18-new-009）
- **事实 10：** 种子 9062 示例：帧长 70 B、CRC16=0xAF86、RSSI -82 dBm、退避 4 s、输入约 982 token/输出约 542 token（示例单价折算 USD 0.000945）（D18-new-009）

## 问题背景与适用边界：专题：错误码排错清单（抓包分析）（D18-new-009）

对「 专题：错误码排错清单（抓包分析）」而言（D18-new-009），最省时间的顺序是先核对 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…，再按错误码排错清单执行并保留 `ip addr && ip route` 的原始输出。（记录 S9062-0640/1） 风险前置检查：底层不通就改应用代码；同时避免把 DNS 失败当 TCP 失败。两项都要写成失败注入或回归用例（补充：见「 专题：错误码排错清单（抓包分析）」）。（记录 S9062-0640/2）

在 D18-new-009 的证据表中补一行：把 DNS 失败当 TCP 失败（编号 S9062-0640）。在 D18-new-009 的核查（编号 S9062-0640）中，从下到上：供电/时钟/引脚→PHY/空口→IP/DHCP/DNS→TCP/UDP→TLS→应用协议。（D18-new-009）。对 D18-new-009 而言，记录每层证据与结论，避免跳层猜测。（D18-new-009），这是后续判定与回归的依据（S9062-0640）。

在 Wireshark/tcpdump 抓包与空口分析任务里，对不可重试错误（证书/鉴权）立即定位，不盲目重试。（D18-new-009），随后用 D18-new-009/S9062-0640 的记录对照预期。另一条可核验信息：Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）（补充：见「 专题：错误码排错清单（抓包分析）」）。（D18-new-009）；它决定 Wireshark/tcpdump 抓包与空口分析的排错顺序与回退点（D18-new-009 / S9062-0640）（补充：见「 专题：错误码排错清单（抓包分析）」）。本页 S9062-0640 复算样例：0xAF86（CRC16）、70 B 载荷、-82 dBm、4 s、982/542 token、USD 0.000945，记录于 D18-new-009（补充：见「 专题：错误码排错清单（抓包分析）」）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 tcpdump 手册页的版本与访问日期（补充：见「 专题：错误码排错清单（抓包分析）」）。（记录 S9062-0640/3） 本页算例/预算口径：种子 9062 示例：帧长 70 B、CRC16=0xAF86、RSSI -82 dBm、退避 4 s、输入约 982 token/输出约 542 token（示例单价折算 USD 0.000945）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S9062-0640/4）

本页证据要求写明：Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3（补充：见「 专题：错误码排错清单（抓包分析）」）。（D18-new-009），并据此记录 S9062-0640。另一条可核验信息：种子 9062 示例：帧长 70 B、CRC16=0xAF86、RSSI -82 dBm、退避 4 s、输入约 982 token/输出约 542 token（示例单价折算 USD 0.000945）（D18-new-009）；它决定 Wireshark/tcpdump 抓包与空口分析的排错顺序与回退点（D18-new-009 / S9062-0640）。将 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13 PINGRESP/14 DISCONNECT；TLS ContentType 22 Handshake/23 Application Data 列为 D18-new-009 的必填证据（编号 S9062-0640）。本页 S9062-0640 复算样例：0xAF86（CRC16）、70 B 载荷、-82 dBm、4 s、982/542 token、USD 0.000945，记录于 D18-new-009（补充：见「 专题：错误码排错清单（抓包分析）」）。

D18-new-009 把「 专题：错误码排错清单（抓包分析）」当作可验证工程：对象 Wireshark/tcpdump 抓包与空口分析，方法错误码排错清单，预算口径种子 9062 示例：帧长 70 B、CRC16=0xAF86、RSSI -82 dBm、退避 4 s、输入约 982 token/输出约 542 token（示例单价折算 USD 0.000945）。（记录 S9062-0640/5） 本页 S9062-0640 复算样例：0xAF86（CRC16）、70 B 载荷、-82 dBm、4 s、982/542 token、USD 0.000945，记录于 D18-new-009。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「 专题：错误码排错清单（抓包分析）」）。（记录 S9062-0640/6）

工作底稿里应保留这一条：tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐（D18-new-009 / S9062-0640）。把上述事实落到 Wireshark/tcpdump 抓包与空口分析场景：典型故障现象：802.11 管理帧缺失（未开 monitor），最终以 `ip addr && ip route` 输出复核（D18-new-009 / S9062-0640）（补充：见「 专题：错误码排错清单（抓包分析）」）。工作底稿里应保留这一条：日志样例：tcpdump: verbose output suppressed, use -v or -vv for full protocol decode（D18-new-009 / S9062-0640）。

## 操作要点（8 条）（D18-new-009）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `ip addr && ip route` 的退出码/摘要，再决定是否修改配置或代码。记录 D18-new-009：对象 Wireshark/tcpdump 抓包与空口分析，方法错误码排错清单，验收命令 `ip addr && ip route`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 tcpdump 手册页，噪声日志先裁剪并保留行号。本页输入标识 checklist-error-triage，来源锚点 tcpdump 手册页，算例/预算种子 9062 示例：帧长 70 B、CRC16=0xAF86、RSSI -82 dBm、退避 4 s、输入约 982 token/输出约 542 token（示例单价折算 USD 0.000945）。
3. **事实参数与口径。** 参数与寄存器以 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8… 为准，写清单位、位宽与条件（如 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…）；涉及写 1 清除/只读位需回读确认。核验口径 D18-new-009：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D18-new-009：先执行 `ip addr && ip route` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D18-new-009）：分层证据齐全；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：底层不通就改应用代码；次级风险：把 DNS 失败当 TCP 失败。两者都应写成反例/失败注入并加入回归集。反例记录（D18-new-009）：底层不通就改应用代码；次级风险把 DNS 失败当 TCP 失败。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D18-new-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `ip addr && ip route` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D18-new-009）：下次重跑 `ip addr && ip route`，更新来源日期与遗留项清单。

## 可执行示例与模板（D18-new-009）

以下命令按 Wireshark/tcpdump 抓包与空口分析与错误码排错清单的路径改写后执行，输出与版本需保存到证据目录（记录 D18-new-009）。

```bash
ip addr && ip route
ping -c 3 192.168.1.1 && nslookup broker.example
openssl s_client -connect broker:8883 -servername broker
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
# 证据保存与校验：种子 9062 示例：帧长 70 B、CRC16=0xAF86、RSSI -82 dBm、退避 4 s、输入约 982 token/输出约 542 token（示例单价折算 USD 0.000945）
sha256sum evidence_D18-new-009.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D18-new-009）

```json
{
  "topic": "checklist-error-triage",
  "domain": "packet-capture",
  "steps": [
    "采集各层当前状态与错误码。",
    "按层验证并记录证据。"
  ],
  "checks": [
    "分层证据齐全",
    "首个失败层明确",
    "修复后各层复测"
  ],
  "source": "tcpdump 手册页",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D18-new-009）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「 专题：错误码排错清单（抓包分析）」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「 专题：错误码排错清单（抓包分析）」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「 专题：错误码排错清单（抓包分析）」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「 专题：错误码排错清单（抓包分析）」核对：分层证据齐全 | 是否满足「分层证据齐全」 | 命令 `ip addr && ip route` 输出/日志 | 通过 / 需复核（D18-new-009） |
| 检查维度 5 | 「 专题：错误码排错清单（抓包分析）」核对：首个失败层明确 | 是否满足「首个失败层明确」 | 命令 `ip addr && ip route` 输出/日志 | 通过 / 需复核（D18-new-009） |

## 成本与时间口径（D18-new-009）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 982 token / 输出约 542 token | 按示例单价折算 USD 0.000945；种子 9062 示例：帧长 70 B、CRC16=0xAF86、RSSI -82 dBm、退避 4 s、输入约 982 token/输出约 542 token（示例单价折算 USD 0.000945） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -82 dBm，帧长 70 B，CRC16=0xAF86 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D18-new-009 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D18-new-009）

- **误区 1：** 把「底层不通就改应用代码」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D18-new-009）。纠正：把 DNS 失败当 TCP 失败（记录 D18-new-009）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D18-new-009）。纠正：未保存各层证据（记录 D18-new-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖把 DNS 失败当 TCP 失败，必须保留失败输出与 diff（D18-new-009）。纠正：重试掩盖根因（记录 D18-new-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9062 示例：帧长 70 B、CRC16=0xAF86、RSSI -82 dBm、退避 4 s、输入约 982 token/输出约 542 token（示例单价折算 USD 0.000945） 仅作口径说明，上板需仪器与环境记录（D18-new-009）。纠正：未切换到 monitor mode 或信道不匹配（记录 D18-new-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D18-new-009）。纠正：过滤表达式把关键握手过滤掉（记录 D18-new-009）。

## 签字前检查（D18-new-009）

- [ ] 分层证据齐全（D18-new-009）
- [ ] 首个失败层明确（D18-new-009）
- [ ] 修复后各层复测（D18-new-009）
- [ ] 排错表更新（D18-new-009）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D18-new-009）
- [ ] 关键握手/重连序列完整呈现（D18-new-009）
- [ ] 已保存 `ip addr && ip route` 的原始输出、退出码与版本/日期（2026-12-16）（D18-new-009）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D18-new-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D18-new-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D18-new-009）

## 相关条目（D18-new-009）

- 配套深化页：[r05-deepen-009-checklist-error-triage-mcp-perm.md](r05-deepen-009-checklist-error-triage-mcp-perm.md)
- 同模块关联：[r05-001-checklist-wifi-provision.md](r05-001-checklist-wifi-provision.md)
- 跨模块阅读 D01：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)

## 来源与核验日期（D18-new-009）

以下来源用于「 专题：错误码排错清单（抓包分析）」 口径核对（记录 D18-new-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-009）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-009）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-009）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-009）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-009）

---

**上一篇**：[日志与数据脱敏清单——面向CoAP/Thread的操作与验收](./r05-008-checklist-log-redaction.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AT/UART项目联网安全审计清单指南](./r05-010-checklist-security-audit.md)
