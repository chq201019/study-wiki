---
title: "深化：Wireshark/tcpdump 抓包与空口分析场景下的固件 BLE GATT 服务实现——团队席位、成本与退出迁移"
description: "团队席位、成本与退出迁移：围绕「Wireshark/tcpdump 抓包与空口分析场景下的固件 BLE GATT 服务实现」补充 Wireshark/tcpdump 抓包与空口分析场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d15", "嵌入式与硬件开发场景", "packet-capture", "topic/network", "topic/capture"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d15-embedded-hardware/r05-002-fw-ble-gatt.md"
manual_ref: "802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13 PINGRESP/14 DISCONNECT；TLS ContentType 22 Handshake/23 Application Data"
sources:
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wireshark 显示过滤器参考 · https://www.wireshark.org/docs/dfref/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9112 HTTP/1.1 · https://www.rfc-editor.org/rfc/rfc9112.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Wireshark/tcpdump 抓包与空口分析场景下的固件 BLE GATT 服务实现——团队席位、成本与退出迁移

「深化：Wireshark/tcpdump 抓包与空口分析场景下的固件 BLE GATT 服务实现——团队席位、成本与退出迁移」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D15-deepen-002）。本页按团队席位、成本与退出迁移组织：验收命令为 `btmon -w ble.btsnoop`，通过标准为「GATT 表声明一致」，核验日期 2026-12-16；算例口径种子 5369 示例：帧长 97 B、CRC16=0x3129、RSSI -74 dBm、退避 16 s、输入约 1489 token/输出约 209 token（示例单价折算 USD 0.000697）。

## 场景锚点与输入事实：深化：Wireshark/tcpdump…（D15-deepen-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D15-deepen-002 |
| 主题焦点 | 团队席位、成本与退出迁移：围绕「Wireshark/tcpdump 抓包与空口分析场景下的固件 BLE GATT 服务实现」补充 Wireshark/tcpdump 抓包与空口分析场景的失败证据、对比维度… · 记录 D15-deepen-002 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D15-deepen-002 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D15-deepen-002 |
| 主验证命令 | `btmon -w ble.btsnoop` · 记录 D15-deepen-002 |
| 验收指标 | GATT 表声明一致 · 记录 D15-deepen-002 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D15-deepen-002 |

## 故障现象与参数对照：深化：Wireshark/tcpdump…（D15-deepen-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D15-deepen-002） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5369 示例：帧长 97 B、CRC16=0x3129、RSSI -74 dBm、退避 16 s、输入约 1489 token/输出约 209 token（示例单价折算 USD 0.000697） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D15-deepen-002 的版本、链接与复查周期 |

## 可核验事实清单（D15-deepen-002）

- **事实 1：** GATT 服务/特性 UUID 与权限（read/write/notify）在表里集中定义，长度/句柄与实现一致。（D15-deepen-002）
- **事实 2：** 通知数据 ≤MTU-3，需处理订阅状态与发送失败；配置 CCCD 0x2902。（D15-deepen-002）
- **事实 3：** 连接参数满足 timeout >(1+latency)×interval×2，断开后清理状态并重新广播。（D15-deepen-002）
- **事实 4：** MTU 协商、DLE 与长包处理按栈能力配置，注意内存拷贝与回调不能阻塞。（D15-deepen-002）
- **事实 5：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D15-deepen-002）
- **事实 6：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D15-deepen-002）
- **事实 7：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D15-deepen-002）
- **事实 8：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D15-deepen-002）
- **事实 9：** 设计并审查 BLE GATT 服务表、连接参数与通知/写入处理：本页采用 Wireshark/tcpdump 抓包与空口分析作为落地对象，示例值均标注条件（D15-deepen-002）
- **事实 10：** 种子 5369 示例：帧长 97 B、CRC16=0x3129、RSSI -74 dBm、退避 16 s、输入约 1489 token/输出约 209 token（示例单价折算 USD 0.000697）（D15-deepen-002）

## 对象拆解与边界：深化：Wireshark/tcpdump…（D15-deepen-002）

本页 D15-deepen-002 处理「深化：Wireshark/tcpdump 抓包与空口分析场景下的固件 BLE GATT…」，对象锁定为 Wireshark/tcpdump 抓包与空口分析，方法以团队席位、成本与退出迁移为主线，先固定种子 5369 示例：帧长 97 B、CRC16=0x3129、RSSI -74 dBm、退避 16 s、输入约 1489 token/输出约 209 token（示例单价折算 USD 0.000697）。（记录 S5369-4400/1） 团队复用时把本页的检查清单和模板放入 Wireshark/tcpdump 抓包与空口分析的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S5369-4400/2）

记录 D15-deepen-002 的关键前提：MTU 为 23 时发送超长包；对应 S5369-4400 的证据文件。把以下内容写入 D15-deepen-002 的复现记录：notify 100 次收到 ≥99（S5369-4400）。检查 D15-deepen-002 时不要漏掉：定义 GATT 服务表与回调；把它对应到编号 S5369-4400 的命令输出。

从风险控制角度，生成初始化/广播/连接/断开代码；在 D15-deepen-002 中把它写成失败注入或回归用例（S5369-4400）。把上述事实落到 Wireshark/tcpdump 抓包与空口分析场景：GATT 服务/特性 UUID 与权限（read/write/notify）在表里集中定义，长度/句柄与实现一致。（D15-deepen-002），最终以 `btmon -w ble.btsnoop` 输出复核（D15-deepen-002 / S5369-4400）。本页 S5369-4400 复算样例：0x3129（CRC16）、97 B 载荷、-74 dBm、16 s、1489/209 token、USD 0.000697，记录于 D15-deepen-002。

每条结论都对应 tcpdump 手册页的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D15-deepen-002）（补充：见「深化：Wireshark/tcpdump 抓包与空口分析场景下的固件 BLE GATT 服务实现——团队席位、成本与退出迁移」）。（记录 S5369-4400/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S5369-4400/4）

现场核对项（D15-deepen-002）：连接参数满足 timeout >(1+latency)×interval×2，断开后清理状态并重新广播。（D15-deepen-002），同时保留 S5369-4400 的原始输出。把上述事实落到 Wireshark/tcpdump 抓包与空口分析场景：tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件（补充：见「深化：Wireshark/tcpdump 抓包与空口分析场景下的固件 BLE GATT 服务实现——团队席位、成本与退出迁移」）。（D15-deepen-002），最终以 `btmon -w ble.btsnoop` 输出复核（D15-deepen-002 / S5369-4400）。把以下内容写入 D15-deepen-002 的复现记录：802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D15-deepen-002）（S5369-4400）。记录 D15-deepen-002/S5369-4400 的示例参数：97 B 帧、0x3129 校验、-74 dBm、16 s 退避、1489/209 token（USD 0.000697）。

「深化：Wireshark/tcpdump 抓包与空口分析场景下的固件 BLE GATT…」是 D15-deepen-002 的核心记录：对象 Wireshark/tcpdump 抓包与空口分析，方法团队席位、成本与退出迁移，所有数值均标注来源/测试条件，种子 5369 示例：帧长 97 B、CRC16=0x3129、RSSI -74 dBm、退避 16 s、输入约 1489 token/输出约 209 token（示例单价折算 USD 0.000697）。（记录 S5369-4400/5） 编号 S5369-4400（D15-deepen-002）的算例条件：CRC16=0x3129，帧长 97 B，信号 -74 dBm，重试退避 16 s，预算 1489+209 token（USD 0.000697）。本页 D15-deepen-002 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S5369-4400/6）

复核 D15-deepen-002 时逐字确认：设计并审查 BLE GATT 服务表、连接参数与通知/写入处理：本页采用 Wireshark/tcpdump 抓包与空口分析作为落地对象，示例值均标注条件（D15-deepen-002）（S5369-4400）。把上述事实落到 Wireshark/tcpdump 抓包与空口分析场景：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式，最终以 `btmon -w ble.btsnoop` 输出复核（D15-deepen-002 / S5369-4400）（补充：见「深化：Wireshark/tcpdump 抓包与空口分析场景下的固件 BLE GATT 服务实现——团队席位、成本与退出迁移」）。把以下内容写入 D15-deepen-002 的复现记录：抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s（S5369-4400）。

## 实践要点速览（8 条）（D15-deepen-002）

1. **范围与完成定义。** 处理「深化：Wireshark/tcpdump 抓包与空口分析场景下的固件 BLE GATT…」时先固定完成定义：以 `btmon -w ble.btsnoop` 复跑并满足「GATT 表声明一致」，改动范围限定在 Wireshark/tcpdump 抓包与空口分析，不顺手修改无关模块。记录 D15-deepen-002：对象 Wireshark/tcpdump 抓包与空口分析，方法团队席位、成本与退出迁移，验收命令 `btmon -w ble.btsnoop`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 tcpdump 手册页，噪声日志先裁剪并保留行号。本页输入标识 fw-ble-gatt-team-seat，来源锚点 tcpdump 手册页，算例/预算种子 5369 示例：帧长 97 B、CRC16=0x3129、RSSI -74 dBm、退避 16 s、输入约 1489 token/输出约 209 token（示例单价折算 USD 0.000697）。
3. **事实参数与口径。** 引用官方来源 tcpdump 手册页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D15-deepen-002：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D15-deepen-002：先执行 `btmon -w ble.btsnoop` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D15-deepen-002）：GATT 表声明一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：特征长度声明与实现不一致；次级风险：断开后未重新广播。两者都应写成反例/失败注入并加入回归集。反例记录（D15-deepen-002）：特征长度声明与实现不一致；次级风险断开后未重新广播。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D15-deepen-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D15-deepen-002）：下次重跑 `btmon -w ble.btsnoop`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D15-deepen-002）

以下命令按 Wireshark/tcpdump 抓包与空口分析与团队席位、成本与退出迁移的路径改写后执行，输出与版本需保存到证据目录（记录 D15-deepen-002）（补充：见「深化：Wireshark/tcpdump 抓包与空口分析场景下的固件 BLE GATT 服务实现——团队席位、成本与退出迁移」）。

```bash
btmon -w ble.btsnoop
bluetoothctl  # connect; gatt.list-attributes
west build -b nrf52840dk_nrf52840 && west flash
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
# 证据保存与校验：种子 5369 示例：帧长 97 B、CRC16=0x3129、RSSI -74 dBm、退避 16 s、输入约 1489 token/输出约 209 token（示例单价折算 USD 0.000697）
sha256sum evidence_D15-deepen-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D15-deepen-002）

```json
{
  "topic": "fw-ble-gatt",
  "domain": "packet-capture",
  "steps": [
    "定义 GATT 服务表与回调。",
    "生成初始化/广播/连接/断开代码。"
  ],
  "checks": [
    "GATT 表声明一致",
    "连接 10 min 稳定",
    "notify 100 次收到 ≥99"
  ],
  "source": "tcpdump 手册页",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D15-deepen-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Wireshark/tcpdump…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「深化：Wireshark/tcpdump…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「深化：Wireshark/tcpdump…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「深化：Wireshark/tcpdump…」核对：GATT 表声明一致 | 是否满足「GATT 表声明一致」 | 命令 `btmon -w ble.btsnoop` 输出/日志 | 通过 / 需复核（D15-deepen-002） |
| 检查维度 5 | 「深化：Wireshark/tcpdump…」核对：连接 10 min 稳定 | 是否满足「连接 10 min 稳定」 | 命令 `btmon -w ble.btsnoop` 输出/日志 | 通过 / 需复核（D15-deepen-002） |

## 时间窗口与预算（D15-deepen-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1489 token / 输出约 209 token | 按示例单价折算 USD 0.000697；种子 5369 示例：帧长 97 B、CRC16=0x3129、RSSI -74 dBm、退避 16 s、输入约 1489 token/输出约 209 token（示例单价折算 USD 0.000697） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -74 dBm，帧长 97 B，CRC16=0x3129 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D15-deepen-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D15-deepen-002）

- **误区 1：** 把「特征长度声明与实现不一致」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D15-deepen-002）。纠正：断开后未重新广播（记录 D15-deepen-002）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D15-deepen-002）。纠正：通知在回调中直接阻塞（记录 D15-deepen-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖断开后未重新广播，必须保留失败输出与 diff（D15-deepen-002）。纠正：MTU 为 23 时发送超长包（记录 D15-deepen-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5369 示例：帧长 97 B、CRC16=0x3129、RSSI -74 dBm、退避 16 s、输入约 1489 token/输出约 209 token（示例单价折算 USD 0.000697） 仅作口径说明，上板需仪器与环境记录（D15-deepen-002）。纠正：未切换到 monitor mode 或信道不匹配（记录 D15-deepen-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D15-deepen-002）。纠正：过滤表达式把关键握手过滤掉（记录 D15-deepen-002）。

## 核对清单（D15-deepen-002）

- [ ] GATT 表声明一致（D15-deepen-002）
- [ ] 连接 10 min 稳定（D15-deepen-002）
- [ ] notify 100 次收到 ≥99（D15-deepen-002）
- [ ] 断开重连 100 次正常（D15-deepen-002）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D15-deepen-002）
- [ ] 关键握手/重连序列完整呈现（D15-deepen-002）
- [ ] 已保存 `btmon -w ble.btsnoop` 的原始输出、退出码与版本/日期（2026-12-16）（D15-deepen-002）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D15-deepen-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D15-deepen-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D15-deepen-002）

## 延伸阅读（D15-deepen-002）

- 基础页：[r05-002-fw-ble-gatt.md](r05-002-fw-ble-gatt.md)
- 同模块关联：[r05-deepen-009-fw-lorawan-node-handoff.md](r05-deepen-009-fw-lorawan-node-handoff.md)
- 跨模块阅读 D18：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D17）：[r05-001-mqtt-remlen.md](../d17-case-studies/r05-001-mqtt-remlen.md)
- 跨模块入口（D20）：[r05-001-volatile-info-patrol.md](../d20-maintenance-antipatterns/r05-001-volatile-info-patrol.md)

## 来源与口径核对（D15-deepen-002）

以下来源用于「深化：Wireshark/tcpdump…」 口径核对（记录 D15-deepen-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：Wireshark/tcpdump 抓包与空口分析场景下的固件 BLE GATT 服务实现——团队席位、成本与退出迁移」）。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-002）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-002）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-002）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-002）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-002）

---

**上一篇**：[r05-deepen-001-fw-wifi-provision-routing-context](./r05-deepen-001-fw-wifi-provision-routing-context.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r05-deepen-003-fw-mqtt-client-audit-license](./r05-deepen-003-fw-mqtt-client-audit-license.md)
