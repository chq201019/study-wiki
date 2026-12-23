---
title: "深化：面向联网固件团队的 Goose 团队席位、成本与退出迁移核对——跨工具同任务对照"
description: "跨工具同任务对照：围绕 Goose 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 LoRa/LoRaWAN 入网与距离排错调试（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r05-017-tool-17-team-seat.md"
fact_card: true
sources:
  - "Goose 文档 · https://block.github.io/goose/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Goose 仓库 · https://github.com/block/goose · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 面向联网固件团队的 Goose 团队席位、成本与退出迁移核对——跨工具同任务对照

「深化：面向联网固件团队的 Goose 团队席位、成本与退出迁移核对——跨工具同任务对照」不假设读者已记住手册细节，因此把对象「Goose（LoRa/LoRaWAN 入网与距离排错场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-deepen-017）。本页按跨工具同任务对照组织：验收命令为 `goose session`，通过标准为「核验 Goose 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 2671 示例：帧长 39 B、CRC16=0xADBF、RSSI -71 dBm、退避 2 s、输入约 1591 token/输出约 391 token（示例单价折算 USD 0.000946）。

## 事实与参数锚点：深化：面向联网固件团队的 Goose…（D01-deepen-017）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Goose（LoRa/LoRaWAN 入网与距离排错场景） · 记录 D01-deepen-017 |
| 主题焦点 | 跨工具同任务对照：围绕 Goose 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 LoRa/LoRaWAN 入网与距离排错调试 · 记录 D01-deepen-017 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D01-deepen-017 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D01-deepen-017 |
| 主验证命令 | `goose session` · 记录 D01-deepen-017 |
| 验收指标 | 核验 Goose 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-deepen-017 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D01-deepen-017 |

## 寄存器与命令速查：深化：面向联网固件团队的 Goose…（D01-deepen-017）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D01-deepen-017） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2671 示例：帧长 39 B、CRC16=0xADBF、RSSI -71 dBm、退避 2 s、输入约 1591 token/输出约 391 token（示例单价折算 USD 0.000946） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-deepen-017 的版本、链接与复查周期 |

## 可核验事实（10 条）（D01-deepen-017）

- **事实 1：** 工具身份：Goose 属于本地开源 AI 代理，厂商 Block，适用版本 2026-12 当前稳定版（D01-deepen-017）
- **事实 2：** 计费事实：开源免费（Apache-2.0）；模型费用由所选 provider 承担；可接本地 Ollama 实现零 API 账单。（D01-deepen-017）
- **事实 3：** 许可事实：Apache-2.0 开源（block/goose 仓库为准）。（D01-deepen-017）
- **事实 4：** 数据条款：本地桌面/CLI 代理，数据发往用户配置的模型与扩展；可配置本地模型与禁用遥测，企业需审查扩展权限。（D01-deepen-017）
- **事实 5：** 上下文限制：会话上下文由对话、扩展工具与文件读取组成；受模型窗口限制，支持 recipe 与子代理拆分任务。（D01-deepen-017）
- **事实 6：** 平台与模型：macOS、Linux、Windows；桌面应用与 CLI；支持 Anthropic、OpenAI、Google、Ollama、OpenRouter、Bedrock 等。（D01-deepen-017）
- **事实 7：** 命令示例：`goose session；goose run -t "任务"；goose configure 选择 provider；扩展用 goose mcp 或内置扩展命令。`（D01-deepen-017）
- **事实 8：** 权限与沙箱：扩展工具调用可按需授权；建议在容器/临时目录运行并限制文件系统与网络；支持扩展白名单与 recipe 固定步骤。（D01-deepen-017）
- **事实 9：** 补充能力与网络调试映射：使用 Recipe（YAML）封装可复用任务与参数，支持子代理、MCP 扩展与本地模型；适合离线/隐私敏感团队。；本页角度跨工具同任务对照，场景 LoRa/LoRaWAN 入网与距离排错（D01-deepen-017）
- **事实 10：** 官方来源：Goose 文档 https://block.github.io/goose/；核验日期 2026-12-16（D01-deepen-017）

## 问题背景与适用边界：深化：面向联网固件团队的 Goose…（D01-deepen-017）

本页 D01-deepen-017 处理「深化：面向联网固件团队的 Goose 团队席位、成本与退出迁移核对——跨工具同任务对照」，对象锁定为 Goose（LoRa/LoRaWAN 入网与距离排错场景），方法以跨工具同任务对照为主线，先固定种子 2671 示例：帧长 39 B、CRC16=0xADBF、RSSI -71 dBm、退避 2 s、输入约 1591 token/输出约 391 token（示例单价折算 USD 0.000946）。（记录 S2671-0209/1） 操作时先读 Goose 文档的版本与章节，再对照本地 `goose session` 输出；若结果不符，回到 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 检查配置差异。（记录 S2671-0209/2）

对 D01-deepen-017 而言，平台与模型：macOS、Linux、Windows；桌面应用与 CLI；支持 Anthropic、OpenAI、Google、Ollama、OpenRouter、Bedrock 等。（D01-deepen-017），这是后续判定与回归的依据（S2671-0209）。现场核对项（D01-deepen-017）：权限与沙箱：扩展工具调用可按需授权；建议在容器/临时目录运行并限制文件系统与网络；支持扩展白名单与 recipe 固定步骤。（D01-deepen-017），同时保留 S2671-0209 的原始输出。围绕 D01-deepen-017，官方来源：Goose 文档 https://block.github.io/goose/；核验日期 2026-12-16（D01-deepen-017）；该条对应记录编号 S2671-0209。

面向 LoRa/LoRaWAN 入网与距离排错的交叉验证：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范），与 S2671-0209 对应的日志/抓包时间窗一并归档（D01-deepen-017）。针对跨工具同任务对照的落地：符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s；把 D01-deepen-017 的判定结果写入 S2671-0209。本页 S2671-0209 复算样例：0xADBF（CRC16）、39 B 载荷、-71 dBm、2 s、1591/391 token、USD 0.000946，记录于 D01-deepen-017。

如果 Goose 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S2671-0209/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D01-deepen-017 记录不得只留结论。（记录 S2671-0209/4）

现场记录要点：典型故障现象：OTAA join 一直失败；填写时附上 D01-deepen-017 与编号 S2671-0209。执行跨工具同任务对照时注意：典型故障现象：网关收不到 uplink；最终由 D01-deepen-017 的清单核验（S2671-0209）。检查 D01-deepen-017 时不要漏掉：日志样例：W (6500) lorawan: JoinAccept not received, retry 1；把它对应到编号 S2671-0209 的命令输出。编号 S2671-0209（D01-deepen-017）的算例条件：CRC16=0xADBF，帧长 39 B，信号 -71 dBm，重试退避 2 s，预算 1591+391 token（USD 0.000946）。

页面 D01-deepen-017 以 Goose（LoRa/LoRaWAN 入网与距离排错场景） 为中心，不做范围外改动；主线跨工具同任务对照，种子 2671 示例：帧长 39 B、CRC16=0xADBF、RSSI -71 dBm、退避 2 s、输入约 1591 token/输出约 391 token（示例单价折算 USD 0.000946）。（记录 S2671-0209/5） 对 D01-deepen-017 的预算口径（S2671-0209）：输入 1591 token、输出 391 token、折算 USD 0.000946；伴随 0xADBF/39 B/-71 dBm/2 s 的复算参数。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 LoRa/LoRaWAN 入网与距离排错故障先读本页清单避免重复踩坑（补充：见「深化：面向联网固件团队的 Goose 团队席位、成本与退出迁移核对——跨工具同任务对照」）。（记录 S2671-0209/6）

在 D01-deepen-017 的证据表中补一行：扩展工具调用可按需授权；建议在容器/临时目录运行并限制文件系统与网络；支持扩展白名单与 recipe 固定步骤（编号 S2671-0209）。面向 LoRa/LoRaWAN 入网与距离排错的交叉验证：EU868 频点/占空比与地区参数不匹配，与 S2671-0209 对应的日志/抓包时间窗一并归档（D01-deepen-017）。记录 D01-deepen-017 的关键前提：核验 Goose 官方价格/版本/许可/数据条款（2026-12-16）；对应 S2671-0209 的证据文件。

## 核心操作要点（8 条）（D01-deepen-017）

1. **范围与完成定义。** 处理「深化：面向联网固件团队的 Goose 团队席位、成本与退出迁移核对——跨工具同任务对照」时先固定完成定义：以 `goose session` 复跑并满足「核验 Goose 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 Goose（LoRa/LoRaWAN 入网与距离排错场景），不顺手修改无关模块。记录 D01-deepen-017：对象 Goose（LoRa/LoRaWAN 入网与距离排错场景），方法跨工具同任务对照，验收命令 `goose session`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-17-team-seat-cross-tool，来源锚点 Goose 文档，算例/预算种子 2671 示例：帧长 39 B、CRC16=0xADBF、RSSI -71 dBm、退避 2 s、输入约 1591 token/输出约 391 token（示例单价折算 USD 0.000946）。
3. **事实参数与口径。** 参数与寄存器以 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 为准，写清单位、位宽与条件（如 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…）；涉及写 1 清除/只读位需回读确认。核验口径 D01-deepen-017：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D01-deepen-017：先执行 `goose session` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D01-deepen-017）：核验 Goose 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D01-deepen-017）：扩展工具调用可按需授权；建议在容器/临时目录运行并限制文件系统与网络；支持扩展白名单与 recipe 固定步骤。；次级风险本地桌面/CLI 代理，数据发往用户配置的模型与扩展；可配置本地模型与禁用遥测，企业需审查扩展权限。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D01-deepen-017）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D01-deepen-017）：下次重跑 `goose session`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D01-deepen-017）

以下命令按 LoRa/LoRaWAN 入网与距离排错与跨工具同任务对照的路径改写后执行，输出与版本需保存到证据目录（记录 D01-deepen-017）（补充：见「深化：面向联网固件团队的 Goose 团队席位、成本与退出迁移核对——跨工具同任务对照」）。

```bash
goose session
goose run -t "任务"
goose configure 选择 provider
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
journalctl -u chirpstack-gateway-bridge -n 100 --no-pager
# 证据保存与校验：种子 2671 示例：帧长 39 B、CRC16=0xADBF、RSSI -71 dBm、退避 2 s、输入约 1591 token/输出约 391 token（示例单价折算 USD 0.000946）
sha256sum evidence_D01-deepen-017.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-deepen-017）

```json
{
  "tool": "Goose",
  "version": "2026-12 当前稳定版",
  "aspect": "跨工具同任务对照",
  "price_reviewed_at": "2026-12-16",
  "permission": "扩展工具调用可按需授权；建议在容器/临时目录运行并限制文件系统与网络；支持扩展白名单与 recipe 固定步骤。",
  "data_terms": "本地桌面/CLI 代理，数据发往用户配置的模型与扩展；可配置本地模型与禁用遥测，企业需审查扩展权限。",
  "limit": "会话上下文由对话、扩展工具与文件读取组成；受模型窗口限制，支持 recipe 与子代理拆分任务。"
}
```

## 风险与证据矩阵（D01-deepen-017）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：面向联网固件团队的 Goose 团队席位…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「深化：面向联网固件团队的 Goose 团队席位…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「深化：面向联网固件团队的 Goose 团队席位…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「深化：面向联网固件团队的 Goose 团队席位…」核对：核验 Goose 官方价格/版本/许可/数据条款… | 是否满足「核验 Goose 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `goose session` 输出/日志 | 通过 / 需复核（D01-deepen-017） |
| 检查维度 5 | 「深化：面向联网固件团队的 Goose 团队席位…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `goose session` 输出/日志 | 通过 / 需复核（D01-deepen-017） |

## 时间窗口与预算（D01-deepen-017）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1591 token / 输出约 391 token | 按示例单价折算 USD 0.000946；种子 2671 示例：帧长 39 B、CRC16=0xADBF、RSSI -71 dBm、退避 2 s、输入约 1591 token/输出约 391 token（示例单价折算 USD 0.000946） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -71 dBm，帧长 39 B，CRC16=0xADBF | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-deepen-017 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D01-deepen-017）

- **误区 1：** 把「扩展工具调用可按需授权；建议在容器/临时目录运行并限制文件系统与网络；支持扩展白名单与 recipe…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-deepen-017）。纠正：本地桌面/CLI 代理，数据发往用户配置的模型与扩展；可配置本地模型与禁用遥测，企业需审查扩展权限。（记录 D01-deepen-017）。
- **误区 2：** 未核对版本与来源就引用参数：Goose 文档的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D01-deepen-017）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D01-deepen-017）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖本地桌面/CLI 代理，数据发往用户配置的模型与扩展；可配置本地模型与禁用遥测…，必须保留失败输出与 diff（D01-deepen-017）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-deepen-017）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2671 示例：帧长 39 B、CRC16=0xADBF、RSSI -71 dBm、退避 2 s、输入约 1591 token/输出约 391 token（示例单价折算 USD 0.000946） 仅作口径说明，上板需仪器与环境记录（D01-deepen-017）。纠正：扩展工具调用可按需授权；建议在容器/临时目录运行并限制文件系统与网络；支持扩展白名单与 recipe 固定步骤。（记录 D01-deepen-017）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-deepen-017）。纠正：本地桌面/CLI 代理，数据发往用户配置的模型与扩展；可配置本地模型与禁用遥测，企业需审查扩展权限。（记录 D01-deepen-017）。

## 签字前检查（D01-deepen-017）

- [ ] 核验 Goose 官方价格/版本/许可/数据条款（2026-12-16）（D01-deepen-017）
- [ ] 规则文件/配置与当前版本字段一致（D01-deepen-017）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-deepen-017）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-deepen-017）
- [ ] 命令可复制复跑并记录退出码（D01-deepen-017）
- [ ] 团队席位/预算/退出迁移有记录（D01-deepen-017）
- [ ] 已保存 `goose session` 的原始输出、退出码与版本/日期（2026-12-16）（D01-deepen-017）
- [ ] 已核对 Goose 文档的适用版本/章节并标注来源（D01-deepen-017）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-deepen-017）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-deepen-017）

## 关联页面（D01-deepen-017）

- 基础页：[r05-017-tool-17-team-seat.md](r05-017-tool-17-team-seat.md)
- 同模块关联：[r05-deepen-015-tool-15-mcp-perm-audit-license.md](r05-deepen-015-tool-15-mcp-perm-audit-license.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与口径核对（D01-deepen-017）

以下来源用于「深化：面向联网固件团队的 Goose 团队席位…」 口径核对（记录 D01-deepen-017），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Goose 文档：[https://block.github.io/goose/](https://block.github.io/goose/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-017）
- Goose 仓库：[https://github.com/block/goose](https://github.com/block/goose)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-017）
- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-017）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-017）

---

**上一篇**：[Qwen Code 模型路由、上下文窗口与长日志评估：从官方来源到无线项目验收——版本升级](./r05-deepen-016-tool-16-routing-context-upgrade-regression.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[OpenHands 选型速查：审计证据、合规与许可与协议调试工作流——失败案例复盘](./r05-deepen-018-tool-18-audit-license-failure-postmortem.md)
