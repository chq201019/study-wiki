---
title: "Roo Code 团队策略、成本与退出迁移拆分与验收：以太网 PHY案例"
description: "围绕 Roo Code 的团队策略、成本与退出迁移：团队使用代理的席位/配额/审计策略、成本计量与供应商迁移退出路径，结合以太网 PHY/RJ45 链路与 RMII 调试给出命令、权限边界、失败回退与可复现验证（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Roo Code 文档 · https://docs.roocode.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Roo Code 仓库 · https://github.com/RooCodeInc/Roo-Code · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Roo Code 团队策略、成本与退出迁移拆分与验收：以太网 PHY案例

「Roo Code 团队策略、成本与退出迁移拆分与验收：以太网 PHY案例」不假设读者已记住手册细节，因此把对象「Roo Code（以太网 PHY/RJ45 链路与 RMII 场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-010）。本页按团队策略、成本与退出迁移组织：验收命令为 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）`，通过标准为「核验 Roo Code 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 5006 示例：帧长 94 B、CRC16=0xA32E、RSSI -41 dBm、退避 2 s、输入约 1126 token/输出约 326 token（示例单价折算 USD 0.000729）。

## 事实速查与参数表：Roo Code 团队策略…（D04-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Roo Code（以太网 PHY/RJ45 链路与 RMII 场景） · 记录 D04-new-010 |
| 主题焦点 | 围绕 Roo Code 的团队策略、成本与退出迁移：团队使用代理的席位/配额/审计策略、成本计量与供应商迁移退出路径，结合以太网 PHY/RJ45 链路与 RMII 调试给出命令、权限边界、失败回退与可复现验证 · 记录 D04-new-010 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D04-new-010 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D04-new-010 |
| 主验证命令 | `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` · 记录 D04-new-010 |
| 验收指标 | 核验 Roo Code 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-new-010 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D04-new-010 |

## 协议字段与现象速查：Roo Code 团队策略、成本与退出迁移拆…（D04-new-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D04-new-010） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5006 示例：帧长 94 B、CRC16=0xA32E、RSSI -41 dBm、退避 2 s、输入约 1126 token/输出约 326 token（示例单价折算 USD 0.000729） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-010 的版本、链接与复查周期 |

## 可核验事实（10 条）（D04-new-010）

- **事实 1：** 工具身份：Roo Code 属于VS Code 编码代理扩展，厂商 Roo Code，适用版本 2026-12 当前版本（D04-new-010）
- **事实 2：** 计费事实：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code Cloud 为可选付费服务。（D04-new-010）
- **事实 3：** 许可事实：Apache-2.0 开源（RooCodeInc/Roo-Code 仓库为准）。（D04-new-010）
- **事实 4：** 数据条款：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。（D04-new-010）
- **事实 5：** 上下文限制：上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩。（D04-new-010）
- **事实 6：** 平台与模型：VS Code 扩展市场；支持 Anthropic、OpenAI、Gemini、OpenRouter、Ollama、LM Studio、Bedrock 等 provider。（D04-new-010）
- **事实 7：** 命令示例：`侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）；命令面板 Roo Code: New Task；.roo/rules 存放规则。`（D04-new-010）
- **事实 8：** 权限与沙箱：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。（D04-new-010）
- **事实 9：** 补充能力与网络调试映射：Custom Modes 以 .roomodes YAML 定义 role 与工具组；支持 Boomerang 编排、MCP 与检查点回滚。；本页角度团队策略、成本与退出迁移，场景以太网 PHY/RJ45 链路与 RMII（D04-new-010）
- **事实 10：** 官方来源：Roo Code 文档 https://docs.roocode.com/；核验日期 2026-12-16（D04-new-010）

## 工程边界与上下文：Roo Code 团队策略…（D04-new-010）

本页 D04-new-010 的讨论边界限定在 Roo Code（以太网 PHY/RJ45 链路与 RMII 场景）：不做无关 refactor，只围绕团队策略、成本与退出迁移收集可验证证据，种子 5006 示例：帧长 94 B、CRC16=0xA32E、RSSI -41 dBm、退避 2 s、输入约 1126 token/输出约 326 token（示例单价折算 USD 0.000729）。（记录 S5006-7218/1） 若日志或抓包与预期不符，先复核 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 与版本信息，再调整假设（D04-new-010）。（记录 S5006-7218/2）

工作底稿里应保留这一条：典型故障现象：link up 但 ping 不通（D04-new-010 / S5006-7218）（补充：见「Roo Code 团队策略、成本与退出迁移拆分与验收：以太网 PHY案例」）。现场核对项（D04-new-010）：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full，同时保留 S5006-7218 的原始输出。工作底稿里应保留这一条：日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d（D04-new-010 / S5006-7218）（补充：见「Roo Code 团队策略、成本与退出迁移拆分与验收：以太网 PHY案例」）。

面向以太网 PHY/RJ45 链路与 RMII 的交叉验证：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写…，与 S5006-7218 对应的日志/抓包时间窗一并归档（D04-new-010）。结合团队策略、成本与退出迁移，RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；若与预期不符，按 S5006-7218 回到原始证据定位（D04-new-010）。示例值核对行（D04-new-010 / S5006-7218）：94 B、CRC16=0xA32E、-41 dBm、退避 2 s、token 1126/326、费用 USD 0.000729。

事实依据来自 Roo Code 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…。（记录 S5006-7218/3） 记录 D04-new-010 的下一步：按 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 复跑并保存输出；若仍失败，把默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写… 写成最小反例。（记录 S5006-7218/4）

在 D04-new-010 的证据表中补一行：核验 Roo Code 官方价格/版本/许可/数据条款（2026-12-16）（编号 S5006-7218）。针对团队策略、成本与退出迁移的落地：只读/写操作权限分级并测试拒绝越界；把 D04-new-010 的判定结果写入 S5006-7218。在 D04-new-010 的核查（编号 S5006-7218）中，核对官方文档、版本与价格/许可字段。本页 S5006-7218 复算样例：0xA32E（CRC16）、94 B 载荷、-41 dBm、2 s、1126/326 token、USD 0.000729，记录于 D04-new-010。

本页 D04-new-010 处理「Roo Code 团队策略、成本与退出迁移拆分与验收：以太网 PHY案例」，对象锁定为 Roo Code（以太网 PHY/RJ45 链路与 RMII 场景），方法以团队策略、成本与退出迁移为主线，先固定种子 5006 示例：帧长 94 B、CRC16=0xA32E、RSSI -41 dBm、退避 2 s、输入约 1126 token/输出约 326 token（示例单价折算 USD 0.000729）。（记录 S5006-7218/5） 本页 D04-new-010 的种子算例（S5006-7218）：帧长 94 B、CRC16=0xA32E、RSSI -41 dBm、退避 2 s、输入约 1126 token/输出约 326 token（USD 0.000729）。本页算例/预算口径：种子 5006 示例：帧长 94 B、CRC16=0xA32E、RSSI -41 dBm、退避 2 s、输入约 1126 token/输出约 326 token（示例单价折算 USD 0.000729）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S5006-7218/6）

对 D04-new-010 而言，用网络调试任务验证命令与输出，这是后续判定与回归的依据（S5006-7218）。结合团队策略、成本与退出迁移，计费事实：扩展开源免费（Apache-2.0）；模型费用由用户自备 API key 承担，按 provider token 单价计费；Roo Code Cloud 为可选付费服务。（D04-new-010）；若与预期不符，按 S5006-7218 回到原始证据定位（D04-new-010）。将数据条款：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。（D04-new-010） 列为 D04-new-010 的必填证据（编号 S5006-7218）。

## 核心操作要点（8 条）（D04-new-010）

1. **范围与完成定义。** 「Roo Code 团队策略、成本与退出迁移拆分与验收：以太网 PHY案例」的第一约束是边界：对象 Roo Code（以太网 PHY/RJ45 链路与 RMII 场景），方法团队策略、成本与退出迁移，禁止把示例值当实测，任何范围外优化另立任务。记录 D04-new-010：对象 Roo Code（以太网 PHY/RJ45 链路与 RMII 场景），方法团队策略、成本与退出迁移，验收命令 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-10-team-cost-exit，来源锚点 Roo Code 文档，算例/预算种子 5006 示例：帧长 94 B、CRC16=0xA32E、RSSI -41 dBm、退避 2 s、输入约 1126 token/输出约 326 token（示例单价折算 USD 0.000729）。
3. **事实参数与口径。** 参数与寄存器以 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 为准，写清单位、位宽与条件（如 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…）；涉及写 1 清除/只读位需回读确认。核验口径 D04-new-010：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D04-new-010：先执行 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D04-new-010）：核验 Roo Code 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D04-new-010）：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写…；次级风险请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 5006 示例：帧长 94 B、CRC16=0xA32E、RSSI -41 dBm、退避 2 s、输入约 1126 token/输出约 326 token（示例单价折算 USD 0.000729） 记录。边界记录（D04-new-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D04-new-010）：下次重跑 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D04-new-010）

以下命令按以太网 PHY/RJ45 链路与 RMII 与团队策略、成本与退出迁移的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-010）。

```bash
侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）
命令面板 Roo Code: New Task
.roo/rules 存放规则。
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
# 证据保存与校验：种子 5006 示例：帧长 94 B、CRC16=0xA32E、RSSI -41 dBm、退避 2 s、输入约 1126 token/输出约 326 token（示例单价折算 USD 0.000729）
sha256sum evidence_D04-new-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-010）

```json
{
  "tool": "Roo Code",
  "version": "2026-12 当前版本",
  "aspect": "团队策略、成本与退出迁移",
  "price_reviewed_at": "2026-12-16",
  "permission": "默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写/浏览器/执行）。",
  "data_terms": "请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。",
  "limit": "上下文包括自定义模式 prompt、文件引用、MCP 工具输出与任务历史；受模型窗口限制并支持上下文压缩。"
}
```

## 判定矩阵与证据（D04-new-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Roo Code 团队策略、成本与退出迁移拆分与验收…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「Roo Code 团队策略、成本与退出迁移拆分与验收…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「Roo Code 团队策略、成本与退出迁移拆分与验收…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「Roo Code 团队策略、成本与退出迁移拆分与验收…」核对：核验 Roo Code 官方价格/版本/许可/数据条款… | 是否满足「核验 Roo Code 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator… | 通过 / 需复核（D04-new-010） |
| 检查维度 5 | 「Roo Code 团队策略、成本与退出迁移拆分与验收…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator… | 通过 / 需复核（D04-new-010） |

## 资源与成本口径（D04-new-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1126 token / 输出约 326 token | 按示例单价折算 USD 0.000729；种子 5006 示例：帧长 94 B、CRC16=0xA32E、RSSI -41 dBm、退避 2 s、输入约 1126 token/输出约 326 token（示例单价折算 USD 0.000729） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -41 dBm，帧长 94 B，CRC16=0xA32E | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D04-new-010）

- **误区 1：** 把「默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-010）。纠正：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。（记录 D04-new-010）。
- **误区 2：** 未核对版本与来源就引用参数：Roo Code 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D04-new-010）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D04-new-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖请求直连所配置 provider；扩展不训练用户代码，但 provider…，必须保留失败输出与 diff（D04-new-010）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5006 示例：帧长 94 B、CRC16=0xA32E、RSSI -41 dBm、退避 2 s、输入约 1126 token/输出约 326 token（示例单价折算 USD 0.000729） 仅作口径说明，上板需仪器与环境记录（D04-new-010）。纠正：默认逐步批准文件修改与命令；可配置 Auto-approve 与只读模式；不同 mode 可限制可用工具组（读/写…（记录 D04-new-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-010）。纠正：请求直连所配置 provider；扩展不训练用户代码，但 provider 条款各异，需核对所选端点与区域。（记录 D04-new-010）。

## 验收核对表（D04-new-010）

- [ ] 核验 Roo Code 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-010）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-010）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-010）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-010）
- [ ] 命令可复制复跑并记录退出码（D04-new-010）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-010）
- [ ] 已保存 `侧栏选择模式（Code/Architect/Ask/Debug/Orchestrator）` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-010）
- [ ] 已核对 Roo Code 文档的适用版本/章节并标注来源（D04-new-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-010）

## 关联页面（D04-new-010）

- 配套深化页：[r05-deepen-010-tool-10-team-cost-exit-upgrade-regression.md](r05-deepen-010-tool-10-team-cost-exit-upgrade-regression.md)
- 同模块关联：[r05-002-tool-02-permission-sandbox.md](r05-002-tool-02-permission-sandbox.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 来源与口径核对（D04-new-010）

以下来源用于「Roo Code 团队策略、成本与退出迁移拆分与验收：以太网…」 口径核对（记录 D04-new-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Roo Code 文档：[https://docs.roocode.com/](https://docs.roocode.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-010）
- Roo Code 仓库：[https://github.com/RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-010）
- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-010）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-010）

---

**上一篇**：[在LwIP/TCP 协议栈与 Socket 排错调试中核验 Cline 的Hooks 门禁与失败](./r05-009-tool-09-hooks-gates.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Kilo Code 配置与规则文件：串口 AT 模组与 UART 日志排错项目落地](./r05-011-tool-11-config-rule.md)
