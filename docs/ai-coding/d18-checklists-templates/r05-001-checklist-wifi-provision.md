---
title: "Wi-Fi 配网验收清单：抓包分析 R05 实战"
description: "Wi-Fi STA/SoftAP 配网功能与异常恢复的验收清单；结合 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer /…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r05", "清单与模板库", "新写", "packet-capture", "topic/network", "topic/capture"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wireshark 显示过滤器参考 · https://www.wireshark.org/docs/dfref/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9112 HTTP/1.1 · https://www.rfc-editor.org/rfc/rfc9112.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wi-Fi 配网验收清单：抓包分析 R05 实战

「Wi-Fi 配网验收清单：抓包分析 R05 实战」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D18-new-001）。 本页按 Wi-Fi 配网验收清单 组织：验收命令为 `idf.py -p /dev/ttyUSB0 monitor`，通过标准为「清单逐项有证据」，核验日期 2026-12-16；算例口径 种子 8286 示例：帧长 14 B、CRC16=0xCEFE、RSSI -76 dBm、退避 2 s、输入约 1606 token/输出约 246 token（示例单价折算 USD 0.000777）。

## 事实速查与参数表：Wi-Fi 配网验收清单：抓包分析…（D18-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D18-new-001 |
| 主题焦点 | Wi-Fi STA/SoftAP 配网功能与异常恢复的验收清单；结合 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi… · 记录 D18-new-001 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D18-new-001 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D18-new-001 |
| 主验证命令 | `idf.py -p /dev/ttyUSB0 monitor` · 记录 D18-new-001 |
| 验收指标 | 清单逐项有证据 · 记录 D18-new-001 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D18-new-001 |

## 协议字段与现象速查：Wi-Fi 配网验收清单：抓包分析 R05…（D18-new-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象 抓包分析（D18-new-001） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8286 示例：帧长 14 B、CRC16=0xCEFE、RSSI -76 dBm、退避 2 s、输入约 1606 token/输出约 246 token（示例单价折算 USD 0.000777） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D18-new-001 的版本、链接与复查周期 |

## 事实与参数记录（D18-new-001）

- **事实 1：** 检查项覆盖：扫描/连接/认证/DHCP/DNS/HTTP 配网页/保存重启/失败重试/日志无敏感信息。（D18-new-001）
- **事实 2：** 验收测试含错误密码、隐藏 SSID、AP 断开、弱信号、中文 SSID、10 次上电重连。（D18-new-001）
- **事实 3：** 每条给判定命令或日志正则与期望（如 reason 无 201/202 连续刷屏）。（D18-new-001）
- **事实 4：** 不通过项明确阻断发布并附复现日志。（D18-new-001）
- **事实 5：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D18-new-001）
- **事实 6：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D18-new-001）
- **事实 7：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D18-new-001）
- **事实 8：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D18-new-001）
- **事实 9：** Wi-Fi STA/SoftAP 配网功能与异常恢复的验收清单：本页采用 Wireshark/tcpdump 抓包与空口分析 作为落地对象，示例值均标注条件（D18-new-001）
- **事实 10：** 种子 8286 示例：帧长 14 B、CRC16=0xCEFE、RSSI -76 dBm、退避 2 s、输入约 1606 token/输出约 246 token（示例单价折算 USD 0.000777）（D18-new-001）

## 对象拆解与边界：Wi-Fi 配网验收清单：抓包分析…（D18-new-001）

页面 D18-new-001 面向需要交付结果的读者：核心是 Wireshark/tcpdump 抓包与空口分析 的 Wi-Fi 配网验收清单，参数按 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… 核对，种子 8286 示例：帧长 14 B、CRC16=0xCEFE、RSSI -76 dBm、退避 2 s、输入约 1606 token/输出约 246 token（示例单价折算 USD 0.000777）。（记录 S8286-7292/1） 如果 tcpdump 手册页 的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S8286-7292/2）

复核 D18-new-001 时逐字确认：802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13 PINGRESP/14 DISCONNECT；TLS ContentType 22 Handshake/23 Application Data（S8286-7292）。 围绕 D18-new-001，tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐；该条对应记录编号 S8286-7292。 现场记录要点：典型故障现象：802.11 管理帧缺失（未开 monitor）；填写时附上 D18-new-001 与编号 S8286-7292。

结合 Wi-Fi 配网验收清单，典型故障现象：pcap 丢包（ring buffer 不足）；若与预期不符，按 S8286-7292 回到原始证据定位（D18-new-001）。 针对 Wi-Fi 配网验收清单 的落地：日志样例：listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header)；把 D18-new-001 的判定结果写入 S8286-7292。 记录 D18-new-001/S8286-7292 的示例参数：14 B 帧、0xCEFE 校验、-76 dBm、2 s 退避、1606/246 token（USD 0.000777）。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「Wi-Fi 配网验收清单：抓包分析 R05 实战」）。（记录 S8286-7292/3） 验收以「清单逐项有证据」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S8286-7292/4）

对 D18-new-001 而言，只测正常密码不测错误路径，这是后续判定与回归的依据（S8286-7292）。 结合 Wireshark/tcpdump 抓包与空口分析 的现场条件，准备测试 AP 与 10 次回归脚本；在 D18-new-001 中以 `idf.py -p /dev/ttyUSB0 monitor` 复验并登记 S8286-7292。 具体到 D18-new-001：异常项提缺陷单并修复回归。 本页 S8286-7292 复算样例：0xCEFE（CRC16）、14 B 载荷、-76 dBm、2 s、1606/246 token、USD 0.000777，记录于 D18-new-001。

页面 D18-new-001 以 Wireshark/tcpdump 抓包与空口分析 为中心，不做范围外改动；主线 Wi-Fi 配网验收清单，种子 8286 示例：帧长 14 B、CRC16=0xCEFE、RSSI -76 dBm、退避 2 s、输入约 1606 token/输出约 246 token（示例单价折算 USD 0.000777）。（记录 S8286-7292/5） 对 D18-new-001 的预算口径（S8286-7292）：输入 1606 token、输出 246 token、折算 USD 0.000777；伴随 0xCEFE/14 B/-76 dBm/2 s 的复算参数。 记录 D18-new-001 的下一步：按 `idf.py -p /dev/ttyUSB0 monitor` 复跑并保存输出；若仍失败，把 只测正常密码不测错误路径 写成最小反例。（记录 S8286-7292/6）

工作底稿里应保留这一条：验收测试含错误密码、隐藏 SSID、AP 断开、弱信号、中文 SSID、10 次上电重连。（D18-new-001）（D18-new-001 / S8286-7292）。 结合 Wireshark/tcpdump 抓包与空口分析 的现场条件，不通过项明确阻断发布并附复现日志。（D18-new-001）；在 D18-new-001 中以 `idf.py -p /dev/ttyUSB0 monitor` 复验并登记 S8286-7292。 现场记录要点：Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）（补充：见「Wi-Fi 配网验收清单：抓包分析 R05 实战」）。（D18-new-001）；填写时附上 D18-new-001 与编号 S8286-7292。

## 交付要点（8 条）（D18-new-001）

1. **范围与完成定义。** 「Wi-Fi 配网验收清单：抓包分析 R05 实战」的第一约束是边界：对象 Wireshark/tcpdump 抓包与空口分析，方法 Wi-Fi 配网验收清单，禁止把示例值当实测，任何范围外优化另立任务。 记录 D18-new-001：对象 Wireshark/tcpdump 抓包与空口分析，方法 Wi-Fi 配网验收清单，验收命令 `idf.py -p /dev/ttyUSB0 monitor`。
2. **输入证据与上下文。** 把 tcpdump 手册页 的适用版本、章节与本地 `idf.py -p /dev/ttyUSB0 monitor` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 checklist-wifi-provision，来源锚点 tcpdump 手册页，算例/预算 种子 8286 示例：帧长 14 B、CRC16=0xCEFE、RSSI -76 dBm、退避 2 s、输入约 1606 token/输出约 246 token（示例单价折算 USD 0.000777）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 8286 示例：帧长 14 B、CRC16=0xCEFE、RSSI -76 dBm、退避 2 s、输入约 1606 token/输出约 246 token（示例单价折算 USD 0.000777） 仅用于说明计算口径。 核验口径 D18-new-001：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D18-new-001：先执行 `idf.py -p /dev/ttyUSB0 monitor` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 清单逐项有证据 与异常路径；保留 `idf.py -p /dev/ttyUSB0 monitor` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D18-new-001）：清单逐项有证据；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D18-new-001）：只测正常密码不测错误路径；次级风险 隐藏 SSID 未覆盖。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D18-new-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `idf.py -p /dev/ttyUSB0 monitor` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D18-new-001）：下次重跑 `idf.py -p /dev/ttyUSB0 monitor`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D18-new-001）

以下命令按 Wireshark/tcpdump 抓包与空口分析 与 Wi-Fi 配网验收清单 的路径改写后执行，输出与版本需保存到证据目录（记录 D18-new-001）（补充：见「Wi-Fi 配网验收清单：抓包分析 R05 实战」）。

```bash
idf.py -p /dev/ttyUSB0 monitor
nmcli -f SSID,CH,SIGNAL,SECURITY dev wifi list
tcpdump -i wlan0 -nn 'port 67 or port 53 or port 80'
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
# 证据保存与校验：种子 8286 示例：帧长 14 B、CRC16=0xCEFE、RSSI -76 dBm、退避 2 s、输入约 1606 token/输出约 246 token（示例单价折算 USD 0.000777）
sha256sum evidence_D18-new-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D18-new-001）

```json
{
  "topic": "checklist-wifi-provision",
  "domain": "packet-capture",
  "steps": [
    "准备测试 AP 与 10 次回归脚本。",
    "按清单逐项执行并记录证据。"
  ],
  "checks": [
    "清单逐项有证据",
    "10 次重连 ≥9 成功",
    "异常路径验证"
  ],
  "source": "tcpdump 手册页",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D18-new-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Wi-Fi 配网验收清单：抓包分析 R05 实战」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「Wi-Fi 配网验收清单：抓包分析 R05 实战」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「Wi-Fi 配网验收清单：抓包分析 R05 实战」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「Wi-Fi 配网验收清单：抓包分析 R05 实战」核对：清单逐项有证据 | 是否满足「清单逐项有证据」 | 命令 `idf.py -p /dev/ttyUSB0 monitor` 输出/日志 | 通过 / 需复核（D18-new-001） |
| 检查维度 5 | 「Wi-Fi 配网验收清单：抓包分析 R05 实战」核对：10 次重连 ≥9 成功 | 是否满足「10 次重连 ≥9 成功」 | 命令 `idf.py -p /dev/ttyUSB0 monitor` 输出/日志 | 通过 / 需复核（D18-new-001） |

## 预算、重试与时间口径（D18-new-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1606 token / 输出约 246 token | 按示例单价折算 USD 0.000777；种子 8286 示例：帧长 14 B、CRC16=0xCEFE、RSSI -76 dBm、退避 2 s、输入约 1606 token/输出约 246 token（示例单价折算 USD 0.000777） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -76 dBm，帧长 14 B，CRC16=0xCEFE | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D18-new-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D18-new-001）

- **误区 1：** 把「只测正常密码不测错误路径」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D18-new-001）。 纠正：隐藏 SSID 未覆盖（记录 D18-new-001）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页 的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析 匹配（D18-new-001）。 纠正：配网页超时退出未验证（记录 D18-new-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 隐藏 SSID 未覆盖，必须保留失败输出与 diff（D18-new-001）。 纠正：日志打印密码（记录 D18-new-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8286 示例：帧长 14 B、CRC16=0xCEFE、RSSI -76 dBm、退避 2 s、输入约 1606 token/输出约 246 token（示例单价折算 USD 0.000777） 仅作口径说明，上板需仪器与环境记录（D18-new-001）。 纠正：未切换到 monitor mode 或信道不匹配（记录 D18-new-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D18-new-001）。 纠正：过滤表达式把关键握手过滤掉（记录 D18-new-001）。

## 交付前自查（D18-new-001）

- [ ] 清单逐项有证据（D18-new-001）
- [ ] 10 次重连 ≥9 成功（D18-new-001）
- [ ] 异常路径验证（D18-new-001）
- [ ] 日志脱敏（D18-new-001）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D18-new-001）
- [ ] 关键握手/重连序列完整呈现（D18-new-001）
- [ ] 已保存 `idf.py -p /dev/ttyUSB0 monitor` 的原始输出、退出码与版本/日期（2026-12-16）（D18-new-001）
- [ ] 已核对 tcpdump 手册页 的适用版本/章节并标注来源（D18-new-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D18-new-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D18-new-001）

## 相关条目（D18-new-001）

- R05 配套深化页：[r05-deepen-001-checklist-wifi-provision-upgrade-regression.md](r05-deepen-001-checklist-wifi-provision-upgrade-regression.md)
- R05 原位补强原页：[r01-005-testing-checklist-acceptance.md](r01-005-testing-checklist-acceptance.md)
- 同模块关联：[r05-011-checklist-handoff.md](r05-011-checklist-handoff.md)
- 跨模块阅读 D01：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)

## 引用来源与核验（D18-new-001）

以下来源用于「Wi-Fi 配网验收清单：抓包分析 R05 实战」R05 口径核对（记录 D18-new-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-001）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-001）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-001）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-001）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-001）
