---
title: "深化：Windsurf 事实卡：跨工具同任务对照（网络/协议调试边界）——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕 Windsurf 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务以太网 PHY/RJ45 链路与 RMII 调试（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d01", "总览与工具选型", "工具事实卡", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d01-overview-tools/r05-008-tool-08-cross-tool.md"
fact_card: true
sources:
  - "Windsurf 文档 · https://docs.windsurf.com/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Windsurf 定价 · https://windsurf.com/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Windsurf 事实卡：跨工具同任务对照（网络/协议调试边界）——自动化脚本与批处理

「深化：Windsurf 事实卡：跨工具同任务对照（网络/协议调试边界）——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「Windsurf（以太网 PHY/RJ45 链路与 RMII 场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D01-deepen-008）。本页按自动化脚本与批处理组织：验收命令为 `Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）`，通过标准为「核验 Windsurf 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 1798 示例：帧长 126 B、CRC16=0xB126、RSSI -78 dBm、退避 8 s、输入约 718 token/输出约 478 token（示例单价折算 USD 0.000789）。

## 本页信息卡：深化：Windsurf 事实卡…（D01-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Windsurf（以太网 PHY/RJ45 链路与 RMII 场景） · 记录 D01-deepen-008 |
| 主题焦点 | 自动化脚本与批处理：围绕 Windsurf 补齐失败案例、跨工具同任务对比、权限/数据边界核对与团队落地清单，服务以太网 PHY/RJ45 链路与 RMII 调试 · 记录 D01-deepen-008 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D01-deepen-008 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D01-deepen-008 |
| 主验证命令 | `Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）` · 记录 D01-deepen-008 |
| 验收指标 | 核验 Windsurf 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D01-deepen-008 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D01-deepen-008 |

## 硬件/网络参数速查：深化：Windsurf 事实卡…（D01-deepen-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D01-deepen-008） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1798 示例：帧长 126 B、CRC16=0xB126、RSSI -78 dBm、退避 8 s、输入约 718 token/输出约 478 token（示例单价折算 USD 0.000789） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D01-deepen-008 的版本、链接与复查周期 |

## 本页事实清单（D01-deepen-008）

- **事实 1：** 工具身份：Windsurf 属于AI 编辑器 / 代理 IDE，厂商 Windsurf (原 Codeium)，适用版本 2026-12 当前版本（D01-deepen-008）
- **事实 2：** 计费事实：Free 档含基础补全与额度；Pro 约 15 美元/月、Teams 约 30 美元/用户/月、Enterprise 按席位报价，按 credit/请求计量，以官网为准。（D01-deepen-008）
- **事实 3：** 许可事实：专有商业软件（Windsurf 服务条款）；客户端闭源。（D01-deepen-008）
- **事实 4：** 数据条款：个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离、零留存选项与审计，需企业协议确认。（D01-deepen-008）
- **事实 5：** 上下文限制：上下文来自代码库索引、Cascade 会话与 Memories；模型窗口决定单轮上限，长任务可新建会话并携带摘要。（D01-deepen-008）
- **事实 6：** 平台与模型：macOS、Linux、Windows；模型含 OpenAI、Anthropic、Google 等与自动路由；提供 JetBrains/VS Code 插件与 Cascade 代理…（D01-deepen-008）
- **事实 7：** 命令示例：`Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）；Ctrl+I 内联编辑；终端命令 windsurf . 打开项目。`（D01-deepen-008）
- **事实 8：** 权限与沙箱：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式；支持工作区规则与 .windsurfrules。（D01-deepen-008）
- **事实 9：** 补充能力与网络调试映射：支持 Memories、Rules、Workflows 与 MCP；多文件编辑在 Cascade 中以 diff 预览确认。；本页角度自动化脚本与批处理，场景以太网 PHY/RJ45 链路与 RMII（D01-deepen-008）
- **事实 10：** 官方来源：Windsurf 文档 https://docs.windsurf.com/；核验日期 2026-12-16（D01-deepen-008）

## 工程场景与边界条件：深化：Windsurf 事实卡…（D01-deepen-008）

围绕「深化：Windsurf 事实卡：跨工具同任务对照（网络/协议调试边界）——自动化脚本与批处理」（记录 D01-deepen-008），工程对象是 Windsurf（以太网 PHY/RJ45 链路与 RMII 场景），本轮用自动化脚本与批处理把现象、证据与验收拆成可复跑步骤，种子 1798 示例：帧长 126 B、CRC16=0xB126、RSSI -78 dBm、退避 8 s、输入约 718 token/输出约 478 token（示例单价折算 USD 0.000789）。（记录 S1798-1699/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S1798-1699/2）

现场核对项（D01-deepen-008）：工具身份：Windsurf 属于AI 编辑器 / 代理 IDE，厂商 Windsurf (原 Codeium)，适用版本 2026-12 当前版本（D01-deepen-008），同时保留 S1798-1699 的原始输出。现场记录要点：许可事实：专有商业软件（Windsurf 服务条款）；客户端闭源。（D01-deepen-008）；填写时附上 D01-deepen-008 与编号 S1798-1699。对 D01-deepen-008 而言，上下文限制：上下文来自代码库索引、Cascade 会话与 Memories；模型窗口决定单轮上限，长任务可新建会话并携带摘要。（D01-deepen-008），这是后续判定与回归的依据（S1798-1699）。

在执行记录中补充：平台与模型：macOS、Linux、Windows；模型含 OpenAI、Anthropic、Google 等与自动路由；提供 JetBrains/VS Code 插件与 Cascade 代理…（D01-deepen-008），并由 D01-deepen-008 的验收清单核对（S1798-1699）。结合自动化脚本与批处理，权限与沙箱：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式；支持工作区规则与 .windsurfrules。（D01-deepen-008）；若与预期不符，按 S1798-1699 回到原始证据定位（D01-deepen-008）。本页 D01-deepen-008 的种子算例（S1798-1699）：帧长 126 B、CRC16=0xB126、RSSI -78 dBm、退避 8 s、输入约 718 token/输出约 478 token（USD 0.000789）。

把正常与异常现象都转为可判定条目，并保存到以太网 PHY/RJ45 链路与 RMII 的证据目录；参数 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…（补充：见「深化：Windsurf 事实卡：跨工具同任务对照（网络/协议调试边界）——自动化脚本与批处理」）。（记录 S1798-1699/3） 关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写。（记录 S1798-1699/4）

将官方来源：Windsurf 文档 https://docs.windsurf.com/；核验日期 2026-12-16（D01-deepen-008） 列为 D01-deepen-008 的必填证据（编号 S1798-1699）。面向以太网 PHY/RJ45 链路与 RMII 的交叉验证：BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05，与 S1798-1699 对应的日志/抓包时间窗一并归档（D01-deepen-008）。围绕 D01-deepen-008，STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3；该条对应记录编号 S1798-1699。记录 D01-deepen-008/S1798-1699 的示例参数：126 B 帧、0xB126 校验、-78 dBm、8 s 退避、718/478 token（USD 0.000789）。

面向以太网 PHY/RJ45 链路与 RMII 的「深化：Windsurf 事实卡：跨工具同任务对照（网络/协议调试边界）——自动化脚本与批处理」（D01-deepen-008）：先列自动化脚本与批处理的输入/输出与判定阈值，再运行 `Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）` 对照结果。（记录 S1798-1699/5） 示例值核对行（D01-deepen-008 / S1798-1699）：126 B、CRC16=0xB126、-78 dBm、退避 8 s、token 718/478、费用 USD 0.000789。完成后把本页 D01-deepen-008 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S1798-1699/6）

在 D01-deepen-008 的核查（编号 S1798-1699）中，典型故障现象：link up 但 ping 不通。执行自动化脚本与批处理时注意：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full；最终由 D01-deepen-008 的清单核验（S1798-1699）。对 D01-deepen-008 而言，日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d，这是后续判定与回归的依据（S1798-1699）。

## 核心操作要点（8 条）（D01-deepen-008）

1. **范围与完成定义。** 处理「深化：Windsurf 事实卡：跨工具同任务对照（网络/协议调试边界）——自动化脚本与批处理」时先固定完成定义：以 `Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）` 复跑并满足「核验 Windsurf 官方价格/版本/许可/数据条款（2026-12-16）」，改动范围限定在 Windsurf（以太网 PHY/RJ45 链路与 RMII 场景），不顺手修改无关模块。记录 D01-deepen-008：对象 Windsurf（以太网 PHY/RJ45 链路与 RMII 场景），方法自动化脚本与批处理，验收命令 `Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）`。
2. **输入证据与上下文。** 把 Windsurf 文档的适用版本、章节与本地 `Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 tool-08-cross-tool-automation，来源锚点 Windsurf 文档，算例/预算种子 1798 示例：帧长 126 B、CRC16=0xB126、RSSI -78 dBm、退避 8 s、输入约 718 token/输出约 478 token（示例单价折算 USD 0.000789）。
3. **事实参数与口径。** 参数与寄存器以 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 为准，写清单位、位宽与条件（如 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…）；涉及写 1 清除/只读位需回读确认。核验口径 D01-deepen-008：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D01-deepen-008：先执行 `Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 Windsurf 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D01-deepen-008）：核验 Windsurf 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D01-deepen-008）：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式；支持工作区规则与…；次级风险个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离、零留存选项与审计…。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 1798 示例：帧长 126 B、CRC16=0xB126、RSSI -78 dBm、退避 8 s、输入约 718 token/输出约 478 token（示例单价折算 USD 0.000789） 记录。边界记录（D01-deepen-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D01-deepen-008）：下次重跑 `Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D01-deepen-008）

以下命令按以太网 PHY/RJ45 链路与 RMII 与自动化脚本与批处理的路径改写后执行，输出与版本需保存到证据目录（记录 D01-deepen-008）（补充：见「深化：Windsurf 事实卡：跨工具同任务对照（网络/协议调试边界）——自动化脚本与批处理」）。

```bash
Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）
Ctrl+I 内联编辑
终端命令 windsurf . 打开项目。
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
# 证据保存与校验：种子 1798 示例：帧长 126 B、CRC16=0xB126、RSSI -78 dBm、退避 8 s、输入约 718 token/输出约 478 token（示例单价折算 USD 0.000789）
sha256sum evidence_D01-deepen-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D01-deepen-008）

```json
{
  "tool": "Windsurf",
  "version": "2026-12 当前版本",
  "aspect": "自动化脚本与批处理",
  "price_reviewed_at": "2026-12-16",
  "permission": "Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式；支持工作区规则与 .windsurfrules。",
  "data_terms": "个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离、零留存选项与审计，需企业协议确认。",
  "limit": "上下文来自代码库索引、Cascade 会话与 Memories；模型窗口决定单轮上限，长任务可新建会话并携带摘要。"
}
```

## 风险与证据矩阵（D01-deepen-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Windsurf 事实卡：跨工具同任务对照…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：Windsurf 事实卡：跨工具同任务对照…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：Windsurf 事实卡：跨工具同任务对照…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：Windsurf 事实卡：跨工具同任务对照…」核对：核验 Windsurf 官方价格/版本/许可/数据条款… | 是否满足「核验 Windsurf 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L… | 通过 / 需复核（D01-deepen-008） |
| 检查维度 5 | 「深化：Windsurf 事实卡：跨工具同任务对照…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L… | 通过 / 需复核（D01-deepen-008） |

## 时间窗口与预算（D01-deepen-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 718 token / 输出约 478 token | 按示例单价折算 USD 0.000789；种子 1798 示例：帧长 126 B、CRC16=0xB126、RSSI -78 dBm、退避 8 s、输入约 718 token/输出约 478 token（示例单价折算 USD 0.000789） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -78 dBm，帧长 126 B，CRC16=0xB126 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D01-deepen-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D01-deepen-008）

- **误区 1：** 把「Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D01-deepen-008）。纠正：个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离、零留存选项与审计，需企业协议确认…（记录 D01-deepen-008）。
- **误区 2：** 未核对版本与来源就引用参数：Windsurf 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D01-deepen-008）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D01-deepen-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise…，必须保留失败输出与 diff（D01-deepen-008）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D01-deepen-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1798 示例：帧长 126 B、CRC16=0xB126、RSSI -78 dBm、退避 8 s、输入约 718 token/输出约 478 token（示例单价折算 USD 0.000789） 仅作口径说明，上板需仪器与环境记录（D01-deepen-008）。纠正：Cascade 默认询问终端命令与文件写入，可设置 allow/deny 列表与终端安全模式；支持工作区规则与…（记录 D01-deepen-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D01-deepen-008）。纠正：个人档数据是否用于训练依隐私设置与条款；Teams/Enterprise 提供数据隔离、零留存选项与审计，需企业协议确认…（记录 D01-deepen-008）。

## 签字前检查（D01-deepen-008）

- [ ] 核验 Windsurf 官方价格/版本/许可/数据条款（2026-12-16）（D01-deepen-008）
- [ ] 规则文件/配置与当前版本字段一致（D01-deepen-008）
- [ ] 只读/写操作权限分级并测试拒绝越界（D01-deepen-008）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D01-deepen-008）
- [ ] 命令可复制复跑并记录退出码（D01-deepen-008）
- [ ] 团队席位/预算/退出迁移有记录（D01-deepen-008）
- [ ] 已保存 `Cascade 面板快捷键 Ctrl+L（Windows/Linux）/Cmd+L（macOS）` 的原始输出、退出码与版本/日期（2026-12-16）（D01-deepen-008）
- [ ] 已核对 Windsurf 文档的适用版本/章节并标注来源（D01-deepen-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D01-deepen-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D01-deepen-008）

## 相关条目（D01-deepen-008）

- 基础页：[r05-008-tool-08-cross-tool.md](r05-008-tool-08-cross-tool.md)
- 同模块关联：[r05-deepen-014-tool-14-capture-perm-team-seat.md](r05-deepen-014-tool-14-capture-perm-team-seat.md)
- 跨模块阅读 D04：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D03）：[r05-001-wifi-provision-prd.md](../d03-spec-driven/r05-001-wifi-provision-prd.md)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)

## 来源与口径核对（D01-deepen-008）

以下来源用于「深化：Windsurf 事实卡：跨工具同任务对照（网络…」 口径核对（记录 D01-deepen-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Windsurf 文档：[https://docs.windsurf.com/](https://docs.windsurf.com/)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-008）
- Windsurf 定价：[https://windsurf.com/pricing](https://windsurf.com/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-008）
- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-008）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D01-deepen-008）

---

**上一篇**：[Cursor 版本升级回归核对表：版本、命令与数据边界——弱网与并发压测](./r05-deepen-007-tool-07-upgrade-regression-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Cline 失败案例复盘评估：从官方来源到无线项目验收——团队交接与知识沉淀](./r05-deepen-009-tool-09-failure-postmortem-handoff.md)
