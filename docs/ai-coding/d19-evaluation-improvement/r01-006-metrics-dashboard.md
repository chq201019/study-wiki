---
title: "指标看板与趋势监控"
description: "指标看板与趋势监控：评测与持续改进主题下的要点、实战模板、检查清单与来源核验（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "OWASP · LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Git 文档 git-bisect · https://git-scm.com/docs/git-bisect · 2026-12 当前版本 · 核验日期：2026-12-16"
---

# 指标看板与趋势监控

本页围绕「指标看板与趋势监控」给出可直接落地的方法、模板与验收口径，属于「评测与持续改进」模块的内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **难度分层。** 对分析失败样本的共同根因而言，难度分层提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。记录本次耗时与成本，作为后续估算与流程优化的基线数据。从风险控制视角看，难度分层是成本很低的前置动作，却能在后期省下大量排查和沟通时间。对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
2. **评分量表。** 学习「指标看板与趋势监控」时，不要只记住工具按钮，更要理解评分量表背后的原因：它让结果可追溯、可比较。执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。在评测与持续改进模块里，评分量表常与校准一起出现，两者需要在同一份任务记录里互相印证。用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。下次同类任务开始前先阅读回归报告，确认上次的遗留项是否已经关闭。
3. **根因分析。** 针对「指标看板与趋势监控」，根因分析首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。把自动评分相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。在设计团队月度评测节奏里处理根因分析时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。将回归报告集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。
4. **人工评分。** 把人工评分纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。当需求发生变化时，人工评分也是影响分析的入口：先看变更触及哪些约束与验收项。把校准的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
5. **评测偏差。** 把评测偏差沉淀为模板后，新人不必从零理解「指标看板与趋势监控」，照着字段填写并核对即可上手。为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。对初学者来说，评测偏差是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。
6. **回归测试。** 在检查评测数据是否泄漏到训练集的复核环节，回归测试通常对应一条可勾选的检查项和一个明确的证据存放位置。在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。「指标看板与趋势监控」中容易出现的问题，大多可以追溯到回归测试没有被写清、没有被检查或没有被归档。把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。
7. **升级评测。** 「指标看板与趋势监控」的实践表明，越早明确升级评测，后续越不容易在无关细节上反复消耗注意力。对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。当团队同时处理升级评测与校准时，升级评测帮助大家使用一致的术语、格式和验收口径。让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
8. **评测目标。** 如果只把评测目标当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。围绕「指标看板与趋势监控」展开工作时，评测目标应与评测与持续改进的整体流程对齐，而不是临时加一道口头提醒。遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。

## 原理与操作框架

### 适用边界与前置条件
把难度分层纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。将「指标看板与趋势监控」纳入复盘时，可以统计人工耗时、返工轮数、缺陷类型和证据完整性四项指标，用趋势而不是单次印象判断改进效果。从工程实践看，「指标看板与趋势监控」需要和现有仓库流程结合，而不是另起一套孤立工具链。把规则放进版本控制、把检查接进提交或 CI、把证据留在可检索目录，才能让方法真正被复用。

### 执行步骤
1. 界定范围：说明「指标看板与趋势监控」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备年度复评历史结论相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新回归报告，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 难度分层 | 难度分层的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 评分量表 | 评分量表的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 根因分析 | 根因分析的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 人工评分 | 人工评分的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「指标看板与趋势监控」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# 失败复盘：指标看板与趋势监控

- 样本- 预期结果与实际结果：
- 根因分类：上下文缺失 / 约束冲突 / 事实错误 / 工具失败 / 验收遗漏
- 修复动作与负责人：
- 回归验证结果：
- 是否更新任务集或提示模板：
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为回归报告的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 改进项是否有负责人和期限
- [ ] 升级前后是否做同集对比
- [ ] 结果是否可复现并记录版本
- [ ] 评测数据是否脱敏并隔离
- [ ] 失败样本是否归类到根因
- [ ] 任务集是否覆盖典型、边界与高风险场景
- [ ] 对「指标看板与趋势监控」的每个结论标注来源、核验日期与适用版本
- [ ] 确认回归报告已归档，且年度复评历史结论中的关键步骤可复现

## 常见误区与纠正

1. **误区：只看平均分不看失败类型。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：年度不复评导致指标漂移。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：失败复盘不落到改进项。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：升级后不重跑历史任务。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：评测集太小且只含简单任务。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 延伸阅读：[升级评测检查清单](./r01-deepen-006-evaluation-checklist.md)
- 同模块关联：[模型与工具升级后再评测](./r01-007-evaluation-tools.md)
- 同模块关联：[评测与持续改进总览](./r01-001-evaluation-overview.md)
- 跨模块阅读：[维护与误区总览](../d20-maintenance-antipatterns/r01-001-maintenance-antipatterns-overview.md)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)
- 专栏入口：[agent 开发工作流](../workflow.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）
- OWASP · LLM Top 10：<https://genai.owasp.org/llm-top-10/>（2026-12 当前版本；核验日期：2026-12-16）
- Anthropic · Building effective agents：<https://www.anthropic.com/engineering/building-effective-agents>（2026-12-16 访问；核验日期：2026-12-16）
- Git 文档 git-bisect：<https://git-scm.com/docs/git-bisect>（2026-12 当前版本；核验日期：2026-12-16）


---



「指标看板与趋势监控」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-inplace-001）。本页按评测集设计组织：验收命令为 `python3 tools/eval_set_check.py eval/network.json`，通过标准为「分层/数量达标」，核验日期 2026-12-16；算例口径种子 9324 示例：帧长 92 B、CRC16=0x3AAC、RSSI -69 dBm、退避 16 s、输入约 1244 token/输出约 324 token（示例单价折算 USD 0.000762）。

### 事实速查与参数表：指标看板与趋势监控（D19-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D19-inplace-001 |
| 主题焦点 | 为网络调试/协议开发场景设计可复现评测集与评分标准；结合以太网 PHY/RJ45 链路与 RMII（STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) /… · 记录 D19-inplace-001 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D19-inplace-001 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D19-inplace-001 |
| 主验证命令 | `python3 tools/eval_set_check.py eval/network.json` · 记录 D19-inplace-001 |
| 验收指标 | 分层/数量达标 · 记录 D19-inplace-001 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D19-inplace-001 |

### 关键字段与命令速查表：指标看板与趋势监控（D19-inplace-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D19-inplace-001） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 9324 示例：帧长 92 B、CRC16=0x3AAC、RSSI -69 dBm、退避 16 s、输入约 1244 token/输出约 324 token（示例单价折算 USD 0.000762） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-inplace-001 的版本、链接与复查周期 |

### 数据与来源事实（D19-inplace-001）

- **事实 1：** 样本分层：协议（Wi-Fi/BLE/MQTT/CoAP/LwIP）、任务（定位/修复/解释/生成测试）、难度与是否含陷阱。（D19-inplace-001）
- **事实 2：** 每样本含输入证据、标准答案/根因、可接受范围与证据引用要求，避免单一字符串匹配。（D19-inplace-001）
- **事实 3：** 包含负面样本（无答案/信息不足）检验拒答与追问。（D19-inplace-001）
- **事实 4：** 固定版本与种子，新增故障样本按流程纳入并标来源。（D19-inplace-001）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D19-inplace-001）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D19-inplace-001）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D19-inplace-001）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D19-inplace-001）
- **事实 9：** 为网络调试/协议开发场景设计可复现评测集与评分标准：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D19-inplace-001）
- **事实 10：** 种子 9308 示例：帧长 76 B、CRC16=0x9F9C、RSSI -53 dBm、退避 8 s、输入约 1228 token/输出约 308 token（示例单价折算 USD 0.000738）（D19-inplace-001）

### 场景拆解与工程边界（D19-inplace-001）

D19-inplace-001 把「指标看板与趋势监控」当作可验证工程：对象以太网 PHY/RJ45 链路与 RMII，方法评测集设计，预算口径种子 9324 示例：帧长 92 B、CRC16=0x3AAC、RSSI -69 dBm、退避 16 s、输入约 1244 token/输出约 324 token（示例单价折算 USD 0.000762）。（记录 S9308-0393/1） 执行顺序采用单变量：先记录基线 `python3 tools/eval_set_check.py eval/network.json`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S9308-0393/2）

复核 D19-inplace-001 时逐字确认：包含负面样本（无答案/信息不足）检验拒答与追问。（D19-inplace-001）（S9308-0393）。把以下内容写入 D19-inplace-001 的复现记录：RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D19-inplace-001）（S9308-0393）。具体到 D19-inplace-001：PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D19-inplace-001）。

面向以太网 PHY/RJ45 链路与 RMII 的交叉验证：以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D19-inplace-001），与 S9308-0393 对应的日志/抓包时间窗一并归档（D19-inplace-001）。从以太网 PHY/RJ45 链路与 RMII 的观测点出发，种子 9308 示例：帧长 76 B、CRC16=0x9F9C、RSSI -53 dBm、退避 8 s、输入约 1228 token/输出约 308 token（示例单价折算 USD 0.000738）（D19-inplace-001）；D19-inplace-001 的复跑结果记入 S9308-0393。本页 S9308-0393 复算样例：0x3AAC（CRC16）、92 B 载荷、-69 dBm、16 s、1244/324 token、USD 0.000762，记录于 D19-inplace-001。

事实依据来自 ESP-IDF Ethernet 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…（补充：见「指标看板与趋势监控」）。（记录 S9308-0393/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类以太网 PHY/RJ45 链路与 RMII 故障先读本页清单避免重复踩坑。（记录 S9308-0393/4）

现场记录要点：BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05；填写时附上 D19-inplace-001 与编号 S9308-0393。面向以太网 PHY/RJ45 链路与 RMII，STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3；若偏差超阈值，按 D19-inplace-001 的步骤回退（S9308-0393）。现场记录要点：典型故障现象：link up 但 ping 不通；填写时附上 D19-inplace-001 与编号 S9308-0393。对 D19-inplace-001 的预算口径（S9308-0393）：输入 1244 token、输出 324 token、折算 USD 0.000762；伴随 0x3AAC/92 B/-69 dBm/16 s 的复算参数。

对「指标看板与趋势监控」而言（D19-inplace-001），最省时间的顺序是先核对 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按评测集设计执行并保留 `python3 tools/eval_set_check.py eval/network.json` 的原始输出。（记录 S9308-0393/5） 本页 D19-inplace-001 的种子算例（S9308-0393）：帧长 92 B、CRC16=0x3AAC、RSSI -69 dBm、退避 16 s、输入约 1244 token/输出约 324 token（USD 0.000762）。完成后把本页 D19-inplace-001 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S9308-0393/6）

对 D19-inplace-001 而言，日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full，这是后续判定与回归的依据（S9308-0393）。另一条可核验信息：日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d；它决定以太网 PHY/RJ45 链路与 RMII 的排错顺序与回退点（D19-inplace-001 / S9308-0393）。把以下内容写入 D19-inplace-001 的复现记录：采集真实日志/抓包并标注根因与证据（S9308-0393）。

### 实践要点速览（8 条）（D19-inplace-001）

1. **范围与完成定义。** 处理「指标看板与趋势监控」时先固定完成定义：以 `python3 tools/eval_set_check.py eval/network.json` 复跑并满足「分层/数量达标」，改动范围限定在以太网 PHY/RJ45 链路与 RMII，不顺手修改无关模块。记录 D19-inplace-001：对象以太网 PHY/RJ45 链路与 RMII，方法评测集设计，验收命令 `python3 tools/eval_set_check.py eval/network.json`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Ethernet 文档，噪声日志先裁剪并保留行号。本页输入标识 eval-set-design，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 9324 示例：帧长 92 B、CRC16=0x3AAC、RSSI -69 dBm、退避 16 s、输入约 1244 token/输出约 324 token（示例单价折算 USD 0.000762）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Ethernet 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D19-inplace-001：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D19-inplace-001：先执行 `python3 tools/eval_set_check.py eval/network.json` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D19-inplace-001）：分层/数量达标；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D19-inplace-001）：样本泄露到提示/训练；次级风险标准答案主观模糊。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D19-inplace-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/eval_set_check.py eval/network.json` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D19-inplace-001）：下次重跑 `python3 tools/eval_set_check.py eval/network.json`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D19-inplace-001）

以下命令按以太网 PHY/RJ45 链路与 RMII 与评测集设计的路径改写后执行，输出与版本需保存到证据目录（记录 D19-inplace-001）（补充：见「指标看板与趋势监控」）。

```bash
python3 tools/eval_set_check.py eval/network.json
python3 tools/eval_run.py --suite eval/network.json --model baseline
git log -1 -- eval/network.json
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 9324 示例：帧长 92 B、CRC16=0x3AAC、RSSI -69 dBm、退避 16 s、输入约 1244 token/输出约 324 token（示例单价折算 USD 0.000762）
sha256sum evidence_D19-inplace-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-inplace-001）

```json
{
  "topic": "eval-set-design",
  "domain": "eth-phy",
  "steps": [
    "定义维度与样本配额（≥30）。",
    "采集真实日志/抓包并标注根因与证据。"
  ],
  "checks": [
    "分层/数量达标",
    "答案含根因+证据",
    "负面样本在列"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D19-inplace-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「指标看板与趋势监控」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「指标看板与趋势监控」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「指标看板与趋势监控」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「指标看板与趋势监控」核对：分层/数量达标 | 是否满足「分层/数量达标」 | 命令 `python3 tools/eval_set_check.py eval… | 通过 / 需复核（D19-inplace-001） |
| 检查维度 5 | 「指标看板与趋势监控」核对：答案含根因+证据 | 是否满足「答案含根因+证据」 | 命令 `python3 tools/eval_set_check.py eval… | 通过 / 需复核（D19-inplace-001） |

## token/重试预算表（D19-inplace-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1244 token / 输出约 324 token | 按示例单价折算 USD 0.000762；种子 9324 示例：帧长 92 B、CRC16=0x3AAC、RSSI -69 dBm、退避 16 s、输入约 1244 token/输出约 324 token（示例单价折算 USD 0.000762） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -69 dBm，帧长 92 B，CRC16=0x3AAC | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-inplace-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 误区与纠正（D19-inplace-001）

- **误区 1：** 把「样本泄露到提示/训练」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-inplace-001）。纠正：标准答案主观模糊（记录 D19-inplace-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D19-inplace-001）。纠正：只覆盖简单题（记录 D19-inplace-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖标准答案主观模糊，必须保留失败输出与 diff（D19-inplace-001）。纠正：无负面样本（记录 D19-inplace-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 9324 示例：帧长 92 B、CRC16=0x3AAC、RSSI -69 dBm、退避 16 s、输入约 1244 token/输出约 324 token（示例单价折算 USD 0.000762） 仅作口径说明，上板需仪器与环境记录（D19-inplace-001）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D19-inplace-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-inplace-001）。纠正：PHY 地址 strap 冲突（记录 D19-inplace-001）。

### 交付前自查（D19-inplace-001）

- [ ] 分层/数量达标（D19-inplace-001）
- [ ] 答案含根因+证据（D19-inplace-001）
- [ ] 负面样本在列（D19-inplace-001）
- [ ] 版本化可复现（D19-inplace-001）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D19-inplace-001）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D19-inplace-001）
- [ ] 已保存 `python3 tools/eval_set_check.py eval/network.json` 的原始输出、退出码与版本/日期（2026-12-16）（D19-inplace-001）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D19-inplace-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-inplace-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-inplace-001）

### 关联页面（D19-inplace-001）

- 对应新增页：[r05-001-eval-set-design.md](r05-001-eval-set-design.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

### 来源与核验日期（D19-inplace-001）

以下来源用于「指标看板与趋势监控」原位补充的口径核对（记录 D19-inplace-001），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-inplace-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-inplace-001）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-inplace-001）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-inplace-001）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-inplace-001）

---

**上一篇**：[失败复盘与根因分析](./r01-005-retrospective.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[模型与工具升级后再评测](./r01-007-evaluation-tools.md)
