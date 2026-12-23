---
title: "深化：在以太网 PHY/RJ45 链路与 RMII调试中核验 Gemini CLI 的Hooks 门禁与失败阻断——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「在以太网 PHY/RJ45 链路与 RMII调试中核验 Gemini CLI 的Hooks 门禁与失败阻断」补充以太网 PHY/RJ45 链路与 RMII 失败回退、跨工具同任务差异与团队策略审计（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d04-editor-cli-agents/r05-004-tool-04-hooks-gates.md"
fact_card: true
sources:
  - "Gemini CLI 文档 · https://google-gemini.github.io/gemini-cli/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gemini API 定价 · https://ai.google.dev/gemini-api/docs/pricing · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 在以太网 PHY/RJ45 链路与 RMII调试中核验 Gemini CLI 的Hooks 门禁与失败阻断——网络出口、代理与离线回退

「深化：在以太网 PHY/RJ45 链路与 RMII调试中核验 Gemini CLI 的Hooks 门禁与失败阻断——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「Gemini CLI（以太网 PHY/RJ45 链路与 RMII 场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-deepen-004）。本页按网络出口、代理与离线回退组织：验收命令为 `gemini --version`，通过标准为「核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 4437 示例：帧长 125 B、CRC16=0x28C5、RSSI -77 dBm、退避 4 s、输入约 557 token/输出约 237 token（示例单价折算 USD 0.000451）。

## 工程锚点表：深化：在以太网 PHY/RJ45 链路与…（D04-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Gemini CLI（以太网 PHY/RJ45 链路与 RMII 场景） · 记录 D04-deepen-004 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「在以太网 PHY/RJ45 链路与 RMII调试中核验 Gemini CLI 的Hooks 门禁与失败阻断」补充以太网 PHY/RJ45 链路与 RMII 失败回退… · 记录 D04-deepen-004 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D04-deepen-004 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D04-deepen-004 |
| 主验证命令 | `gemini --version` · 记录 D04-deepen-004 |
| 验收指标 | 核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-deepen-004 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D04-deepen-004 |

## 故障现象与参数对照：深化：在以太网 PHY/RJ45 链路与…（D04-deepen-004）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D04-deepen-004） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4437 示例：帧长 125 B、CRC16=0x28C5、RSSI -77 dBm、退避 4 s、输入约 557 token/输出约 237 token（示例单价折算 USD 0.000451） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-deepen-004 的版本、链接与复查周期 |

## 本页事实清单（D04-deepen-004）

- **事实 1：** 工具身份：Gemini CLI 属于终端编码代理，厂商 Google，适用版本 2026-12 当前稳定版（D04-deepen-004）
- **事实 2：** 计费事实：开源 CLI 免费（Apache-2.0）；使用 Google 账户登录享个人免费额度（每分钟/每日请求数按官网），超出可切 Gemini API key 按每百万 token 计费或…（D04-deepen-004）
- **事实 3：** 许可事实：Apache-2.0 开源（google-gemini/gemini-cli 仓库为准）；Gemini 模型为专有服务。（D04-deepen-004）
- **事实 4：** 数据条款：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认，不要把密钥提交到仓库。（D04-deepen-004）
- **事实 5：** 上下文限制：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress。（D04-deepen-004）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Node.js 环境）；支持 Google 登录、GEMINI_API_KEY、Vertex AI；可在 VS Code 侧栏使用。（D04-deepen-004）
- **事实 7：** 命令示例：`gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress。`（D04-deepen-004）
- **事实 8：** 权限与沙箱：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt）与 GEMINI.md 规则。（D04-deepen-004）
- **事实 9：** 补充能力与网络调试映射：支持 MCP 服务器、GEMINI.md 分层上下文、内置 Google Search 与文件读取工具；--sandbox 指定隔离运行。；本页角度网络出口、代理与离线回退，场景以太网 PHY/RJ45 链路与 RMII（D04-deepen-004）
- **事实 10：** 官方来源：Gemini CLI 文档 https://google-gemini.github.io/gemini-cli/；核验日期 2026-12-16（D04-deepen-004）

## 场景说明与限制条件：深化：在以太网 PHY/RJ45 链路与…（D04-deepen-004）

页面 D04-deepen-004 面向需要交付结果的读者：核心是 Gemini CLI（以太网 PHY/RJ45 链路与 RMII 场景） 的网络出口、代理与离线回退，参数按 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 核对，种子 4437 示例：帧长 125 B、CRC16=0x28C5、RSSI -77 dBm、退避 4 s、输入约 557 token/输出约 237 token（示例单价折算 USD 0.000451）。（记录 S4437-9755/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S4437-9755/2）

本页证据要求写明：上下文限制：上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress。（D04-deepen-004），并据此记录 S4437-9755。将命令示例：`gemini --version；gemini -p "解释构建失败"；gemini --approval-mode plan；/memory show；/compress。`（D04-deepen-004） 列为 D04-deepen-004 的必填证据（编号 S4437-9755）。记录 D04-deepen-004 的关键前提：补充能力与网络调试映射：支持 MCP 服务器、GEMINI.md 分层上下文、内置 Google Search 与文件读取工具；--sandbox 指定隔离运行。；本页角度网络出口、代理与离线回退，场景以太网 PHY/RJ45 链路与 RMII（D04-deepen-004）；对应 S4437-9755 的证据文件。

结合网络出口、代理与离线回退，官方来源：Gemini CLI 文档 https://google-gemini.github.io/gemini-cli/；核验日期 2026-12-16（D04-deepen-004）；若与预期不符，按 S4437-9755 回到原始证据定位（D04-deepen-004）。在执行记录中补充：BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05，并由 D04-deepen-004 的验收清单核对（S4437-9755）。本页 D04-deepen-004 的种子算例（S4437-9755）：帧长 125 B、CRC16=0x28C5、RSSI -77 dBm、退避 4 s、输入约 557 token/输出约 237 token（USD 0.000451）（补充：见「深化：在以太网 PHY/RJ45 链路与 RMII调试中核验 Gemini CLI 的Hooks 门禁与失败阻断——网络出口、代理与离线回退」）。

事实依据来自 Gemini CLI 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…。（记录 S4437-9755/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类以太网 PHY/RJ45 链路与 RMII 故障先读本页清单避免重复踩坑。（记录 S4437-9755/4）

本页证据要求写明：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3，并据此记录 S4437-9755。面向以太网 PHY/RJ45 链路与 RMII 的交叉验证：典型故障现象：link up 但 ping 不通，与 S4437-9755 对应的日志/抓包时间窗一并归档（D04-deepen-004）。工作底稿里应保留这一条：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full（D04-deepen-004 / S4437-9755）（补充：见「深化：在以太网 PHY/RJ45 链路与 RMII调试中核验 Gemini CLI 的Hooks 门禁与失败阻断——网络出口、代理与离线回退」）。本页 D04-deepen-004 的种子算例（S4437-9755）：帧长 125 B、CRC16=0x28C5、RSSI -77 dBm、退避 4 s、输入约 557 token/输出约 237 token（USD 0.000451）（补充：见「深化：在以太网 PHY/RJ45 链路与 RMII调试中核验 Gemini CLI 的Hooks 门禁与失败阻断——网络出口、代理与离线回退」）。

对「深化：在以太网 PHY/RJ45 链路与 RMII调试中核验 Gemini CLI 的Hooks…」而言（D04-deepen-004），最省时间的顺序是先核对 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按网络出口、代理与离线回退执行并保留 `gemini --version` 的原始输出。（记录 S4437-9755/5） 示例值核对行（D04-deepen-004 / S4437-9755）：125 B、CRC16=0x28C5、-77 dBm、退避 4 s、token 557/237、费用 USD 0.000451。完成后把本页 D04-deepen-004 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S4437-9755/6）

本页证据要求写明：日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d，并据此记录 S4437-9755。结合以太网 PHY/RJ45 链路与 RMII 的现场条件，免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud…；在 D04-deepen-004 中以 `gemini --version` 复验并登记 S4437-9755。现场核对项（D04-deepen-004）：把工具默认权限当最小授权，未审查外发与记录，同时保留 S4437-9755 的原始输出。

## 方法要点（8 条）（D04-deepen-004）

1. **范围与完成定义。** 「深化：在以太网 PHY/RJ45 链路与 RMII调试中核验 Gemini CLI 的Hooks…」的第一约束是边界：对象 Gemini CLI（以太网 PHY/RJ45 链路与 RMII 场景），方法网络出口、代理与离线回退，禁止把示例值当实测，任何范围外优化另立任务。记录 D04-deepen-004：对象 Gemini CLI（以太网 PHY/RJ45 链路与 RMII 场景），方法网络出口、代理与离线回退，验收命令 `gemini --version`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 tool-04-hooks-gates-egress-offline，来源锚点 Gemini CLI 文档，算例/预算种子 4437 示例：帧长 125 B、CRC16=0x28C5、RSSI -77 dBm、退避 4 s、输入约 557 token/输出约 237 token（示例单价折算 USD 0.000451）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 4437 示例：帧长 125 B、CRC16=0x28C5、RSSI -77 dBm、退避 4 s、输入约 557 token/输出约 237 token（示例单价折算 USD 0.000451） 仅用于说明计算口径。核验口径 D04-deepen-004：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D04-deepen-004：先执行 `gemini --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D04-deepen-004）：核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D04-deepen-004）：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式…；次级风险免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google…。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 4437 示例：帧长 125 B、CRC16=0x28C5、RSSI -77 dBm、退避 4 s、输入约 557 token/输出约 237 token（示例单价折算 USD 0.000451） 记录。边界记录（D04-deepen-004）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D04-deepen-004）：下次重跑 `gemini --version`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D04-deepen-004）

以下命令按以太网 PHY/RJ45 链路与 RMII 与网络出口、代理与离线回退的路径改写后执行，输出与版本需保存到证据目录（记录 D04-deepen-004）（补充：见「深化：在以太网 PHY/RJ45 链路与 RMII调试中核验 Gemini CLI 的Hooks 门禁与失败阻断——网络出口、代理与离线回退」）。

```bash
gemini --version
gemini -p "解释构建失败"
gemini --approval-mode plan
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
# 证据保存与校验：种子 4437 示例：帧长 125 B、CRC16=0x28C5、RSSI -77 dBm、退避 4 s、输入约 557 token/输出约 237 token（示例单价折算 USD 0.000451）
sha256sum evidence_D04-deepen-004.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-deepen-004）

```json
{
  "tool": "Gemini CLI",
  "version": "2026-12 当前稳定版",
  "aspect": "Hooks 门禁与失败阻断",
  "price_reviewed_at": "2026-12-16",
  "permission": "approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器/Podman/macOS Seatbelt…",
  "data_terms": "免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud 数据条款与企业设置确认…",
  "limit": "上下文窗口取决于所选 Gemini 模型（以模型卡为准），支持大窗口但按 token 计费；长会话可用 /compress。"
}
```

## 记录与判定表（D04-deepen-004）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：在以太网 PHY/RJ45 链路与…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：在以太网 PHY/RJ45 链路与…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：在以太网 PHY/RJ45 链路与…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：在以太网 PHY/RJ45 链路与…」核对：核验 Gemini CLI 官方价格/版本/许可/数据条款… | 是否满足「核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `gemini --version` 输出/日志 | 通过 / 需复核（D04-deepen-004） |
| 检查维度 5 | 「深化：在以太网 PHY/RJ45 链路与…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `gemini --version` 输出/日志 | 通过 / 需复核（D04-deepen-004） |

## token/重试预算表（D04-deepen-004）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 557 token / 输出约 237 token | 按示例单价折算 USD 0.000451；种子 4437 示例：帧长 125 B、CRC16=0x28C5、RSSI -77 dBm、退避 4 s、输入约 557 token/输出约 237 token（示例单价折算 USD 0.000451） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -77 dBm，帧长 125 B，CRC16=0x28C5 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-deepen-004 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D04-deepen-004）

- **误区 1：** 把「approval-mode 含 default/auto_edit/yolo/plan，默认询问…」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-deepen-004）。纠正：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud…（记录 D04-deepen-004）。
- **误区 2：** 未核对版本与来源就引用参数：Gemini CLI 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D04-deepen-004）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D04-deepen-004）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费…，必须保留失败输出与 diff（D04-deepen-004）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-deepen-004）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4437 示例：帧长 125 B、CRC16=0x28C5、RSSI -77 dBm、退避 4 s、输入约 557 token/输出约 237 token（示例单价折算 USD 0.000451） 仅作口径说明，上板需仪器与环境记录（D04-deepen-004）。纠正：approval-mode 含 default/auto_edit/yolo/plan，默认询问；支持沙箱模式（容器…（记录 D04-deepen-004）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-deepen-004）。纠正：免费层与付费 API 的数据处理条款不同：免费层可能用于改进产品，付费/Vertex 需按 Google Cloud…（记录 D04-deepen-004）。

## 验收检查清单（D04-deepen-004）

- [ ] 核验 Gemini CLI 官方价格/版本/许可/数据条款（2026-12-16）（D04-deepen-004）
- [ ] 规则文件/配置与当前版本字段一致（D04-deepen-004）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-deepen-004）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-deepen-004）
- [ ] 命令可复制复跑并记录退出码（D04-deepen-004）
- [ ] 团队席位/预算/退出迁移有记录（D04-deepen-004）
- [ ] 已保存 `gemini --version` 的原始输出、退出码与版本/日期（2026-12-16）（D04-deepen-004）
- [ ] 已核对 Gemini CLI 文档的适用版本/章节并标注来源（D04-deepen-004）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-deepen-004）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-deepen-004）

## 相关页面（D04-deepen-004）

- 基础页：[r05-004-tool-04-hooks-gates.md](r05-004-tool-04-hooks-gates.md)
- 同模块关联：[r05-deepen-003-tool-03-noninteractive-multifile-handoff.md](r05-deepen-003-tool-03-noninteractive-multifile-handoff.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 来源与核验日期（D04-deepen-004）

以下来源用于「深化：在以太网 PHY/RJ45 链路与 RMII调试中核验…」 口径核对（记录 D04-deepen-004），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Gemini CLI 文档：[https://google-gemini.github.io/gemini-cli/](https://google-gemini.github.io/gemini-cli/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-004）
- Gemini API 定价：[https://ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-004）
- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-004）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-deepen-004）

---

**上一篇**：[OpenAI Codex Cloud 配置实录：非交互批量与多文件补丁（LwIP/TCP）](./r05-deepen-003-tool-03-noninteractive-multifile-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[GitHub Copilot 团队策略、成本与退出迁移拆分与验收：AT/UART案例——抓](./r05-deepen-005-tool-05-team-cost-exit-capture-perm.md)
