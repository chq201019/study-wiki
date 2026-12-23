---
title: "Wireshark/tcpdump 抓包与空口分析场景下的Agent 会话交接协议"
description: "长调试任务跨会话/跨人交接时的结构化状态包与恢复流程；结合 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer /…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d09", "MCP/工具调用/Agent/Skills", "packet-capture", "topic/network", "topic/capture"]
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

# Wireshark/tcpdump 抓包与空口分析场景下的Agent 会话交接协议

「Wireshark/tcpdump 抓包与空口分析场景下的Agent 会话交接协议」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D09-new-012）。本页按 Agent 会话交接协议组织：验收命令为 `git status --short && git rev-parse --short HEAD`，通过标准为「交接后 10 min 内可复跑」，核验日期 2026-12-16；算例口径种子 272 示例：帧长 40 B、CRC16=0x4C10、RSSI -92 dBm、退避 4 s、输入约 592 token/输出约 392 token（示例单价折算 USD 0.000648）。

## 本页信息卡：Wireshark/tcpdump…（D09-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D09-new-012 |
| 主题焦点 | 长调试任务跨会话/跨人交接时的结构化状态包与恢复流程；结合 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/… · 记录 D09-new-012 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D09-new-012 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D09-new-012 |
| 主验证命令 | `git status --short && git rev-parse --short HEAD` · 记录 D09-new-012 |
| 验收指标 | 交接后 10 min 内可复跑 · 记录 D09-new-012 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D09-new-012 |

## 协议参数与错误码速查：Wireshark/tcpdump…（D09-new-012）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D09-new-012） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 272 示例：帧长 40 B、CRC16=0x4C10、RSSI -92 dBm、退避 4 s、输入约 592 token/输出约 392 token（示例单价折算 USD 0.000648） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D09-new-012 的版本、链接与复查周期 |

## 核验事实列表（D09-new-012）

- **事实 1：** 交接包字段：目标/现状、复现命令、已采证据、已排除假设、当前假设、待执行步骤、权限与截止时间。（D09-new-012）
- **事实 2：** 引用证据用路径+SHA/时间戳，不复制全部日志；敏感数据脱敏。（D09-new-012）
- **事实 3：** 接手方第一步复跑基线命令确认环境与证据一致，再继续实验。（D09-new-012）
- **事实 4：** 每次交接记录花费/剩余预算与未决风险，避免重复劳动。（D09-new-012）
- **事实 5：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D09-new-012）
- **事实 6：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D09-new-012）
- **事实 7：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D09-new-012）
- **事实 8：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D09-new-012）
- **事实 9：** 长调试任务跨会话/跨人交接时的结构化状态包与恢复流程：本页采用 Wireshark/tcpdump 抓包与空口分析作为落地对象，示例值均标注条件（D09-new-012）
- **事实 10：** 种子 272 示例：帧长 40 B、CRC16=0x4C10、RSSI -92 dBm、退避 4 s、输入约 592 token/输出约 392 token（示例单价折算 USD 0.000648）（D09-new-012）

## 工程场景与边界条件：Wireshark/tcpdump…（D09-new-012）

面向 Wireshark/tcpdump 抓包与空口分析的「Wireshark/tcpdump 抓包与空口分析场景下的Agent 会话交接协议」（D09-new-012）：先列 Agent 会话交接协议的输入/输出与判定阈值，再运行 `git status --short && git rev-parse --short HEAD` 对照结果。（记录 S0272-6318/1） 风险前置检查：交接包缺版本/复现命令；同时避免证据含密钥。两项都要写成失败注入或回归用例（补充：见「Wireshark/tcpdump 抓包与空口分析场景下的Agent 会话交接协议」）。（记录 S0272-6318/2）

记录 D09-new-012 的关键前提：写 handoff.md 模板并填当前状态；对应 S0272-6318 的证据文件。具体到 D09-new-012：接手方复跑验证并确认/修正假设表。记录 D09-new-012 的关键前提：引用证据用路径+SHA/时间戳，不复制全部日志；敏感数据脱敏。（D09-new-012）；对应 S0272-6318 的证据文件。

从 Wireshark/tcpdump 抓包与空口分析的观测点出发，接手方第一步复跑基线命令确认环境与证据一致，再继续实验。（D09-new-012）；D09-new-012 的复跑结果记入 S0272-6318。在 Wireshark/tcpdump 抓包与空口分析任务里，tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D09-new-012），随后用 D09-new-012/S0272-6318 的记录对照预期。本页 D09-new-012 的种子算例（S0272-6318）：帧长 40 B、CRC16=0x4C10、RSSI -92 dBm、退避 4 s、输入约 592 token/输出约 392 token（USD 0.000648）。

若日志或抓包与预期不符，先复核 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8… 与版本信息，再调整假设（D09-new-012）（补充：见「Wireshark/tcpdump 抓包与空口分析场景下的Agent 会话交接协议」）。（记录 S0272-6318/3） 本页 D09-new-012 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S0272-6318/4）

复核清单第 D09-new-012 项：802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D09-new-012）（编号 S0272-6318）。针对 Agent 会话交接协议的落地：长调试任务跨会话/跨人交接时的结构化状态包与恢复流程：本页采用 Wireshark/tcpdump 抓包与空口分析作为落地对象，示例值均标注条件（D09-new-012）；把 D09-new-012 的判定结果写入 S0272-6318。具体到 D09-new-012：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式。编号 S0272-6318（D09-new-012）的算例条件：CRC16=0x4C10，帧长 40 B，信号 -92 dBm，重试退避 4 s，预算 592+392 token（USD 0.000648）。

围绕「Wireshark/tcpdump 抓包与空口分析场景下的Agent 会话交接协议」（记录 D09-new-012），工程对象是 Wireshark/tcpdump 抓包与空口分析，本轮用 Agent 会话交接协议把现象、证据与验收拆成可复跑步骤，种子 272 示例：帧长 40 B、CRC16=0x4C10、RSSI -92 dBm、退避 4 s、输入约 592 token/输出约 392 token（示例单价折算 USD 0.000648）。（记录 S0272-6318/5） 本页 D09-new-012 的种子算例（S0272-6318）：帧长 40 B、CRC16=0x4C10、RSSI -92 dBm、退避 4 s、输入约 592 token/输出约 392 token（USD 0.000648）。完成后把本页 D09-new-012 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S0272-6318/6）

围绕 D09-new-012，抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s；该条对应记录编号 S0272-6318。把上述事实落到 Wireshark/tcpdump 抓包与空口分析场景：典型故障现象：抓不到目标流量（接口/过滤/加密），最终以 `git status --short && git rev-parse --short HEAD` 输出复核（D09-new-012 / S0272-6318）（补充：见「Wireshark/tcpdump 抓包与空口分析场景下的Agent 会话交接协议」）。在 D09-new-012 的核查（编号 S0272-6318）中，典型故障现象：pcap 丢包（ring buffer 不足）。

## 实践要点速览（8 条）（D09-new-012）

1. **范围与完成定义。** 处理「Wireshark/tcpdump 抓包与空口分析场景下的Agent 会话交接协议」时先固定完成定义：以 `git status --short && git rev-parse --short HEAD` 复跑并满足「交接后 10 min 内可复跑」，改动范围限定在 Wireshark/tcpdump 抓包与空口分析，不顺手修改无关模块。记录 D09-new-012：对象 Wireshark/tcpdump 抓包与空口分析，方法 Agent 会话交接协议，验收命令 `git status --short && git rev-parse --short HEAD`。
2. **输入证据与上下文。** 把 tcpdump 手册页的适用版本、章节与本地 `git status --short && git rev-parse --short HEAD` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 agent-handoff-protocol，来源锚点 tcpdump 手册页，算例/预算种子 272 示例：帧长 40 B、CRC16=0x4C10、RSSI -92 dBm、退避 4 s、输入约 592 token/输出约 392 token（示例单价折算 USD 0.000648）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 272 示例：帧长 40 B、CRC16=0x4C10、RSSI -92 dBm、退避 4 s、输入约 592 token/输出约 392 token（示例单价折算 USD 0.000648） 仅用于说明计算口径。核验口径 D09-new-012：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D09-new-012：先执行 `git status --short && git rev-parse --short HEAD` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D09-new-012）：交接后 10 min 内可复跑；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D09-new-012）：交接包缺版本/复现命令；次级风险证据含密钥。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D09-new-012）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D09-new-012）：下次重跑 `git status --short && git rev-parse --short HEAD`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D09-new-012）

以下命令按 Wireshark/tcpdump 抓包与空口分析与 Agent 会话交接协议的路径改写后执行，输出与版本需保存到证据目录（记录 D09-new-012）。

```bash
git status --short && git rev-parse --short HEAD
sha256sum debug_pack/*.log
python3 tools/handoff_check.py handoff.md
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
# 证据保存与校验：种子 272 示例：帧长 40 B、CRC16=0x4C10、RSSI -92 dBm、退避 4 s、输入约 592 token/输出约 392 token（示例单价折算 USD 0.000648）
sha256sum evidence_D09-new-012.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D09-new-012）

```json
{
  "topic": "agent-handoff-protocol",
  "domain": "packet-capture",
  "steps": [
    "写 handoff.md 模板并填当前状态。",
    "附复现脚本/日志/抓包路径与哈希。"
  ],
  "checks": [
    "交接后 10 min 内可复跑",
    "字段完整无遗漏",
    "证据哈希可校验"
  ],
  "source": "tcpdump 手册页",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D09-new-012）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Wireshark/tcpdump…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「Wireshark/tcpdump…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「Wireshark/tcpdump…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「Wireshark/tcpdump…」核对：交接后 10 min 内可复跑 | 是否满足「交接后 10 min 内可复跑」 | 命令 `git status --short && git rev-parse --short… | 通过 / 需复核（D09-new-012） |
| 检查维度 5 | 「Wireshark/tcpdump…」核对：字段完整无遗漏 | 是否满足「字段完整无遗漏」 | 命令 `git status --short && git rev-parse --short… | 通过 / 需复核（D09-new-012） |

## token/重试预算表（D09-new-012）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 592 token / 输出约 392 token | 按示例单价折算 USD 0.000648；种子 272 示例：帧长 40 B、CRC16=0x4C10、RSSI -92 dBm、退避 4 s、输入约 592 token/输出约 392 token（示例单价折算 USD 0.000648） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -92 dBm，帧长 40 B，CRC16=0x4C10 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D09-new-012 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D09-new-012）

- **误区 1：** 把「交接包缺版本/复现命令」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D09-new-012）。纠正：证据含密钥（记录 D09-new-012）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D09-new-012）。纠正：假设列表缺失导致重复排查（记录 D09-new-012）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖证据含密钥，必须保留失败输出与 diff（D09-new-012）。纠正：权限/预算未交接（记录 D09-new-012）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 272 示例：帧长 40 B、CRC16=0x4C10、RSSI -92 dBm、退避 4 s、输入约 592 token/输出约 392 token（示例单价折算 USD 0.000648） 仅作口径说明，上板需仪器与环境记录（D09-new-012）。纠正：未切换到 monitor mode 或信道不匹配（记录 D09-new-012）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D09-new-012）。纠正：过滤表达式把关键握手过滤掉（记录 D09-new-012）。

## 签字前检查（D09-new-012）

- [ ] 交接后 10 min 内可复跑（D09-new-012）
- [ ] 字段完整无遗漏（D09-new-012）
- [ ] 证据哈希可校验（D09-new-012）
- [ ] 无敏感数据外泄（D09-new-012）
- [ ] 抓包文件可被 tshark 解析且无丢包提示（D09-new-012）
- [ ] 关键握手/重连序列完整呈现（D09-new-012）
- [ ] 已保存 `git status --short && git rev-parse --short HEAD` 的原始输出、退出码与版本/日期（2026-12-16）（D09-new-012）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D09-new-012）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D09-new-012）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D09-new-012）

## 相关条目（D09-new-012）

- 同模块关联：[r05-002-mcp-serial-monitor.md](r05-002-mcp-serial-monitor.md)
- 跨模块阅读 D12：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D11）：[r05-001-local-vs-cloud-protocol.md](../d11-model-selection/r05-001-local-vs-cloud-protocol.md)
- 跨模块入口（D14）：[r05-001-verify-register-address.md](../d14-hallucination-verification/r05-001-verify-register-address.md)

## 来源与口径核对（D09-new-012）

以下来源用于「Wireshark/tcpdump 抓包与空口分析场景下的Age…」 口径核对（记录 D09-new-012），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-012）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-012）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-012）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-012）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-new-012）

---

**上一篇**：[MCP 工具网络出口沙箱：CoAP/Thread 实战](./r05-011-mcp-egress-sandbox.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[多 Skill/工具编排与冲突处理——面向AT/UART的操作与验收](./r05-013-skill-orchestration.md)
