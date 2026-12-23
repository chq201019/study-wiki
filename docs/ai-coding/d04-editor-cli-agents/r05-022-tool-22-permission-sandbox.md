---
title: "权限审批与网络沙箱手册：JetBrains Junie × 以太网 PHY/RJ45 链路与 RMII"
description: "围绕 JetBrains Junie 的权限审批与网络沙箱：网络抓包、串口设备、云端 broker 访问与固件烧录的权限白名单、沙箱与审批点，结合以太网 PHY/RJ45 链路与 RMII 调试给出命令、权限边界、失败回退与可复现验证（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Junie 文档 · https://www.jetbrains.com/help/junie/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "JetBrains AI 定价 · https://www.jetbrains.com/ai-ides/buy/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 权限审批与网络沙箱手册：JetBrains Junie × 以太网 PHY/RJ45 链路与 RMII

「权限审批与网络沙箱手册：JetBrains Junie × 以太网 PHY/RJ45 链路与 RMII」不假设读者已记住手册细节，因此把对象「JetBrains Junie（以太网 PHY/RJ45 链路与 RMII 场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-022）。本页按权限审批与网络沙箱组织：验收命令为 `工具窗打开 Junie，输入任务并选择 Plan/Execute`，通过标准为「核验 JetBrains Junie 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 6170 示例：帧长 58 B、CRC16=0xF3FA、RSSI -50 dBm、退避 1 s、输入约 890 token/输出约 530 token（示例单价折算 USD 0.000903）。

## 对象、参数与验收锚点：权限审批与网络沙箱手册：JetBrain…（D04-new-022）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | JetBrains Junie（以太网 PHY/RJ45 链路与 RMII 场景） · 记录 D04-new-022 |
| 主题焦点 | 围绕 JetBrains Junie 的权限审批与网络沙箱：网络抓包、串口设备、云端 broker 访问与固件烧录的权限白名单、沙箱与审批点，结合以太网 PHY/RJ45 链路与 RMII 调试给出命令、权限边界… · 记录 D04-new-022 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D04-new-022 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D04-new-022 |
| 主验证命令 | `工具窗打开 Junie，输入任务并选择 Plan/Execute` · 记录 D04-new-022 |
| 验收指标 | 核验 JetBrains Junie 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-new-022 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D04-new-022 |

## 协议参数与错误码速查：权限审批与网络沙箱手册：JetBrains…（D04-new-022）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D04-new-022） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6170 示例：帧长 58 B、CRC16=0xF3FA、RSSI -50 dBm、退避 1 s、输入约 890 token/输出约 530 token（示例单价折算 USD 0.000903） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-022 的版本、链接与复查周期 |

## 10 条具体事实（D04-new-022）

- **事实 1：** 工具身份：JetBrains Junie 属于IDE 内编码代理，厂商 JetBrains，适用版本 2026-12 当前版本（D04-new-022）
- **事实 2：** 计费事实：包含在 JetBrains AI Pro/Ultimate 与部分 IDE 订阅中，按 AI credits 计量；独立配额与超量计费以官网购买页为准。（D04-new-022）
- **事实 3：** 许可事实：专有商业软件（JetBrains 条款）。（D04-new-022）
- **事实 4：** 数据条款：代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI 企业设置控制数据留存与模型选择。（D04-new-022）
- **事实 5：** 上下文限制：读取项目索引、文件、任务上下文与 IDE 诊断；长任务以计划-执行-验证循环推进，受模型窗口限制。（D04-new-022）
- **事实 6：** 平台与模型：JetBrains 全系 IDE；支持云端模型与部分本地模型配置；提供 Junie CLI（抢先体验，以文档为准）。（D04-new-022）
- **事实 7：** 命令示例：`工具窗打开 Junie，输入任务并选择 Plan/Execute；使用 @file 引用上下文；在设置中配置 Junie 的模型与审批行为。`（D04-new-022）
- **事实 8：** 权限与沙箱：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制，需谨慎启用。（D04-new-022）
- **事实 9：** 补充能力与网络调试映射：支持项目级 Guidelines（.junie/guidelines.md 等）、自定义命令与 MCP；与 IDE 重构/测试运行器深度集成。；本页角度权限审批与网络沙箱，场景以太网 PHY/RJ45 链路与 RMII（D04-new-022）
- **事实 10：** 官方来源：Junie 文档 https://www.jetbrains.com/help/junie/；核验日期 2026-12-16（D04-new-022）

## 对象拆解与边界：权限审批与网络沙箱手册：JetBrain…（D04-new-022）

阅读「权限审批与网络沙箱手册：JetBrains Junie × 以太网 PHY/RJ45 链路与 RMII」（D04-new-022）前先确认 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按权限审批与网络沙箱收集证据并运行 `工具窗打开 Junie，输入任务并选择 Plan/Execute`。（记录 S6170-8265/1） 如果 Junie 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S6170-8265/2）

在 D04-new-022 的核查（编号 S6170-8265）中，计费事实：包含在 JetBrains AI Pro/Ultimate 与部分 IDE 订阅中，按 AI credits 计量；独立配额与超量计费以官网购买页为准。（D04-new-022）。把以下内容写入 D04-new-022 的复现记录：数据条款：代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI 企业设置控制数据留存与模型选择。（D04-new-022）（S6170-8265）。在 D04-new-022 的核查（编号 S6170-8265）中，平台与模型：JetBrains 全系 IDE；支持云端模型与部分本地模型配置；提供 Junie CLI（抢先体验，以文档为准）。（D04-new-022）。

在以太网 PHY/RJ45 链路与 RMII 任务里，命令示例：`工具窗打开 Junie，输入任务并选择 Plan/Execute；使用 @file 引用上下文；在设置中配置 Junie 的模型与审批行为。`（D04-new-022），随后用 D04-new-022/S6170-8265 的记录对照预期。把上述事实落到以太网 PHY/RJ45 链路与 RMII 场景：补充能力与网络调试映射：支持项目级 Guidelines（.junie/guidelines.md 等）、自定义命令与 MCP；与 IDE 重构/测试运行器深度集成。；本页角度权限审批与网络沙箱，场景以太网 PHY/RJ45 链路与 RMII（D04-new-022），最终以 `工具窗打开 Junie，输入任务并选择 Plan/Execute` 输出复核（D04-new-022 / S6170-8265）。示例值核对行（D04-new-022 / S6170-8265）：58 B、CRC16=0xF3FA、-50 dBm、退避 1 s、token 890/530、费用 USD 0.000903。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「权限审批与网络沙箱手册：JetBrains Junie × 以太网 PHY/RJ45 链路与 RMII」）。（记录 S6170-8265/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S6170-8265/4）

对 D04-new-022 的验收而言，10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B）；核对通过后登记 S6170-8265。面向以太网 PHY/RJ45 链路与 RMII 的交叉验证：RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms，与 S6170-8265 对应的日志/抓包时间窗一并归档（D04-new-022）。记录 D04-new-022 的关键前提：典型故障现象：link down（carrier=0）；对应 S6170-8265 的证据文件。对 D04-new-022 的预算口径（S6170-8265）：输入 890 token、输出 530 token、折算 USD 0.000903；伴随 0xF3FA/58 B/-50 dBm/1 s 的复算参数。

把「权限审批与网络沙箱手册：JetBrains Junie × 以太网 PHY/RJ45 链路与 RMII」当作一次可复跑的小工程（D04-new-022）：对象 JetBrains Junie（以太网 PHY/RJ45 链路与 RMII 场景），关键约束 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，并用权限审批与网络沙箱固定变量。（记录 S6170-8265/5） 编号 S6170-8265（D04-new-022）的算例条件：CRC16=0xF3FA，帧长 58 B，信号 -50 dBm，重试退避 1 s，预算 890+530 token（USD 0.000903）。遗留项须写清影响范围、临时绕过方式与到期复查日；D04-new-022 记录不得只留结论。（记录 S6170-8265/6）

记录 D04-new-022 的关键前提：典型故障现象：高速丢包/CRC 错误增长；对应 S6170-8265 的证据文件。在执行记录中补充：日志样例：E (3400) eth: phy read timeout addr=0，并由 D04-new-022 的验收清单核对（S6170-8265）。记录 D04-new-022 的关键前提：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制…；对应 S6170-8265 的证据文件。

## 关键要点（8 条）（D04-new-022）

1. **范围与完成定义。** 「权限审批与网络沙箱手册：JetBrains Junie × 以太网 PHY/RJ45 链路与 RMII」的第一约束是边界：对象 JetBrains Junie（以太网 PHY/RJ45 链路与 RMII 场景），方法权限审批与网络沙箱，禁止把示例值当实测，任何范围外优化另立任务。记录 D04-new-022：对象 JetBrains Junie（以太网 PHY/RJ45 链路与 RMII 场景），方法权限审批与网络沙箱，验收命令 `工具窗打开 Junie，输入任务并选择 Plan/Execute`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Junie 文档，噪声日志先裁剪并保留行号。本页输入标识 tool-22-permission-sandbox，来源锚点 Junie 文档，算例/预算种子 6170 示例：帧长 58 B、CRC16=0xF3FA、RSSI -50 dBm、退避 1 s、输入约 890 token/输出约 530 token（示例单价折算 USD 0.000903）。
3. **事实参数与口径。** 引用官方来源 Junie 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D04-new-022：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D04-new-022：先执行 `工具窗打开 Junie，输入任务并选择 Plan/Execute` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 JetBrains Junie 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `工具窗打开 Junie，输入任务并选择 Plan/Execute` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D04-new-022）：核验 JetBrains Junie 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D04-new-022）：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制…；次级风险代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI…。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 6170 示例：帧长 58 B、CRC16=0xF3FA、RSSI -50 dBm、退避 1 s、输入约 890 token/输出约 530 token（示例单价折算 USD 0.000903） 记录。边界记录（D04-new-022）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D04-new-022）：下次重跑 `工具窗打开 Junie，输入任务并选择 Plan/Execute`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D04-new-022）

以下命令按以太网 PHY/RJ45 链路与 RMII 与权限审批与网络沙箱的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-022）。

```bash
工具窗打开 Junie，输入任务并选择 Plan/Execute
使用 @file 引用上下文
在设置中配置 Junie 的模型与审批行为。
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
# 证据保存与校验：种子 6170 示例：帧长 58 B、CRC16=0xF3FA、RSSI -50 dBm、退避 1 s、输入约 890 token/输出约 530 token（示例单价折算 USD 0.000903）
sha256sum evidence_D04-new-022.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-022）

```json
{
  "tool": "JetBrains Junie",
  "version": "2026-12 当前版本",
  "aspect": "权限审批与网络沙箱",
  "price_reviewed_at": "2026-12-16",
  "permission": "默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制，需谨慎启用。",
  "data_terms": "代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI 企业设置控制数据留存与模型选择。",
  "limit": "读取项目索引、文件、任务上下文与 IDE 诊断；长任务以计划-执行-验证循环推进，受模型窗口限制。"
}
```

## 记录与判定表（D04-new-022）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「权限审批与网络沙箱手册：JetBrains…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「权限审批与网络沙箱手册：JetBrains…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「权限审批与网络沙箱手册：JetBrains…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「权限审批与网络沙箱手册：JetBrains…」核对：核验 JetBrains Junie 官方价格/版本/许可/数据条款… | 是否满足「核验 JetBrains Junie 官方价格/版本/许可/数据条款（2026-12-16… | 命令 `工具窗打开 Junie，输入任务并选择 Plan/Execute` 输出/日志 | 通过 / 需复核（D04-new-022） |
| 检查维度 5 | 「权限审批与网络沙箱手册：JetBrains…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `工具窗打开 Junie，输入任务并选择 Plan/Execute` 输出/日志 | 通过 / 需复核（D04-new-022） |

## 预算与权限边界表（D04-new-022）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 890 token / 输出约 530 token | 按示例单价折算 USD 0.000903；种子 6170 示例：帧长 58 B、CRC16=0xF3FA、RSSI -50 dBm、退避 1 s、输入约 890 token/输出约 530 token（示例单价折算 USD 0.000903） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -50 dBm，帧长 58 B，CRC16=0xF3FA | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-022 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D04-new-022）

- **误区 1：** 把「默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-022）。纠正：代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI…（记录 D04-new-022）。
- **误区 2：** 未核对版本与来源就引用参数：Junie 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D04-new-022）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D04-new-022）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖代码与上下文发往 JetBrains AI 服务或所选 provider…，必须保留失败输出与 diff（D04-new-022）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-022）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6170 示例：帧长 58 B、CRC16=0xF3FA、RSSI -50 dBm、退避 1 s、输入约 890 token/输出约 530 token（示例单价折算 USD 0.000903） 仅作口径说明，上板需仪器与环境记录（D04-new-022）。纠正：默认对文件修改与命令执行请求确认；可配置允许的 shell 命令与自动执行策略；Brave Mode 会放宽限制…（记录 D04-new-022）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-022）。纠正：代码与上下文发往 JetBrains AI 服务或所选 provider；企业可通过 JetBrains AI…（记录 D04-new-022）。

## 核对清单（D04-new-022）

- [ ] 核验 JetBrains Junie 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-022）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-022）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-022）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-022）
- [ ] 命令可复制复跑并记录退出码（D04-new-022）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-022）
- [ ] 已保存 `工具窗打开 Junie，输入任务并选择 Plan/Execute` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-022）
- [ ] 已核对 Junie 文档的适用版本/章节并标注来源（D04-new-022）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-022）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-022）

## 关联阅读（D04-new-022）

- 同模块关联：[r05-014-tool-14-hooks-gates.md](r05-014-tool-14-hooks-gates.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 来源与口径核对（D04-new-022）

以下来源用于「权限审批与网络沙箱手册：JetBrains Junie ×…」 口径核对（记录 D04-new-022），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Junie 文档：[https://www.jetbrains.com/help/junie/](https://www.jetbrains.com/help/junie/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-022）
- JetBrains AI 定价：[https://www.jetbrains.com/ai-ides/buy/](https://www.jetbrains.com/ai-ides/buy/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-022）
- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-022）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-022）

---

**上一篇**：[JetBrains AI Assistant 配置与规则文件：LwIP/TCP 协议栈与 Soc](./r05-021-tool-21-config-rule.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Zed 配置实录：非交互批量与多文件补丁（AT/UART）](./r05-023-tool-23-noninteractive-multifile.md)
