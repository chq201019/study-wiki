---
title: "Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制"
description: "核验 Replit Agent 在跨工具同任务对照上的事实与边界，并映射到以太网 PHY/RJ45 链路与 RMII 调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Replit Agent 文档 · https://docs.replit.com/replitai/agent · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Replit 定价 · https://replit.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制

「Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制」不假设读者已记住手册细节，因此把对象「Replit Agent（以太网 PHY/RJ45 链路与 RMII 场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-new-020）。本页按跨工具同任务对照组织：验收命令为 `在 Replit 项目点击 Agent 按钮或用提示框描述需求`，通过标准为「核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 2949 示例：帧长 77 B、CRC16=0xD3F5、RSSI -74 dBm、退避 16 s、输入约 469 token/输出约 189 token（示例单价折算 USD 0.000367）。

## 事实速查与参数表：Replit Agent 事实卡…（D01-new-020）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Replit Agent（以太网 PHY/RJ45 链路与 RMII 场景） · 记录 D01-new-020 |
| 主题焦点 | 核验 Replit Agent 在跨工具同任务对照上的事实与边界，并映射到以太网 PHY/RJ45 链路与 RMII 调试任务：价格、许可、数据条款、上下文限制、命令、权限沙箱与官方来源（核验日期… · 记录 D01-new-020 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D01-new-020 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D01-new-020 |
| 主验证命令 | `在 Replit 项目点击 Agent 按钮或用提示框描述需求` · 记录 D01-new-020 |
| 验收指标 | 核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-new-020 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D01-new-020 |

## 关键字段与命令速查表：Replit Agent 事实卡…（D01-new-020）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D01-new-020） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2949 示例：帧长 77 B、CRC16=0xD3F5、RSSI -74 dBm、退避 16 s、输入约 469 token/输出约 189 token（示例单价折算 USD 0.000367） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-new-020 的版本、链接与复查周期 |

## 本页事实清单（D01-new-020）

- **事实 1：** 工具身份：Replit Agent 属于云端一体化开发代理，厂商 Replit，适用版本 2026-12 当前在线版（D01-new-020）
- **事实 2：** 计费事实：随 Replit 订阅提供：Starter 免费有限额度，Core 约 20 美元/月、Teams 按席位、Enterprise 定制；Agent 用量按 credits/checkpoint…（D01-new-020）
- **事实 3：** 许可事实：专有商业云服务（Replit 条款）。（D01-new-020）
- **事实 4：** 数据条款：项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。（D01-new-020）
- **事实 5：** 上下文限制：Agent 读取项目文件、数据库与运行日志；上下文受会话与模型窗口限制，长任务分段 checkpoint。（D01-new-020）
- **事实 6：** 平台与模型：浏览器 Web IDE 与移动端；内置 Postgres、对象存储、部署与域名；模型由 Replit 托管并自动路由。（D01-new-020）
- **事实 7：** 命令示例：`在 Replit 项目点击 Agent 按钮或用提示框描述需求；Agent 自动创建文件并运行；通过 Shell 面板执行命令。`（D01-new-020）
- **事实 8：** 权限与沙箱：Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认，建议在分支/副本中试验。（D01-new-020）
- **事实 9：** 补充能力与网络调试映射：适合快速原型、Web 应用与教学；Checkpoint 可回滚到历史版本，团队版提供协作与权限管理。；本页角度跨工具同任务对照，场景以太网 PHY/RJ45 链路与 RMII（D01-new-020）
- **事实 10：** 官方来源：Replit Agent 文档 https://docs.replit.com/replitai/agent；核验日期 2026-12-16（D01-new-020）

## 适用场景与风险边界：Replit Agent 事实卡…（D01-new-020）

D01-new-020 记录的对象为 Replit Agent（以太网 PHY/RJ45 链路与 RMII 场景），主验证命令 `在 Replit 项目点击 Agent 按钮或用提示框描述需求`；本文用跨工具同任务对照组织事实、操作与反例，种子 2949 示例：帧长 77 B、CRC16=0xD3F5、RSSI -74 dBm、退避 16 s、输入约 469 token/输出约 189 token（示例单价折算 USD 0.000367）。（记录 S2949-4178/1） 每条结论都对应 Replit Agent 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D01-new-020）。（记录 S2949-4178/2）

记录 D01-new-020 的关键前提：上下文限制：Agent 读取项目文件、数据库与运行日志；上下文受会话与模型窗口限制，长任务分段 checkpoint。（D01-new-020）；对应 S2949-4178 的证据文件。现场记录要点：命令示例：`在 Replit 项目点击 Agent 按钮或用提示框描述需求；Agent 自动创建文件并运行；通过 Shell 面板执行命令（补充：见「Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制」）。`（D01-new-020）；填写时附上 D01-new-020 与编号 S2949-4178。本页证据要求写明：补充能力与网络调试映射：适合快速原型、Web 应用与教学；Checkpoint 可回滚到历史版本，团队版提供协作与权限管理。；本页角度跨工具同任务对照，场景以太网 PHY/RJ45 链路与 RMII（D01-new-020），并据此记录 S2949-4178。

结合跨工具同任务对照，官方来源：Replit Agent 文档 https://docs.replit.com/replitai/agent；核验日期 2026-12-16（D01-new-020）；若与预期不符，按 S2949-4178 回到原始证据定位（D01-new-020）。结合以太网 PHY/RJ45 链路与 RMII 的现场条件，BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05；在 D01-new-020 中以 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 复验并登记 S2949-4178。示例值核对行（D01-new-020 / S2949-4178）：77 B、CRC16=0xD3F5、-74 dBm、退避 16 s、token 469/189、费用 USD 0.000367（补充：见「Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制」）。

若日志或抓包与预期不符，先复核 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 与版本信息，再调整假设（D01-new-020）（补充：见「Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制」）。（记录 S2949-4178/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S2949-4178/4）

对 D01-new-020 的验收而言，STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3；核对通过后登记 S2949-4178。执行跨工具同任务对照时注意：典型故障现象：link up 但 ping 不通；最终由 D01-new-020 的清单核验（S2949-4178）。在 D01-new-020 的核查（编号 S2949-4178）中，日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full。示例值核对行（D01-new-020 / S2949-4178）：77 B、CRC16=0xD3F5、-74 dBm、退避 16 s、token 469/189、费用 USD 0.000367（补充：见「Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制」）。

页面 D01-new-020 以 Replit Agent（以太网 PHY/RJ45 链路与 RMII 场景） 为中心，不做范围外改动；主线跨工具同任务对照，种子 2949 示例：帧长 77 B、CRC16=0xD3F5、RSSI -74 dBm、退避 16 s、输入约 469 token/输出约 189 token（示例单价折算 USD 0.000367）。（记录 S2949-4178/5） 对 D01-new-020 的预算口径（S2949-4178）：输入 469 token、输出 189 token、折算 USD 0.000367；伴随 0xD3F5/77 B/-74 dBm/16 s 的复算参数。本页算例/预算口径：种子 2949 示例：帧长 77 B、CRC16=0xD3F5、RSSI -74 dBm、退避 16 s、输入约 469 token/输出约 189 token（示例单价折算 USD 0.000367）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S2949-4178/6）

对 D01-new-020 而言，日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d，这是后续判定与回归的依据（S2949-4178）。面向以太网 PHY/RJ45 链路与 RMII，项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款；若偏差超阈值，按 D01-new-020 的步骤回退（S2949-4178）。本页证据要求写明：把工具默认权限当最小授权，未审查外发与记录，并据此记录 S2949-4178。

## 核心操作要点（8 条）（D01-new-020）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 的退出码/摘要，再决定是否修改配置或代码。记录 D01-new-020：对象 Replit Agent（以太网 PHY/RJ45 链路与 RMII 场景），方法跨工具同任务对照，验收命令 `在 Replit 项目点击 Agent 按钮或用提示框描述需求`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Replit Agent 文档，噪声日志先裁剪并保留行号。本页输入标识 tool-20-cross-tool，来源锚点 Replit Agent 文档，算例/预算种子 2949 示例：帧长 77 B、CRC16=0xD3F5、RSSI -74 dBm、退避 16 s、输入约 469 token/输出约 189 token（示例单价折算 USD 0.000367）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 2949 示例：帧长 77 B、CRC16=0xD3F5、RSSI -74 dBm、退避 16 s、输入约 469 token/输出约 189 token（示例单价折算 USD 0.000367） 仅用于说明计算口径。核验口径 D01-new-020：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D01-new-020：先执行 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D01-new-020）：核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D01-new-020）：Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认，建议在分支…；次级风险项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D01-new-020）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D01-new-020）：下次重跑 `在 Replit 项目点击 Agent 按钮或用提示框描述需求`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D01-new-020）

以下命令按以太网 PHY/RJ45 链路与 RMII 与跨工具同任务对照的路径改写后执行，输出与版本需保存到证据目录（记录 D01-new-020）（补充：见「Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制」）。

```bash
在 Replit 项目点击 Agent 按钮或用提示框描述需求
Agent 自动创建文件并运行
通过 Shell 面板执行命令。
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
# 证据保存与校验：种子 2949 示例：帧长 77 B、CRC16=0xD3F5、RSSI -74 dBm、退避 16 s、输入约 469 token/输出约 189 token（示例单价折算 USD 0.000367）
sha256sum evidence_D01-new-020.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-new-020）

```json
{
  "tool": "Replit Agent",
  "version": "2026-12 当前在线版",
  "aspect": "跨工具同任务对照",
  "price_reviewed_at": "2026-12-16",
  "permission": "Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认，建议在分支/副本中试验。",
  "data_terms": "项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。",
  "limit": "Agent 读取项目文件、数据库与运行日志；上下文受会话与模型窗口限制，长任务分段 checkpoint。"
}
```

## 核对、判定与证据矩阵（D01-new-020）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Replit Agent 事实卡：跨工具同任务对照的…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「Replit Agent 事实卡：跨工具同任务对照的…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「Replit Agent 事实卡：跨工具同任务对照的…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「Replit Agent 事实卡：跨工具同任务对照的…」核对：核验 Replit Agent 官方价格/版本/许可/数据条款… | 是否满足「核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 输出/日志 | 通过 / 需复核（D01-new-020） |
| 检查维度 5 | 「Replit Agent 事实卡：跨工具同任务对照的…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 输出/日志 | 通过 / 需复核（D01-new-020） |

## 预算、重试与时间口径（D01-new-020）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 469 token / 输出约 189 token | 按示例单价折算 USD 0.000367；种子 2949 示例：帧长 77 B、CRC16=0xD3F5、RSSI -74 dBm、退避 16 s、输入约 469 token/输出约 189 token（示例单价折算 USD 0.000367） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -74 dBm，帧长 77 B，CRC16=0xD3F5 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-new-020 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D01-new-020）

- **误区 1：** 把「Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-new-020）。纠正：项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。（记录 D01-new-020）。
- **误区 2：** 未核对版本与来源就引用参数：Replit Agent 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D01-new-020）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D01-new-020）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设…，必须保留失败输出与 diff（D01-new-020）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-new-020）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2949 示例：帧长 77 B、CRC16=0xD3F5、RSSI -74 dBm、退避 16 s、输入约 469 token/输出约 189 token（示例单价折算 USD 0.000367） 仅作口径说明，上板需仪器与环境记录（D01-new-020）。纠正：Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认，建议在分支…（记录 D01-new-020）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-new-020）。纠正：项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。（记录 D01-new-020）。

## 核对清单（D01-new-020）

- [ ] 核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16）（D01-new-020）
- [ ] 规则文件/配置与当前版本字段一致（D01-new-020）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-new-020）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-new-020）
- [ ] 命令可复制复跑并记录退出码（D01-new-020）
- [ ] 团队席位/预算/退出迁移有记录（D01-new-020）
- [ ] 已保存 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 的原始输出、退出码与版本/日期（2026-12-16）（D01-new-020）
- [ ] 已核对 Replit Agent 文档的适用版本/章节并标注来源（D01-new-020）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-new-020）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-new-020）

## 参考与互链（D01-new-020）

- 配套深化页：[r05-deepen-020-tool-20-cross-tool-automation.md](r05-deepen-020-tool-20-cross-tool-automation.md)
- 同模块关联：[r05-001-tool-01-egress-offline.md](r05-001-tool-01-egress-offline.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与口径核对（D01-new-020）

以下来源用于「Replit Agent 事实卡：跨工具同任务对照的价格、许可…」 口径核对（记录 D01-new-020），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Replit Agent 文档：[https://docs.replit.com/replitai/agent](https://docs.replit.com/replitai/agent)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-020）
- Replit 定价：[https://replit.com/pricing](https://replit.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-020）
- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-020）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-new-020）

---

**上一篇**：[Devin 在 Wi-Fi/BLE/MQTT 项目中的版本升级回归要点](./r05-019-tool-19-upgrade-regression.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[JetBrains AI Assistant 失败案例复盘核对表：版本、命令与数据边界](./r05-021-tool-21-failure-postmortem.md)
