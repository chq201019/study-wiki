---
title: "GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与退出迁移要点"
description: "核验 GitHub Copilot 在团队席位、成本与退出迁移上的事实与边界，并映射到 LoRa/LoRaWAN 入网与距离排错调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "GitHub Copilot 文档 · https://docs.github.com/en/copilot · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Copilot 定价 · https://github.com/features/copilot/plans · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与退出迁移要点

「GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与退出迁移要点」不假设读者已记住手册细节，因此把对象「GitHub Copilot（LoRa/LoRaWAN 入网与距离排错场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-new-005）。本页按团队席位、成本与退出迁移组织：验收命令为 `VS Code 中 Ctrl+Alt+I 打开 Chat`，通过标准为「核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 1494 示例：帧长 62 B、CRC16=0x2EF6、RSSI -49 dBm、退避 16 s、输入约 414 token/输出约 174 token（示例单价折算 USD 0.000333）。

## 事实与参数锚点：GitHub Copilot 在…（D01-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot（LoRa/LoRaWAN 入网与距离排错场景） · 记录 D01-new-005 |
| 主题焦点 | 核验 GitHub Copilot 在团队席位、成本与退出迁移上的事实与边界，并映射到 LoRa/LoRaWAN 入网与距离排错调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期… · 记录 D01-new-005 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D01-new-005 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D01-new-005 |
| 主验证命令 | `VS Code 中 Ctrl+Alt+I 打开 Chat` · 记录 D01-new-005 |
| 验收指标 | 核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-new-005 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D01-new-005 |

## 协议字段与现象速查：GitHub Copilot 在 Wi-Fi…（D01-new-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D01-new-005） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1494 示例：帧长 62 B、CRC16=0x2EF6、RSSI -49 dBm、退避 16 s、输入约 414 token/输出约 174 token（示例单价折算 USD 0.000333） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-new-005 的版本、链接与复查周期 |

## 本页事实清单（D01-new-005）

- **事实 1：** 工具身份：GitHub Copilot 属于IDE 编码助手 / 订阅服务，厂商 GitHub / Microsoft，适用版本 2026-12 当前订阅与插件版本（D01-new-005）
- **事实 2：** 计费事实：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约 39 美元/月；Business 约 19 美元/用户/月、Enterprise 约 39 美元/用户/月…（D01-new-005）
- **事实 3：** 许可事实：专有商业订阅；VS Code 扩展、JetBrains 插件等客户端非开源。（D01-new-005）
- **事实 4：** 数据条款：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise 默认不保留提示用于训练并提供审计与策略控制，个人档需核对设置。（D01-new-005）
- **事实 5：** 上下文限制：补全上下文受编辑器打开文件与仓库索引影响；Chat 请求上下文按模型窗口截断，Chat 支持 @workspace、#file 等上下文引用。（D01-new-005）
- **事实 6：** 平台与模型：VS Code、Visual Studio、JetBrains、Neovim、Xcode、GitHub Web；模型含 OpenAI、Anthropic、Google 等可选系列…（D01-new-005）
- **事实 7：** 命令示例：`VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联 Chat；Copilot CLI 使用 gh copilot suggest/explain；配置存于…`（D01-new-005）
- **事实 8：** 权限与沙箱：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认。（D01-new-005）
- **事实 9：** 补充能力与网络调试映射：GitHub Copilot Business/Enterprise 支持策略管理、审计日志、内容排除与知识库；Copilot Chat 的 custom instructions 存于…；本页角度团队席位、成本与退出迁移，场景 LoRa/LoRaWAN 入网与距离排错（D01-new-005）
- **事实 10：** 官方来源：GitHub Copilot 文档 https://docs.github.com/en/copilot；核验日期 2026-12-16（D01-new-005）

## 适用场景与风险边界：GitHub Copilot 在…（D01-new-005）

本页 D01-new-005 的讨论边界限定在 GitHub Copilot（LoRa/LoRaWAN 入网与距离排错场景）：不做无关 refactor，只围绕团队席位、成本与退出迁移收集可验证证据，种子 1494 示例：帧长 62 B、CRC16=0x2EF6、RSSI -49 dBm、退避 16 s、输入约 414 token/输出约 174 token（示例单价折算 USD 0.000333）（补充：见「GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与退出迁移要点」）。（记录 S1494-3090/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 GitHub Copilot 文档的版本与访问日期。（记录 S1494-3090/2）

检查 D01-new-005 时不要漏掉：命令示例：`VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联 Chat；Copilot CLI 使用 gh copilot suggest/explain；配置存于…`（D01-new-005）；把它对应到编号 S1494-3090 的命令输出。在 D01-new-005 的证据表中补一行：补充能力与网络调试映射：GitHub Copilot Business/Enterprise 支持策略管理、审计日志、内容排除与知识库；Copilot Chat 的 custom instructions 存于…；本页角度团队席位、成本与退出迁移，场景 LoRa/LoRaWAN 入网与距离排错（D01-new-005）（编号 S1494-3090）。复核清单第 D01-new-005 项：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范）（编号 S1494-3090）。

执行团队席位、成本与退出迁移时注意：SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00；最终由 D01-new-005 的清单核验（S1494-3090）。结合 LoRa/LoRaWAN 入网与距离排错的现场条件，SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack；在 D01-new-005 中以 `VS Code 中 Ctrl+Alt+I 打开 Chat` 复验并登记 S1494-3090。本页 D01-new-005 的种子算例（S1494-3090）：帧长 62 B、CRC16=0x2EF6、RSSI -49 dBm、退避 16 s、输入约 414 token/输出约 174 token（USD 0.000333）。

把正常与异常现象都转为可判定条目，并保存到 LoRa/LoRaWAN 入网与距离排错的证据目录；参数 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…（补充：见「GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与退出迁移要点」）。（记录 S1494-3090/3） 本页 D01-new-005 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S1494-3090/4）

对 D01-new-005 的验收而言，典型故障现象：上报距离只有 200 m；核对通过后登记 S1494-3090。把上述事实落到 LoRa/LoRaWAN 入网与距离排错场景：日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B，最终以 `VS Code 中 Ctrl+Alt+I 打开 Chat` 输出复核（D01-new-005 / S1494-3090）（补充：见「GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与退出迁移要点」）。本页证据要求写明：日志样例：E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80)，并据此记录 S1494-3090。记录 D01-new-005/S1494-3090 的示例参数：62 B 帧、0x2EF6 校验、-49 dBm、16 s 退避、414/174 token（USD 0.000333）。

本页 D01-new-005 的讨论边界限定在 GitHub Copilot（LoRa/LoRaWAN 入网与距离排错场景）：不做无关 refactor，只围绕团队席位、成本与退出迁移收集可验证证据，种子 1494 示例：帧长 62 B、CRC16=0x2EF6、RSSI -49 dBm、退避 16 s、输入约 414 token/输出约 174 token（示例单价折算 USD 0.000333）（补充：见「GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与退出迁移要点」）。（记录 S1494-3090/5） 示例值核对行（D01-new-005 / S1494-3090）：62 B、CRC16=0x2EF6、-49 dBm、退避 16 s、token 414/174、费用 USD 0.000333。记录 D01-new-005 的下一步：按 `VS Code 中 Ctrl+Alt+I 打开 Chat` 复跑并保存输出；若仍失败，把企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat… 写成最小反例。（记录 S1494-3090/6）

现场核对项（D01-new-005）：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise…，同时保留 S1494-3090 的原始输出。面向 LoRa/LoRaWAN 入网与距离排错，把工具默认权限当最小授权，未审查外发与记录；若偏差超阈值，按 D01-new-005 的步骤回退（S1494-3090）。现场记录要点：规则文件/配置与当前版本字段一致；填写时附上 D01-new-005 与编号 S1494-3090。

## 核心操作要点（8 条）（D01-new-005）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `VS Code 中 Ctrl+Alt+I 打开 Chat` 的退出码/摘要，再决定是否修改配置或代码。记录 D01-new-005：对象 GitHub Copilot（LoRa/LoRaWAN 入网与距离排错场景），方法团队席位、成本与退出迁移，验收命令 `VS Code 中 Ctrl+Alt+I 打开 Chat`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 GitHub Copilot 文档，噪声日志先裁剪并保留行号。本页输入标识 tool-05-team-seat，来源锚点 GitHub Copilot 文档，算例/预算种子 1494 示例：帧长 62 B、CRC16=0x2EF6、RSSI -49 dBm、退避 16 s、输入约 414 token/输出约 174 token（示例单价折算 USD 0.000333）。
3. **事实参数与口径。** 参数与寄存器以 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 为准，写清单位、位宽与条件（如 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…）；涉及写 1 清除/只读位需回读确认。核验口径 D01-new-005：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D01-new-005：先执行 `VS Code 中 Ctrl+Alt+I 打开 Chat` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D01-new-005）：核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D01-new-005）：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat…；次级风险代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise…。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D01-new-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D01-new-005）：下次重跑 `VS Code 中 Ctrl+Alt+I 打开 Chat`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D01-new-005）

以下命令按 LoRa/LoRaWAN 入网与距离排错与团队席位、成本与退出迁移的路径改写后执行，输出与版本需保存到证据目录（记录 D01-new-005）（补充：见「GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与退出迁移要点」）。

```bash
VS Code 中 Ctrl+Alt+I 打开 Chat
Ctrl+I 内联 Chat
Copilot CLI 使用 gh copilot suggest/explain
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
journalctl -u chirpstack-gateway-bridge -n 100 --no-pager
# 证据保存与校验：种子 1494 示例：帧长 62 B、CRC16=0x2EF6、RSSI -49 dBm、退避 16 s、输入约 414 token/输出约 174 token（示例单价折算 USD 0.000333）
sha256sum evidence_D01-new-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-new-005）

```json
{
  "tool": "GitHub Copilot",
  "version": "2026-12 当前订阅与插件版本",
  "aspect": "团队席位、成本与退出迁移",
  "price_reviewed_at": "2026-12-16",
  "permission": "企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认。",
  "data_terms": "代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise 默认不保留提示用于训练并提供审计与策略控制…",
  "limit": "补全上下文受编辑器打开文件与仓库索引影响；Chat 请求上下文按模型窗口截断，Chat 支持 @workspace、#file 等上下文引用…"
}
```

## 风险与证据矩阵（D01-new-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「GitHub Copilot 在 Wi-Fi/BLE…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「GitHub Copilot 在 Wi-Fi/BLE…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「GitHub Copilot 在 Wi-Fi/BLE…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「GitHub Copilot 在 Wi-Fi/BLE…」核对：核验 GitHub Copilot 官方价格/版本/许可/数据条款… | 是否满足「核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16… | 命令 `VS Code 中 Ctrl+Alt+I 打开 Chat` 输出/日志 | 通过 / 需复核（D01-new-005） |
| 检查维度 5 | 「GitHub Copilot 在 Wi-Fi/BLE…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `VS Code 中 Ctrl+Alt+I 打开 Chat` 输出/日志 | 通过 / 需复核（D01-new-005） |

## 预算与权限边界表（D01-new-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 414 token / 输出约 174 token | 按示例单价折算 USD 0.000333；种子 1494 示例：帧长 62 B、CRC16=0x2EF6、RSSI -49 dBm、退避 16 s、输入约 414 token/输出约 174 token（示例单价折算 USD 0.000333） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -49 dBm，帧长 62 B，CRC16=0x2EF6 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-new-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D01-new-005）

- **误区 1：** 把「企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-new-005）。纠正：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise…（记录 D01-new-005）。
- **误区 2：** 未核对版本与来源就引用参数：GitHub Copilot 文档的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D01-new-005）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D01-new-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖代码片段与提示按 GitHub Copilot 信任中心条款处理…，必须保留失败输出与 diff（D01-new-005）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-new-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1494 示例：帧长 62 B、CRC16=0x2EF6、RSSI -49 dBm、退避 16 s、输入约 414 token/输出约 174 token（示例单价折算 USD 0.000333） 仅作口径说明，上板需仪器与环境记录（D01-new-005）。纠正：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat…（记录 D01-new-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-new-005）。纠正：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise…（记录 D01-new-005）。

## 签字前检查（D01-new-005）

- [ ] 核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16）（D01-new-005）
- [ ] 规则文件/配置与当前版本字段一致（D01-new-005）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-new-005）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-new-005）
- [ ] 命令可复制复跑并记录退出码（D01-new-005）
- [ ] 团队席位/预算/退出迁移有记录（D01-new-005）
- [ ] 已保存 `VS Code 中 Ctrl+Alt+I 打开 Chat` 的原始输出、退出码与版本/日期（2026-12-16）（D01-new-005）
- [ ] 已核对 GitHub Copilot 文档的适用版本/章节并标注来源（D01-new-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-new-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-new-005）

## 相关条目（D01-new-005）

- 配套深化页：[r05-deepen-005-tool-05-team-seat-cross-tool.md](r05-deepen-005-tool-05-team-seat-cross-tool.md)
- 同模块关联：[r05-015-tool-15-mcp-perm.md](r05-015-tool-15-mcp-perm.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 引用来源与核验（D01-new-005）

以下来源用于「GitHub Copilot 在 Wi-Fi/BLE/MQTT…」 口径核对（记录 D01-new-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- GitHub Copilot 文档：[https://docs.github.com/en/copilot](https://docs.github.com/en/copilot)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-005）
- Copilot 定价：[https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-005）
- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-005）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-005）

---

**上一篇**：[Gemini CLI 选型速查：模型路由、上下文窗口与长日志与协议调试工作流](./r05-004-tool-04-routing-context.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot CLI 事实卡：审计证据、合规与许可的价格、许可、权限与限制](./r05-006-tool-06-audit-license.md)
