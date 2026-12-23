---
title: "深化：GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与退出迁移要点——跨工具同任务对照"
description: "跨工具同任务对照：围绕 GitHub Copilot 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 LoRa/LoRaWAN 入网与距离排错调试（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r05-005-tool-05-team-seat.md"
fact_card: true
sources:
  - "GitHub Copilot 文档 · https://docs.github.com/en/copilot · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Copilot 定价 · https://github.com/features/copilot/plans · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与退出迁移要点——跨工具同任务对照

「深化：GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与退出迁移要点——跨工具同任务对照」不假设读者已记住手册细节，因此把对象「GitHub Copilot（LoRa/LoRaWAN 入网与距离排错场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-deepen-005）。本页按跨工具同任务对照组织：验收命令为 `VS Code 中 Ctrl+Alt+I 打开 Chat`，通过标准为「核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 1507 示例：帧长 75 B、CRC16=0x5CF3、RSSI -62 dBm、退避 4 s、输入约 427 token/输出约 187 token（示例单价折算 USD 0.000352）。

## 本页信息卡：深化：GitHub Copilot 在…（D01-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | GitHub Copilot（LoRa/LoRaWAN 入网与距离排错场景） · 记录 D01-deepen-005 |
| 主题焦点 | 跨工具同任务对照：围绕 GitHub Copilot 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务 LoRa/LoRaWAN 入网与距离排错调试 · 记录 D01-deepen-005 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D01-deepen-005 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D01-deepen-005 |
| 主验证命令 | `VS Code 中 Ctrl+Alt+I 打开 Chat` · 记录 D01-deepen-005 |
| 验收指标 | 核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-deepen-005 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D01-deepen-005 |

## 协议字段与现象速查：深化：GitHub Copilot 在…（D01-deepen-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D01-deepen-005） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1507 示例：帧长 75 B、CRC16=0x5CF3、RSSI -62 dBm、退避 4 s、输入约 427 token/输出约 187 token（示例单价折算 USD 0.000352） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-deepen-005 的版本、链接与复查周期 |

## 具体事实（10 项）（D01-deepen-005）

- **事实 1：** 工具身份：GitHub Copilot 属于IDE 编码助手 / 订阅服务，厂商 GitHub / Microsoft，适用版本 2026-12 当前订阅与插件版本（D01-deepen-005）
- **事实 2：** 计费事实：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约 39 美元/月；Business 约 19 美元/用户/月、Enterprise 约 39 美元/用户/月…（D01-deepen-005）
- **事实 3：** 许可事实：专有商业订阅；VS Code 扩展、JetBrains 插件等客户端非开源。（D01-deepen-005）
- **事实 4：** 数据条款：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise 默认不保留提示用于训练并提供审计与策略控制，个人档需核对设置。（D01-deepen-005）
- **事实 5：** 上下文限制：补全上下文受编辑器打开文件与仓库索引影响；Chat 请求上下文按模型窗口截断，Chat 支持 @workspace、#file 等上下文引用。（D01-deepen-005）
- **事实 6：** 平台与模型：VS Code、Visual Studio、JetBrains、Neovim、Xcode、GitHub Web；模型含 OpenAI、Anthropic、Google 等可选系列…（D01-deepen-005）
- **事实 7：** 命令示例：`VS Code 中 Ctrl+Alt+I 打开 Chat；Ctrl+I 内联 Chat；Copilot CLI 使用 gh copilot suggest/explain；配置存于…`（D01-deepen-005）
- **事实 8：** 权限与沙箱：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认。（D01-deepen-005）
- **事实 9：** 补充能力与网络调试映射：GitHub Copilot Business/Enterprise 支持策略管理、审计日志、内容排除与知识库；Copilot Chat 的 custom instructions 存于…；本页角度跨工具同任务对照，场景 LoRa/LoRaWAN 入网与距离排错（D01-deepen-005）
- **事实 10：** 官方来源：GitHub Copilot 文档 https://docs.github.com/en/copilot；核验日期 2026-12-16（D01-deepen-005）

## 场景拆解与适用边界：深化：GitHub Copilot 在…（D01-deepen-005）

本页 D01-deepen-005 处理「深化：GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位…」，对象锁定为 GitHub Copilot（LoRa/LoRaWAN 入网与距离排错场景），方法以跨工具同任务对照为主线，先固定种子 1507 示例：帧长 75 B、CRC16=0x5CF3、RSSI -62 dBm、退避 4 s、输入约 427 token/输出约 187 token（示例单价折算 USD 0.000352）。（记录 S1507-5698/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S1507-5698/2）

现场核对项（D01-deepen-005）：日志样例：E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80)，同时保留 S1507-5698 的原始输出。复核清单第 D01-deepen-005 项：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise…（编号 S1507-5698）。工作底稿里应保留这一条：把工具默认权限当最小授权，未审查外发与记录（D01-deepen-005 / S1507-5698）（补充：见「深化：GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与退出迁移要点——跨工具同任务对照」）。

把上述事实落到 LoRa/LoRaWAN 入网与距离排错场景：核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16），最终以 `VS Code 中 Ctrl+Alt+I 打开 Chat` 输出复核（D01-deepen-005 / S1507-5698）。针对跨工具同任务对照的落地：只读/写操作权限分级并测试拒绝越界；把 D01-deepen-005 的判定结果写入 S1507-5698。记录 D01-deepen-005/S1507-5698 的示例参数：75 B 帧、0x5CF3 校验、-62 dBm、4 s 退避、427/187 token（USD 0.000352）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「深化：GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与退出迁移要点——跨工具同任务对照」）。（记录 S1507-5698/3） 记录 D01-deepen-005 的下一步：按 `VS Code 中 Ctrl+Alt+I 打开 Chat` 复跑并保存输出；若仍失败，把企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat… 写成最小反例。（记录 S1507-5698/4）

本页证据要求写明：核对官方文档、版本与价格/许可字段，并据此记录 S1507-5698。面向 LoRa/LoRaWAN 入网与距离排错的交叉验证：用网络调试任务验证命令与输出，与 S1507-5698 对应的日志/抓包时间窗一并归档（D01-deepen-005）。现场记录要点：计费事实：Free 档有限补全与聊天额度；Pro 约 10 美元/月、Pro+ 约 39 美元/月；Business 约 19 美元/用户/月、Enterprise 约 39 美元/用户/月…（D01-deepen-005）；填写时附上 D01-deepen-005 与编号 S1507-5698。本页 S1507-5698 复算样例：0x5CF3（CRC16）、75 B 载荷、-62 dBm、4 s、427/187 token、USD 0.000352，记录于 D01-deepen-005。

对「深化：GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位…」而言（D01-deepen-005），最省时间的顺序是先核对 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…，再按跨工具同任务对照执行并保留 `VS Code 中 Ctrl+Alt+I 打开 Chat` 的原始输出。（记录 S1507-5698/5） 对 D01-deepen-005 的预算口径（S1507-5698）：输入 427 token、输出 187 token、折算 USD 0.000352；伴随 0x5CF3/75 B/-62 dBm/4 s 的复算参数。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与退出迁移要点——跨工具同任务对照」）。（记录 S1507-5698/6）

对 D01-deepen-005 的验收而言，数据条款：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise 默认不保留提示用于训练并提供审计与策略控制，个人档需核对设置。（D01-deepen-005）；核对通过后登记 S1507-5698。把上述事实落到 LoRa/LoRaWAN 入网与距离排错场景：平台与模型：VS Code、Visual Studio、JetBrains、Neovim、Xcode、GitHub Web；模型含 OpenAI、Anthropic、Google 等可选系列…（D01-deepen-005），最终以 `VS Code 中 Ctrl+Alt+I 打开 Chat` 输出复核（D01-deepen-005 / S1507-5698）。围绕 D01-deepen-005，权限与沙箱：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认。（D01-deepen-005）；该条对应记录编号 S1507-5698。

## 核心操作要点（8 条）（D01-deepen-005）

1. **范围与完成定义。** 「深化：GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位…」的第一约束是边界：对象 GitHub Copilot（LoRa/LoRaWAN 入网与距离排错场景），方法跨工具同任务对照，禁止把示例值当实测，任何范围外优化另立任务。记录 D01-deepen-005：对象 GitHub Copilot（LoRa/LoRaWAN 入网与距离排错场景），方法跨工具同任务对照，验收命令 `VS Code 中 Ctrl+Alt+I 打开 Chat`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 GitHub Copilot 文档，噪声日志先裁剪并保留行号。本页输入标识 tool-05-team-seat-cross-tool，来源锚点 GitHub Copilot 文档，算例/预算种子 1507 示例：帧长 75 B、CRC16=0x5CF3、RSSI -62 dBm、退避 4 s、输入约 427 token/输出约 187 token（示例单价折算 USD 0.000352）。
3. **事实参数与口径。** 参数与寄存器以 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 为准，写清单位、位宽与条件（如 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…）；涉及写 1 清除/只读位需回读确认。核验口径 D01-deepen-005：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `VS Code 中 Ctrl+Alt+I 打开 Chat` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D01-deepen-005：先执行 `VS Code 中 Ctrl+Alt+I 打开 Chat` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D01-deepen-005）：核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D01-deepen-005）：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat…；次级风险代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise…。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D01-deepen-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D01-deepen-005）：下次重跑 `VS Code 中 Ctrl+Alt+I 打开 Chat`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D01-deepen-005）

以下命令按 LoRa/LoRaWAN 入网与距离排错与跨工具同任务对照的路径改写后执行，输出与版本需保存到证据目录（记录 D01-deepen-005）（补充：见「深化：GitHub Copilot 在 Wi-Fi/BLE/MQTT 项目中的团队席位、成本与退出迁移要点——跨工具同任务对照」）。

```bash
VS Code 中 Ctrl+Alt+I 打开 Chat
Ctrl+I 内联 Chat
Copilot CLI 使用 gh copilot suggest/explain
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
journalctl -u chirpstack-gateway-bridge -n 100 --no-pager
# 证据保存与校验：种子 1507 示例：帧长 75 B、CRC16=0x5CF3、RSSI -62 dBm、退避 4 s、输入约 427 token/输出约 187 token（示例单价折算 USD 0.000352）
sha256sum evidence_D01-deepen-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-deepen-005）

```json
{
  "tool": "GitHub Copilot",
  "version": "2026-12 当前订阅与插件版本",
  "aspect": "跨工具同任务对照",
  "price_reviewed_at": "2026-12-16",
  "permission": "企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat 的终端命令需用户确认。",
  "data_terms": "代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise 默认不保留提示用于训练并提供审计与策略控制…",
  "limit": "补全上下文受编辑器打开文件与仓库索引影响；Chat 请求上下文按模型窗口截断，Chat 支持 @workspace、#file 等上下文引用…"
}
```

## 风险与证据矩阵（D01-deepen-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：GitHub Copilot 在 Wi-Fi…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「深化：GitHub Copilot 在 Wi-Fi…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「深化：GitHub Copilot 在 Wi-Fi…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「深化：GitHub Copilot 在 Wi-Fi…」核对：核验 GitHub Copilot 官方价格/版本/许可/数据条款… | 是否满足「核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16… | 命令 `VS Code 中 Ctrl+Alt+I 打开 Chat` 输出/日志 | 通过 / 需复核（D01-deepen-005） |
| 检查维度 5 | 「深化：GitHub Copilot 在 Wi-Fi…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `VS Code 中 Ctrl+Alt+I 打开 Chat` 输出/日志 | 通过 / 需复核（D01-deepen-005） |

## 成本与时间口径（D01-deepen-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 427 token / 输出约 187 token | 按示例单价折算 USD 0.000352；种子 1507 示例：帧长 75 B、CRC16=0x5CF3、RSSI -62 dBm、退避 4 s、输入约 427 token/输出约 187 token（示例单价折算 USD 0.000352） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -62 dBm，帧长 75 B，CRC16=0x5CF3 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-deepen-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D01-deepen-005）

- **误区 1：** 把「企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-deepen-005）。纠正：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise…（记录 D01-deepen-005）。
- **误区 2：** 未核对版本与来源就引用参数：GitHub Copilot 文档的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D01-deepen-005）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D01-deepen-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖代码片段与提示按 GitHub Copilot 信任中心条款处理…，必须保留失败输出与 diff（D01-deepen-005）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-deepen-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1507 示例：帧长 75 B、CRC16=0x5CF3、RSSI -62 dBm、退避 4 s、输入约 427 token/输出约 187 token（示例单价折算 USD 0.000352） 仅作口径说明，上板需仪器与环境记录（D01-deepen-005）。纠正：企业可关闭公开代码匹配建议、限制模型与 MCP 服务器、开启内容排除；本地补全不直接执行命令，Chat…（记录 D01-deepen-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-deepen-005）。纠正：代码片段与提示按 GitHub Copilot 信任中心条款处理；Business/Enterprise…（记录 D01-deepen-005）。

## 交付前自查（D01-deepen-005）

- [ ] 核验 GitHub Copilot 官方价格/版本/许可/数据条款（2026-12-16）（D01-deepen-005）
- [ ] 规则文件/配置与当前版本字段一致（D01-deepen-005）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-deepen-005）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-deepen-005）
- [ ] 命令可复制复跑并记录退出码（D01-deepen-005）
- [ ] 团队席位/预算/退出迁移有记录（D01-deepen-005）
- [ ] 已保存 `VS Code 中 Ctrl+Alt+I 打开 Chat` 的原始输出、退出码与版本/日期（2026-12-16）（D01-deepen-005）
- [ ] 已核对 GitHub Copilot 文档的适用版本/章节并标注来源（D01-deepen-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-deepen-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-deepen-005）

## 延伸阅读（D01-deepen-005）

- 基础页：[r05-005-tool-05-team-seat.md](r05-005-tool-05-team-seat.md)
- 同模块关联：[r05-deepen-004-tool-04-routing-context-upgrade-regression.md](r05-deepen-004-tool-04-routing-context-upgrade-regression.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与访问日期（D01-deepen-005）

以下来源用于「深化：GitHub Copilot 在 Wi-Fi/BLE…」 口径核对（记录 D01-deepen-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- GitHub Copilot 文档：[https://docs.github.com/en/copilot](https://docs.github.com/en/copilot)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-005）
- Copilot 定价：[https://github.com/features/copilot/plans](https://github.com/features/copilot/plans)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-005）
- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-005）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-005）

---

**上一篇**：[Gemini CLI 选型速查：模型路由、上下文窗口与长日志与协议调试工作流——版本升级回](./r05-deepen-004-tool-04-routing-context-upgrade-regression.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot CLI 事实卡：审计证据、合规与许可的价格、许可、权限与限制](./r05-deepen-006-tool-06-audit-license-failure-postmortem.md)
