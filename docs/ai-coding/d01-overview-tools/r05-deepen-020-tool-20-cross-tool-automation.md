---
title: "深化：Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕 Replit Agent 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务以太网 PHY/RJ45 链路与 RMII 调试（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r05-020-tool-20-cross-tool.md"
fact_card: true
sources:
  - "Replit Agent 文档 · https://docs.replit.com/replitai/agent · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Replit 定价 · https://replit.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制——自动化脚本与批处理

「深化：Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「Replit Agent（以太网 PHY/RJ45 链路与 RMII 场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-deepen-020）。本页按自动化脚本与批处理组织：验收命令为 `在 Replit 项目点击 Agent 按钮或用提示框描述需求`，通过标准为「核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 2962 示例：帧长 90 B、CRC16=0x01F2、RSSI -87 dBm、退避 4 s、输入约 482 token/输出约 202 token（示例单价折算 USD 0.000387）。

## 场景事实卡：深化：Replit Agent 事实卡…（D01-deepen-020）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Replit Agent（以太网 PHY/RJ45 链路与 RMII 场景） · 记录 D01-deepen-020 |
| 主题焦点 | 自动化脚本与批处理：围绕 Replit Agent 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务以太网 PHY/RJ45 链路与 RMII 调试 · 记录 D01-deepen-020 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D01-deepen-020 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D01-deepen-020 |
| 主验证命令 | `在 Replit 项目点击 Agent 按钮或用提示框描述需求` · 记录 D01-deepen-020 |
| 验收指标 | 核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-deepen-020 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D01-deepen-020 |

## 协议参数与错误码速查：深化：Replit Agent 事实卡…（D01-deepen-020）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D01-deepen-020） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2962 示例：帧长 90 B、CRC16=0x01F2、RSSI -87 dBm、退避 4 s、输入约 482 token/输出约 202 token（示例单价折算 USD 0.000387） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-deepen-020 的版本、链接与复查周期 |

## 数据与来源事实（D01-deepen-020）

- **事实 1：** 工具身份：Replit Agent 属于云端一体化开发代理，厂商 Replit，适用版本 2026-12 当前在线版（D01-deepen-020）
- **事实 2：** 计费事实：随 Replit 订阅提供：Starter 免费有限额度，Core 约 20 美元/月、Teams 按席位、Enterprise 定制；Agent 用量按 credits/checkpoint…（D01-deepen-020）
- **事实 3：** 许可事实：专有商业云服务（Replit 条款）。（D01-deepen-020）
- **事实 4：** 数据条款：项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。（D01-deepen-020）
- **事实 5：** 上下文限制：Agent 读取项目文件、数据库与运行日志；上下文受会话与模型窗口限制，长任务分段 checkpoint。（D01-deepen-020）
- **事实 6：** 平台与模型：浏览器 Web IDE 与移动端；内置 Postgres、对象存储、部署与域名；模型由 Replit 托管并自动路由。（D01-deepen-020）
- **事实 7：** 命令示例：`在 Replit 项目点击 Agent 按钮或用提示框描述需求；Agent 自动创建文件并运行；通过 Shell 面板执行命令。`（D01-deepen-020）
- **事实 8：** 权限与沙箱：Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认，建议在分支/副本中试验。（D01-deepen-020）
- **事实 9：** 补充能力与网络调试映射：适合快速原型、Web 应用与教学；Checkpoint 可回滚到历史版本，团队版提供协作与权限管理。；本页角度自动化脚本与批处理，场景以太网 PHY/RJ45 链路与 RMII（D01-deepen-020）
- **事实 10：** 官方来源：Replit Agent 文档 https://docs.replit.com/replitai/agent；核验日期 2026-12-16（D01-deepen-020）

## 场景拆解与适用边界：深化：Replit Agent 事实卡…（D01-deepen-020）

本页 D01-deepen-020 的讨论边界限定在 Replit Agent（以太网 PHY/RJ45 链路与 RMII 场景）：不做无关 refactor，只围绕自动化脚本与批处理收集可验证证据，种子 2962 示例：帧长 90 B、CRC16=0x01F2、RSSI -87 dBm、退避 4 s、输入约 482 token/输出约 202 token（示例单价折算 USD 0.000387）。（记录 S2962-2661/1） 事实依据来自 Replit Agent 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…。（记录 S2962-2661/2）

现场核对项（D01-deepen-020）：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full，同时保留 S2962-2661 的原始输出。检查 D01-deepen-020 时不要漏掉：日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d；把它对应到编号 S2962-2661 的命令输出。将项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款列为 D01-deepen-020 的必填证据（编号 S2962-2661）。

从以太网 PHY/RJ45 链路与 RMII 的观测点出发，RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；D01-deepen-020 的复跑结果记入 S2962-2661。从风险控制角度，核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16）；在 D01-deepen-020 中把它写成失败注入或回归用例（S2962-2661）。本页 S2962-2661 复算样例：0x01F2（CRC16）、90 B 载荷、-87 dBm、4 s、482/202 token、USD 0.000387，记录于 D01-deepen-020。

如果 Replit Agent 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S2962-2661/3） 记录 D01-deepen-020 的下一步：按 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 复跑并保存输出；若仍失败，把 Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认，建议在分支… 写成最小反例。（记录 S2962-2661/4）

在 D01-deepen-020 的证据表中补一行：只读/写操作权限分级并测试拒绝越界（编号 S2962-2661）。另一条可核验信息：核对官方文档、版本与价格/许可字段；它决定以太网 PHY/RJ45 链路与 RMII 的排错顺序与回退点（D01-deepen-020 / S2962-2661）（补充：见「深化：Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制——自动化脚本与批处理」）。复核 D01-deepen-020 时逐字确认：用网络调试任务验证命令与输出（S2962-2661）。示例值核对行（D01-deepen-020 / S2962-2661）：90 B、CRC16=0x01F2、-87 dBm、退避 4 s、token 482/202、费用 USD 0.000387。

「深化：Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制——自动化脚本与批处理」是 D01-deepen-020 的核心记录：对象 Replit Agent（以太网 PHY/RJ45 链路与 RMII 场景），方法自动化脚本与批处理，所有数值均标注来源/测试条件，种子 2962 示例：帧长 90 B、CRC16=0x01F2、RSSI -87 dBm、退避 4 s、输入约 482 token/输出约 202 token（示例单价折算 USD 0.000387）。（记录 S2962-2661/5） 本页 S2962-2661 复算样例：0x01F2（CRC16）、90 B 载荷、-87 dBm、4 s、482/202 token、USD 0.000387，记录于 D01-deepen-020。遗留项须写清影响范围、临时绕过方式与到期复查日；D01-deepen-020 记录不得只留结论。（记录 S2962-2661/6）

围绕 D01-deepen-020，计费事实：随 Replit 订阅提供：Starter 免费有限额度，Core 约 20 美元/月、Teams 按席位、Enterprise 定制；Agent 用量按 credits/checkpoint…（D01-deepen-020）；该条对应记录编号 S2962-2661。在执行记录中补充：数据条款：项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。（D01-deepen-020），并由 D01-deepen-020 的验收清单核对（S2962-2661）。现场记录要点：平台与模型：浏览器 Web IDE 与移动端；内置 Postgres、对象存储、部署与域名；模型由 Replit 托管并自动路由。（D01-deepen-020）；填写时附上 D01-deepen-020 与编号 S2962-2661。

## 落地步骤要点（8 条）（D01-deepen-020）

1. **范围与完成定义。** 「深化：Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制——自动化脚本与批处理」的第一约束是边界：对象 Replit Agent（以太网 PHY/RJ45 链路与 RMII 场景），方法自动化脚本与批处理，禁止把示例值当实测，任何范围外优化另立任务。记录 D01-deepen-020：对象 Replit Agent（以太网 PHY/RJ45 链路与 RMII 场景），方法自动化脚本与批处理，验收命令 `在 Replit 项目点击 Agent 按钮或用提示框描述需求`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Replit Agent 文档，噪声日志先裁剪并保留行号。本页输入标识 tool-20-cross-tool-automation，来源锚点 Replit Agent 文档，算例/预算种子 2962 示例：帧长 90 B、CRC16=0x01F2、RSSI -87 dBm、退避 4 s、输入约 482 token/输出约 202 token（示例单价折算 USD 0.000387）。
3. **事实参数与口径。** 引用官方来源 Replit Agent 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D01-deepen-020：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D01-deepen-020：先执行 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D01-deepen-020）：核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认，建议在分支…；次级风险：项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。两者都应写成反例/失败注入并加入回归集。反例记录（D01-deepen-020）：Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认，建议在分支…；次级风险项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 2962 示例：帧长 90 B、CRC16=0x01F2、RSSI -87 dBm、退避 4 s、输入约 482 token/输出约 202 token（示例单价折算 USD 0.000387） 记录。边界记录（D01-deepen-020）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D01-deepen-020）：下次重跑 `在 Replit 项目点击 Agent 按钮或用提示框描述需求`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D01-deepen-020）

以下命令按以太网 PHY/RJ45 链路与 RMII 与自动化脚本与批处理的路径改写后执行，输出与版本需保存到证据目录（记录 D01-deepen-020）（补充：见「深化：Replit Agent 事实卡：跨工具同任务对照的价格、许可、权限与限制——自动化脚本与批处理」）。

```bash
在 Replit 项目点击 Agent 按钮或用提示框描述需求
Agent 自动创建文件并运行
通过 Shell 面板执行命令。
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
# 证据保存与校验：种子 2962 示例：帧长 90 B、CRC16=0x01F2、RSSI -87 dBm、退避 4 s、输入约 482 token/输出约 202 token（示例单价折算 USD 0.000387）
sha256sum evidence_D01-deepen-020.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-deepen-020）

```json
{
  "tool": "Replit Agent",
  "version": "2026-12 当前在线版",
  "aspect": "自动化脚本与批处理",
  "price_reviewed_at": "2026-12-16",
  "permission": "Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认，建议在分支/副本中试验。",
  "data_terms": "项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。",
  "limit": "Agent 读取项目文件、数据库与运行日志；上下文受会话与模型窗口限制，长任务分段 checkpoint。"
}
```

## 核对、判定与证据矩阵（D01-deepen-020）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Replit Agent 事实卡…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：Replit Agent 事实卡…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：Replit Agent 事实卡…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：Replit Agent 事实卡…」核对：核验 Replit Agent 官方价格/版本/许可/数据条款… | 是否满足「核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 输出/日志 | 通过 / 需复核（D01-deepen-020） |
| 检查维度 5 | 「深化：Replit Agent 事实卡…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 输出/日志 | 通过 / 需复核（D01-deepen-020） |

## token/重试预算表（D01-deepen-020）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 482 token / 输出约 202 token | 按示例单价折算 USD 0.000387；种子 2962 示例：帧长 90 B、CRC16=0x01F2、RSSI -87 dBm、退避 4 s、输入约 482 token/输出约 202 token（示例单价折算 USD 0.000387） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -87 dBm，帧长 90 B，CRC16=0x01F2 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-deepen-020 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D01-deepen-020）

- **误区 1：** 把「Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-deepen-020）。纠正：项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。（记录 D01-deepen-020）。
- **误区 2：** 未核对版本与来源就引用参数：Replit Agent 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D01-deepen-020）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D01-deepen-020）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设…，必须保留失败输出与 diff（D01-deepen-020）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-deepen-020）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2962 示例：帧长 90 B、CRC16=0x01F2、RSSI -87 dBm、退避 4 s、输入约 482 token/输出约 202 token（示例单价折算 USD 0.000387） 仅作口径说明，上板需仪器与环境记录（D01-deepen-020）。纠正：Agent 在 Replit 云容器运行，可读写项目与数据库；生产部署与 secrets 需人工确认，建议在分支…（记录 D01-deepen-020）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-deepen-020）。纠正：项目与数据存于 Replit 云端，公开/私有 Repl 可见性可设；训练与留存按隐私政策，企业需核对团队数据条款。（记录 D01-deepen-020）。

## 签字前检查（D01-deepen-020）

- [ ] 核验 Replit Agent 官方价格/版本/许可/数据条款（2026-12-16）（D01-deepen-020）
- [ ] 规则文件/配置与当前版本字段一致（D01-deepen-020）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-deepen-020）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-deepen-020）
- [ ] 命令可复制复跑并记录退出码（D01-deepen-020）
- [ ] 团队席位/预算/退出迁移有记录（D01-deepen-020）
- [ ] 已保存 `在 Replit 项目点击 Agent 按钮或用提示框描述需求` 的原始输出、退出码与版本/日期（2026-12-16）（D01-deepen-020）
- [ ] 已核对 Replit Agent 文档的适用版本/章节并标注来源（D01-deepen-020）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-deepen-020）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-deepen-020）

## 相关页面（D01-deepen-020）

- 基础页：[r05-020-tool-20-cross-tool.md](r05-020-tool-20-cross-tool.md)
- 同模块关联：[r05-deepen-025-tool-25-egress-offline-routing-context.md](r05-deepen-025-tool-25-egress-offline-routing-context.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与核验日期（D01-deepen-020）

以下来源用于「深化：Replit Agent 事实卡：跨工具同任务对照的价格…」 口径核对（记录 D01-deepen-020），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Replit Agent 文档：[https://docs.replit.com/replitai/agent](https://docs.replit.com/replitai/agent)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-020）
- Replit 定价：[https://replit.com/pricing](https://replit.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-020）
- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-020）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-020）

---

**上一篇**：[Devin 在 Wi-Fi/BLE/MQTT 项目中的版本升级回归要点——弱网与并发压测](./r05-deepen-019-tool-19-upgrade-regression-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[JetBrains AI Assistant 失败案例复盘核对表：版本、命令与数据边界—](./r05-deepen-021-tool-21-failure-postmortem-handoff.md)
