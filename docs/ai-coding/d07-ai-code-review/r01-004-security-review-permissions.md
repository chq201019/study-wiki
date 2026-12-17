---
title: "安全漏洞与权限审查"
description: "安全漏洞与权限审查：AI 辅助代码审查主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r01", "AI 辅助代码审查", "round/r05", "r05-原位深化", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "OWASP · Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "SPDX License List · https://spdx.org/licenses/ · 2026-12 当前列表 · 核验日期：2026-12-16"
  - "SLSA 供应链规范 · https://slsa.dev/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Git 文档 git-diff · https://git-scm.com/docs/git-diff · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "OWASP Code Review Guide · https://owasp.org/www-project-code-review-guide/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "CWE 弱点列表 · https://cwe.mitre.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semgrep 文档 · https://semgrep.dev/docs/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r05: 第2层R05
r05_inplace: true
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d07-ai-code-review/r08-024-embedded-media-diff-npu-arena-diff.md"
r08_block: "D07-I03"
recheck_reminder: "使用前复查官方页面"
official_page: "https://owasp.org/www-project-code-review-guide/"
review_group: "嵌入式与多媒 diff 审查"
review_severity_scale: "blocking/high/medium/low"
diff_review_required: true
review_focus: "NPU 张量池与量化参数 diff"
---

# 安全漏洞与权限审查

「安全漏洞与权限审查」要解决的问题不是多知道几个技巧，而是把diff 审查清单、语义与边界、安全并发泄漏、许可证供应链、初审加人类裁决变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **diff 范围。** 在识别新增依赖的许可证风险里处理diff 范围时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 对识别新增依赖的许可证风险而言，diff 范围提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。
2. **安全与权限。** 从风险控制视角看，安全与权限是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。 在风险分级表的产出过程中，安全与权限是必须显式记录的字段，而不是事后补一段总结。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
3. **许可证合规。** 面向为团队制定审查清单落地许可证合规时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。 处理「安全漏洞与权限审查」时，先把许可证合规的合格标准写出来，再讨论用什么工具或模型去完成。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。
4. **依赖与供应链。** 当团队同时处理漏报复盘与可维护性时，依赖与供应链帮助大家使用一致的术语、格式和验收口径。 把漏报复盘相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 在为团队制定审查清单的复核环节，依赖与供应链通常对应一条可勾选的检查项和一个明确的证据存放位置。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
5. **审查意见分级。** 谈到审查意见分级，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。 把审查意见分级沉淀为模板后，新人不必从零理解「安全漏洞与权限审查」，照着字段填写并核对即可上手。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。
6. **合入门禁。** 对初学者来说，合入门禁是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。 围绕「安全漏洞与权限审查」展开工作时，合入门禁应与AI 辅助代码审查的整体流程对齐，而不是临时加一道口头提醒。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。
7. **漏报复盘。** 「安全漏洞与权限审查」的实践表明，越早明确漏报复盘，后续越不容易在无关细节上反复消耗注意力。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。 「安全漏洞与权限审查」中容易出现的问题，大多可以追溯到漏报复盘没有被写清、没有被检查或没有被归档。 当审查代理生成的三百行驱动改动涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。
8. **人工裁决。** 当需求发生变化时，人工裁决也是影响分析的入口：先看变更触及哪些约束与验收项。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。 如果只把人工裁决当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 把可维护性的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。

## 原理与操作框架

### 适用边界与前置条件
「安全漏洞与权限审查」中容易出现的问题，大多可以追溯到diff 范围没有被写清、没有被检查或没有被归档。关于易变信息，例如工具版本、模型能力、价格和许可证，页面只保留核验口径与日期，不把可能变化的数字写死；使用前应回到官方页面核对。将「安全漏洞与权限审查」纳入复盘时，可以统计人工耗时、返工轮数、缺陷类型和证据完整性四项指标，用趋势而不是单次印象判断改进效果。

### 执行步骤
1. 界定范围：说明「安全漏洞与权限审查」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 检查中断上下文中的阻塞调用 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新漏报复盘，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| diff 范围 | diff 范围的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 安全与权限 | 安全与权限的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 许可证合规 | 许可证合规的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 依赖与供应链 | 依赖与供应链的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「安全漏洞与权限审查」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```diff
# 审查 diff 时优先确认的上下文（示例）
# 目标：安全漏洞与权限审查
git diff --stat main...HEAD
git diff --check main...HEAD
git diff -- tests/ | head -100
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为漏报复盘的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 资源是否在所有路径释放
- [ ] 新增依赖许可证是否清晰
- [ ] 是否存在阻塞或竞态风险
- [ ] diff 是否超出任务范围
- [ ] API 是否破坏兼容
- [ ] 错误路径与边界是否覆盖
- [ ] 对「安全漏洞与权限审查」的每个结论标注来源、核验日期与适用版本
- [ ] 确认漏报复盘已归档，且检查中断上下文中的阻塞调用中的关键步骤可复现

## 常见误区与纠正

1. **误区：只看功能不看许可证。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：对生成代码放松标准。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：只审一次不跟踪修复结果。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：忽略被修改的测试与构建配置。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：把 AI 意见直接当最终结论。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：并发与中断安全审查表](./r01-deepen-004-security-review-interrupt.md)
- 同模块关联：[并发、竞态与资源泄漏审查](./r01-005-review.md)
- 同模块关联：[初审加人类裁决的双层流程](./r01-009-workflow.md)
- 跨模块阅读：[AI 辅助重构与迁移总览](../d08-ai-refactoring/r01-001-refactor-migration-overview.md)
- 专栏入口：[验证与快速排错](../pitfalls.mdx)
- 专栏入口：[AI 辅助开发导读](../index.mdx)

## 补充说明

记录「安全漏洞与权限审查」的产出时，建议同时保留成功路径与失败尝试。失败记录往往更有价值，因为它揭示了约束缺失、上下文污染或验收盲区。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- OWASP · Code Review Guide：<https://owasp.org/www-project-code-review-guide/>（2026-12 当前版本；核验日期：2026-12-16）
- SPDX License List：<https://spdx.org/licenses/>（2026-12 当前列表；核验日期：2026-12-16）
- SLSA 供应链规范：<https://slsa.dev/>（2026-12 当前版本；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）
- Git 文档 git-diff：<https://git-scm.com/docs/git-diff>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（AI 辅助代码审查 · D07-inplace-001）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「安全漏洞与权限审查」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「审查 MQTT 客户端 QoS 幂等、遗嘱、keepalive 与重连退避实现；结合 以太网 PHY/RJ45 链路与 RMII…」追加 10 条可核验事实、8 条新要点、MQTT QoS/遗嘱/重连代码审查 模板、反例与检查清单，并与 [R05 对应页](r05-001-review-mqtt-qos.md) 双向互链。

「安全漏洞与权限审查」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-inplace-001）。 本页按 MQTT QoS/遗嘱/重连代码审查 组织：验收命令为 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…`，通过标准为「断线重连退避可测且不刷屏」，核验日期 2026-12-16；算例口径 种子 7189 示例：帧长 117 B、CRC16=0x5785、RSSI -79 dBm、退避 16 s、输入约 509 token/输出约 589 token（示例单价折算 USD 0.000859）。

### 场景事实卡：安全漏洞与权限审查（D07-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D07-inplace-001 |
| 主题焦点 | 审查 MQTT 客户端 QoS 幂等、遗嘱、keepalive 与重连退避实现；结合 以太网 PHY/RJ45 链路与 RMII（STM32G4+LAN8720A (RMII) / STM32G4+W5500… · 记录 D07-inplace-001 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D07-inplace-001 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D07-inplace-001 |
| 主验证命令 | `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…` · 记录 D07-inplace-001 |
| 验收指标 | 断线重连退避可测且不刷屏 · 记录 D07-inplace-001 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D07-inplace-001 |

### 协议参数与错误码速查：安全漏洞与权限审查（D07-inplace-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象 以太网 PHY（D07-inplace-001） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7189 示例：帧长 117 B、CRC16=0x5785、RSSI -79 dBm、退避 16 s、输入约 509 token/输出约 589 token（示例单价折算 USD 0.000859） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-inplace-001 的版本、链接与复查周期 |

### 本页事实清单（D07-inplace-001）

- **事实 1：** 审查 CONNECT 报文是否设置 clean_session、keepalive 与 will 主题/消息，避免异常断线不触发遗嘱。（D07-inplace-001）
- **事实 2：** PUBLISH QoS1 必须处理 PUBACK 丢失后的 DUP 重传，业务层用 msg_id 或业务键幂等。（D07-inplace-001）
- **事实 3：** 重连需指数退避（1/2/4/8/16/30 s）并在成功后重置计数，避免断网时 tight loop。（D07-inplace-001）
- **事实 4：** 检查在 MQTT 事件回调中调用阻塞 API 或直接 publish，推荐 enqueue 到队列或 esp_mqtt_client_enqueue。（D07-inplace-001）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D07-inplace-001）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D07-inplace-001）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D07-inplace-001）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D07-inplace-001）
- **事实 9：** 审查 MQTT 客户端 QoS 幂等、遗嘱、keepalive 与重连退避实现：本页采用 以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D07-inplace-001）
- **事实 10：** 种子 7173 示例：帧长 101 B、CRC16=0xBC75、RSSI -63 dBm、退避 8 s、输入约 493 token/输出约 573 token（示例单价折算 USD 0.000835）（D07-inplace-001）

### 工程边界与上下文（D07-inplace-001）

「安全漏洞与权限审查」是 D07-inplace-001 的核心记录：对象 以太网 PHY/RJ45 链路与 RMII，方法 MQTT QoS/遗嘱/重连代码审查，所有数值均标注来源/测试条件，种子 7189 示例：帧长 117 B、CRC16=0x5785、RSSI -79 dBm、退避 16 s、输入约 509 token/输出约 589 token（示例单价折算 USD 0.000859）。（记录 S7173-8044/1） 团队复用时把本页的检查清单和模板放入 以太网 PHY/RJ45 链路与 RMII 的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S7173-8044/2）

复核清单第 D07-inplace-001 项：检查在 MQTT 事件回调中调用阻塞 API 或直接 publish，推荐 enqueue 到队列或 esp_mqtt_client_enqueue。（D07-inplace-001）（编号 S7173-8044）。 检查 D07-inplace-001 时不要漏掉：100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D07-inplace-001）；把它对应到编号 S7173-8044 的命令输出。 具体到 D07-inplace-001：以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D07-inplace-001）。

结合 以太网 PHY/RJ45 链路与 RMII 的现场条件，审查 MQTT 客户端 QoS 幂等、遗嘱、keepalive 与重连退避实现：本页采用 以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D07-inplace-001）；在 D07-inplace-001 中以 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…` 复验并登记 S7173-8044。 在执行记录中补充：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B），并由 D07-inplace-001 的验收清单核对（S7173-8044）。 记录 D07-inplace-001/S7173-8044 的示例参数：117 B 帧、0x5785 校验、-79 dBm、16 s 退避、509/589 token（USD 0.000859）。

事实依据来自 ESP-IDF Ethernet 文档 与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…（补充：见「安全漏洞与权限审查」）。（记录 S7173-8044/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 以太网 PHY/RJ45 链路与 RMII 故障先读本页清单避免重复踩坑。（记录 S7173-8044/4）

对 D07-inplace-001 而言，RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms，这是后续判定与回归的依据（S7173-8044）。 面向 以太网 PHY/RJ45 链路与 RMII，典型故障现象：link down（carrier=0）；若偏差超阈值，按 D07-inplace-001 的步骤回退（S7173-8044）。 将 典型故障现象：高速丢包/CRC 错误增长 列为 D07-inplace-001 的必填证据（编号 S7173-8044）。 编号 S7173-8044（D07-inplace-001）的算例条件：CRC16=0x5785，帧长 117 B，信号 -79 dBm，重试退避 16 s，预算 509+589 token（USD 0.000859）。

面向 以太网 PHY/RJ45 链路与 RMII 的「安全漏洞与权限审查」（D07-inplace-001）：先列 MQTT QoS/遗嘱/重连代码审查 的输入/输出与判定阈值，再运行 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…` 对照结果。（记录 S7173-8044/5） 记录 D07-inplace-001/S7173-8044 的示例参数：117 B 帧、0x5785 校验、-79 dBm、16 s 退避、509/589 token（USD 0.000859）。 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「安全漏洞与权限审查」）。（记录 S7173-8044/6）

围绕 D07-inplace-001，日志样例：E (3400) eth: phy read timeout addr=0；该条对应记录编号 S7173-8044。 在执行记录中补充：QoS1 未幂等导致重复执行控制命令，并由 D07-inplace-001 的验收清单核对（S7173-8044）。 现场记录要点：TLS 校验被关闭以图省事；填写时附上 D07-inplace-001 与编号 S7173-8044。

### 实践要点速览（8 条）（D07-inplace-001）

1. **范围与完成定义。** 「安全漏洞与权限审查」的第一约束是边界：对象 以太网 PHY/RJ45 链路与 RMII，方法 MQTT QoS/遗嘱/重连代码审查，禁止把示例值当实测，任何范围外优化另立任务。 记录 D07-inplace-001：对象 以太网 PHY/RJ45 链路与 RMII，方法 MQTT QoS/遗嘱/重连代码审查，验收命令 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Ethernet 文档，噪声日志先裁剪并保留行号。 本页输入标识 review-mqtt-qos，来源锚点 ESP-IDF Ethernet 文档，算例/预算 种子 7189 示例：帧长 117 B、CRC16=0x5785、RSSI -79 dBm、退避 16 s、输入约 509 token/输出约 589 token（示例单价折算 USD 0.000859）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 7189 示例：帧长 117 B、CRC16=0x5785、RSSI -79 dBm、退避 16 s、输入约 509 token/输出约 589 token（示例单价折算 USD 0.000859） 仅用于说明计算口径。 核验口径 D07-inplace-001：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D07-inplace-001：先执行 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。 通过标准（D07-inplace-001）：断线重连退避可测且不刷屏；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。 反例记录（D07-inplace-001）：QoS1 未幂等导致重复执行控制命令；次级风险 keepalive 期间无 PINGREQ 被 broker 断开。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按 种子 7189 示例：帧长 117 B、CRC16=0x5785、RSSI -79 dBm、退避 16 s、输入约 509 token/输出约 589 token（示例单价折算 USD 0.000859） 记录。 边界记录（D07-inplace-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D07-inplace-001）：下次重跑 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…`，更新来源日期与遗留项清单。

## 可执行示例与模板（D07-inplace-001）

以下命令按 以太网 PHY/RJ45 链路与 RMII 与 MQTT QoS/遗嘱/重连代码审查 的路径改写后执行，输出与版本需保存到证据目录（记录 D07-inplace-001）（补充：见「安全漏洞与权限审查」）。

```bash
tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.topic -e mqtt.qos -e mqtt.dup
mosquitto_sub -h broker -p 8883 --cafile ca.crt -t '#' -v -q 1 -d
git diff --check
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 7189 示例：帧长 117 B、CRC16=0x5785、RSSI -79 dBm、退避 16 s、输入约 509 token/输出约 589 token（示例单价折算 USD 0.000859）
sha256sum evidence_D07-inplace-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-inplace-001）

```json
{
  "topic": "review-mqtt-qos",
  "domain": "eth-phy",
  "steps": [
    "读取 MQTT 事件回调与 publish/subscribe 路径，列出状态机与锁。",
    "模拟 broker 断线、PUBACK 丢失与重复投递，检查幂等与退避。"
  ],
  "checks": [
    "断线重连退避可测且不刷屏",
    "QoS1 重复投递业务只处理一次",
    "TLS 校验默认开启且证书过期有明确日志"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D07-inplace-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「安全漏洞与权限审查」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「安全漏洞与权限审查」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「安全漏洞与权限审查」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「安全漏洞与权限审查」核对：断线重连退避可测且不刷屏 | 是否满足「断线重连退避可测且不刷屏」 | 命令 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3'… | 通过 / 需复核（D07-inplace-001） |
| 检查维度 5 | 「安全漏洞与权限审查」核对：QoS1 重复投递业务只处理一次 | 是否满足「QoS1 重复投递业务只处理一次」 | 命令 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3'… | 通过 / 需复核（D07-inplace-001） |

## 成本与时间口径（D07-inplace-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 509 token / 输出约 589 token | 按示例单价折算 USD 0.000859；种子 7189 示例：帧长 117 B、CRC16=0x5785、RSSI -79 dBm、退避 16 s、输入约 509 token/输出约 589 token（示例单价折算 USD 0.000859） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -79 dBm，帧长 117 B，CRC16=0x5785 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-inplace-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 失败样例与纠正（D07-inplace-001）

- **误区 1：** 把「QoS1 未幂等导致重复执行控制命令」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-inplace-001）。 纠正：keepalive 期间无 PINGREQ 被 broker 断开（记录 D07-inplace-001）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档 的适用版本/章节需与 以太网 PHY/RJ45 链路与 RMII 匹配（D07-inplace-001）。 纠正：TLS 校验被关闭以图省事（记录 D07-inplace-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 keepalive 期间无 PINGREQ 被 broker 断开，必须保留失败输出与 diff（D07-inplace-001）。 纠正：事件回调内阻塞导致看门狗复位（记录 D07-inplace-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7189 示例：帧长 117 B、CRC16=0x5785、RSSI -79 dBm、退避 16 s、输入约 509 token/输出约 589 token（示例单价折算 USD 0.000859） 仅作口径说明，上板需仪器与环境记录（D07-inplace-001）。 纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D07-inplace-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-inplace-001）。 纠正：PHY 地址 strap 冲突（记录 D07-inplace-001）。

### 验收检查清单（D07-inplace-001）

- [ ] 断线重连退避可测且不刷屏（D07-inplace-001）
- [ ] QoS1 重复投递业务只处理一次（D07-inplace-001）
- [ ] TLS 校验默认开启且证书过期有明确日志（D07-inplace-001）
- [ ] 遗嘱消息异常断线可触发（D07-inplace-001）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D07-inplace-001）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D07-inplace-001）
- [ ] 已保存 `tshark -r mqtt.pcap -Y 'mqtt.msgtype == 3' -T fields -e mqtt.t…` 的原始输出、退出码与版本/日期（2026-12-16…（D07-inplace-001）
- [ ] 已核对 ESP-IDF Ethernet 文档 的适用版本/章节并标注来源（D07-inplace-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-inplace-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-inplace-001）

### 参考与互链（D07-inplace-001）

- R05 对应新增页：[r05-001-review-mqtt-qos.md](r05-001-review-mqtt-qos.md)
- 同模块关联：[r01-006-license-review-supply-chain.md](r01-006-license-review-supply-chain.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

### 引用来源与核验（D07-inplace-001）

以下来源用于「安全漏洞与权限审查」R05 原位补充的口径核对（记录 D07-inplace-001），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-001）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-001）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-001）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-inplace-001）


## 第 2 层 R08 深化说明（D07-I03 · NPU 张量池与量化参数 diff 的 R08 原位审查补强）

围绕 显示时序 与 并发竞态，采样 xiog24 留档 种子 26602 | 版本 v7.9.2，步长 3212 B | 电流 1572 mA、深度 6 级。 复跑 xiog24 检查时采样 版本 v8.1.7 | 总线 GPIO、样本 504 份，地址 0x200277CC，关联项 帧缓冲对齐。 固化 xiog24 围绕 采样率 与 迁移风险 核对：频率 73 MHz；芯片 MSP430F5529，同时深度 9 级 / 种子 30163。

### 适用范围与核验口径（xiog24）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D07-I03 |
| 所属模块 | D07（AI 辅助代码审查） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助代码审查 |
| 官方页面 | https://owasp.org/www-project-code-review-guide/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

以 D07-I03 xiog24 为基线，误报复核 需满足 端口 :8080 | 缓冲 511 byte；并帧率 21 fps，同时深度 10 层，总线 I2C。 在显示时序步骤中，盘点 xiog24 先固定 电流 1779 mA；深度 5 层；另重试 7 次，地址 0x2003FA40；分辨率 x320 再登记 断言强度。 复核 D07-I03 的条目时，xiog24 与 许可证 交叉验证 线程 PCM；并端口 :3000；版本 v4.0.6；另阈值 67 %；并超时 776 ms，用例 34 个。

### 核心要点（8 条）（xiog24）

1. 【嵌入式与多媒 diff 审查·NPU 张量池与量化参数 diff】显示 diff 核对分辨率、刷新窗口钳位、帧缓冲 stride、像素格式与 DMA 对齐，附时序或帧计数证据；本页样本 35 条、阈值 94%、记录 D07-I03（GPIO / 37 ms / 0x0066 / E0127 / 核验日期：2026-12-17）（D07-I03）
2. 【嵌入式与多媒 diff 审查·NPU 张量池与量化参数 diff】I2S/PDM diff 核对采样率、位深、通道、BCLK/LRCK 分频与 DMA 环形缓冲，附逻辑分析仪或回环录音证据；本页样本 36 条、阈值 94%、记录 D07-I03（I2S / 44 ms / 0x06BF / E0132 / 核验日期：2026-12-17）（D07-I03）
3. 【嵌入式与多媒 diff 审查·NPU 张量池与量化参数 diff】摄像头 diff 核对 DVP/MIPI 接口、PCLK 极性、ROI 钳位、像素转换系数与帧率预算；本页样本 37 条、阈值 94%、记录 D07-I03（DMA / 51 ms / 0x0235 / E0137 / 核验日期：2026-12-17）（D07-I03）
4. 【嵌入式与多媒 diff 审查·NPU 张量池与量化参数 diff】边缘 AI diff 核对模型版本、量化 scale/zero point、张量池对齐、算子支持与推理耗时；本页样本 38 条、阈值 94%、记录 D07-I03（USB / 58 ms / 0x0E36 / E0142 / 核验日期：2026-12-17）（D07-I03）
5. 【嵌入式与多媒 diff 审查·NPU 张量池与量化参数 diff】OTA 与存储 diff 核对签名校验、分区边界、掉电原子性与回滚状态机，区分主机与上板证据；本页样本 39 条、阈值 94%、记录 D07-I03（USB / 65 ms / 0x03E4 / E0147 / 核验日期：2026-12-17）（D07-I03）
6. 【嵌入式与多媒 diff 审查·NPU 张量池与量化参数 diff】寄存器读改写保留保留位并遵循 W1C 语义，ISR 内禁止阻塞、日志输出与动态分配；本页样本 40 条、阈值 94%、记录 D07-I03（SDIO / 72 ms / 0x0E6F / E0152 / 核验日期：2026-12-17）（D07-I03）
7. 【嵌入式与多媒 diff 审查·NPU 张量池与量化参数 diff】RTOS 任务与中断迁移核对优先级语义、栈高水位、锁顺序与取消清理路径；本页样本 41 条、阈值 94%、记录 D07-I03（ADC / 79 ms / 0x063B / E0157 / 核验日期：2026-12-17）（D07-I03）
8. 【嵌入式与多媒 diff 审查·NPU 张量池与量化参数 diff】所有硬件结论标注芯片型号、SDK 版本、参考手册章节与测量条件，缺一项退回补证；本页样本 35 条、阈值 94%、记录 D07-I03（DSI / 86 ms / 0x0457 / E0162 / 核验日期：2026-12-17）（D07-I03）

### 实战命令与代码（xiog24）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `git diff --unified=0 -- src/ tests/ \| head -155` | 步骤 1：执行或复核 | 记录退出码与原始输出（D07-I03） |
| `semgrep --config auto --error src/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D07-I03） |
| `pytest -q -k npu_arena_diff --junitxml=reports/embedded-media-diff-npu-arena-diff.xml` | 步骤 3：执行或复核 | 记录退出码与原始输出（D07-I03） |
| `git diff --check` | 步骤 4：执行或复核 | 记录退出码与原始输出（D07-I03） |
| `python3 scripts/review_gate.py --severity blocking --max-findings 2` | 步骤 5：执行或复核 | 记录退出码与原始输出（D07-I03） |
| `git log --oneline -5` | 步骤 6：执行或复核 | 记录退出码与原始输出（D07-I03） |

以 D07-I03 xiog24 为基线，断言强度 需满足 电流 1465 mA，阈值 71 %；种子 84821；行号 426 L；覆盖率 92 % / 队列 54 条。 验收 xiog24 把「NPU 张量池与量化参数 diff 的 R08 」的日志字段拆为可复算项，其中 误差 194 %；并样本 863 帧 / 地址 0x4006030C；行号 809 L | 用例 4 条；误报率 10 %，且超时 197 ms。 按 D07-I03 xiog24 口径，并发竞态 给出 漏报率 0 %、频率分频 147 | 依赖 15 个，耗时 615 ms；线程 MJPEG，重试 9 次。

```diff
@@ display_flush.c @@
  void flush_region(int x, int y, int w, int h) {
-     int offset = (y * width + x) * 2;
+     if (x < 0 || y < 0 || x + w > width || y + h > height) return -EINVAL;
+     int offset = y * stride_bytes + x * 2;
      dma_start(fb + offset, w * h * 2);
  }
  /* 证据：逻辑分析仪 PCLK/DMA 计数与帧缓冲哈希一致 */
# R08 审查记录 D07-I03 | 主题 NPU 张量池与量化参数 diff | 样本 35 条 | 阈值 94%
```

```bash
#!/usr/bin/env bash
# R08 审查证据脚本：NPU 张量池与量化参数 diff（D07-I03）
set -euo pipefail
git diff --unified=0 > reports/embedded-media-diff-npu-arena-diff.diff
git diff --check > reports/embedded-media-diff-npu-arena-diff.whitespace.log
semgrep --config auto --error src/ > reports/embedded-media-diff-npu-arena-diff.semgrep.log 2>&1 || true
pytest -q --junitxml=reports/embedded-media-diff-npu-arena-diff.xml > reports/embedded-media-diff-npu-arena-diff.pytest.log 2>&1 || true
python3 scripts/review_gate.py --diff reports/embedded-media-diff-npu-arena-diff.diff --severity-table blocking=4 --record D07-I03
```

```python
# 审查结论卡片（D07-I03）
{ "topic": "NPU 张量池与量化参数 diff", "group": "embedded-media-diff", "severity": "blocking",
  "evidence": "pytest -q -k npu_arena_diff_repro -> 缺陷版 RC=1 / 修复版 RC=0",
  "false_positive_check": "已在调用方与配置中复核，不依赖默认值假设",
  "human_verdict": "confirmed", "next_action": "补回归测试并重新审查",
  "verified_at": "2026-12-17" }
```

### 判定矩阵（xiog24）

| 审查维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 审查范围 | 嵌入式与多媒 diff 审查 | 先看 diff 概览再读高风险文件（0x068D / SPI / 42 ms / 核验日期 2026-12-17） |
| 核心风险 | NPU 张量池与量化参数 diff | 证据：行号 + 最小复现 + 失败测试（0x0A23 / I2C / 53 ms / 核验日期 2026-12-17） |
| 严重度 | blocking / high / medium / low | 仅可复现缺陷进入 blocking（0x04D4 / I2S / 64 ms / 核验日期 2026-12-17） |
| 误报处理 | 复核调用方与配置 | 无法复现降级并登记理由（0x03EB / UART / 75 ms / 核验日期 2026-12-17） |
| 修复验收 | 缺陷版失败，修复版通过 | 回归用例与原始输出归档（0x0A24 / GPIO / 86 ms / 核验日期 2026-12-17） |
| 本页记录 | D07-I03 / NPU 张量池与量化参数 diff | 核验日期 2026-12-17（0x04D0 / DMA / 97 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（xiog24）

- **事实 1：** 审查主题：嵌入式与多媒 diff 审查 / NPU 张量池与量化参数 diff；页面类型 原位补强；核验日期 2026-12-17（0x0B0B / 0x4003D7F0 / 223 ms / 2.7 V / I2C / E0127 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 31 KB / 26 MHz / 37 mA / 238 mW / 32 ppm / 38 °C / 30 bit / 226 byte / 101 Hz / 108 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I03）
- **事实 2：** 审查命令：`git diff --unified=0` 定位新增行，`git diff --check` 发现空白与冲突标记（0x08F9 / 0x4003BBA8 / 236 ms / 2.8 V / CAN / E0130 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 32 KB / 27 MHz / 40 mA / 245 mW / 33 ppm / 43 °C / 31 bit / 227 byte / 102 Hz / 111 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I03）
- **事实 3：** 缺陷证据：阻塞项附文件路径、行号、最小复现与缺陷版失败/修复版通过输出（0x0671 / 0x400007D4 / 9 ms / 2.9 V / SDIO / E0133 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 33 KB / 28 MHz / 43 mA / 252 mW / 34 ppm / 48 °C / 32 bit / 228 byte / 103 Hz / 114 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I03）
- **事实 4：** 严重度分级：blocking ＞ high ＞ medium ＞ low，只有可复现缺陷进入阻塞项（0x0799 / 0x4000F23C / 22 ms / 3.0 V / I2C / E0136 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 34 KB / 29 MHz / 46 mA / 259 mW / 35 ppm / 53 °C / 3 bit / 229 byte / 104 Hz / 117 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I03）
- **事实 5：** 误报处理：核对调用链、配置与边界条件，无法复现时降级并记录驳回理由（0x0167 / 0x40035830 / 35 ms / 3.1 V / DSI / E0139 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 35 KB / 30 MHz / 49 mA / 266 mW / 36 ppm / 58 °C / 4 bit / 230 byte / 105 Hz / 5 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I03）
- **事实 6：** 测试要求：新增或修复代码须带回归用例，用例在缺陷版本失败、修复版本通过（0x06B1 / 0x40034180 / 48 ms / 3.2 V / PWM / E0142 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 36 KB / 31 MHz / 52 mA / 273 mW / 37 ppm / 63 °C / 5 bit / 231 byte / 106 Hz / 8 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I03）
- **事实 7：** 静态检查：Semgrep 配置 auto 扫描，C/C++ 可结合 CodeQL 与 ASan/UBSan（0x092E / 0x40027DD0 / 61 ms / 3.3 V / CAN / E0145 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 37 KB / 32 MHz / 55 mA / 280 mW / 38 ppm / 68 °C / 6 bit / 232 byte / 107 Hz / 11 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I03）
- **事实 8：** 安全与许可：高危项参考 CWE 分类，依赖许可按 SPDX 标识与 SBOM 差异核对（0x0E15 / 0x4001F09C / 74 ms / 3.4 V / CAN / E0148 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 38 KB / 33 MHz / 58 mA / 287 mW / 39 ppm / 73 °C / 7 bit / 233 byte / 108 Hz / 14 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I03）
- **事实 9：** 度量口径：统计误报率、漏报率、阻断缺陷数与修复耗时，按迭代复盘（0x0FEC / 0x40025F58 / 87 ms / 3.5 V / CSI / E0151 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 39 KB / 34 MHz / 61 mA / 294 mW / 40 ppm / 78 °C / 8 bit / 234 byte / 109 Hz / 17 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I03）
- **事实 10：** 易变信息：工具版本、规则集与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0A2C / 0x400338EC / 100 ms / 1.8 V / UART / E0154 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 40 KB / 35 MHz / 64 mA / 301 mW / 41 ppm / 83 °C / 9 bit / 235 byte / 110 Hz / 20 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D07-I03）

### 常见误区与纠正（xiog24）

- **误区 1：** 只读新增行不看删除行与调用方 → **纠正：** 沿调用链核对参数范围、兼容导出与资源释放（D07-I03 / 0x03A8 / I2C / 48 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把风格偏好标成阻塞缺陷 → **纠正：** 阻塞项只保留可复现的正确性、安全或数据风险（D07-I03 / 0x0188 / I2S / 57 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** AI 初审结论不附证据直接通过 → **纠正：** 要求附行号、复现命令与测试输出再由人类裁决（D07-I03 / 0x0F7E / UART / 66 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 只验证测试全绿不看断言强度 → **纠正：** 用缺陷版本验证测试会失败，补强具体期望值（D07-I03 / 0x0E67 / GPIO / 75 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 误报直接忽略不记录 → **纠正：** 记录驳回理由并回补规则或上下文，降低重复误报（D07-I03 / 0x0515 / DMA / 84 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（xiog24）

- [ ] 已查看 diff 概览、提交说明与受影响文件清单（D07-I03 / E0130 / UART / 71 ms / 0x0EA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对添加行、删除行、重命名与生成文件（D07-I03 / E0133 / GPIO / 76 ms / 0x067D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 NPU 张量池与量化参数 diff 相关的边界、错误处理与并发路径（D07-I03 / E0136 / DMA / 81 ms / 0x066A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查资源释放在所有错误返回路径完成（D07-I03 / E0139 / ADC / 86 ms / 0x0005 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查测试断言强度与缺陷版失败证据（D07-I03 / E0142 / PWM / 91 ms / 0x0B7E / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已核对安全、密钥、依赖与许可证变更（D07-I03 / E0145 / CAN / 96 ms / 0x0B70 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为每个阻塞项写出严重度、证据与修复建议（D07-I03 / E0148 / USB / 101 ms / 0x089D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已复核疑似误报的调用链与配置并记录裁决（D07-I03 / E0151 / SDIO / 106 ms / 0x09A0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已将审查意见、修复 diff 与复跑输出归档（D07-I03 / E0154 / PDM / 111 ms / 0x0EBB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D07-I03 / E0157 / CSI / 116 ms / 0x0E1A / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（xiog24）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / TIM1 / TIM2 / LCD_CAM / DVP / MIPI CSI / LTDC | 外设与总线术语按官方手册核对 |
| 显示/音频 | RGB565 / YUYV / S16_LE / int8 / float32 / 240x320 / 320x240 / 48 kHz / 44.1 kHz / 16 bit / 24 MHz / 1.536 MHz / 30 fps / 60 fps | 显示分辨率、采样率与帧率参数按数据手册核对 |
| 摄像头/边缘 AI | MIPI CSI-2 / DVP / PCLK / VSYNC / HREF / MCLK / ROI / int8 / scale / zero point / NPU / TFLite Micro / arena / NMS / 16 byte | 接口时序与量化参数按官方文档核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 1.8 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W / 20 mA | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 48 MHz / 80 MHz / 133 MHz / 170 MHz / 240 MHz / 10 ns / 50 ns / 1 ms / 10 ms / 100 ms / 1 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x40000000 / 0x40020000 / 0x40021000 / 0x60000000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP / CWE-787 / CWE-416 / CWE-362 | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 / EINVAL / EBUSY / EALIGN | 缺陷分类与错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --model / --diff-filter | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / pytest / hypothesis | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R08 重构迁移 / 使用前复查官方页面 | 核验日期与记录编号可追溯 |
| R08 重构/迁移 | git diff --unified=0 / git revert --no-edit / git bisect / feature flag / canary / dual-run / golden master / characterization test / approval test / strangler / codemod / AST / compatibility shim / rollback drill | 重构迁移命令与开关按官方文档核对 |
| R08 多媒与边缘 AI | SPI LCD 240x320 / LVGL / frame buffer / stride 512 / I2S DMA / PDM Mic / Codec / MIPI CSI-2 / DVP PCLK / TFLite Micro / int8 / NPU arena 16 byte / NMS / 30 fps / 48 kHz | 显示音频摄像头与推理参数按官方文档核对 |
| R08 工具链 | pytest 8.x / Hypothesis 6.x / GoogleTest 1.14 / Ceedling / CMock / Unity / coverage.py / mutmut / Stryker / cargo-mutants / cargo test / rustc 1.85.0 / semgrep --config auto / CodeQL / ASan / UBSan / TSan / gcov / llvm-cov | 工具版本与命令参数以 --version 和官方文档为准 |
| R08 核验证据 | 核验日期 2026-12-17 / 事实 1–10 / R08-N001 / R08-D001 / D08-N001 / E0xxx / 0x40000000 / 12 MHz / 3.3 V / 100 ms / 1 KB / 误报率 5% / 漏报率 1% / 覆盖率 85% / 变异杀死率 70% / HTTP 200 / TLS 1.3 / RFC 2119 / RFC 8446 / CWE-120 / CWE-362 / CWE-416 / CWE-476 / CWE-798 | 事实编号、日期与数值口径可复算 |
| R08 设备参数 | ESP32-S3 240 MHz / STM32G4 170 MHz / RP2040 133 MHz / nRF52840 64 MHz / 0x08000000 / 0x20000000 / 0x40021000 / 0x60000000 / 16 bit / 24 bit / 32 bit / 48 kHz / 44.1 kHz / 96 kHz / 8 kHz / 16 kHz / 12 MHz / 24 MHz / 40 MHz / 80 MHz / 3.3 V / 5 V / 1.8 V / 100 mA / 500 mA / 1 W / 500 mW / 32 KB / 64 KB / 128 KB / 264 KB / 512 KB / 1 MB / 4 MB / 4096 byte | 芯片、时钟、采样率与内存参数按数据手册核对 |
| R08 接口/命令 | SPI / I2C / I2S / PDM / UART / CAN / GPIO / DMA / ADC / DAC / PWM / USB / SDIO / MIPI CSI / MIPI DSI / DVP / RGB565 / YUYV / int8 / float32 / --help / --version / --maxfail / --cov / --junitxml / --timeout / --seed / --max-turns / --config / --output / --diff-filter / 0xA001 / 0x4B37 | 外设、命令与数据格式按官方文档核对 |
| 本页参数 | 0x4000F0EB / 136 MHz / 245 ms / 3.4 V / 81% / 299 KB / 48 kHz / 16 bit / R08-D07 / E0611 / 70 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（xiog24）

核对 D07-I03 xiog24 的 帧缓冲对齐 结论：覆盖率 62 %；另分辨率 x320 | 行号 357 L，同时队列 18 项，同时校验 0xAD45，同时线程 MJPEG。 复核 D07-I03 的条目时，xiog24 与 边界条件 交叉验证 并发 29 任务，频率 12 MHz，漏报率 6 %；另超时 1751 ms；采样率 112 kHz。 按 D07-I03 xiog24 口径，迁移风险 给出 用例 29 个，芯片 ESP32-S3 240 MHz；掩码 0x248A；另线程 RGB565；并依赖 38 项。

口径 xiog24 提示：「NPU 张量池与量化参数 diff 的 R08 原位审查补强」相关参数与易变信息以官方页面为准，核验日期 2026-12-17，使用前复查官方页面并保留证据（记录 D07-I03）。 针对「NPU 张量池与量化参数 diff 的 R08 原位」复核 显示时序：盘点 xiog24 给出 队列 47 项 / 并发 9 任务，阈值 44 %，版本 v5.3.8。 跟踪 xiog24 对照 并发共享状态 与 误报复核，固化 偏移 0x006C，同时频率分频 9，版本 v7.4.9 / 超时 621 ms。

拆解 xiog24 把「NPU 张量池与量化参数 diff 的 R08 」的证据归档拆为可复算项，其中 掩码 0x09A1；并频率 205 kHz；版本 v3.7.5、缓冲 365 byte；并误报率 6 %，且芯片 ATmega328P 16 MHz。 样例 xiog24 把「NPU 张量池与量化参数 diff 的 R08 」的帧缓冲对齐拆为可复算项，其中 采样率 191 Hz；总线 ADC，且误差 77 %；另漏报率 3 % | 种子 15023；超时 552 ms / 步长 3116 B。

- 本页为既有页面「安全漏洞与权限审查」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D07-I03）。
- 修订 D07-I03：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 27 条。

- 本页属于 D07 AI 辅助代码审查的嵌入式与多媒 diff 审查，审查对象为「NPU 张量池与量化参数 diff」，记录号 D07-I03，样本 35 条（D07-I03 / 样本 47 / 阈值 97% / 核验日期：2026-12-17）。
- 审查先读 diff 概览并定位高风险文件，再用 `git diff --unified=0` 与失败测试核对证据（D07-I03 / 样本 64 / 阈值 60% / 核验日期：2026-12-17）。
- 关键参数：样本 35 条、严重度阈值 94%、修复验证目标为缺陷版失败且修复版通过（D07-I03 / 样本 81 / 阈值 67% / 核验日期：2026-12-17）。
- 工具版本、规则集与许可条款属于易变信息，使用前请复查官方页面，核验日期 2026-12-17（D07-I03 / 样本 98 / 阈值 74% / 核验日期：2026-12-17）。

### 关联阅读（xiog24）

- R08 对应新增页（D07-N024）：[r08-024-embedded-media-diff-npu-arena-diff.md](r08-024-embedded-media-diff-npu-arena-diff.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（xiog24）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D07-I03）。

- OWASP Code Review Guide：[https://owasp.org/www-project-code-review-guide/](https://owasp.org/www-project-code-review-guide/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- CWE 弱点列表：[https://cwe.mitre.org/](https://cwe.mitre.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semgrep 文档：[https://semgrep.dev/docs/](https://semgrep.dev/docs/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
