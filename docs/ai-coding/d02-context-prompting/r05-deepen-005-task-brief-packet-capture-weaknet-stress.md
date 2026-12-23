---
title: "深化：任务书五件套——面向抓包分析的上下文与提示设计——弱网与并发压测"
description: "弱网与并发压测：围绕「任务书五件套——面向抓包分析的上下文与提示设计」补充 Wireshark/tcpdump 抓包与空口分析的失败样例、裁剪前后 token 对比、反例与团队复用清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "packet-capture", "topic/network", "topic/capture"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r05-005-task-brief-packet-capture.md"
sources:
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wireshark 显示过滤器参考 · https://www.wireshark.org/docs/dfref/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 9112 HTTP/1.1 · https://www.rfc-editor.org/rfc/rfc9112.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Wi-Fi 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 任务书五件套——面向抓包分析的上下文与提示设计——弱网与并发压测

「深化：任务书五件套——面向抓包分析的上下文与提示设计——弱网与并发压测」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-deepen-005）。本页按任务书五件套组织：验收命令为 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，通过标准为「写目标与完成定义（一条可执行验收命令）（补充：见「深化：任务书五件套——面向抓包分析的上下文与提示设计——弱网与并发压测」）。」，核验日期 2026-12-16；算例口径种子 2516 示例：帧长 124 B、CRC16=0xFF94、RSSI -81 dBm、退避 2 s、输入约 1436 token/输出约 236 token（示例单价折算 USD 0.000714）。

## 对象、参数与验收锚点：深化：任务书五件套——面向抓包分析的上下…（D02-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D02-deepen-005 |
| 主题焦点 | 弱网与并发压测：围绕「任务书五件套——面向抓包分析的上下文与提示设计」补充 Wireshark/tcpdump 抓包与空口分析的失败样例、裁剪前后 token 对比、反例与团队复用清单 · 记录 D02-deepen-005 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D02-deepen-005 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D02-deepen-005 |
| 主验证命令 | `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` · 记录 D02-deepen-005 |
| 验收指标 | 写目标与完成定义（一条可执行验收命令）。· 记录 D02-deepen-005 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D02-deepen-005 |

## 协议字段与现象速查：深化：任务书五件套——面向抓包分析的上下文与…（D02-deepen-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D02-deepen-005） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2516 示例：帧长 124 B、CRC16=0xFF94、RSSI -81 dBm、退避 2 s、输入约 1436 token/输出约 236 token（示例单价折算 USD 0.000714） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-deepen-005 的版本、链接与复查周期 |

## 事实与参数记录（D02-deepen-005）

- **事实 1：** 任务书五件套：目标与完成定义、输入证据与上下文、事实参数与口径、执行/验收方式、边界与禁止项。（D02-deepen-005）
- **事实 2：** 目标必须写成可验证结果（测试通过/日志无错误/时延达标），禁止写「优化一下」这类不可验收目标。（D02-deepen-005）
- **事实 3：** 输入证据列出文件路径、版本/commit、日志时间窗与抓包摘要，不让模型猜环境。（D02-deepen-005）
- **事实 4：** 事实参数写清单位、位宽、协议版本与来源章节，例如 MQTT 3.1.1 Keep Alive 60 s、2.4 GHz 信道 6。（D02-deepen-005）
- **事实 5：** 边界明确禁止改动的目录、不可逆操作（烧录 eFuse/量产密钥）与数据脱敏要求。（D02-deepen-005）
- **事实 6：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D02-deepen-005）
- **事实 7：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D02-deepen-005）
- **事实 8：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D02-deepen-005）
- **事实 9：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D02-deepen-005）
- **事实 10：** 种子 2516 示例：帧长 124 B、CRC16=0xFF94、RSSI -81 dBm、退避 2 s、输入约 1436 token/输出约 236 token（示例单价折算 USD 0.000714）（D02-deepen-005）

## 场景拆解与适用边界：深化：任务书五件套——面向抓包分析的上下…（D02-deepen-005）

本页 D02-deepen-005 的讨论边界限定在 Wireshark/tcpdump 抓包与空口分析：不做无关 refactor，只围绕任务书五件套收集可验证证据，种子 2516 示例：帧长 124 B、CRC16=0xFF94、RSSI -81 dBm、退避 2 s、输入约 1436 token/输出约 236 token（示例单价折算 USD 0.000714）。（记录 S2516-7877/1） 把正常与异常现象都转为可判定条目，并保存到 Wireshark/tcpdump 抓包与空口分析的证据目录；参数 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…。（记录 S2516-7877/2）

对 D02-deepen-005 而言，tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D02-deepen-005），这是后续判定与回归的依据（S2516-7877）（补充：见「深化：任务书五件套——面向抓包分析的上下文与提示设计——弱网与并发压测」）。对 D02-deepen-005 而言，802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D02-deepen-005），这是后续判定与回归的依据（S2516-7877）（补充：见「深化：任务书五件套——面向抓包分析的上下文与提示设计——弱网与并发压测」）。现场记录要点：种子 2516 示例：帧长 124 B、CRC16=0xFF94、RSSI -81 dBm、退避 2 s、输入约 1436 token/输出约 236 token（示例单价折算 USD 0.000714）（D02-deepen-005）；填写时附上 D02-deepen-005 与编号 S2516-7877。

结合 Wireshark/tcpdump 抓包与空口分析的现场条件，snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式；在 D02-deepen-005 中以 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 复验并登记 S2516-7877。把上述事实落到 Wireshark/tcpdump 抓包与空口分析场景：抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s，最终以 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 输出复核（D02-deepen-005 / S2516-7877）。编号 S2516-7877（D02-deepen-005）的算例条件：CRC16=0xFF94，帧长 124 B，信号 -81 dBm，重试退避 2 s，预算 1436+236 token（USD 0.000714）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 tcpdump 手册页的版本与访问日期（补充：见「深化：任务书五件套——面向抓包分析的上下文与提示设计——弱网与并发压测」）。（记录 S2516-7877/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D02-deepen-005 记录不得只留结论。（记录 S2516-7877/4）

现场记录要点：典型故障现象：抓不到目标流量（接口/过滤/加密）；填写时附上 D02-deepen-005 与编号 S2516-7877。面向 Wireshark/tcpdump 抓包与空口分析的交叉验证：典型故障现象：pcap 丢包（ring buffer 不足），与 S2516-7877 对应的日志/抓包时间窗一并归档（D02-deepen-005）。在 D02-deepen-005 的核查（编号 S2516-7877）中，日志样例：listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header)。记录 D02-deepen-005/S2516-7877 的示例参数：124 B 帧、0xFF94 校验、-81 dBm、2 s 退避、1436/236 token（USD 0.000714）。

围绕「深化：任务书五件套——面向抓包分析的上下文与提示设计——弱网与并发压测」（记录 D02-deepen-005），工程对象是 Wireshark/tcpdump 抓包与空口分析，本轮用任务书五件套把现象、证据与验收拆成可复跑步骤，种子 2516 示例：帧长 124 B、CRC16=0xFF94、RSSI -81 dBm、退避 2 s、输入约 1436 token/输出约 236 token（示例单价折算 USD 0.000714）。（记录 S2516-7877/5） 示例值核对行（D02-deepen-005 / S2516-7877）：124 B、CRC16=0xFF94、-81 dBm、退避 2 s、token 1436/236、费用 USD 0.000714。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「深化：任务书五件套——面向抓包分析的上下文与提示设计——弱网与并发压测」）。（记录 S2516-7877/6）

现场记录要点：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改；填写时附上 D02-deepen-005 与编号 S2516-7877。面向 Wireshark/tcpdump 抓包与空口分析的交叉验证：过滤表达式把关键握手过滤掉，与 S2516-7877 对应的日志/抓包时间窗一并归档（D02-deepen-005）。本页证据要求写明：写目标与完成定义（一条可执行验收命令），并据此记录 S2516-7877。

## 核心操作要点（8 条）（D02-deepen-005）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的退出码/摘要，再决定是否修改配置或代码。记录 D02-deepen-005：对象 Wireshark/tcpdump 抓包与空口分析，方法任务书五件套，验收命令 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 task-brief-packet-capture-weaknet-stress，来源锚点 tcpdump 手册页，算例/预算种子 2516 示例：帧长 124 B、CRC16=0xFF94、RSSI -81 dBm、退避 2 s、输入约 1436 token/输出约 236 token（示例单价折算 USD 0.000714）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 2516 示例：帧长 124 B、CRC16=0xFF94、RSSI -81 dBm、退避 2 s、输入约 1436 token/输出约 236 token（示例单价折算 USD 0.000714） 仅用于说明计算口径。核验口径 D02-deepen-005：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D02-deepen-005：先执行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D02-deepen-005）：写目标与完成定义（一条可执行验收命令）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D02-deepen-005）：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改；次级风险未切换到 monitor mode 或信道不匹配。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D02-deepen-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D02-deepen-005）：下次重跑 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D02-deepen-005）

以下命令按 Wireshark/tcpdump 抓包与空口分析与任务书五件套的路径改写后执行，输出与版本需保存到证据目录（记录 D02-deepen-005）（补充：见「深化：任务书五件套——面向抓包分析的上下文与提示设计——弱网与并发压测」）。

```bash
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
sudo tcpdump -i wlan0 -nn -s0 -w wifi.pcap
sudo tcpdump -i any -nn -s0 -C 32 -W 8 -w mqtt-%Y%m%d.pcap 'tcp port 8883'
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 2516 示例：帧长 124 B、CRC16=0xFF94、RSSI -81 dBm、退避 2 s、输入约 1436 token/输出约 236 token（示例单价折算 USD 0.000714）
sha256sum evidence_D02-deepen-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-deepen-005）

```yaml
task_id: D02-deepen-005
objective: "深化：任务书五件套——面向抓包分析的上下文与提示设计——弱网与并发压测"
domain: "packet-capture"
method: "任务书五件套"
params: "snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "抓包文件可被 tshark 解析且无丢包提示"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 风险与证据矩阵（D02-deepen-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：任务书五件套——面向抓包分析的上下文与提示设计…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「深化：任务书五件套——面向抓包分析的上下文与提示设计…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「深化：任务书五件套——面向抓包分析的上下文与提示设计…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「深化：任务书五件套——面向抓包分析的上下文与提示设计…」核对：写目标与完成定义（一条可执行验收命令）。| 是否满足「写目标与完成定义（一条可执行验收命令）。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D02-deepen-005） |
| 检查维度 5 | 「深化：任务书五件套——面向抓包分析的上下文与提示设计…」核对：列出输入证据路径与版本。| 是否满足「列出输入证据路径与版本。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D02-deepen-005） |

## 资源与成本口径（D02-deepen-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1436 token / 输出约 236 token | 按示例单价折算 USD 0.000714；种子 2516 示例：帧长 124 B、CRC16=0xFF94、RSSI -81 dBm、退避 2 s、输入约 1436 token/输出约 236 token（示例单价折算 USD 0.000714） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -81 dBm，帧长 124 B，CRC16=0xFF94 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-deepen-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D02-deepen-005）

- **误区 1：** 把「任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-deepen-005）。纠正：未切换到 monitor mode 或信道不匹配（记录 D02-deepen-005）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D02-deepen-005）。纠正：过滤表达式把关键握手过滤掉（记录 D02-deepen-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未切换到 monitor mode 或信道不匹配，必须保留失败输出与 diff（D02-deepen-005）。纠正：snaplen 截断导致应用层字段缺失（记录 D02-deepen-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2516 示例：帧长 124 B、CRC16=0xFF94、RSSI -81 dBm、退避 2 s、输入约 1436 token/输出约 236 token（示例单价折算 USD 0.000714） 仅作口径说明，上板需仪器与环境记录（D02-deepen-005）。纠正：任务书缺验收命令导致「看起来完成」；未写禁止项导致越界修改（记录 D02-deepen-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-deepen-005）。纠正：未切换到 monitor mode 或信道不匹配（记录 D02-deepen-005）。

## 核对清单（D02-deepen-005）

- [ ] 写目标与完成定义（一条可执行验收命令）。（D02-deepen-005）
- [ ] 列出输入证据路径与版本。（D02-deepen-005）
- [ ] 固定事实参数与来源，标注未知项。（D02-deepen-005）
- [ ] 写清允许修改范围与验收/回滚标准。（D02-deepen-005）
- [ ] 任务书含验收命令与禁止项（D02-deepen-005）
- [ ] 上下文先给路径/时间窗再看全文（D02-deepen-005）
- [ ] 已保存 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的原始输出、退出码与版本/日期（2026-12-16…（D02-deepen-005）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D02-deepen-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-deepen-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-deepen-005）

## 参考与互链（D02-deepen-005）

- 基础页：[r05-005-task-brief-packet-capture.md](r05-005-task-brief-packet-capture.md)
- 同模块关联：[r05-deepen-023-injection-isolation-mqtt-tls-routing-context.md](r05-deepen-023-injection-isolation-mqtt-tls-routing-context.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与核验日期（D02-deepen-005）

以下来源用于「深化：任务书五件套——面向抓包分析的上下文与提示设计——弱网与并…」 口径核对（记录 D02-deepen-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-005）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-005）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-005）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-005）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-005）

---

**上一篇**：[LwIP/TCP 协议栈与 Socket 排错项目如何做任务书五件套——失败案例复盘](./r05-deepen-004-task-brief-lwip-tcp-failure-postmortem.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表——自动化脚本与批处理](./r05-deepen-006-context-budget-wifi-provision-automation.md)
