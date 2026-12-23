---
title: "深化：Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地」补充以太网 PHY/RJ45 链路与 RMII 失败回退、跨工具同任务差异与团队策略审计（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r05-016-tool-16-config-rule.md"
fact_card: true
sources:
  - "Qwen Code 文档 · https://qwenlm.github.io/qwen-code-docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Qwen Code 仓库 · https://github.com/QwenLM/qwen-code · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地——网络出口、代理与离线回退

「深化：Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「Qwen Code（以太网 PHY/RJ45 链路与 RMII 场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-deepen-016）。本页按网络出口、代理与离线回退组织：验收命令为 `qwen --version`，通过标准为「核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 5601 示例：帧长 89 B、CRC16=0x7991、RSSI -86 dBm、退避 2 s、输入约 321 token/输出约 441 token（示例单价折算 USD 0.000625）。

## 事实与参数锚点：深化：Qwen Code 配置与规则文件…（D04-deepen-016）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Qwen Code（以太网 PHY/RJ45 链路与 RMII 场景） · 记录 D04-deepen-016 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地」补充以太网 PHY/RJ45 链路与 RMII 失败回退、跨工具同任务差异与团队策略审计 · 记录 D04-deepen-016 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D04-deepen-016 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D04-deepen-016 |
| 主验证命令 | `qwen --version` · 记录 D04-deepen-016 |
| 验收指标 | 核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-deepen-016 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D04-deepen-016 |

## 协议参数与错误码速查：深化：Qwen Code 配置与规则文件…（D04-deepen-016）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D04-deepen-016） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5601 示例：帧长 89 B、CRC16=0x7991、RSSI -86 dBm、退避 2 s、输入约 321 token/输出约 441 token（示例单价折算 USD 0.000625） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-deepen-016 的版本、链接与复查周期 |

## 具体事实（10 项）（D04-deepen-016）

- **事实 1：** 工具身份：Qwen Code 属于终端编码代理，厂商 Alibaba / Qwen，适用版本 2026-12 当前版本（D04-deepen-016）
- **事实 2：** 计费事实：CLI 开源免费（Apache-2.0）；使用 Qwen 模型可经 DashScope/阿里云百炼按 token 计费，也可配置 OpenAI 兼容端点或本地模型；免费额度以官网为准。（D04-deepen-016）
- **事实 3：** 许可事实：Apache-2.0 开源（QwenLM/qwen-code 仓库为准）；Qwen 模型有开源权重与商业 API 两种形态。（D04-deepen-016）
- **事实 4：** 数据条款：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。（D04-deepen-016）
- **事实 5：** 上下文限制：支持大上下文 Qwen 模型（窗口按具体模型卡）；终端会话与文件读取受模型窗口限制，可配置压缩。（D04-deepen-016）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Node.js）；支持 Qwen3-Coder 等模型、OpenAI 兼容端点与本地部署。（D04-deepen-016）
- **事实 7：** 命令示例：`qwen --version；qwen -p "生成单元测试"；/auth 配置认证；/model 切换模型；配置文件位于 ~/.qwen/。`（D04-deepen-016）
- **事实 8：** 权限与沙箱：默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。（D04-deepen-016）
- **事实 9：** 补充能力与网络调试映射：支持 OpenAI 兼容 API、MCP、子代理/工具调用与 QWEN.md 项目上下文；适合在已有 Qwen 生态中复用密钥与配额。；本页角度网络出口、代理与离线回退，场景以太网 PHY/RJ45 链路与 RMII（D04-deepen-016）
- **事实 10：** 官方来源：Qwen Code 文档 https://qwenlm.github.io/qwen-code-docs/；核验日期 2026-12-16（D04-deepen-016）

## 对象拆解与边界：深化：Qwen Code 配置与规则文件…（D04-deepen-016）

本页 D04-deepen-016 的讨论边界限定在 Qwen Code（以太网 PHY/RJ45 链路与 RMII 场景）：不做无关 refactor，只围绕网络出口、代理与离线回退收集可验证证据，种子 5601 示例：帧长 89 B、CRC16=0x7991、RSSI -86 dBm、退避 2 s、输入约 321 token/输出约 441 token（示例单价折算 USD 0.000625）。（记录 S5601-8558/1） 操作时先读 Qwen Code 文档的版本与章节，再对照本地 `qwen --version` 输出；若结果不符，回到 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 检查配置差异。（记录 S5601-8558/2）

在 D04-deepen-016 的证据表中补一行：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置（编号 S5601-8558）。围绕 D04-deepen-016，把工具默认权限当最小授权，未审查外发与记录；该条对应记录编号 S5601-8558。复核 D04-deepen-016 时逐字确认：规则文件/配置与当前版本字段一致（S5601-8558）。

把上述事实落到以太网 PHY/RJ45 链路与 RMII 场景：只读/写操作权限分级并测试拒绝越界，最终以 `qwen --version` 输出复核（D04-deepen-016 / S5601-8558）。另一条可核验信息：核对官方文档、版本与价格/许可字段；它决定以太网 PHY/RJ45 链路与 RMII 的排错顺序与回退点（D04-deepen-016 / S5601-8558）（补充：见「深化：Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地——网络出口、代理与离线回退」）。本页 D04-deepen-016 的种子算例（S5601-8558）：帧长 89 B、CRC16=0x7991、RSSI -86 dBm、退避 2 s、输入约 321 token/输出约 441 token（USD 0.000625）。

关键参数包括 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，寄存器/协议字段涉及 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「深化：Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地——网络出口、代理与离线回退」）。（记录 S5601-8558/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类以太网 PHY/RJ45 链路与 RMII 故障先读本页清单避免重复踩坑。（记录 S5601-8558/4）

对 D04-deepen-016 的验收而言，用网络调试任务验证命令与输出；核对通过后登记 S5601-8558。把上述事实落到以太网 PHY/RJ45 链路与 RMII 场景：计费事实：CLI 开源免费（Apache-2.0）；使用 Qwen 模型可经 DashScope/阿里云百炼按 token 计费，也可配置 OpenAI 兼容端点或本地模型；免费额度以官网为准。（D04-deepen-016），最终以 `qwen --version` 输出复核（D04-deepen-016 / S5601-8558）。把以下内容写入 D04-deepen-016 的复现记录：数据条款：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。（D04-deepen-016）（S5601-8558）。本页 S5601-8558 复算样例：0x7991（CRC16）、89 B 载荷、-86 dBm、2 s、321/441 token、USD 0.000625，记录于 D04-deepen-016。

围绕「深化：Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地——网络出口…」（记录 D04-deepen-016），工程对象是 Qwen Code（以太网 PHY/RJ45 链路与 RMII 场景），本轮用网络出口、代理与离线回退把现象、证据与验收拆成可复跑步骤，种子 5601 示例：帧长 89 B、CRC16=0x7991、RSSI -86 dBm、退避 2 s、输入约 321 token/输出约 441 token（示例单价折算 USD 0.000625）。（记录 S5601-8558/5） 本页 S5601-8558 复算样例：0x7991（CRC16）、89 B 载荷、-86 dBm、2 s、321/441 token、USD 0.000625，记录于 D04-deepen-016。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地——网络出口、代理与离线回退」）。（记录 S5601-8558/6）

对 D04-deepen-016 的验收而言，平台与模型：macOS、Linux、Windows（Node.js）；支持 Qwen3-Coder 等模型、OpenAI 兼容端点与本地部署。（D04-deepen-016）；核对通过后登记 S5601-8558。从风险控制角度，权限与沙箱：默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。（D04-deepen-016）；在 D04-deepen-016 中把它写成失败注入或回归用例（S5601-8558）。将官方来源：Qwen Code 文档 https://qwenlm.github.io/qwen-code-docs/；核验日期 2026-12-16（D04-deepen-016） 列为 D04-deepen-016 的必填证据（编号 S5601-8558）。

## 实践要点速览（8 条）（D04-deepen-016）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `qwen --version` 的退出码/摘要，再决定是否修改配置或代码。记录 D04-deepen-016：对象 Qwen Code（以太网 PHY/RJ45 链路与 RMII 场景），方法网络出口、代理与离线回退，验收命令 `qwen --version`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-16-config-rule-egress-offline，来源锚点 Qwen Code 文档，算例/预算种子 5601 示例：帧长 89 B、CRC16=0x7991、RSSI -86 dBm、退避 2 s、输入约 321 token/输出约 441 token（示例单价折算 USD 0.000625）。
3. **事实参数与口径。** 引用官方来源 Qwen Code 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D04-deepen-016：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D04-deepen-016：先执行 `qwen --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D04-deepen-016）：核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。；次级风险：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。两者都应写成反例/失败注入并加入回归集。反例记录（D04-deepen-016）：默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。；次级风险请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D04-deepen-016）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `qwen --version` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D04-deepen-016）：下次重跑 `qwen --version`，更新来源日期与遗留项清单。

## 可执行示例与模板（D04-deepen-016）

以下命令按以太网 PHY/RJ45 链路与 RMII 与网络出口、代理与离线回退的路径改写后执行，输出与版本需保存到证据目录（记录 D04-deepen-016）（补充：见「深化：Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地——网络出口、代理与离线回退」）。

```bash
qwen --version
qwen -p "生成单元测试"
/auth 配置认证
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
# 证据保存与校验：种子 5601 示例：帧长 89 B、CRC16=0x7991、RSSI -86 dBm、退避 2 s、输入约 321 token/输出约 441 token（示例单价折算 USD 0.000625）
sha256sum evidence_D04-deepen-016.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-deepen-016）

```json
{
  "tool": "Qwen Code",
  "version": "2026-12 当前版本",
  "aspect": "配置与规则文件",
  "price_reviewed_at": "2026-12-16",
  "permission": "默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。",
  "data_terms": "请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。",
  "limit": "支持大上下文 Qwen 模型（窗口按具体模型卡）；终端会话与文件读取受模型窗口限制，可配置压缩。"
}
```

## 记录与判定表（D04-deepen-016）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：Qwen Code 配置与规则文件：以太网…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：Qwen Code 配置与规则文件：以太网…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：Qwen Code 配置与规则文件：以太网…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：Qwen Code 配置与规则文件：以太网…」核对：核验 Qwen Code 官方价格/版本/许可/数据条款… | 是否满足「核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `qwen --version` 输出/日志 | 通过 / 需复核（D04-deepen-016） |
| 检查维度 5 | 「深化：Qwen Code 配置与规则文件：以太网…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `qwen --version` 输出/日志 | 通过 / 需复核（D04-deepen-016） |

## 预算与权限边界表（D04-deepen-016）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 321 token / 输出约 441 token | 按示例单价折算 USD 0.000625；种子 5601 示例：帧长 89 B、CRC16=0x7991、RSSI -86 dBm、退避 2 s、输入约 321 token/输出约 441 token（示例单价折算 USD 0.000625） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -86 dBm，帧长 89 B，CRC16=0x7991 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-deepen-016 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D04-deepen-016）

- **误区 1：** 把「默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-deepen-016）。纠正：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。（记录 D04-deepen-016）。
- **误区 2：** 未核对版本与来源就引用参数：Qwen Code 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D04-deepen-016）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D04-deepen-016）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖请求发往所选端点；DashScope 与自部署模型的数据条款不同…，必须保留失败输出与 diff（D04-deepen-016）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-deepen-016）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5601 示例：帧长 89 B、CRC16=0x7991、RSSI -86 dBm、退避 2 s、输入约 321 token/输出约 441 token（示例单价折算 USD 0.000625） 仅作口径说明，上板需仪器与环境记录（D04-deepen-016）。纠正：默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。（记录 D04-deepen-016）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-deepen-016）。纠正：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。（记录 D04-deepen-016）。

## 核对清单（D04-deepen-016）

- [ ] 核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16）（D04-deepen-016）
- [ ] 规则文件/配置与当前版本字段一致（D04-deepen-016）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-deepen-016）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-deepen-016）
- [ ] 命令可复制复跑并记录退出码（D04-deepen-016）
- [ ] 团队席位/预算/退出迁移有记录（D04-deepen-016）
- [ ] 已保存 `qwen --version` 的原始输出、退出码与版本/日期（2026-12-16）（D04-deepen-016）
- [ ] 已核对 Qwen Code 文档的适用版本/章节并标注来源（D04-deepen-016）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-deepen-016）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-deepen-016）

## 相关条目（D04-deepen-016）

- 基础页：[r05-016-tool-16-config-rule.md](r05-016-tool-16-config-rule.md)
- 同模块关联：[r05-deepen-020-tool-20-team-cost-exit-team-seat.md](r05-deepen-020-tool-20-team-cost-exit-team-seat.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 引用来源与核验（D04-deepen-016）

以下来源用于「深化：Qwen Code 配置与规则文件：以太网 PHY…」 口径核对（记录 D04-deepen-016），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Qwen Code 文档：[https://qwenlm.github.io/qwen-code-docs/](https://qwenlm.github.io/qwen-code-docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-016）
- Qwen Code 仓库：[https://github.com/QwenLM/qwen-code](https://github.com/QwenLM/qwen-code)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-016）
- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-016）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-016）

---

**上一篇**：[dsh (DeepSeek Harness) 团队策略、成本与退出迁移拆分与验收：LwIP](./r05-deepen-015-tool-15-team-cost-exit-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与网络沙箱手册：Goose × 串口 AT 模组与 UART 日志排错——抓包/串](./r05-deepen-017-tool-17-permission-sandbox-capture-perm.md)
