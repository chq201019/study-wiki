---
title: "Cursor 版本升级回归核对表：版本、命令与数据边界"
description: "核验 Cursor 在版本升级回归上的事实与边界，并映射到 Wireshark/tcpdump 抓包与空口分析调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "packet-capture", "topic/network", "topic/capture"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Cursor 文档 · https://docs.cursor.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Cursor 定价 · https://cursor.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wireshark 显示过滤器参考 · https://www.wireshark.org/docs/dfref/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Cursor 版本升级回归核对表：版本、命令与数据边界

「Cursor 版本升级回归核对表：版本、命令与数据边界」不假设读者已记住手册细节，因此把对象「Cursor（Wireshark/tcpdump 抓包与空口分析场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-new-007）。本页按版本升级回归组织：验收命令为 `Ctrl+K 内联编辑`，通过标准为「核验 Cursor 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 1688 示例：帧长 16 B、CRC16=0x6718、RSSI -78 dBm、退避 8 s、输入约 608 token/输出约 368 token（示例单价折算 USD 0.000624）。

## 工程锚点表：Cursor 版本升级回归核对表：版本…（D01-new-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Cursor（Wireshark/tcpdump 抓包与空口分析场景） · 记录 D01-new-007 |
| 主题焦点 | 核验 Cursor 在版本升级回归上的事实与边界，并映射到 Wireshark/tcpdump 抓包与空口分析调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16） · 记录 D01-new-007 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D01-new-007 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D01-new-007 |
| 主验证命令 | `Ctrl+K 内联编辑` · 记录 D01-new-007 |
| 验收指标 | 核验 Cursor 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-new-007 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D01-new-007 |

## 关键字段与命令速查表：Cursor 版本升级回归核对表：版本…（D01-new-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D01-new-007） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1688 示例：帧长 16 B、CRC16=0x6718、RSSI -78 dBm、退避 8 s、输入约 608 token/输出约 368 token（示例单价折算 USD 0.000624） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-new-007 的版本、链接与复查周期 |

## 具体事实（10 项）（D01-new-007）

- **事实 1：** 工具身份：Cursor 属于AI 编辑器（VS Code 分支），厂商 Cursor / Anysphere，适用版本 2026-12 当前稳定版（D01-new-007）
- **事实 2：** 计费事实：Hobby 免费；Pro 约 20 美元/月、Pro+ 约 60 美元/月、Ultra 约 200 美元/月，Business 约 40 美元/用户/月，按席位与用量额度计费，以官网为准。（D01-new-007）
- **事实 3：** 许可事实：编辑器客户端为专有商业软件；基于 VS Code 开源生态并遵守其许可证与扩展市场条款。（D01-new-007）
- **事实 4：** 数据条款：Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制，具体以隐私政策与设置页为准。（D01-new-007）
- **事实 5：** 上下文限制：上下文来自代码库索引、打开文件、@ 引用与 Rules；Agent 对话上下文受模型窗口限制，长任务触发自动摘要。（D01-new-007）
- **事实 6：** 平台与模型：macOS、Linux、Windows；内置模型含 OpenAI、Anthropic、Google 等系列及自定义 API key；支持 CLI（cursor-agent）与后台…（D01-new-007）
- **事实 7：** 命令示例：`Ctrl+K 内联编辑；Ctrl+L 打开 Chat；Ctrl+I 打开 Composer/Agent；Cursor CLI 用 cursor-agent "任务" 或…`（D01-new-007）
- **事实 8：** 权限与沙箱：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持 .cursorignore 与 Rules 限制范围。（D01-new-007）
- **事实 9：** 补充能力与网络调试映射：Rules 分 Project Rules（.cursor/rules/*.mdc）、User Rules 与 Team Rules；支持 MCP、预算上限与团队用量看板。；本页角度版本升级回归，场景 Wireshark/tcpdump 抓包与空口分析（D01-new-007）
- **事实 10：** 官方来源：Cursor 文档 https://docs.cursor.com/；核验日期 2026-12-16（D01-new-007）

## 场景说明与限制条件：Cursor 版本升级回归核对表：版本…（D01-new-007）

阅读「Cursor 版本升级回归核对表：版本、命令与数据边界」（D01-new-007）前先确认 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…，再按版本升级回归收集证据并运行 `Ctrl+K 内联编辑`。（记录 S1688-4217/1） 事实依据来自 Cursor 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…。（记录 S1688-4217/2）

将典型故障现象：抓不到目标流量（接口/过滤/加密） 列为 D01-new-007 的必填证据（编号 S1688-4217）。记录 D01-new-007 的关键前提：典型故障现象：pcap 丢包（ring buffer 不足）；对应 S1688-4217 的证据文件。在 D01-new-007 的核查（编号 S1688-4217）中，日志样例：listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header)。

把上述事实落到 Wireshark/tcpdump 抓包与空口分析场景：日志样例：tshark: 1234 packets captured，最终以 `Ctrl+K 内联编辑` 输出复核（D01-new-007 / S1688-4217）。执行版本升级回归时注意：Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制…；最终由 D01-new-007 的清单核验（S1688-4217）。对 D01-new-007 的预算口径（S1688-4217）：输入 608 token、输出 368 token、折算 USD 0.000624；伴随 0x6718/16 B/-78 dBm/8 s 的复算参数。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「Cursor 版本升级回归核对表：版本、命令与数据边界」）。（记录 S1688-4217/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D01-new-007 记录不得只留结论。（记录 S1688-4217/4）

将把工具默认权限当最小授权，未审查外发与记录列为 D01-new-007 的必填证据（编号 S1688-4217）。面向 Wireshark/tcpdump 抓包与空口分析，规则文件/配置与当前版本字段一致；若偏差超阈值，按 D01-new-007 的步骤回退（S1688-4217）。复核 D01-new-007 时逐字确认：抓包/日志输出脱敏且不含 token 或密码（S1688-4217）。本页 S1688-4217 复算样例：0x6718（CRC16）、16 B 载荷、-78 dBm、8 s、608/368 token、USD 0.000624，记录于 D01-new-007。

页面 D01-new-007 以 Cursor（Wireshark/tcpdump 抓包与空口分析场景） 为中心，不做范围外改动；主线版本升级回归，种子 1688 示例：帧长 16 B、CRC16=0x6718、RSSI -78 dBm、退避 8 s、输入约 608 token/输出约 368 token（示例单价折算 USD 0.000624）。（记录 S1688-4217/5） 示例值核对行（D01-new-007 / S1688-4217）：16 B、CRC16=0x6718、-78 dBm、退避 8 s、token 608/368、费用 USD 0.000624。完成后把本页 D01-new-007 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S1688-4217/6）

复核清单第 D01-new-007 项：按最小权限配置规则/沙箱并测试越界（编号 S1688-4217）。针对版本升级回归的落地：工具身份：Cursor 属于AI 编辑器（VS Code 分支），厂商 Cursor / Anysphere，适用版本 2026-12 当前稳定版（D01-new-007）；把 D01-new-007 的判定结果写入 S1688-4217。将许可事实：编辑器客户端为专有商业软件；基于 VS Code 开源生态并遵守其许可证与扩展市场条款。（D01-new-007） 列为 D01-new-007 的必填证据（编号 S1688-4217）。

## 关键结论与口径（8 条）（D01-new-007）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `Ctrl+K 内联编辑` 的退出码/摘要，再决定是否修改配置或代码。记录 D01-new-007：对象 Cursor（Wireshark/tcpdump 抓包与空口分析场景），方法版本升级回归，验收命令 `Ctrl+K 内联编辑`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Cursor 文档，噪声日志先裁剪并保留行号。本页输入标识 tool-07-upgrade-regression，来源锚点 Cursor 文档，算例/预算种子 1688 示例：帧长 16 B、CRC16=0x6718、RSSI -78 dBm、退避 8 s、输入约 608 token/输出约 368 token（示例单价折算 USD 0.000624）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 1688 示例：帧长 16 B、CRC16=0x6718、RSSI -78 dBm、退避 8 s、输入约 608 token/输出约 368 token（示例单价折算 USD 0.000624） 仅用于说明计算口径。核验口径 D01-new-007：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `Ctrl+K 内联编辑` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D01-new-007：先执行 `Ctrl+K 内联编辑` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 Cursor 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `Ctrl+K 内联编辑` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D01-new-007）：核验 Cursor 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持 .cursorignore…；次级风险：Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制…。两者都应写成反例/失败注入并加入回归集。反例记录（D01-new-007）：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持 .cursorignore…；次级风险 Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制…。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D01-new-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D01-new-007）：下次重跑 `Ctrl+K 内联编辑`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D01-new-007）

以下命令按 Wireshark/tcpdump 抓包与空口分析与版本升级回归的路径改写后执行，输出与版本需保存到证据目录（记录 D01-new-007）（补充：见「Cursor 版本升级回归核对表：版本、命令与数据边界」）。

```bash
Ctrl+K 内联编辑
Ctrl+L 打开 Chat
Ctrl+I 打开 Composer/Agent
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
sudo tcpdump -i wlan0 -nn -s0 -w wifi.pcap
# 证据保存与校验：种子 1688 示例：帧长 16 B、CRC16=0x6718、RSSI -78 dBm、退避 8 s、输入约 608 token/输出约 368 token（示例单价折算 USD 0.000624）
sha256sum evidence_D01-new-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-new-007）

```json
{
  "tool": "Cursor",
  "version": "2026-12 当前稳定版",
  "aspect": "版本升级回归",
  "price_reviewed_at": "2026-12-16",
  "permission": "Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持 .cursorignore 与 Rules 限制范围。",
  "data_terms": "Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制，具体以隐私政策与设置页为准。",
  "limit": "上下文来自代码库索引、打开文件、@ 引用与 Rules；Agent 对话上下文受模型窗口限制，长任务触发自动摘要。"
}
```

## 记录与判定表（D01-new-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Cursor 版本升级回归核对表：版本…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「Cursor 版本升级回归核对表：版本…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「Cursor 版本升级回归核对表：版本…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「Cursor 版本升级回归核对表：版本…」核对：核验 Cursor 官方价格/版本/许可/数据条款… | 是否满足「核验 Cursor 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `Ctrl+K 内联编辑` 输出/日志 | 通过 / 需复核（D01-new-007） |
| 检查维度 5 | 「Cursor 版本升级回归核对表：版本…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `Ctrl+K 内联编辑` 输出/日志 | 通过 / 需复核（D01-new-007） |

## 预算与权限边界表（D01-new-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 608 token / 输出约 368 token | 按示例单价折算 USD 0.000624；种子 1688 示例：帧长 16 B、CRC16=0x6718、RSSI -78 dBm、退避 8 s、输入约 608 token/输出约 368 token（示例单价折算 USD 0.000624） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -78 dBm，帧长 16 B，CRC16=0x6718 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-new-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D01-new-007）

- **误区 1：** 把「Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-new-007）。纠正：Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制…（记录 D01-new-007）。
- **误区 2：** 未核对版本与来源就引用参数：Cursor 文档的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D01-new-007）。纠正：未切换到 monitor mode 或信道不匹配（记录 D01-new-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队…，必须保留失败输出与 diff（D01-new-007）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-new-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1688 示例：帧长 16 B、CRC16=0x6718、RSSI -78 dBm、退避 8 s、输入约 608 token/输出约 368 token（示例单价折算 USD 0.000624） 仅作口径说明，上板需仪器与环境记录（D01-new-007）。纠正：Agent 默认对命令与文件修改请求批准，可配置自动运行白名单/黑名单与受保护文件；支持 .cursorignore 与…（记录 D01-new-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-new-007）。纠正：Privacy Mode 开启时承诺代码不用于训练并短期留存后删除；团队/企业版有零数据保留与审计控制…（记录 D01-new-007）。

## 交付前自查（D01-new-007）

- [ ] 核验 Cursor 官方价格/版本/许可/数据条款（2026-12-16）（D01-new-007）
- [ ] 规则文件/配置与当前版本字段一致（D01-new-007）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-new-007）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-new-007）
- [ ] 命令可复制复跑并记录退出码（D01-new-007）
- [ ] 团队席位/预算/退出迁移有记录（D01-new-007）
- [ ] 已保存 `Ctrl+K 内联编辑` 的原始输出、退出码与版本/日期（2026-12-16）（D01-new-007）
- [ ] 已核对 Cursor 文档的适用版本/章节并标注来源（D01-new-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-new-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-new-007）

## 相关页面（D01-new-007）

- 配套深化页：[r05-deepen-007-tool-07-upgrade-regression-weaknet-stress.md](r05-deepen-007-tool-07-upgrade-regression-weaknet-stress.md)
- 同模块关联：[r05-021-tool-21-failure-postmortem.md](r05-021-tool-21-failure-postmortem.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与核验日期（D01-new-007）

以下来源用于「Cursor 版本升级回归核对表：版本、命令与数据边界」 口径核对（记录 D01-new-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Cursor 文档：[https://docs.cursor.com/](https://docs.cursor.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-007）
- Cursor 定价：[https://cursor.com/pricing](https://cursor.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-007）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-007）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-007）

---

**上一篇**：[GitHub Copilot CLI 事实卡：审计证据、合规与许可的价格、许可、权限与限制](./r05-006-tool-06-audit-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Windsurf 事实卡：跨工具同任务对照（网络/协议调试边界）](./r05-008-tool-08-cross-tool.md)
