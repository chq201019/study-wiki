---
title: "权限分级与审批制度"
description: "权限分级与审批制度：团队流程与治理主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r01", "团队流程与治理", "round/r05", "r05-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "GitHub Docs · About CODEOWNERS · https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "NIST SSDF · https://csrc.nist.gov/projects/ssdf · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Git 文档 githooks · https://git-scm.com/docs/githooks · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "GitHub Actions 文档 · https://docs.github.com/en/actions · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "OWASP · LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12 当前版本 · 核验日期：2026-12-16"
deepened_in_r05: 第2层R05
r05_inplace: true
---

# 权限分级与审批制度

本页围绕「权限分级与审批制度」给出可直接落地的方法、模板与验收口径，属于「团队流程与治理」模块的第 2 层 R01 内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **升级路径。** 「权限分级与审批制度」中容易出现的问题，大多可以追溯到升级路径没有被写清、没有被检查或没有被归档。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 从风险控制视角看，升级路径是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 把团队规范相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
2. **制度迭代。** 如果只把制度迭代当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 将CODEOWNERS集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 在在 CI 中加入隐式检查与密钥扫描的复核环节，制度迭代通常对应一条可勾选的检查项和一个明确的证据存放位置。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。
3. **目录级规则。** 对制定 Definition of Done而言，目录级规则提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 检查所选模型或工具的权限档位是否遵循最小授权，禁止不必要的联网与写入。 处理「权限分级与审批制度」时，先把目录级规则的合格标准写出来，再讨论用什么工具或模型去完成。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
4. **AGENTS.md。** 对初学者来说，AGENTS.md是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 在团队规则文件的产出过程中，AGENTS.md是必须显式记录的字段，而不是事后补一段总结。 当团队统一 AGENTS.md 与子目录规则涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
5. **CI 门禁。** 针对「权限分级与审批制度」，CI 门禁首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 学习「权限分级与审批制度」时，不要只记住工具按钮，更要理解CI 门禁背后的原因：它让结果可追溯、可比较。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
6. **代码所有权。** 在跨时区交接代理任务里处理代码所有权时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 把代码所有权纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。
7. **验收责任。** 面向在 CI 中加入隐式检查与密钥扫描落地验收责任时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 执行时先列出允许范围与禁止项，把任务拆成能独立验证的小步，并在每步后保留结果。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 「权限分级与审批制度」的实践表明，越早明确验收责任，后续越不容易在无关细节上反复消耗注意力。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
8. **审批制度。** 当需求发生变化时，审批制度也是影响分析的入口：先看变更触及哪些约束与验收项。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。 在团队流程与治理模块里，审批制度常与升级路径一起出现，两者需要在同一份任务记录里互相印证。 把任务拆分的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。

## 原理与操作框架

### 适用边界与前置条件
把升级路径纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。把要点落到检查表时，每条最好都能回答三个问题：看什么、合格标准是什么、证据放在哪里。无法回答的条目应删除或改写。不要把「权限分级与审批制度」当成一次性演示。真正有效的做法是形成可复制的最小流程，让新成员照着清单就能完成第一次实践。

### 执行步骤
1. 界定范围：说明「权限分级与审批制度」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 团队统一 AGENTS.md 与子目录规则 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新CODEOWNERS，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 升级路径 | 升级路径的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 制度迭代 | 制度迭代的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 目录级规则 | 目录级规则的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| AGENTS.md | AGENTS.md的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「权限分级与审批制度」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# AGENTS.md（团队模板）

## 仓库与构建
- 构建命令：
- 测试命令：
- 烧录/上板限制：

## 目录规则
- `src/`：允许编辑；`docs/`：仅更新说明；`vendor/`：只读

## 红线
- 不删除或跳过测试；不关闭警告；不改 CI 门禁；不提交密钥

## 验收与交接
- 每次任务附：diff 摘要、测试输出、遗留项、核验日期
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为CODEOWNERS的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 所有权是否明确到团队或角色
- [ ] DoD 是否要求证据而非口头确认
- [ ] CI 是否阻断密钥与危险改动
- [ ] 规则文件是否分目录且可维护
- [ ] 培训是否包含实操考核
- [ ] 权限分级是否与风险匹配
- [ ] 对「权限分级与审批制度」的每个结论标注来源、核验日期与适用版本
- [ ] 确认CODEOWNERS已归档，且团队统一 AGENTS.md 与子目录规则中的关键步骤可复现

## 常见误区与纠正

1. **误区：培训只讲工具不讲验收方法。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：跨团队交接没有明确收件人。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：所有任务都走同一审批级别。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：DoD 没有可执行证据。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：规则文件过长无人维护。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：代码所有权与 CODEOWNERS 示例](./r01-deepen-005-codeowners.md)
- 同模块关联：[代码所有权与审查责任](./r01-006-review.md)
- 同模块关联：[远程协作与跨时区流程](./r01-010-workflow.md)
- 跨模块阅读：[ESP32 实测案例：传感器驱动闭环](../d17-case-studies/r01-001-esp32.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 补充说明

对高风险操作设置人工闸门并不等于效率低，相反它把人的注意力集中在真正需要判断的位置，把重复搬运交给自动化。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- GitHub Docs · About CODEOWNERS：<https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners>（2026-12 当前文档；核验日期：2026-12-16）
- NIST SSDF：<https://csrc.nist.gov/projects/ssdf>（2026-12 当前版本；核验日期：2026-12-16）
- Git 文档 githooks：<https://git-scm.com/docs/githooks>（2026-12 当前版本；核验日期：2026-12-16）
- GitHub Actions 文档：<https://docs.github.com/en/actions>（2026-12 当前文档；核验日期：2026-12-16）
- OWASP · LLM Top 10：<https://genai.owasp.org/llm-top-10/>（2026-12 当前版本；核验日期：2026-12-16）


---

## 第 2 层 R05 深化说明（团队流程与治理 · D16-inplace-001）

> **第 2 层 R05 原位深化说明（核验日期：2026-12-16）**：本区块为「权限分级与审批制度」的 R05 原位补充，保留上方 R01–R04 全部正文与原 URL 不变；围绕无线/网络/协议调试的「制定抓包/日志/串口采集与提交的统一规范；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI)…」追加 10 条可核验事实、8 条新要点、团队网络调试规范 模板、反例与检查清单，并与 [R05 对应页](r05-001-team-network-debug-spec.md) 双向互链。

「权限分级与审批制度」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D16-inplace-001）。 本页按 团队网络调试规范 组织：验收命令为 `python3 tools/debug_pack_check.py debug_pack/`，通过标准为「采集模板覆盖四类证据」，核验日期 2026-12-16；算例口径 种子 6297 示例：帧长 65 B、CRC16=0x52C9、RSSI -67 dBm、退避 4 s、输入约 1017 token/输出约 177 token（示例单价折算 USD 0.000517）。

### 本页信息卡：权限分级与审批制度（D16-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D16-inplace-001 |
| 主题焦点 | 制定抓包/日志/串口采集与提交的统一规范；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 /… · 记录 D16-inplace-001 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D16-inplace-001 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D16-inplace-001 |
| 主验证命令 | `python3 tools/debug_pack_check.py debug_pack/` · 记录 D16-inplace-001 |
| 验收指标 | 采集模板覆盖四类证据 · 记录 D16-inplace-001 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D16-inplace-001 |

### 寄存器与命令速查：权限分级与审批制度（D16-inplace-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D16-inplace-001） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6297 示例：帧长 65 B、CRC16=0x52C9、RSSI -67 dBm、退避 4 s、输入约 1017 token/输出约 177 token（示例单价折算 USD 0.000517） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D16-inplace-001 的版本、链接与复查周期 |

### 可核验事实清单（D16-inplace-001）

- **事实 1：** 规定采集清单：问题描述、版本/commit、硬件接线、网络拓扑、日志时间窗、pcap 摘要与复现脚本。（D16-inplace-001）
- **事实 2：** 规定统一工具版本与命令模板（tcpdump/tshark/idf.py monitor/mosquitto_sub）。（D16-inplace-001）
- **事实 3：** 规定敏感数据处理：密码/token/私钥/MAC/IP 脱敏规则与访问审批。（D16-inplace-001）
- **事实 4：** 规定提交给 AI 的上下文包格式与脱敏检查，避免把原始大文件直接贴出。（D16-inplace-001）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D16-inplace-001）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D16-inplace-001）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D16-inplace-001）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D16-inplace-001）
- **事实 9：** 制定抓包/日志/串口采集与提交的统一规范：本页采用 LoRa/LoRaWAN 入网与距离排错 作为落地对象，示例值均标注条件（D16-inplace-001）
- **事实 10：** 种子 6281 示例：帧长 49 B、CRC16=0xB7B9、RSSI -51 dBm、退避 2 s、输入约 1001 token/输出约 161 token（示例单价折算 USD 0.000494）（D16-inplace-001）

### 问题背景与适用边界（D16-inplace-001）

面向 LoRa/LoRaWAN 入网与距离排错 的「权限分级与审批制度」（D16-inplace-001）：先列 团队网络调试规范 的输入/输出与判定阈值，再运行 `python3 tools/debug_pack_check.py debug_pack/` 对照结果。（记录 S6281-6997/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Semtech SX1276 产品页 的版本与访问日期。（记录 S6281-6997/2）

检查 D16-inplace-001 时不要漏掉：SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00；把它对应到编号 S6281-6997 的命令输出。 记录 D16-inplace-001 的关键前提：SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack；对应 S6281-6997 的证据文件。 把以下内容写入 D16-inplace-001 的复现记录：典型故障现象：上报距离只有 200 m（S6281-6997）。

在执行记录中补充：典型故障现象：网关收不到 uplink，并由 D16-inplace-001 的验收清单核对（S6281-6997）。 把上述事实落到 LoRa/LoRaWAN 入网与距离排错 场景：日志样例：W (6500) lorawan: JoinAccept not received, retry 1，最终以 `python3 tools/debug_pack_check.py debug_pack/` 输出复核（D16-inplace-001 / S6281-6997）（补充：见「权限分级与审批制度」）。 对 D16-inplace-001 的预算口径（S6281-6997）：输入 1017 token、输出 177 token、折算 USD 0.000517；伴随 0x52C9/65 B/-67 dBm/4 s 的复算参数。

把正常与异常现象都转为可判定条目，并保存到 LoRa/LoRaWAN 入网与距离排错 的证据目录；参数 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…（补充：见「权限分级与审批制度」）。（记录 S6281-6997/3） 最终交付包含：证据包、命令记录、种子 6297 示例：帧长 65 B、CRC16=0x52C9、RSSI -67 dBm、退避 4 s、输入约 1017 token/输出约 177 token（示例单价折算 USD 0.000517） 的预算说明、风险清单与验收签字。（记录 S6281-6997/4）

工作底稿里应保留这一条：各人抓包过滤/时间戳不一致（D16-inplace-001 / S6281-6997）。 在 LoRa/LoRaWAN 入网与距离排错 任务里，规定采集清单：问题描述、版本/commit、硬件接线、网络拓扑、日志时间窗、pcap 摘要与复现脚本。（D16-inplace-001），随后用 D16-inplace-001/S6281-6997 的记录对照预期。 在 D16-inplace-001 的证据表中补一行：规定敏感数据处理：密码/token/私钥/MAC/IP 脱敏规则与访问审批。（D16-inplace-001）（编号 S6281-6997）。 本页 S6281-6997 复算样例：0x52C9（CRC16）、65 B 载荷、-67 dBm、4 s、1017/177 token、USD 0.000517，记录于 D16-inplace-001。

D16-inplace-001 把「权限分级与审批制度」当作可验证工程：对象 LoRa/LoRaWAN 入网与距离排错，方法 团队网络调试规范，预算口径 种子 6297 示例：帧长 65 B、CRC16=0x52C9、RSSI -67 dBm、退避 4 s、输入约 1017 token/输出约 177 token（示例单价折算 USD 0.000517）。（记录 S6281-6997/5） 记录 D16-inplace-001/S6281-6997 的示例参数：65 B 帧、0x52C9 校验、-67 dBm、4 s 退避、1017/177 token（USD 0.000517）。 本页算例/预算口径：种子 6297 示例：帧长 65 B、CRC16=0x52C9、RSSI -67 dBm、退避 4 s、输入约 1017 token/输出约 177 token（示例单价折算 USD 0.000517）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S6281-6997/6）

围绕 D16-inplace-001，LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D16-inplace-001）；该条对应记录编号 S6281-6997。 执行 团队网络调试规范 时注意：SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D16-inplace-001）；最终由 D16-inplace-001 的清单核验（S6281-6997）。 检查 D16-inplace-001 时不要漏掉：制定抓包/日志/串口采集与提交的统一规范：本页采用 LoRa/LoRaWAN 入网与距离排错 作为落地对象，示例值均标注条件（D16-inplace-001）；把它对应到编号 S6281-6997 的命令输出。

### 关键结论与口径（8 条）（D16-inplace-001）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/debug_pack_check.py debug_pack/` 的退出码/摘要，再决定是否修改配置或代码。 记录 D16-inplace-001：对象 LoRa/LoRaWAN 入网与距离排错，方法 团队网络调试规范，验收命令 `python3 tools/debug_pack_check.py debug_pack/`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Semtech SX1276 产品页，噪声日志先裁剪并保留行号。 本页输入标识 team-network-debug-spec，来源锚点 Semtech SX1276 产品页，算例/预算 种子 6297 示例：帧长 65 B、CRC16=0x52C9、RSSI -67 dBm、退避 4 s、输入约 1017 token/输出约 177 token（示例单价折算 USD 0.000517）。
3. **事实参数与口径。** 引用官方来源 Semtech SX1276 产品页 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D16-inplace-001：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/debug_pack_check.py debug_pack/` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D16-inplace-001：先执行 `python3 tools/debug_pack_check.py debug_pack/` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。 通过标准（D16-inplace-001）：采集模板覆盖四类证据；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D16-inplace-001）：各人抓包过滤/时间戳不一致；次级风险 敏感数据随意上传工单。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按 种子 6297 示例：帧长 65 B、CRC16=0x52C9、RSSI -67 dBm、退避 4 s、输入约 1017 token/输出约 177 token（示例单价折算 USD 0.000517） 记录。 边界记录（D16-inplace-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/debug_pack_check.py debug_pack/` 与关键边界样例，确认指标未退化再切换并保留回滚路径。 复查安排（D16-inplace-001）：下次重跑 `python3 tools/debug_pack_check.py debug_pack/`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D16-inplace-001）

以下命令按 LoRa/LoRaWAN 入网与距离排错 与 团队网络调试规范 的路径改写后执行，输出与版本需保存到证据目录（记录 D16-inplace-001）（补充：见「权限分级与审批制度」）。

```bash
python3 tools/debug_pack_check.py debug_pack/
tshark -r cap.pcap -q -z io,stat,1 | head
git rev-parse HEAD && idf.py --version
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 6297 示例：帧长 65 B、CRC16=0x52C9、RSSI -67 dBm、退避 4 s、输入约 1017 token/输出约 177 token（示例单价折算 USD 0.000517）
sha256sum evidence_D16-inplace-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D16-inplace-001）

```json
{
  "topic": "team-network-debug-spec",
  "domain": "lorawan",
  "steps": [
    "起草规范并与团队评审。",
    "提供脚本模板与检查清单。"
  ],
  "checks": [
    "采集模板覆盖四类证据",
    "脱敏检查可自动执行",
    "新成员按规范可复现"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D16-inplace-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「权限分级与审批制度」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「权限分级与审批制度」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「权限分级与审批制度」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「权限分级与审批制度」核对：采集模板覆盖四类证据 | 是否满足「采集模板覆盖四类证据」 | 命令 `python3 tools/debug_pack_check.py debug_pack… | 通过 / 需复核（D16-inplace-001） |
| 检查维度 5 | 「权限分级与审批制度」核对：脱敏检查可自动执行 | 是否满足「脱敏检查可自动执行」 | 命令 `python3 tools/debug_pack_check.py debug_pack… | 通过 / 需复核（D16-inplace-001） |

## token/重试预算表（D16-inplace-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1017 token / 输出约 177 token | 按示例单价折算 USD 0.000517；种子 6297 示例：帧长 65 B、CRC16=0x52C9、RSSI -67 dBm、退避 4 s、输入约 1017 token/输出约 177 token（示例单价折算 USD 0.000517） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -67 dBm，帧长 65 B，CRC16=0x52C9 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D16-inplace-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

### 反例与修正（D16-inplace-001）

- **误区 1：** 把「各人抓包过滤/时间戳不一致」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D16-inplace-001）。 纠正：敏感数据随意上传工单（记录 D16-inplace-001）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页 的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错 匹配（D16-inplace-001）。 纠正：缺版本信息无法复现（记录 D16-inplace-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 敏感数据随意上传工单，必须保留失败输出与 diff（D16-inplace-001）。 纠正：规范文档过期（记录 D16-inplace-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6297 示例：帧长 65 B、CRC16=0x52C9、RSSI -67 dBm、退避 4 s、输入约 1017 token/输出约 177 token（示例单价折算 USD 0.000517） 仅作口径说明，上板需仪器与环境记录（D16-inplace-001）。 纠正：EU868 频点/占空比与地区参数不匹配（记录 D16-inplace-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D16-inplace-001）。 纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D16-inplace-001）。

### 放行检查（D16-inplace-001）

- [ ] 采集模板覆盖四类证据（D16-inplace-001）
- [ ] 脱敏检查可自动执行（D16-inplace-001）
- [ ] 新成员按规范可复现（D16-inplace-001）
- [ ] 版本化维护（D16-inplace-001）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D16-inplace-001）
- [ ] 连续 100 帧上报丢包 <2%（D16-inplace-001）
- [ ] 已保存 `python3 tools/debug_pack_check.py debug_pack/` 的原始输出、退出码与版本/日期（2026-12-16）（D16-inplace-001）
- [ ] 已核对 Semtech SX1276 产品页 的适用版本/章节并标注来源（D16-inplace-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D16-inplace-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D16-inplace-001）

### 参考与互链（D16-inplace-001）

- R05 对应新增页：[r05-001-team-network-debug-spec.md](r05-001-team-network-debug-spec.md)
- 跨模块阅读 D19：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)

### 引用来源与核验（D16-inplace-001）

以下来源用于「权限分级与审批制度」R05 原位补充的口径核对（记录 D16-inplace-001），核验日期统一为 2026-12-16；价格、许可、版本与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-inplace-001）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-inplace-001）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-inplace-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-inplace-001）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-inplace-001）
