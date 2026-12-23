---
title: "Devin 在 Wi-Fi/BLE/MQTT 项目中的版本升级回归要点"
description: "核验 Devin 在版本升级回归上的事实与边界，并映射到 Wireshark/tcpdump 抓包与空口分析调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "packet-capture", "topic/network", "topic/capture"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Devin 文档 · https://docs.devin.ai/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Devin 定价 · https://devin.ai/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Wireshark 显示过滤器参考 · https://www.wireshark.org/docs/dfref/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Devin 在 Wi-Fi/BLE/MQTT 项目中的版本升级回归要点

「Devin 在 Wi-Fi/BLE/MQTT 项目中的版本升级回归要点」不假设读者已记住手册细节，因此把对象「Devin（Wireshark/tcpdump 抓包与空口分析场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-new-019）。本页按版本升级回归组织：验收命令为 `在 Web 会话中 @Devin 分配任务`，通过标准为「核验 Devin 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 2852 示例：帧长 100 B、CRC16=0xB7E4、RSSI -87 dBm、退避 4 s、输入约 372 token/输出约 572 token（示例单价折算 USD 0.000798）。

## 对象、参数与验收锚点：Devin 在 Wi-Fi/BLE…（D01-new-019）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Devin（Wireshark/tcpdump 抓包与空口分析场景） · 记录 D01-new-019 |
| 主题焦点 | 核验 Devin 在版本升级回归上的事实与边界，并映射到 Wireshark/tcpdump 抓包与空口分析调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16） · 记录 D01-new-019 |
| 关键参数/锚点 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05… · 记录 D01-new-019 |
| 寄存器/环境/约束 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… · 记录 D01-new-019 |
| 主验证命令 | `在 Web 会话中 @Devin 分配任务` · 记录 D01-new-019 |
| 验收指标 | 核验 Devin 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-new-019 |
| 适用版本/核验日期 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 /…；核验日期：2026-12-16 · 记录 D01-new-019 |

## 协议字段与现象速查：Devin 在 Wi-Fi/BLE/MQTT…（D01-new-019）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | Linux 抓包主机 + monitor mode 网卡（mt76/ath9k/iwlwifi）/ nRF52840 Sniffer / 以太网镜像口 / ESP32 串口日志 | 页面对象抓包分析（D01-new-019） |
| 关键参数与范围 | snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05/0x08/0x0B/0x00/0x01/0x0C；过滤表达式 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 抓包时间戳精度 µs/ns；RTT、重传间隔；Wi-Fi beacon 100 ms、DTIM 1–3；BLE 连接事件 interval；tshark 统计 io,stat 1 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | 抓包网卡支持 monitor mode 与外置天线；USB 串口抓日志；逻辑分析仪抓 SPI/UART；示波器抓电源/使能 | 按板级设计与数据手册检查 |
| 常用命令 | sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up ; sudo iw dev wlan0 set channel 6 HT20 ; sudo tcpdump… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | tcpdump: verbose output suppressed, use -v or -vv for full protocol decode ; listening on wlan0, link-type IEEE802_11_RADIO (802.11 plus radiotap header) ; tshark: 1234… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2852 示例：帧长 100 B、CRC16=0xB7E4、RSSI -87 dBm、退避 4 s、输入约 372 token/输出约 572 token（示例单价折算 USD 0.000798） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | tcpdump；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-new-019 的版本、链接与复查周期 |

## 具体事实（10 项）（D01-new-019）

- **事实 1：** 工具身份：Devin 属于云端自主软件工程师，厂商 Cognition，适用版本 2026-12 当前在线版（D01-new-019）
- **事实 2：** 计费事实：按团队席位与 ACU（Agent Compute Unit）用量计费：Core/Team/Enterprise 档位与单价以官网销售页为准，通常含月付基础费加超额用量。（D01-new-019）
- **事实 3：** 许可事实：专有商业云服务（Cognition 条款）。（D01-new-019）
- **事实 4：** 数据条款：代码在 Devin 云端工作区克隆并执行；数据留存、训练与区域由企业合同和隐私政策约定，私有仓库连接需授权。（D01-new-019）
- **事实 5：** 上下文限制：上下文来自仓库克隆、Slack/Linear/GitHub 集成、知识库与对话；长任务在云端会话中持续运行并自动摘要。（D01-new-019）
- **事实 6：** 平台与模型：Web 应用 + API；连接 GitHub/GitLab、Slack、Linear、Jira；可在 IDE 中查看 Devin 会话与 PR。（D01-new-019）
- **事实 7：** 命令示例：`在 Web 会话中 @Devin 分配任务；集成 Slack 用 @Devin 发起；API 通过 Devin API 创建 session（以文档为准）。`（D01-new-019）
- **事实 8：** 权限与沙箱：云端 VM 沙箱按仓库权限执行；可用 Playbooks 限制操作步骤，企业需配置 secrets 管理与网络策略；产出经 PR 人工审查后合并。（D01-new-019）
- **事实 9：** 补充能力与网络调试映射：支持 Playbooks（可复用流程）、Knowledge、Machine Snapshots 与并行会话；适合边界清晰、可验收的中小任务。；本页角度版本升级回归，场景 Wireshark/tcpdump 抓包与空口分析（D01-new-019）
- **事实 10：** 官方来源：Devin 文档 https://docs.devin.ai/；核验日期 2026-12-16（D01-new-019）

## 场景说明与限制条件：Devin 在 Wi-Fi/BLE…（D01-new-019）

D01-new-019 把「Devin 在 Wi-Fi/BLE/MQTT 项目中的版本升级回归要点」当作可验证工程：对象 Devin（Wireshark/tcpdump 抓包与空口分析场景），方法版本升级回归，预算口径种子 2852 示例：帧长 100 B、CRC16=0xB7E4、RSSI -87 dBm、退避 4 s、输入约 372 token/输出约 572 token（示例单价折算 USD 0.000798）。（记录 S2852-6146/1） 关键参数包括 snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…，寄存器/协议字段涉及 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S2852-6146/2）

具体到 D01-new-019：工具身份：Devin 属于云端自主软件工程师，厂商 Cognition，适用版本 2026-12 当前在线版（D01-new-019）。检查 D01-new-019 时不要漏掉：许可事实：专有商业云服务（Cognition 条款）。（D01-new-019）；把它对应到编号 S2852-6146 的命令输出。在 D01-new-019 的证据表中补一行：上下文限制：上下文来自仓库克隆、Slack/Linear/GitHub 集成、知识库与对话；长任务在云端会话中持续运行并自动摘要。（D01-new-019）（编号 S2852-6146）。

在 Wireshark/tcpdump 抓包与空口分析任务里，平台与模型：Web 应用 + API；连接 GitHub/GitLab、Slack、Linear、Jira；可在 IDE 中查看 Devin 会话与 PR。（D01-new-019），随后用 D01-new-019/S2852-6146 的记录对照预期。在执行记录中补充：权限与沙箱：云端 VM 沙箱按仓库权限执行；可用 Playbooks 限制操作步骤，企业需配置 secrets 管理与网络策略；产出经 PR 人工审查后合并。（D01-new-019），并由 D01-new-019 的验收清单核对（S2852-6146）。记录 D01-new-019/S2852-6146 的示例参数：100 B 帧、0xB7E4 校验、-87 dBm、4 s 退避、372/572 token（USD 0.000798）。

团队复用时把本页的检查清单和模板放入 Wireshark/tcpdump 抓包与空口分析的证据包，并在合并前核对权限、脱敏与成本口径（补充：见「Devin 在 Wi-Fi/BLE/MQTT 项目中的版本升级回归要点」）。（记录 S2852-6146/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S2852-6146/4）

工作底稿里应保留这一条：官方来源：Devin 文档 https://docs.devin.ai/；核验日期 2026-12-16（D01-new-019）（D01-new-019 / S2852-6146）。面向 Wireshark/tcpdump 抓包与空口分析的交叉验证：802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8 SUBSCRIBE/9 SUBACK/12 PINGREQ/13 PINGRESP/14 DISCONNECT；TLS ContentType 22 Handshake/23 Application Data，与 S2852-6146 对应的日志/抓包时间窗一并归档（D01-new-019）。复核 D01-new-019 时逐字确认：tcpdump/tshark + Wireshark GUI + 可调衰减 + 测试 AP/broker + 固定信道固定频点 + NTP 时钟对齐（S2852-6146）。本页 S2852-6146 复算样例：0xB7E4（CRC16）、100 B 载荷、-87 dBm、4 s、372/572 token、USD 0.000798，记录于 D01-new-019。

面向 Wireshark/tcpdump 抓包与空口分析的「Devin 在 Wi-Fi/BLE/MQTT 项目中的版本升级回归要点」（D01-new-019）：先列版本升级回归的输入/输出与判定阈值，再运行 `在 Web 会话中 @Devin 分配任务` 对照结果。（记录 S2852-6146/5） 对 D01-new-019 的预算口径（S2852-6146）：输入 372 token、输出 572 token、折算 USD 0.000798；伴随 0xB7E4/100 B/-87 dBm/4 s 的复算参数。验收以「核验 Devin 官方价格/版本/许可/数据条款（2026-12-16）」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S2852-6146/6）

记录 D01-new-019 的关键前提：典型故障现象：802.11 管理帧缺失（未开 monitor）；对应 S2852-6146 的证据文件。执行版本升级回归时注意：日志样例：tcpdump: verbose output suppressed, use -v or -vv for full protocol decode；最终由 D01-new-019 的清单核验（S2852-6146）。把以下内容写入 D01-new-019 的复现记录：日志样例：tshark: 1234 packets captured（S2852-6146）。

## 落地步骤要点（8 条）（D01-new-019）

1. **范围与完成定义。** 处理「Devin 在 Wi-Fi/BLE/MQTT 项目中的版本升级回归要点」时先固定完成定义：以 `在 Web 会话中 @Devin 分配任务` 复跑并满足「核验 Devin 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 Devin（Wireshark/tcpdump 抓包与空口分析场景），不顺手修改无关模块。记录 D01-new-019：对象 Devin（Wireshark/tcpdump 抓包与空口分析场景），方法版本升级回归，验收命令 `在 Web 会话中 @Devin 分配任务`。
2. **输入证据与上下文。** 把 Devin 文档的适用版本、章节与本地 `在 Web 会话中 @Devin 分配任务` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-19-upgrade-regression，来源锚点 Devin 文档，算例/预算种子 2852 示例：帧长 100 B、CRC16=0xB7E4、RSSI -87 dBm、退避 4 s、输入约 372 token/输出约 572 token（示例单价折算 USD 0.000798）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 2852 示例：帧长 100 B、CRC16=0xB7E4、RSSI -87 dBm、退避 4 s、输入约 372 token/输出约 572 token（示例单价折算 USD 0.000798） 仅用于说明计算口径。核验口径 D01-new-019：snaplen -s0 全包；ring buffer -C 32 -W 8；混杂模式 vs monitor mode；pcap/pcapng；802.11 管理帧 type=0 subtype 0x04/0x05…；寄存器/字段 802.11 Frame Control 字段 type(2 bit)/subtype(4 bit)/ToDS/FromDS/Retry/PwrMgt/MoreData/Protected；MQTT 报文类型 1 CONNECT/3 PUBLISH/8…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `在 Web 会话中 @Devin 分配任务` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D01-new-019：先执行 `在 Web 会话中 @Devin 分配任务` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 Devin 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `在 Web 会话中 @Devin 分配任务` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D01-new-019）：核验 Devin 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D01-new-019）：云端 VM 沙箱按仓库权限执行；可用 Playbooks 限制操作步骤，企业需配置 secrets 管理与网络策略…；次级风险代码在 Devin 云端工作区克隆并执行；数据留存、训练与区域由企业合同和隐私政策约定，私有仓库连接需授权。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D01-new-019）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `在 Web 会话中 @Devin 分配任务` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D01-new-019）：下次重跑 `在 Web 会话中 @Devin 分配任务`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D01-new-019）

以下命令按 Wireshark/tcpdump 抓包与空口分析与版本升级回归的路径改写后执行，输出与版本需保存到证据目录（记录 D01-new-019）（补充：见「Devin 在 Wi-Fi/BLE/MQTT 项目中的版本升级回归要点」）。

```bash
在 Web 会话中 @Devin 分配任务
集成 Slack 用 @Devin 发起
API 通过 Devin API 创建 session（以文档为准）。
sudo ip link set wlan0 down && sudo iw dev wlan0 set type monitor && sudo ip link set wlan0 up
sudo iw dev wlan0 set channel 6 HT20
sudo tcpdump -i wlan0 -nn -s0 -w wifi.pcap
# 证据保存与校验：种子 2852 示例：帧长 100 B、CRC16=0xB7E4、RSSI -87 dBm、退避 4 s、输入约 372 token/输出约 572 token（示例单价折算 USD 0.000798）
sha256sum evidence_D01-new-019.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-new-019）

```json
{
  "tool": "Devin",
  "version": "2026-12 当前在线版",
  "aspect": "版本升级回归",
  "price_reviewed_at": "2026-12-16",
  "permission": "云端 VM 沙箱按仓库权限执行；可用 Playbooks 限制操作步骤，企业需配置 secrets 管理与网络策略；产出经 PR 人工审查后合并。",
  "data_terms": "代码在 Devin 云端工作区克隆并执行；数据留存、训练与区域由企业合同和隐私政策约定，私有仓库连接需授权。",
  "limit": "上下文来自仓库克隆、Slack/Linear/GitHub 集成、知识库与对话；长任务在云端会话中持续运行并自动摘要。"
}
```

## 判定矩阵与证据（D01-new-019）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Devin 在 Wi-Fi/BLE/MQTT…」核对：抓不到包 | 接口选错、过滤表达式有误或流量已加密 | tcpdump -D + 无过滤试抓 | 在目标接口看到至少 1 个期望报文 |
| 检查维度 2 | 「Devin 在 Wi-Fi/BLE/MQTT…」核对：802.11 管理帧缺失 | 网卡未进入 monitor mode 或信道未固定 | iw dev wlan0 info + radiotap 头 | link-type IEEE802_11_RADIO 且信标每 100 ms 一次 |
| 检查维度 3 | 「Devin 在 Wi-Fi/BLE/MQTT…」核对：抓包丢包 | snaplen 截断/内核缓冲小/磁盘慢 | tcpdump -vv 统计 dropped by kernel | dropped=0 且报文长度完整 |
| 检查维度 4 | 「Devin 在 Wi-Fi/BLE/MQTT…」核对：核验 Devin 官方价格/版本/许可/数据条款… | 是否满足「核验 Devin 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `在 Web 会话中 @Devin 分配任务` 输出/日志 | 通过 / 需复核（D01-new-019） |
| 检查维度 5 | 「Devin 在 Wi-Fi/BLE/MQTT…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `在 Web 会话中 @Devin 分配任务` 输出/日志 | 通过 / 需复核（D01-new-019） |

## token/重试预算表（D01-new-019）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 372 token / 输出约 572 token | 按示例单价折算 USD 0.000798；种子 2852 示例：帧长 100 B、CRC16=0xB7E4、RSSI -87 dBm、退避 4 s、输入约 372 token/输出约 572 token（示例单价折算 USD 0.000798） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -87 dBm，帧长 100 B，CRC16=0xB7E4 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-new-019 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D01-new-019）

- **误区 1：** 把「云端 VM 沙箱按仓库权限执行；可用 Playbooks 限制操作步骤，企业需配置 secrets…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-new-019）。纠正：代码在 Devin 云端工作区克隆并执行；数据留存、训练与区域由企业合同和隐私政策约定，私有仓库连接需授权。（记录 D01-new-019）。
- **误区 2：** 未核对版本与来源就引用参数：Devin 文档的适用版本/章节需与 Wireshark/tcpdump 抓包与空口分析匹配（D01-new-019）。纠正：未切换到 monitor mode 或信道不匹配（记录 D01-new-019）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖代码在 Devin 云端工作区克隆并执行；数据留存…，必须保留失败输出与 diff（D01-new-019）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-new-019）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2852 示例：帧长 100 B、CRC16=0xB7E4、RSSI -87 dBm、退避 4 s、输入约 372 token/输出约 572 token（示例单价折算 USD 0.000798） 仅作口径说明，上板需仪器与环境记录（D01-new-019）。纠正：云端 VM 沙箱按仓库权限执行；可用 Playbooks 限制操作步骤，企业需配置 secrets 管理与网络策略…（记录 D01-new-019）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-new-019）。纠正：代码在 Devin 云端工作区克隆并执行；数据留存、训练与区域由企业合同和隐私政策约定，私有仓库连接需授权。（记录 D01-new-019）。

## 验收核对表（D01-new-019）

- [ ] 核验 Devin 官方价格/版本/许可/数据条款（2026-12-16）（D01-new-019）
- [ ] 规则文件/配置与当前版本字段一致（D01-new-019）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-new-019）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-new-019）
- [ ] 命令可复制复跑并记录退出码（D01-new-019）
- [ ] 团队席位/预算/退出迁移有记录（D01-new-019）
- [ ] 已保存 `在 Web 会话中 @Devin 分配任务` 的原始输出、退出码与版本/日期（2026-12-16）（D01-new-019）
- [ ] 已核对 Devin 文档的适用版本/章节并标注来源（D01-new-019）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-new-019）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-new-019）

## 延伸阅读（D01-new-019）

- 配套深化页：[r05-deepen-019-tool-19-upgrade-regression-weaknet-stress.md](r05-deepen-019-tool-19-upgrade-regression-weaknet-stress.md)
- 同模块关联：[r05-028-tool-28-routing-context.md](r05-028-tool-28-routing-context.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 引用来源与核验（D01-new-019）

以下来源用于「Devin 在 Wi-Fi/BLE/MQTT 项目中的…」 口径核对（记录 D01-new-019），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Devin 文档：[https://docs.devin.ai/](https://docs.devin.ai/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-019）
- Devin 定价：[https://devin.ai/pricing](https://devin.ai/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-019）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-019）
- Wireshark 显示过滤器参考：[https://www.wireshark.org/docs/dfref/](https://www.wireshark.org/docs/dfref/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-019）

---

**上一篇**：[OpenHands 选型速查：审计证据、合规与许可与协议调试工作流](./r05-018-tool-18-audit-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制](./r05-020-tool-20-cross-tool.md)
