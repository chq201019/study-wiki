---
title: "Wireshark/tcpdump 抓包与空口分析场景的模板库与版本管理核对表"
description: "模板库与版本管理在 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志）场景的落地…（核验日期 2026-12-16）。"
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

# Wireshark/tcpdump 抓包与空口分析场景的模板库与版本管理核对表

「Wireshark/tcpdump 抓包与空口分析场景的模板库与版本管理核对表」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-new-030）。本页按模板库与版本管理组织：验收命令为 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，通过标准为「把验证有效的提示词/检查表沉淀为模板并编号（补充：见「Wireshark/tcpdump 抓包与空口分析场景的模板库与版本管理核对表」）。」，核验日期 2026-12-16；算例口径种子 4928 示例：帧长 16 B、CRC16=0x8F40、RSSI -73 dBm、退避 8 s、输入约 1048 token/输出约 248 token（示例单价折算 USD 0.000612）。

## 输入与约束锚点：Wireshark/tcpdump…（D02-new-030）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D02-new-030 |
| 主题焦点 | 模板库与版本管理在 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer /… · 记录 D02-new-030 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D02-new-030 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D02-new-030 |
| 主验证命令 | `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` · 记录 D02-new-030 |
| 验收指标 | 把验证有效的提示词/检查表沉淀为模板并编号。· 记录 D02-new-030 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D02-new-030 |

## 硬件/网络参数速查：Wireshark/tcpdump…（D02-new-030）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D02-new-030） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4928 示例：帧长 16 B、CRC16=0x8F40、RSSI -73 dBm、退避 8 s、输入约 1048 token/输出约 248 token（示例单价折算 USD 0.000612） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-new-030 的版本、链接与复查周期 |

## 本页事实清单（D02-new-030）

- **事实 1：** 模板库按任务类型（配网/抓包/OTA/代码审查）组织，每个模板带版本号、适用 SDK/模型版本与更新日期。（D02-new-030）
- **事实 2：** 模板包含变量替换标记（如 {{log_window}}、{{firmware_sha}}），禁止硬编码个人密钥或临时路径。（D02-new-030）
- **事实 3：** 模板变更与回归样例一起提交审查，旧版本保留可回滚。（D02-new-030）
- **事实 4：** 每季度按易变信息复查（工具版本/价格/API）更新模板，并记录修订原因。（D02-new-030）
- **事实 5：** 模板使用率与失败率纳入评估，低效模板定期淘汰。（D02-new-030）
- **事实 6：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D02-new-030）
- **事实 7：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D02-new-030）
- **事实 8：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D02-new-030）
- **事实 9：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D02-new-030）
- **事实 10：** 种子 4928 示例：帧长 16 B、CRC16=0x8F40、RSSI -73 dBm、退避 8 s、输入约 1048 token/输出约 248 token（示例单价折算 USD 0.000612）（D02-new-030）

## 场景拆解与工程边界：Wireshark/tcpdump…（D02-new-030）

围绕「Wireshark/tcpdump 抓包与空口分析场景的模板库与版本管理核对表」（记录 D02-new-030），工程对象是 Wireshark/tcpdump 抓包与空口分析，本轮用模板库与版本管理把现象、证据与验收拆成可复跑步骤，种子 4928 示例：帧长 16 B、CRC16=0x8F40、RSSI -73 dBm、退避 8 s、输入约 1048 token/输出约 248 token（示例单价折算 USD 0.000612）。（记录 S4928-4241/1） 如果 tcpdump 手册页的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S4928-4241/2）

把以下内容写入 D02-new-030 的复现记录：模板库按任务类型（配网/抓包/OTA/代码审查）组织，每个模板带版本号、适用 SDK/模型版本与更新日期。（D02-new-030）（S4928-4241）。复核清单第 D02-new-030 项：模板变更与回归样例一起提交审查，旧版本保留可回滚。（D02-new-030）（编号 S4928-4241）。把以下内容写入 D02-new-030 的复现记录：模板使用率与失败率纳入评估，低效模板定期淘汰。（D02-new-030）（S4928-4241）。

结合模板库与版本管理，tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D02-new-030）；若与预期不符，按 S4928-4241 回到原始证据定位（D02-new-030）。另一条可核验信息：802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication（补充：见「Wireshark/tcpdump 抓包与空口分析场景的模板库与版本管理核对表」）。（D02-new-030）；它决定 Wireshark/tcpdump 抓包与空口分析的排错顺序与回退点（D02-new-030 / S4928-4241）（补充：见「Wireshark/tcpdump 抓包与空口分析场景的模板库与版本管理核对表」）。本页 S4928-4241 复算样例：0x8F40（CRC16）、16 B 载荷、-73 dBm、8 s、1048/248 token、USD 0.000612，记录于 D02-new-030。

团队复用时把本页的检查清单和模板放入 Wireshark/tcpdump 抓包与空口分析的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「Wireshark/tcpdump 抓包与空口分析场景的模板库与版本管理核对表」）。（记录 S4928-4241/3） 验收以「把验证有效的提示词/检查表沉淀为模板并编号。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「Wireshark/tcpdump 抓包与空口分析场景的模板库与版本管理核对表」）。（记录 S4928-4241/4）

对 D02-new-030 而言，种子 4928 示例：帧长 16 B、CRC16=0x8F40、RSSI -73 dBm、退避 8 s、输入约 1048 token/输出约 248 token（示例单价折算 USD 0.000612）（D02-new-030），这是后续判定与回归的依据（S4928-4241）。在 Wireshark/tcpdump 抓包与空口分析任务里，802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13 PINGRESP/14 DISCONNECT；TLS ContentType 22 Handshake/23 Application Data，随后用 D02-new-030/S4928-4241 的记录对照预期。现场记录要点：tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐；填写时附上 D02-new-030 与编号 S4928-4241。编号 S4928-4241（D02-new-030）的算例条件：CRC16=0x8F40，帧长 16 B，信号 -73 dBm，重试退避 8 s，预算 1048+248 token（USD 0.000612）。

「Wireshark/tcpdump 抓包与空口分析场景的模板库与版本管理核对表」（D02-new-030）不假设读者记住手册细节，先把 Wireshark/tcpdump 抓包与空口分析的寄存器/协议字段与模板库与版本管理的观测点放到同一证据目录。（记录 S4928-4241/5） 示例值核对行（D02-new-030 / S4928-4241）：16 B、CRC16=0x8F40、-73 dBm、退避 8 s、token 1048/248、费用 USD 0.000612。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「Wireshark/tcpdump 抓包与空口分析场景的模板库与版本管理核对表」）。（记录 S4928-4241/6）

围绕 D02-new-030，典型故障现象：802.11 管理帧缺失（未开 monitor）；该条对应记录编号 S4928-4241。面向 Wireshark/tcpdump 抓包与空口分析，日志样例：tcpdump: verbose output suppressed, use -v or -vv for full protocol decode；若偏差超阈值，按 D02-new-030 的步骤回退（S4928-4241）。在 D02-new-030 的证据表中补一行：日志样例：tshark: 1234 packets captured（编号 S4928-4241）。

## 关键结论与口径（8 条）（D02-new-030）

1. **范围与完成定义。** 处理「Wireshark/tcpdump 抓包与空口分析场景的模板库与版本管理核对表」时先固定完成定义：以 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 复跑并满足「把验证有效的提示词/检查表沉淀为模板并编号。」，改动范围限定在 Wireshark/tcpdump 抓包与空口分析，不顺手修改无关模块。记录 D02-new-030：对象 Wireshark/tcpdump 抓包与空口分析，方法模板库与版本管理，验收命令 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 tcpdump 手册页，噪声日志先裁剪并保留行号。本页输入标识 template-lib-packet-capture，来源锚点 tcpdump 手册页，算例/预算种子 4928 示例：帧长 16 B、CRC16=0x8F40、RSSI -73 dBm、退避 8 s、输入约 1048 token/输出约 248 token（示例单价折算 USD 0.000612）。
3. **事实参数与口径。** 引用官方来源 tcpdump 手册页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D02-new-030：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D02-new-030：先执行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D02-new-030）：把验证有效的提示词/检查表沉淀为模板并编号。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D02-new-030）：模板复制后长期不更新，引用过期 SDK/价格；模板里硬编码了个人 token；次级风险未切换到 monitor mode 或信道不匹配。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 4928 示例：帧长 16 B、CRC16=0x8F40、RSSI -73 dBm、退避 8 s、输入约 1048 token/输出约 248 token（示例单价折算 USD 0.000612） 记录。边界记录（D02-new-030）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D02-new-030）：下次重跑 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D02-new-030）

以下命令按 Wireshark/tcpdump 抓包与空口分析与模板库与版本管理的路径改写后执行，输出与版本需保存到证据目录（记录 D02-new-030）。

```bash
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
sudo tcpdump -i wlan0 -nn -s0 -w wifi.pcap
sudo tcpdump -i any -nn -s0 -C 32 -W 8 -w mqtt-%Y%m%d.pcap 'tcp port 8883'
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 4928 示例：帧长 16 B、CRC16=0x8F40、RSSI -73 dBm、退避 8 s、输入约 1048 token/输出约 248 token（示例单价折算 USD 0.000612）
sha256sum evidence_D02-new-030.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-new-030）

```yaml
task_id: D02-new-030
objective: "Wireshark/tcpdump 抓包与空口分析场景的模板库与版本管理核对表"
domain: "packet-capture"
method: "模板库与版本管理"
params: "snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "抓包文件可被 tshark 解析且无丢包提示"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 风险与证据矩阵（D02-new-030）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Wireshark/tcpdump…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「Wireshark/tcpdump…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「Wireshark/tcpdump…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「Wireshark/tcpdump…」核对：把验证有效的提示词/检查表沉淀为模板并编号。| 是否满足「把验证有效的提示词/检查表沉淀为模板并编号。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D02-new-030） |
| 检查维度 5 | 「Wireshark/tcpdump…」核对：抽取变量替换标记并写清必填项。| 是否满足「抽取变量替换标记并写清必填项。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D02-new-030） |

## 预算与权限边界表（D02-new-030）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1048 token / 输出约 248 token | 按示例单价折算 USD 0.000612；种子 4928 示例：帧长 16 B、CRC16=0x8F40、RSSI -73 dBm、退避 8 s、输入约 1048 token/输出约 248 token（示例单价折算 USD 0.000612） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -73 dBm，帧长 16 B，CRC16=0x8F40 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-new-030 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D02-new-030）

- **误区 1：** 把「模板复制后长期不更新，引用过期 SDK/价格；模板里硬编码了个人 token」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-new-030）。纠正：未切换到 monitor mode 或信道不匹配（记录 D02-new-030）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D02-new-030）。纠正：过滤表达式把关键握手过滤掉（记录 D02-new-030）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未切换到 monitor mode 或信道不匹配，必须保留失败输出与 diff（D02-new-030）。纠正：snaplen 截断导致应用层字段缺失（记录 D02-new-030）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4928 示例：帧长 16 B、CRC16=0x8F40、RSSI -73 dBm、退避 8 s、输入约 1048 token/输出约 248 token（示例单价折算 USD 0.000612） 仅作口径说明，上板需仪器与环境记录（D02-new-030）。纠正：模板复制后长期不更新，引用过期 SDK/价格；模板里硬编码了个人 token（记录 D02-new-030）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-new-030）。纠正：未切换到 monitor mode 或信道不匹配（记录 D02-new-030）。

## 验收检查清单（D02-new-030）

- [ ] 把验证有效的提示词/检查表沉淀为模板并编号。（D02-new-030）
- [ ] 抽取变量替换标记并写清必填项。（D02-new-030）
- [ ] 配 2 个正例与 1 个反例作为模板测试。（D02-new-030）
- [ ] 登记版本、适用范围与复查日期，纳入评审。（D02-new-030）
- [ ] 任务书含验收命令与禁止项（D02-new-030）
- [ ] 上下文先给路径/时间窗再看全文（D02-new-030）
- [ ] 已保存 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的原始输出、退出码与版本/日期（2026-12-16…（D02-new-030）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D02-new-030）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-new-030）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-new-030）

## 参考与互链（D02-new-030）

- 同模块关联：[r05-025-injection-isolation-packet-capture.md](r05-025-injection-isolation-packet-capture.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与口径核对（D02-new-030）

以下来源用于「Wireshark/tcpdump 抓包与空口分析场景的模板库与…」 口径核对（记录 D02-new-030），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-030）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-030）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-030）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-030）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-030）

---

**上一篇**：[模板库与版本管理——面向LwIP/TCP的上下文与提示设计](./r05-029-template-lib-lwip-tcp.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[任务书五件套：Wi-Fi STA/AP 配网与断连场景的可验收写法——审计证据、合规与许可](./r05-deepen-001-task-brief-wifi-provision-audit-license.md)
