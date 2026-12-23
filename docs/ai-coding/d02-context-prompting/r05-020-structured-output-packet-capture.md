---
title: "围绕Wireshark/tcpdump 抓包与空口分析的结构化输出 Schema指南"
description: "结构化输出 Schema在 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志…（核验日期 2026-12-16）。"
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

# 围绕Wireshark/tcpdump 抓包与空口分析的结构化输出 Schema指南

「围绕Wireshark/tcpdump 抓包与空口分析的结构化输出 Schema指南」不假设读者已记住手册细节，因此把对象「Wireshark/tcpdump 抓包与空口分析」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-new-020）。本页按结构化输出 Schema 组织：验收命令为 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，通过标准为「定义最少字段的 schema 与枚举（补充：见「围绕Wireshark/tcpdump 抓包与空口分析的结构化输出 Schema指南」）。」，核验日期 2026-12-16；算例口径种子 3958 示例：帧长 126 B、CRC16=0x7696、RSSI -93 dBm、退避 8 s、输入约 1478 token/输出约 238 token（示例单价折算 USD 0.000729）。

## 工程锚点表：围绕Wireshark/tcpdump…（D02-new-020）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Wireshark/tcpdump 抓包与空口分析 · 记录 D02-new-020 |
| 主题焦点 | 结构化输出 Schema在 Wireshark/tcpdump 抓包与空口分析（Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer /… · 记录 D02-new-020 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D02-new-020 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D02-new-020 |
| 主验证命令 | `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` · 记录 D02-new-020 |
| 验收指标 | 定义最少字段的 schema 与枚举。· 记录 D02-new-020 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D02-new-020 |

## 寄存器与命令速查：围绕Wireshark/tcpdump…（D02-new-020）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D02-new-020） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3958 示例：帧长 126 B、CRC16=0x7696、RSSI -93 dBm、退避 8 s、输入约 1478 token/输出约 238 token（示例单价折算 USD 0.000729） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-new-020 的版本、链接与复查周期 |

## 具体事实（10 项）（D02-new-020）

- **事实 1：** 优先用 JSON Schema（type/properties/required/additionalProperties:false）或严格表格模板约束输出。（D02-new-020）
- **事实 2：** JSON 必须可被 json.loads 解析（RFC 8259），不要输出注释、尾随逗号或 Markdown 代码围栏夹带解释。（D02-new-020）
- **事实 3：** 枚举值用固定集合（如 PASS/FAIL/NEED_INFO），数字字段声明单位与范围（如 rssi_dbm: -127..0）。（D02-new-020）
- **事实 4：** 要求模型在字段中给出证据引用（文件:行号、命令输出、手册章节），无证据时填 NEED_INFO 而非猜测。（D02-new-020）
- **事实 5：** 解析失败时把校验错误信息回传模型修复，最多重试 2 次，仍失败则人工介入。（D02-new-020）
- **事实 6：** tcpdump 使用 -i 指定接口、-nn 禁止解析、-s0 抓完整包、-w 写 pcap、-C 32 -W 8 做约 32 MB×8 的滚动文件。（D02-new-020）
- **事实 7：** Linux 上抓 802.11 管理帧需先将网卡设为 monitor mode（iw dev wlan0 set type monitor）并固定信道（iw dev wlan0 set channel 6 HT20）。（D02-new-020）
- **事实 8：** 802.11 管理帧子类型：0x08 Beacon、0x04 Probe Request、0x05 Probe Response、0x0B Authentication、0x00 Association Request、0x01 Association Response、0x0C Deauthentication。（D02-new-020）
- **事实 9：** Wireshark 显示过滤器示例：wlan.fc.type_subtype == 0x08、eapol、tcp.analysis.retransmission、tcp.analysis.zero_window、mqtt.msgtype == 3。（D02-new-020）
- **事实 10：** 种子 3958 示例：帧长 126 B、CRC16=0x7696、RSSI -93 dBm、退避 8 s、输入约 1478 token/输出约 238 token（示例单价折算 USD 0.000729）（D02-new-020）

## 场景拆解与适用边界：围绕Wireshark/tcpdump…（D02-new-020）

对「围绕Wireshark/tcpdump 抓包与空口分析的结构化输出 Schema指南」而言（D02-new-020），最省时间的顺序是先核对 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…，再按结构化输出 Schema 执行并保留 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的原始输出。（记录 S3958-6465/1） 团队复用时把本页的检查清单和模板放入 Wireshark/tcpdump 抓包与空口分析的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S3958-6465/2）

具体到 D02-new-020：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式。检查 D02-new-020 时不要漏掉：抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s；把它对应到编号 S3958-6465 的命令输出。在 D02-new-020 的证据表中补一行：典型故障现象：抓不到目标流量（接口/过滤/加密）（编号 S3958-6465）。

把上述事实落到 Wireshark/tcpdump 抓包与空口分析场景：典型故障现象：802.11 管理帧缺失（未开 monitor），最终以 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 输出复核（D02-new-020 / S3958-6465）（补充：见「围绕Wireshark/tcpdump 抓包与空口分析的结构化输出 Schema指南」）。在 Wireshark/tcpdump 抓包与空口分析任务里，日志样例：tcpdump: verbose output suppressed, use -v or -vv for full protocol decode，随后用 D02-new-020/S3958-6465 的记录对照预期。记录 D02-new-020/S3958-6465 的示例参数：126 B 帧、0x7696 校验、-93 dBm、8 s 退避、1478/238 token（USD 0.000729）。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「围绕Wireshark/tcpdump 抓包与空口分析的结构化输出 Schema指南」）。（记录 S3958-6465/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D02-new-020 记录不得只留结论。（记录 S3958-6465/4）

现场记录要点：日志样例：tshark: 1234 packets captured；填写时附上 D02-new-020 与编号 S3958-6465。结合 Wireshark/tcpdump 抓包与空口分析的现场条件，未切换到 monitor mode 或信道不匹配；在 D02-new-020 中以 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 复验并登记 S3958-6465。对 D02-new-020 而言，snaplen 截断导致应用层字段缺失，这是后续判定与回归的依据（S3958-6465）。对 D02-new-020 的预算口径（S3958-6465）：输入 1478 token、输出 238 token、折算 USD 0.000729；伴随 0x7696/126 B/-93 dBm/8 s 的复算参数。

阅读「围绕Wireshark/tcpdump 抓包与空口分析的结构化输出 Schema指南」（D02-new-020）前先确认 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…，再按结构化输出 Schema 收集证据并运行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`。（记录 S3958-6465/5） 本页 D02-new-020 的种子算例（S3958-6465）：帧长 126 B、CRC16=0x7696、RSSI -93 dBm、退避 8 s、输入约 1478 token/输出约 238 token（USD 0.000729）。验收以「定义最少字段的 schema 与枚举。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「围绕Wireshark/tcpdump 抓包与空口分析的结构化输出 Schema指南」）。（记录 S3958-6465/6）

在 D02-new-020 的证据表中补一行：给 1 个通过示例和 1 个校验失败示例（编号 S3958-6465）。结合 Wireshark/tcpdump 抓包与空口分析的现场条件，记录解析失败率并按错误类型迭代 schema；在 D02-new-020 中以 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 复验并登记 S3958-6465。围绕 D02-new-020，JSON 必须可被 json.loads 解析（RFC 8259），不要输出注释、尾随逗号或 Markdown 代码围栏夹带解释。（D02-new-020）；该条对应记录编号 S3958-6465。

## 操作要点（8 条）（D02-new-020）

1. **范围与完成定义。** 「围绕Wireshark/tcpdump 抓包与空口分析的结构化输出 Schema指南」的第一约束是边界：对象 Wireshark/tcpdump 抓包与空口分析，方法结构化输出 Schema，禁止把示例值当实测，任何范围外优化另立任务。记录 D02-new-020：对象 Wireshark/tcpdump 抓包与空口分析，方法结构化输出 Schema，验收命令 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 tcpdump 手册页，噪声日志先裁剪并保留行号。本页输入标识 structured-output-packet-capture，来源锚点 tcpdump 手册页，算例/预算种子 3958 示例：帧长 126 B、CRC16=0x7696、RSSI -93 dBm、退避 8 s、输入约 1478 token/输出约 238 token（示例单价折算 USD 0.000729）。
3. **事实参数与口径。** 参数与寄存器以 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8… 为准，写清单位、位宽与条件（如 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…）；涉及写 1 清除/只读位需回读确认。核验口径 D02-new-020：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D02-new-020：先执行 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D02-new-020）：定义最少字段的 schema 与枚举。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D02-new-020）：schema 过于复杂或字段含义模糊；未校验直接信任模型输出写入配置；次级风险未切换到 monitor mode 或信道不匹配。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D02-new-020）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D02-new-020）：下次重跑 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D02-new-020）

以下命令按 Wireshark/tcpdump 抓包与空口分析与结构化输出 Schema 的路径改写后执行，输出与版本需保存到证据目录（记录 D02-new-020）（补充：见「围绕Wireshark/tcpdump 抓包与空口分析的结构化输出 Schema指南」）。

```bash
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
sudo tcpdump -i wlan0 -nn -s0 -w wifi.pcap
sudo tcpdump -i any -nn -s0 -C 32 -W 8 -w mqtt-%Y%m%d.pcap 'tcp port 8883'
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 3958 示例：帧长 126 B、CRC16=0x7696、RSSI -93 dBm、退避 8 s、输入约 1478 token/输出约 238 token（示例单价折算 USD 0.000729）
sha256sum evidence_D02-new-020.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-new-020）

```yaml
task_id: D02-new-020
objective: "围绕Wireshark/tcpdump 抓包与空口分析的结构化输出 Schema指南"
domain: "packet-capture"
method: "结构化输出 Schema"
params: "snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "抓包文件可被 tshark 解析且无丢包提示"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 检查维度对照（D02-new-020）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「围绕Wireshark/tcpdump…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「围绕Wireshark/tcpdump…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「围绕Wireshark/tcpdump…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「围绕Wireshark/tcpdump…」核对：定义最少字段的 schema 与枚举。| 是否满足「定义最少字段的 schema 与枚举。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D02-new-020） |
| 检查维度 5 | 「围绕Wireshark/tcpdump…」核对：给 1 个通过示例和 1 个校验失败示例。| 是否满足「给 1 个通过示例和 1 个校验失败示例。」 | 命令 `sudo ip link set wlan0 down && sudo iw dev… | 通过 / 需复核（D02-new-020） |

## 预算、重试与时间口径（D02-new-020）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1478 token / 输出约 238 token | 按示例单价折算 USD 0.000729；种子 3958 示例：帧长 126 B、CRC16=0x7696、RSSI -93 dBm、退避 8 s、输入约 1478 token/输出约 238 token（示例单价折算 USD 0.000729） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -93 dBm，帧长 126 B，CRC16=0x7696 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-new-020 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D02-new-020）

- **误区 1：** 把「schema 过于复杂或字段含义模糊；未校验直接信任模型输出写入配置」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-new-020）。纠正：未切换到 monitor mode 或信道不匹配（记录 D02-new-020）。
- **误区 2：** 未核对版本与来源就引用参数：tcpdump 手册页的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D02-new-020）。纠正：过滤表达式把关键握手过滤掉（记录 D02-new-020）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未切换到 monitor mode 或信道不匹配，必须保留失败输出与 diff（D02-new-020）。纠正：snaplen 截断导致应用层字段缺失（记录 D02-new-020）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3958 示例：帧长 126 B、CRC16=0x7696、RSSI -93 dBm、退避 8 s、输入约 1478 token/输出约 238 token（示例单价折算 USD 0.000729） 仅作口径说明，上板需仪器与环境记录（D02-new-020）。纠正：schema 过于复杂或字段含义模糊；未校验直接信任模型输出写入配置（记录 D02-new-020）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-new-020）。纠正：未切换到 monitor mode 或信道不匹配（记录 D02-new-020）。

## 核对清单（D02-new-020）

- [ ] 定义最少字段的 schema 与枚举。（D02-new-020）
- [ ] 给 1 个通过示例和 1 个校验失败示例。（D02-new-020）
- [ ] 用 json.loads/ajv 校验输出并检查必填与范围。（D02-new-020）
- [ ] 记录解析失败率并按错误类型迭代 schema。（D02-new-020）
- [ ] 任务书含验收命令与禁止项（D02-new-020）
- [ ] 上下文先给路径/时间窗再看全文（D02-new-020）
- [ ] 已保存 `sudo ip link set wlan0 down && sudo iw dev wlan0 set type moni…` 的原始输出、退出码与版本/日期（2026-12-16…（D02-new-020）
- [ ] 已核对 tcpdump 手册页的适用版本/章节并标注来源（D02-new-020）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-new-020）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-new-020）

## 相关页面（D02-new-020）

- 配套深化页：[r05-deepen-020-structured-output-packet-capture-egress-offline.md](r05-deepen-020-structured-output-packet-capture-egress-offline.md)
- 同模块关联：[r05-025-injection-isolation-packet-capture.md](r05-025-injection-isolation-packet-capture.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与核验日期（D02-new-020）

以下来源用于「围绕Wireshark/tcpdump 抓包与空口分析的结构化输…」 口径核对（记录 D02-new-020），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-020）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-020）
- RFC 9112 HTTP/1.1：[https://www.rfc-editor.org/rfc/rfc9112.html](https://www.rfc-editor.org/rfc/rfc9112.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-020）
- ESP-IDF ESP32-S3 Wi-Fi 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_wifi.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-020）
- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-020）

---

**上一篇**：[结构化输出 Schema：LwIP/TCP 协议栈与 Socket 排错场景的可验收写法](./r05-019-structured-output-lwip-tcp.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[注入隔离与权限约束模板：Wi-Fi STA/AP 配网与断连调试任务单](./r05-021-injection-isolation-wifi-provision.md)
