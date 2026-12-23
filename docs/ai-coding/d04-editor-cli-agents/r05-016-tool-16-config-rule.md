---
title: "Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地"
description: "围绕 Qwen Code 的配置与规则文件：AGENTS.md/CLAUDE.md/.cursorrules/opencode.json 等规则文件中的网络调试约束、命令白名单与项目上下文，结合以太网 PHY/RJ45 链路与 RMII 调试给出命令…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d04", "编辑器与 CLI 代理实战", "工具事实卡", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
fact_card: true
sources:
  - "Qwen Code 文档 · https://qwenlm.github.io/qwen-code-docs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Qwen Code 仓库 · https://github.com/QwenLM/qwen-code · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地

「Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地」不假设读者已记住手册细节，因此把对象「Qwen Code（以太网 PHY/RJ45 链路与 RMII 场景）」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D04-new-016）。本页按配置与规则文件组织：验收命令为 `qwen --version`，通过标准为「核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16）」，核验日期 2026-12-16；算例口径种子 5588 示例：帧长 76 B、CRC16=0x4B94、RSSI -73 dBm、退避 8 s、输入约 1708 token/输出约 428 token（示例单价折算 USD 0.001026）。

## 场景锚点与输入事实：Qwen Code 配置与规则文件…（D04-new-016）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | Qwen Code（以太网 PHY/RJ45 链路与 RMII 场景） · 记录 D04-new-016 |
| 主题焦点 | 围绕 Qwen Code 的配置与规则文件：AGENTS.md/CLAUDE.md/.cursorrules/opencode.json 等规则文件中的网络调试约束、命令白名单与项目上下文，结合以太网 PHY… · 记录 D04-new-016 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D04-new-016 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D04-new-016 |
| 主验证命令 | `qwen --version` · 记录 D04-new-016 |
| 验收指标 | 核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16） · 记录 D04-new-016 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D04-new-016 |

## 寄存器与命令速查：Qwen Code 配置与规则文件：以太网…（D04-new-016）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D04-new-016） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 5588 示例：帧长 76 B、CRC16=0x4B94、RSSI -73 dBm、退避 8 s、输入约 1708 token/输出约 428 token（示例单价折算 USD 0.001026） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D04-new-016 的版本、链接与复查周期 |

## 10 条具体事实（D04-new-016）

- **事实 1：** 工具身份：Qwen Code 属于终端编码代理，厂商 Alibaba / Qwen，适用版本 2026-12 当前版本（D04-new-016）
- **事实 2：** 计费事实：CLI 开源免费（Apache-2.0）；使用 Qwen 模型可经 DashScope/阿里云百炼按 token 计费，也可配置 OpenAI 兼容端点或本地模型；免费额度以官网为准。（D04-new-016）
- **事实 3：** 许可事实：Apache-2.0 开源（QwenLM/qwen-code 仓库为准）；Qwen 模型有开源权重与商业 API 两种形态。（D04-new-016）
- **事实 4：** 数据条款：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。（D04-new-016）
- **事实 5：** 上下文限制：支持大上下文 Qwen 模型（窗口按具体模型卡）；终端会话与文件读取受模型窗口限制，可配置压缩。（D04-new-016）
- **事实 6：** 平台与模型：macOS、Linux、Windows（Node.js）；支持 Qwen3-Coder 等模型、OpenAI 兼容端点与本地部署。（D04-new-016）
- **事实 7：** 命令示例：`qwen --version；qwen -p "生成单元测试"；/auth 配置认证；/model 切换模型；配置文件位于 ~/.qwen/。`（D04-new-016）
- **事实 8：** 权限与沙箱：默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。（D04-new-016）
- **事实 9：** 补充能力与网络调试映射：支持 OpenAI 兼容 API、MCP、子代理/工具调用与 QWEN.md 项目上下文；适合在已有 Qwen 生态中复用密钥与配额。；本页角度配置与规则文件，场景以太网 PHY/RJ45 链路与 RMII（D04-new-016）
- **事实 10：** 官方来源：Qwen Code 文档 https://qwenlm.github.io/qwen-code-docs/；核验日期 2026-12-16（D04-new-016）

## 场景说明与限制条件：Qwen Code 配置与规则文件…（D04-new-016）

阅读「Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地」（D04-new-016）前先确认 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按配置与规则文件收集证据并运行 `qwen --version`。（记录 S5588-4885/1） 团队复用时把本页的检查清单和模板放入以太网 PHY/RJ45 链路与 RMII 的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S5588-4885/2）

具体到 D04-new-016：补充能力与网络调试映射：支持 OpenAI 兼容 API、MCP、子代理/工具调用与 QWEN.md 项目上下文；适合在已有 Qwen 生态中复用密钥与配额。；本页角度配置与规则文件，场景以太网 PHY/RJ45 链路与 RMII（D04-new-016）。在 D04-new-016 的核查（编号 S5588-4885）中，10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B）。将 RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms 列为 D04-new-016 的必填证据（编号 S5588-4885）。

针对配置与规则文件的落地：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3；把 D04-new-016 的判定结果写入 S5588-4885。面向以太网 PHY/RJ45 链路与 RMII 的交叉验证：典型故障现象：link up 但 ping 不通，与 S5588-4885 对应的日志/抓包时间窗一并归档（D04-new-016）。记录 D04-new-016/S5588-4885 的示例参数：76 B 帧、0x4B94 校验、-73 dBm、8 s 退避、1708/428 token（USD 0.001026）。

若日志或抓包与预期不符，先复核 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 与版本信息，再调整假设（D04-new-016）（补充：见「Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地」）。（记录 S5588-4885/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S5588-4885/4）

对 D04-new-016 而言，日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full，这是后续判定与回归的依据（S5588-4885）。从风险控制角度，日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d；在 D04-new-016 中把它写成失败注入或回归用例（S5588-4885）。把以下内容写入 D04-new-016 的复现记录：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置（S5588-4885）。本页 D04-new-016 的种子算例（S5588-4885）：帧长 76 B、CRC16=0x4B94、RSSI -73 dBm、退避 8 s、输入约 1708 token/输出约 428 token（USD 0.001026）。

围绕「Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地」（记录 D04-new-016），工程对象是 Qwen Code（以太网 PHY/RJ45 链路与 RMII 场景），本轮用配置与规则文件把现象、证据与验收拆成可复跑步骤，种子 5588 示例：帧长 76 B、CRC16=0x4B94、RSSI -73 dBm、退避 8 s、输入约 1708 token/输出约 428 token（示例单价折算 USD 0.001026）。（记录 S5588-4885/5） 编号 S5588-4885（D04-new-016）的算例条件：CRC16=0x4B94，帧长 76 B，信号 -73 dBm，重试退避 8 s，预算 1708+428 token（USD 0.001026）。验收以「核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16）」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S5588-4885/6）

将把工具默认权限当最小授权，未审查外发与记录列为 D04-new-016 的必填证据（编号 S5588-4885）。在以太网 PHY/RJ45 链路与 RMII 任务里，规则文件/配置与当前版本字段一致，随后用 D04-new-016/S5588-4885 的记录对照预期。对 D04-new-016 的验收而言，抓包/日志输出脱敏且不含 token 或密码；核对通过后登记 S5588-4885。

## 关键要点（8 条）（D04-new-016）

1. **范围与完成定义。** 「Qwen Code 配置与规则文件：以太网 PHY/RJ45 链路与 RMII项目落地」的第一约束是边界：对象 Qwen Code（以太网 PHY/RJ45 链路与 RMII 场景），方法配置与规则文件，禁止把示例值当实测，任何范围外优化另立任务。记录 D04-new-016：对象 Qwen Code（以太网 PHY/RJ45 链路与 RMII 场景），方法配置与规则文件，验收命令 `qwen --version`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Qwen Code 文档，噪声日志先裁剪并保留行号。本页输入标识 tool-16-config-rule，来源锚点 Qwen Code 文档，算例/预算种子 5588 示例：帧长 76 B、CRC16=0x4B94、RSSI -73 dBm、退避 8 s、输入约 1708 token/输出约 428 token（示例单价折算 USD 0.001026）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 5588 示例：帧长 76 B、CRC16=0x4B94、RSSI -73 dBm、退避 8 s、输入约 1708 token/输出约 428 token（示例单价折算 USD 0.001026） 仅用于说明计算口径。核验口径 D04-new-016：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D04-new-016：先执行 `qwen --version` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16） 与异常路径；保留 `qwen --version` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D04-new-016）：核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16）；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D04-new-016）：默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。；次级风险请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D04-new-016）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D04-new-016）：下次重跑 `qwen --version`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D04-new-016）

以下命令按以太网 PHY/RJ45 链路与 RMII 与配置与规则文件的路径改写后执行，输出与版本需保存到证据目录（记录 D04-new-016）。

```bash
qwen --version
qwen -p "生成单元测试"
/auth 配置认证
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
# 证据保存与校验：种子 5588 示例：帧长 76 B、CRC16=0x4B94、RSSI -73 dBm、退避 8 s、输入约 1708 token/输出约 428 token（示例单价折算 USD 0.001026）
sha256sum evidence_D04-new-016.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 工具配置与权限核验片段（D04-new-016）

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

## 判定矩阵与证据（D04-new-016）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「Qwen Code 配置与规则文件：以太网 PHY…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「Qwen Code 配置与规则文件：以太网 PHY…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「Qwen Code 配置与规则文件：以太网 PHY…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「Qwen Code 配置与规则文件：以太网 PHY…」核对：核验 Qwen Code 官方价格/版本/许可/数据条款… | 是否满足「核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16）」 | 命令 `qwen --version` 输出/日志 | 通过 / 需复核（D04-new-016） |
| 检查维度 5 | 「Qwen Code 配置与规则文件：以太网 PHY…」核对：规则文件/配置与当前版本字段一致 | 是否满足「规则文件/配置与当前版本字段一致」 | 命令 `qwen --version` 输出/日志 | 通过 / 需复核（D04-new-016） |

## 成本与时间口径（D04-new-016）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1708 token / 输出约 428 token | 按示例单价折算 USD 0.001026；种子 5588 示例：帧长 76 B、CRC16=0x4B94、RSSI -73 dBm、退避 8 s、输入约 1708 token/输出约 428 token（示例单价折算 USD 0.001026） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -73 dBm，帧长 76 B，CRC16=0x4B94 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D04-new-016 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D04-new-016）

- **误区 1：** 把「默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D04-new-016）。纠正：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。（记录 D04-new-016）。
- **误区 2：** 未核对版本与来源就引用参数：Qwen Code 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D04-new-016）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D04-new-016）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖请求发往所选端点；DashScope 与自部署模型的数据条款不同…，必须保留失败输出与 diff（D04-new-016）。纠正：把工具默认权限当最小授权，未审查外发与记录（记录 D04-new-016）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 5588 示例：帧长 76 B、CRC16=0x4B94、RSSI -73 dBm、退避 8 s、输入约 1708 token/输出约 428 token（示例单价折算 USD 0.001026） 仅作口径说明，上板需仪器与环境记录（D04-new-016）。纠正：默认询问工具执行与文件修改；支持 approval 模式与沙箱配置；项目规则可由 QWEN.md 提供。（记录 D04-new-016）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D04-new-016）。纠正：请求发往所选端点；DashScope 与自部署模型的数据条款不同，企业应选择合规区域与零留存配置。（记录 D04-new-016）。

## 交付前自查（D04-new-016）

- [ ] 核验 Qwen Code 官方价格/版本/许可/数据条款（2026-12-16）（D04-new-016）
- [ ] 规则文件/配置与当前版本字段一致（D04-new-016）
- [ ] 只读/写操作权限分级并测试拒绝越界（D04-new-016）
- [ ] 抓包/日志输出脱敏且不含 token 或密码（D04-new-016）
- [ ] 命令可复制复跑并记录退出码（D04-new-016）
- [ ] 团队席位/预算/退出迁移有记录（D04-new-016）
- [ ] 已保存 `qwen --version` 的原始输出、退出码与版本/日期（2026-12-16）（D04-new-016）
- [ ] 已核对 Qwen Code 文档的适用版本/章节并标注来源（D04-new-016）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D04-new-016）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D04-new-016）

## 相关页面（D04-new-016）

- 配套深化页：[r05-deepen-016-tool-16-config-rule-egress-offline.md](r05-deepen-016-tool-16-config-rule-egress-offline.md)
- 同模块关联：[r05-021-tool-21-config-rule.md](r05-021-tool-21-config-rule.md)
- 跨模块阅读 D07：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D06）：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)

## 引用来源与核验（D04-new-016）

以下来源用于「Qwen Code 配置与规则文件：以太网 PHY/RJ45…」 口径核对（记录 D04-new-016），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Qwen Code 文档：[https://qwenlm.github.io/qwen-code-docs/](https://qwenlm.github.io/qwen-code-docs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-016）
- Qwen Code 仓库：[https://github.com/QwenLM/qwen-code](https://github.com/QwenLM/qwen-code)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-016）
- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-016）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D04-new-016）

---

**上一篇**：[dsh (DeepSeek Harness) 团队策略、成本与退出迁移拆分与验收：LwIP/TC](./r05-015-tool-15-team-cost-exit.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[权限审批与网络沙箱手册：Goose × 串口 AT 模组与 UART 日志排错](./r05-017-tool-17-permission-sandbox.md)
