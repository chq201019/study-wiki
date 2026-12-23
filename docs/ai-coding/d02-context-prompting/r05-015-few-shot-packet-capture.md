---
title: "Few-shot 与反例模板：Wireshark/tcpdump 抓包与空口分析调试任务单"
description: "Few-shot 与反例在 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "packet-capture", "topic/network", "topic/capture"]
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

# Few-shot 与反例模板：Wireshark/tcpdump 抓包与空口分析调试任务单

「Few-shot 与反例模板：Wireshark/tcpdump 抓包与空口分析调试任务单」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-new-015）。本页按 Few-shot 与反例组织：验收命令为 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，通过标准为「挑 2–3 个覆盖主要分支的真实（脱敏）样例（补充：见「Few-shot 与反例模板：Wireshark/tcpdump 抓包与空口分析调试任务单」）。」，核验日期 2026-12-16；算例口径种子 3473 示例：帧长 121 B、CRC16=0xEA41、RSSI -48 dBm、退避 8 s、输入约 993 token/输出约 233 token（示例单价折算 USD 0.000577）。

## 工程锚点表：Few-shot 与反例模板…（D02-new-015）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D02-new-015 |
| 主题焦点 | Few-shot 与反例在 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer /… · 记录 D02-new-015 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D02-new-015 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D02-new-015 |
| 主验证命令 | `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` · 记录 D02-new-015 |
| 验收指标 | 挑 2–3 个覆盖主要分支的真实（脱敏）样例。· 记录 D02-new-015 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D02-new-015 |

## 故障现象与参数对照：Few-shot 与反例模板…（D02-new-015）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D02-new-015） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3473 示例：帧长 121 B、CRC16=0xEA41、RSSI -48 dBm、退避 8 s、输入约 993 token/输出约 233 token（示例单价折算 USD 0.000577） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-new-015 的版本、链接与复查周期 |

## 可核验事实（10 条）（D02-new-015）

- **事实 1：** Few-shot 示例选 2–4 个高信息量样例即可，超过 5 个边际收益低且占用大量上下文。（D02-new-015）
- **事实 2：** 每个示例包含输入、期望输出与一句判定理由，格式必须与真实输出 schema 完全一致。（D02-new-015）
- **事实 3：** 反例（错误输出/日志）比正例更能约束模型避开常见错误，至少配 1 个反例。（D02-new-015）
- **事实 4：** 示例中不要包含真实密钥、客户数据或未脱敏 MAC/IP，使用替换标记并说明替换规则。（D02-new-015）
- **事实 5：** 示例顺序把最接近当前任务的放最后，并明确「按示例格式输出，不解释过程」。（D02-new-015）
- **事实 6：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D02-new-015）
- **事实 7：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D02-new-015）
- **事实 8：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D02-new-015）
- **事实 9：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D02-new-015）
- **事实 10：** 种子 3473 示例：帧长 121 B、CRC16=0xEA41、RSSI -48 dBm、退避 8 s、输入约 993 token/输出约 233 token（示例单价折算 USD 0.000577）（D02-new-015）

## 工程边界与上下文：Few-shot 与反例模板…（D02-new-015）

本页 D02-new-015 的讨论边界限定在 Wireshark/tcpdump 抓包与空口分析：不做无关 refactor，只围绕 Few-shot 与反例收集可验证证据，种子 3473 示例：帧长 121 B、CRC16=0xEA41、RSSI -48 dBm、退避 8 s、输入约 993 token/输出约 233 token（示例单价折算 USD 0.000577）。（记录 S3473-0108/1） 每条结论都对应 tcpdump 手册页的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D02-new-015）。（记录 S3473-0108/2）

复核 D02-new-015 时逐字确认：每个示例包含输入、期望输出与一句判定理由，格式必须与真实输出 schema 完全一致。（D02-new-015）（S3473-0108）。记录 D02-new-015 的关键前提：示例中不要包含真实密钥、客户数据或未脱敏 MAC/IP，使用替换标记并说明替换规则。（D02-new-015）；对应 S3473-0108 的证据文件。对 D02-new-015 的验收而言，tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D02-new-015）；核对通过后登记 S3473-0108。

从 Wireshark/tcpdump 抓包与空口分析的观测点出发，Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D02-new-015）；D02-new-015 的复跑结果记入 S3473-0108。从风险控制角度，Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D02-new-015）；在 D02-new-015 中把它写成失败注入或回归用例（S3473-0108）。对 D02-new-015 的预算口径（S3473-0108）：输入 993 token、输出 233 token、折算 USD 0.000577；伴随 0xEA41/121 B/-48 dBm/8 s 的复算参数。

执行顺序采用单变量：先记录基线 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「Few-shot 与反例模板：Wireshark/tcpdump 抓包与空口分析调试任务单」）。（记录 S3473-0108/3） 完成后把本页 D02-new-015 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S3473-0108/4）

围绕 D02-new-015，snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式；该条对应记录编号 S3473-0108。在执行记录中补充：抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s，并由 D02-new-015 的验收清单核对（S3473-0108）。对 D02-new-015 的验收而言，典型故障现象：抓不到目标流量（接口/过滤/加密）；核对通过后登记 S3473-0108。本页 S3473-0108 复算样例：0xEA41（CRC16）、121 B 载荷、-48 dBm、8 s、993/233 token、USD 0.000577，记录于 D02-new-015。

把「Few-shot 与反例模板：Wireshark/tcpdump 抓包与空口分析调试任务单」当作一次可复跑的小工程（D02-new-015）：对象 Wireshark/tcpdump 抓包与空口分析，关键约束 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…，并用 Few-shot 与反例固定变量。（记录 S3473-0108/5） 编号 S3473-0108（D02-new-015）的算例条件：CRC16=0xEA41，帧长 121 B，信号 -48 dBm，重试退避 8 s，预算 993+233 token（USD 0.000577）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「Few-shot 与反例模板：Wireshark/tcpdump 抓包与空口分析调试任务单」）。（记录 S3473-0108/6）

围绕 D02-new-015，典型故障现象：pcap 丢包（ring buffer 不足）；该条对应记录编号 S3473-0108。在 Wireshark/tcpdump 抓包与空口分析任务里，日志样例：listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header)，随后用 D02-new-015/S3473-0108 的记录对照预期。在 D02-new-015 的核查（编号 S3473-0108）中，示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算。

## 操作要点（8 条）（D02-new-015）

1. **范围与完成定义。** 处理「Few-shot 与反例模板：Wireshark/tcpdump 抓包与空口分析调试任务单」时先固定完成定义：以 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 复跑并满足「挑 2–3 个覆盖主要分支的真实（脱敏）样例。」，改动范围限定在 Wireshark/tcpdump 抓包与空口分析，不顺手修改无关模块。记录 D02-new-015：对象 Wireshark/tcpdump 抓包与空口分析，方法 Few-shot 与反例，验收命令 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`。
2. **输入证据与上下文。** 把 tcpdump 手册页的适用版本、章节与本地 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 few-shot-packet-capture，来源锚点 tcpdump 手册页，算例/预算种子 3473 示例：帧长 121 B、CRC16=0xEA41、RSSI -48 dBm、退避 8 s、输入约 993 token/输出约 233 token（示例单价折算 USD 0.000577）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3473 示例：帧长 121 B、CRC16=0xEA41、RSSI -48 dBm、退避 8 s、输入约 993 token/输出约 233 token（示例单价折算 USD 0.000577） 仅用于说明计算口径。核验口径 D02-new-015：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D02-new-015：先执行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D02-new-015）：挑 2–3 个覆盖主要分支的真实（脱敏）样例。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D02-new-015）：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算；次级风险未切换到 monitor mode 或信道不匹配。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D02-new-015）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D02-new-015）：下次重跑 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D02-new-015）

以下命令按 Wireshark/tcpdump 抓包与空口分析与 Few-shot 与反例的路径改写后执行，输出与版本需保存到证据目录（记录 D02-new-015）（补充：见「Few-shot 与反例模板：Wireshark/tcpdump 抓包与空口分析调试任务单」）。

```bash
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
sudo tcpdump -i wlan0 -nn -s0 -w wifi.pcap
sudo tcpdump -i any -nn -s0 -C 32 -W 8 -w mqtt-%Y%m%d.pcap 'tcp port 8883'
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 3473 示例：帧长 121 B、CRC16=0xEA41、RSSI -48 dBm、退避 8 s、输入约 993 token/输出约 233 token（示例单价折算 USD 0.000577）
sha256sum evidence_D02-new-015.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-new-015）

```yaml
task_id: D02-new-015
objective: "Few-shot 与反例模板：Wireshark/tcpdump 抓包与空口分析调试任务单"
domain: "packet-capture"
method: "Few-shot 与反例"
params: "snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "抓包文件可被 tshark 解析且无丢包提示"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 记录与判定表（D02-new-015）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Few-shot 与反例模板：Wireshark…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「Few-shot 与反例模板：Wireshark…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「Few-shot 与反例模板：Wireshark…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「Few-shot 与反例模板：Wireshark…」核对：挑 2–3 个覆盖主要分支的真实（脱敏）样例。| 是否满足「挑 2–3 个覆盖主要分支的真实（脱敏）样例。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D02-new-015） |
| 检查维度 5 | 「Few-shot 与反例模板：Wireshark…」核对：构造 1 个典型错误输出反例并标注错因。| 是否满足「构造 1 个典型错误输出反例并标注错因。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D02-new-015） |

## token/重试预算表（D02-new-015）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 993 token / 输出约 233 token | 按示例单价折算 USD 0.000577；种子 3473 示例：帧长 121 B、CRC16=0xEA41、RSSI -48 dBm、退避 8 s、输入约 993 token/输出约 233 token（示例单价折算 USD 0.000577） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -48 dBm，帧长 121 B，CRC16=0xEA41 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-new-015 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D02-new-015）

- **误区 1：** 把「示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-new-015）。纠正：未切换到 monitor mode 或信道不匹配（记录 D02-new-015）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D02-new-015）。纠正：过滤表达式把关键握手过滤掉（记录 D02-new-015）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未切换到 monitor mode 或信道不匹配，必须保留失败输出与 diff（D02-new-015）。纠正：snaplen 截断导致应用层字段缺失（记录 D02-new-015）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3473 示例：帧长 121 B、CRC16=0xEA41、RSSI -48 dBm、退避 8 s、输入约 993 token/输出约 233 token（示例单价折算 USD 0.000577） 仅作口径说明，上板需仪器与环境记录（D02-new-015）。纠正：示例格式与要求不一致导致输出漂移；示例过多挤占真实证据预算（记录 D02-new-015）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-new-015）。纠正：未切换到 monitor mode 或信道不匹配（记录 D02-new-015）。

## 验收核对表（D02-new-015）

- [ ] 挑 2–3 个覆盖主要分支的真实（脱敏）样例。（D02-new-015）
- [ ] 构造 1 个典型错误输出反例并标注错因。（D02-new-015）
- [ ] 统一输入输出格式与字段名。（D02-new-015）
- [ ] 在验收样例上测试格式遵循率与内容正确率。（D02-new-015）
- [ ] 任务书含验收命令与禁止项（D02-new-015）
- [ ] 上下文先给路径/时间窗再看全文（D02-new-015）
- [ ] 已保存 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的原始输出、退出码与版本/日期（2026-12-16…（D02-new-015）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D02-new-015）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-new-015）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-new-015）

## 相关条目（D02-new-015）

- 配套深化页：[r05-deepen-015-few-shot-packet-capture-cross-tool.md](r05-deepen-015-few-shot-packet-capture-cross-tool.md)
- 同模块关联：[r05-009-context-budget-lwip-tcp.md](r05-009-context-budget-lwip-tcp.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 引用来源与核验（D02-new-015）

以下来源用于「Few-shot 与反例模板：Wireshark/tcpdump…」 口径核对（记录 D02-new-015），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-015）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-015）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-015）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-015）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-015）

---

**上一篇**：[围绕LwIP/TCP 协议栈与 Socket 排错的Few-shot 与反例指南](./r05-014-few-shot-lwip-tcp.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi STA/AP 配网与断连项目如何做结构化输出 Schema](./r05-016-structured-output-wifi-provision.md)
