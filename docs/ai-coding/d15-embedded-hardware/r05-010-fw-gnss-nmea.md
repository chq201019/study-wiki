---
title: "抓包分析项目GNSS NMEA 解析固件实现指南"
description: "实现 UART NMEA 接收、校验和检查、GGA/RMC 解析与定位质量判定；结合 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d15", "嵌入式与硬件开发场景", "packet-capture", "topic/network", "topic/capture"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13 PINGRESP/14 DISCONNECT；TLS ContentType 22 Handshake/23 Application Data"
sources:
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wireshark 显示过滤器参考 · https://www.wireshark.org/docs/dfref/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9112 HTTP/1.1 · https://www.rfc-editor.org/rfc/rfc9112.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 抓包分析项目GNSS NMEA 解析固件实现指南

「抓包分析项目GNSS NMEA 解析固件实现指南」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D15-new-010）。本页按 GNSS NMEA 解析固件实现组织：验收命令为 `python3 tools/nmea_parse.py samples.txt`，通过标准为「坏校验 100% 丢弃」，核验日期 2026-12-16；算例口径种子 6132 示例：帧长 20 B、CRC16=0xE3B4、RSSI -67 dBm、退避 4 s、输入约 852 token/输出约 492 token（示例单价折算 USD 0.000846）。

## 对象、参数与验收锚点：抓包分析项目GNSS NMEA…（D15-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D15-new-010 |
| 主题焦点 | 实现 UART NMEA 接收、校验和检查、GGA/RMC 解析与定位质量判定；结合 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k… · 记录 D15-new-010 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D15-new-010 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D15-new-010 |
| 主验证命令 | `python3 tools/nmea_parse.py samples.txt` · 记录 D15-new-010 |
| 验收指标 | 坏校验 100% 丢弃 · 记录 D15-new-010 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D15-new-010 |

## 现场速查卡：抓包分析项目GNSS NMEA…（D15-new-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D15-new-010） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6132 示例：帧长 20 B、CRC16=0xE3B4、RSSI -67 dBm、退避 4 s、输入约 852 token/输出约 492 token（示例单价折算 USD 0.000846） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D15-new-010 的版本、链接与复查周期 |

## 本页事实清单（D15-new-010）

- **事实 1：** 按行缓冲接收（≤82 字符），校验 `$` 与 `*` 之间 XOR 与两位十六进制；失败丢弃并计数。（D15-new-010）
- **事实 2：** 解析 GGA/RMC 字段，ddmm.mmmm 转十进制度，N/S/E/W 决定符号。（D15-new-010）
- **事实 3：** 根据定位质量（0/1/2/4）与卫星数/HDOP 判断定位有效；无定位保留上次时间戳与失效标记。（D15-new-010）
- **事实 4：** 处理串口分片/粘行与乱码，日志输出校验错误统计。（D15-new-010）
- **事实 5：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D15-new-010）
- **事实 6：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D15-new-010）
- **事实 7：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D15-new-010）
- **事实 8：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D15-new-010）
- **事实 9：** 实现 UART NMEA 接收、校验和检查、GGA/RMC 解析与定位质量判定：本页采用 Wireshark/tcpdump 抓包与空口分析作为落地对象，示例值均标注条件（D15-new-010）
- **事实 10：** 种子 6132 示例：帧长 20 B、CRC16=0xE3B4、RSSI -67 dBm、退避 4 s、输入约 852 token/输出约 492 token（示例单价折算 USD 0.000846）（D15-new-010）

## 场景说明与限制条件：抓包分析项目GNSS NMEA…（D15-new-010）

D15-new-010 记录的对象为 Wireshark/tcpdump 抓包与空口分析，主验证命令 `python3 tools/nmea_parse.py samples.txt`；本文用 GNSS NMEA 解析固件实现组织事实、操作与反例，种子 6132 示例：帧长 20 B、CRC16=0xE3B4、RSSI -67 dBm、退避 4 s、输入约 852 token/输出约 492 token（示例单价折算 USD 0.000846）。（记录 S6132-4058/1） 如果 tcpdump 手册页的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S6132-4058/2）

复核清单第 D15-new-010 项：坐标转换误差 <1e-4°（编号 S6132-4058）。把以下内容写入 D15-new-010 的复现记录：解析 GGA/RMC 并输出结构化定位（S6132-4058）。现场核对项（D15-new-010）：按行缓冲接收（≤82 字符），校验 `$` 与 `*` 之间 XOR 与两位十六进制；失败丢弃并计数。（D15-new-010），同时保留 S6132-4058 的原始输出。

结合 GNSS NMEA 解析固件实现，解析 GGA/RMC 字段，ddmm.mmmm 转十进制度，N/S/E/W 决定符号。（D15-new-010）；若与预期不符，按 S6132-4058 回到原始证据定位（D15-new-010）。面向 Wireshark/tcpdump 抓包与空口分析，处理串口分片/粘行与乱码，日志输出校验错误统计。（D15-new-010）；若偏差超阈值，按 D15-new-010 的步骤回退（S6132-4058）。对 D15-new-010 的预算口径（S6132-4058）：输入 852 token、输出 492 token、折算 USD 0.000846；伴随 0xE3B4/20 B/-67 dBm/4 s 的复算参数（补充：见「抓包分析项目GNSS NMEA 解析固件实现指南」）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「抓包分析项目GNSS NMEA 解析固件实现指南」）。（记录 S6132-4058/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 Wireshark/tcpdump 抓包与空口分析故障先读本页清单避免重复踩坑。（记录 S6132-4058/4）

本页证据要求写明：Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）（补充：见「抓包分析项目GNSS NMEA 解析固件实现指南」）。（D15-new-010），并据此记录 S6132-4058。把上述事实落到 Wireshark/tcpdump 抓包与空口分析场景：Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3（补充：见「抓包分析项目GNSS NMEA 解析固件实现指南」）。（D15-new-010），最终以 `python3 tools/nmea_parse.py samples.txt` 输出复核（D15-new-010 / S6132-4058）。在 D15-new-010 的核查（编号 S6132-4058）中，种子 6132 示例：帧长 20 B、CRC16=0xE3B4、RSSI -67 dBm、退避 4 s、输入约 852 token/输出约 492 token（示例单价折算 USD 0.000846）（D15-new-010）。对 D15-new-010 的预算口径（S6132-4058）：输入 852 token、输出 492 token、折算 USD 0.000846；伴随 0xE3B4/20 B/-67 dBm/4 s 的复算参数（补充：见「抓包分析项目GNSS NMEA 解析固件实现指南」）。

阅读「抓包分析项目GNSS NMEA 解析固件实现指南」（D15-new-010）前先确认 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…，再按 GNSS NMEA 解析固件实现收集证据并运行 `python3 tools/nmea_parse.py samples.txt`。（记录 S6132-4058/5） 示例值核对行（D15-new-010 / S6132-4058）：20 B、CRC16=0xE3B4、-67 dBm、退避 4 s、token 852/492、费用 USD 0.000846。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「抓包分析项目GNSS NMEA 解析固件实现指南」）。（记录 S6132-4058/6）

把以下内容写入 D15-new-010 的复现记录：802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13 PINGRESP/14 DISCONNECT；TLS ContentType 22 Handshake/23 Application Data（S6132-4058）。另一条可核验信息：tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐；它决定 Wireshark/tcpdump 抓包与空口分析的排错顺序与回退点（D15-new-010 / S6132-4058）（补充：见「抓包分析项目GNSS NMEA 解析固件实现指南」）。本页证据要求写明：典型故障现象：802.11 管理帧缺失（未开 monitor），并据此记录 S6132-4058。

## 核心操作要点（8 条）（D15-new-010）

1. **范围与完成定义。** 处理「抓包分析项目GNSS NMEA 解析固件实现指南」时先固定完成定义：以 `python3 tools/nmea_parse.py samples.txt` 复跑并满足「坏校验 100% 丢弃」，改动范围限定在 Wireshark/tcpdump 抓包与空口分析，不顺手修改无关模块。记录 D15-new-010：对象 Wireshark/tcpdump 抓包与空口分析，方法 GNSS NMEA 解析固件实现，验收命令 `python3 tools/nmea_parse.py samples.txt`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 fw-gnss-nmea，来源锚点 tcpdump 手册页，算例/预算种子 6132 示例：帧长 20 B、CRC16=0xE3B4、RSSI -67 dBm、退避 4 s、输入约 852 token/输出约 492 token（示例单价折算 USD 0.000846）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 6132 示例：帧长 20 B、CRC16=0xE3B4、RSSI -67 dBm、退避 4 s、输入约 852 token/输出约 492 token（示例单价折算 USD 0.000846） 仅用于说明计算口径。核验口径 D15-new-010：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D15-new-010：先执行 `python3 tools/nmea_parse.py samples.txt` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖坏校验 100% 丢弃与异常路径；保留 `python3 tools/nmea_parse.py samples.txt` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D15-new-010）：坏校验 100% 丢弃；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D15-new-010）：校验和把 \$ 或 * 算进去；次级风险负号/方向处理错。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D15-new-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D15-new-010）：下次重跑 `python3 tools/nmea_parse.py samples.txt`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D15-new-010）

以下命令按 Wireshark/tcpdump 抓包与空口分析与 GNSS NMEA 解析固件实现的路径改写后执行，输出与版本需保存到证据目录（记录 D15-new-010）。

```bash
python3 tools/nmea_parse.py samples.txt
idf.py -p /dev/ttyUSB0 monitor
python3 -m serial.tools.miniterm /dev/ttyUSB0 9600
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
# 证据保存与校验：种子 6132 示例：帧长 20 B、CRC16=0xE3B4、RSSI -67 dBm、退避 4 s、输入约 852 token/输出约 492 token（示例单价折算 USD 0.000846）
sha256sum evidence_D15-new-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D15-new-010）

```json
{
  "topic": "fw-gnss-nmea",
  "domain": "packet-capture",
  "steps": [
    "实现行缓冲与 NMEA 校验函数。",
    "解析 GGA/RMC 并输出结构化定位。"
  ],
  "checks": [
    "坏校验 100% 丢弃",
    "坐标转换误差 <1e-4°",
    "无定位明确标记"
  ],
  "source": "tcpdump 手册页",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D15-new-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「抓包分析项目GNSS NMEA 解析固件实现指南」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「抓包分析项目GNSS NMEA 解析固件实现指南」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「抓包分析项目GNSS NMEA 解析固件实现指南」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「抓包分析项目GNSS NMEA 解析固件实现指南」核对：坏校验 100% 丢弃 | 是否满足「坏校验 100% 丢弃」 | 命令 `python3 tools/nmea_parse.py samples.txt` 输出… | 通过 / 需复核（D15-new-010） |
| 检查维度 5 | 「抓包分析项目GNSS NMEA 解析固件实现指南」核对：坐标转换误差 <1e-4° | 是否满足「坐标转换误差 <1e-4°」 | 命令 `python3 tools/nmea_parse.py samples.txt` 输出… | 通过 / 需复核（D15-new-010） |

## 资源与成本口径（D15-new-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 852 token / 输出约 492 token | 按示例单价折算 USD 0.000846；种子 6132 示例：帧长 20 B、CRC16=0xE3B4、RSSI -67 dBm、退避 4 s、输入约 852 token/输出约 492 token（示例单价折算 USD 0.000846） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -67 dBm，帧长 20 B，CRC16=0xE3B4 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D15-new-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D15-new-010）

- **误区 1：** 把「校验和把 \$ 或 * 算进去」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D15-new-010）。纠正：负号/方向处理错（记录 D15-new-010）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D15-new-010）。纠正：坏校验仍更新位置（记录 D15-new-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖负号/方向处理错，必须保留失败输出与 diff（D15-new-010）。纠正：无定位时输出 0,0 误导（记录 D15-new-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6132 示例：帧长 20 B、CRC16=0xE3B4、RSSI -67 dBm、退避 4 s、输入约 852 token/输出约 492 token（示例单价折算 USD 0.000846） 仅作口径说明，上板需仪器与环境记录（D15-new-010）。纠正：未切换到 monitor mode 或信道不匹配（记录 D15-new-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D15-new-010）。纠正：过滤表达式把关键握手过滤掉（记录 D15-new-010）。

## 核对清单（D15-new-010）

- [ ] 坏校验 100% 丢弃（D15-new-010）
- [ ] 坐标转换误差 <1e-4°（D15-new-010）
- [ ] 无定位明确标记（D15-new-010）
- [ ] 分片/乱码不崩（D15-new-010）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D15-new-010）
- [ ] 关键握手/重连序列完整呈现（D15-new-010）
- [ ] 已保存 `python3 tools/nmea_parse.py samples.txt` 的原始输出、退出码与版本/日期（2026-12-16）（D15-new-010）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D15-new-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D15-new-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D15-new-010）

## 关联阅读（D15-new-010）

- 配套深化页：[r05-deepen-010-fw-gnss-nmea-egress-offline.md](r05-deepen-010-fw-gnss-nmea-egress-offline.md)
- 同模块关联：[r05-002-fw-ble-gatt.md](r05-002-fw-ble-gatt.md)
- 跨模块阅读 D18：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)

## 来源与口径核对（D15-new-010）

以下来源用于「抓包分析项目GNSS NMEA 解析固件实现指南」 口径核对（记录 D15-new-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-010）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-010）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-010）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-010）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-010）

---

**上一篇**：[专题：LoRaWAN 节点固件实现（CoAP/Thread）](./r05-009-fw-lorawan-node.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[NFC NDEF 读写固件实现：AT/UART 实战](./r05-011-fw-nfc-ndef.md)
