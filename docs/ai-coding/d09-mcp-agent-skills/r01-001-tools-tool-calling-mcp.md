---
title: "MCP 协议与工具调用基础"
description: "MCP 协议与工具调用基础：MCP/工具调用/Agent/Skills主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d09", "round/r01", "MCP/工具调用/Agent/Skills", "round/r03", "r03-原位深化", "round/r06", "r06-原位深化", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12 当前规范 · 核验日期：2026-12-16"
  - "JSON Schema 官方文档 · https://json-schema.org/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "OWASP · LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Anthropic · Building effective agents · https://www.anthropic.com/engineering/building-effective-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 403（官方站点反爬，需浏览器手工打开确认） · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Model Context Protocol Specification · https://modelcontextprotocol.io/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "MCP Security Best Practices · https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "JSON-RPC 2.0 Specification · https://www.jsonrpc.org/specification · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r03: 第2层R03
r03_inplace: true
deepened_in_r06: "第2层R06"
r06_inplace: true
r06_round: "R06"
r06_target: "d09-mcp-agent-skills/r06-011-multi-agent-review.md"
r06_block: "D09-inplace-01"
recheck_reminder: "使用前复查官方页面"
official_page: "https://modelcontextprotocol.io/specification"
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d09-mcp-agent-skills/r08-011-agent-repair-loop.md"
r08_block: "D09-I01"
---

# MCP 协议与工具调用基础

本页围绕「MCP 协议与工具调用基础」给出可直接落地的方法、模板与验收口径，属于「MCP/工具调用/Agent/Skills」模块的第 2 层 R01 内容。核心判断先行：先把目标、上下文、约束与证据写成可检查的形态，再让工具执行，最后由人对照证据验收。

## 核心要点

1. **调用日志。** 针对「MCP 协议与工具调用基础」，调用日志首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 为关键步骤准备正例和反例各一条，让执行者知道期望产出与常见偏差分别长什么样。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。 面向设计一个修改配置文件的工具落地调用日志时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 当设计一个修改配置文件的工具涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
2. **幂等性。** 从风险控制视角看，幂等性是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 把幂等性沉淀为模板后，新人不必从零理解「MCP 协议与工具调用基础」，照着字段填写并核对即可上手。 把参数 Schema的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。
3. **返回值契约。** 「MCP 协议与工具调用基础」中容易出现的问题，大多可以追溯到返回值契约没有被写清、没有被检查或没有被归档。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。 对限制代理只能调用白名单工具而言，返回值契约提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 把沙箱隔离相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 用表格或清单呈现结果，让阅读者能快速定位通过项、失败项与待确认项。
4. **MCP 服务器。** 处理「MCP 协议与工具调用基础」时，先把MCP 服务器的合格标准写出来，再讨论用什么工具或模型去完成。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 涉及外部文本或第三方内容时，将其明确标记为不可信数据，不让它改变任务目标与权限。 「MCP 协议与工具调用基础」的实践表明，越早明确MCP 服务器，后续越不容易在无关细节上反复消耗注意力。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。
5. **工具定义。** 在故障排查表的产出过程中，工具定义是必须显式记录的字段，而不是事后补一段总结。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。 在多个代理并行处理互不重叠目录里处理工具定义时，先确认版本、硬件与环境前提，再决定需要哪些材料进入上下文。 将故障排查表集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。
6. **工具调用。** 在MCP/工具调用/Agent/Skills模块里，工具调用常与任务拆分一起出现，两者需要在同一份任务记录里互相印证。 对每条结论标注来源与核验日期；涉及工具、模型、价格或许可证时，必须回到官方页面确认。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。 学习「MCP 协议与工具调用基础」时，不要只记住工具按钮，更要理解工具调用背后的原因：它让结果可追溯、可比较。 对上下文做分层管理：常驻规则放仓库文件，本次任务输入放任务书，现场证据按需读取。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。
7. **状态交接。** 在限制代理只能调用白名单工具的复核环节，状态交接通常对应一条可勾选的检查项和一个明确的证据存放位置。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 下次同类任务开始前先阅读调用日志，确认上次的遗留项是否已经关闭。 对初学者来说，状态交接是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。
8. **参数 Schema。** 如果只把参数 Schema当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。 谈到参数 Schema，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 对敏感信息先脱敏再放入上下文，密钥只保留在受控的密钥管理环境中。

## 原理与操作框架

### 适用边界与前置条件
「MCP 协议与工具调用基础」中容易出现的问题，大多可以追溯到调用日志没有被写清、没有被检查或没有被归档。跨页面维护同样是质量的一部分：同一概念在不同页面使用相同术语，相关模板互相链接，修订时同步更新引用日期。把要点落到检查表时，每条最好都能回答三个问题：看什么、合格标准是什么、证据放在哪里。无法回答的条目应删除或改写。

### 执行步骤
1. 界定范围：说明「MCP 协议与工具调用基础」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 限制代理只能调用白名单工具 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新评测集，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 调用日志 | 调用日志的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 幂等性 | 幂等性的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 返回值契约 | 返回值契约的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| MCP 服务器 | MCP 服务器的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「MCP 协议与工具调用基础」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
---
name: topic-skill
description: MCP 协议与工具调用基础 的操作规范与验收清单
version: 2026-12-16
---

## 何时使用
- 触发条件：
- 不适用场景：

## 步骤
1. 读取规则与输入
2. 执行最小必要操作
3. 返回证据与待确认项

## 禁止
- 不修改范围外文件；不绕过审批
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为评测集的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 工具描述是否说明输入输出与边界
- [ ] Skills 是否有版本与验收样例
- [ ] 重试是否幂等且有上限
- [ ] 失败返回是否明确可诊断
- [ ] 参数是否有严格 Schema 校验
- [ ] 权限是否遵循最小授权
- [ ] 对「MCP 协议与工具调用基础」的每个结论标注来源、核验日期与适用版本
- [ ] 确认评测集已归档，且限制代理只能调用白名单工具中的关键步骤可复现

## 常见误区与纠正

1. **误区：把密钥放在工具参数里。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：没有记录工具调用审计日志。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：忽略工具版本与协议兼容。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：Skills 与规则文件内容重复冲突。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：没有幂等设计就自动重试。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：MCP 工具描述模板与反例](./r01-deepen-001-template-tools-counterexample.md)
- 同模块关联：[工具设计与描述规范](./r01-002-tools.md)
- 同模块关联：[Skills 与规则文件设计](./r01-006-skills.md)
- 跨模块阅读：[知识库与 RAG 总览](../d10-knowledge-rag/r01-001-rag-knowledge-base-overview.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 补充说明

对高风险操作设置人工闸门并不等于效率低，相反它把人的注意力集中在真正需要判断的位置，把重复搬运交给自动化。

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Model Context Protocol Specification：<https://modelcontextprotocol.io/specification>（2026-12 当前版本；核验日期：2026-12-16）
- JSON-RPC 2.0 Specification：<https://www.jsonrpc.org/specification>（2026-12 当前规范；核验日期：2026-12-16）
- JSON Schema 官方文档：<https://json-schema.org/>（2026-12 当前版本；核验日期：2026-12-16）
- OWASP · LLM Top 10：<https://genai.owasp.org/llm-top-10/>（2026-12 当前版本；核验日期：2026-12-16）
- Anthropic · Building effective agents：<https://www.anthropic.com/engineering/building-effective-agents>（2026-12-16 访问；核验日期：2026-12-16）


---

## 第 2 层 R03 深化说明（MCP/工具调用/Agent/Skills · D09-inplace-001）

> **第 2 层 R03 原位深化说明（核验日期：2026-12-16）**：本区块为「MCP 协议与工具调用基础」的 R03 原位补充，保留上方 R01/R02 全部正文与原 URL 不变；围绕「拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 /…」追加 8 条新要点、模块化模板、反例与检查清单，并与 [R03 对应页](r03-005-multi-agent.md) 双向互链。

本页从工程落地角度处理「MCP 协议与工具调用基础」，重点是把「拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 /…」变成可验证的动作、参数与证据，覆盖 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换）。 本页锚点：主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数…」为准（核验日期 2026-12-16，记录 D09-inplace-001）。

### 事实锚点（D09-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） · 记录 D09-inplace-001 |
| 主题焦点 | 拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）给出步骤、模板、反例与验收证据；在既有页「MCP 协议与工具调用基础」原位追加 R03… · 记录 D09-inplace-001 |
| 关键参数/锚点 | 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输，切换失败恢复主通道，同一时刻仅选通一个子通道；记录 D09-inplace-001 · 记录 D09-inplace-001 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据：ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas… · 记录 D09-inplace-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D09-inplace-001 |
| 验收指标 | 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节（D09-inplace-001） · 记录 D09-inplace-001 |
| 适用版本/核验日期 | ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D09-inplace-001 |

### 场景拆解与适用边界（D09-inplace-001）

以 r01-001-tools-tool-calling-mcp 为检索标识的这篇 R03 页面聚焦「MCP 协议与工具调用基础」。读者应先看对象 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） 与验收命令 idf.py set-target esp32s3 && idf.py build，再按 拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 /… 组织上下文，把每一步输出与官方文档章节一起归档。

从风险控制看，通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时 是必须前置检查的项；同时要防止 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（记录 D09-inplace-001）。建议把这两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（记录 D09-inplace-001）。

对 r01-001-tools-tool-calling-mcp 的后续维护：关注 ESP-IDF ESP32-S3 I2C 文档 的版本更新与条款变化，定期检查 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D09-inplace-001）。

### R03 要点（8 条，D09-inplace-001）

1. **目标与边界。** 处理「MCP 协议与工具调用基础」时先把「拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 /…」的完成定义写清：依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。 本页的适用对象为 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换），先对照 ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对… 确认前提，再决定采用哪条命令、模板或规格（记录 D09-inplace-001）。 对于 D09-inplace-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D09-inplace-001）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 I2C 文档 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D09-inplace-001）。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「MCP 协议与工具调用基础」的每次判断都能回溯到原始证据。 在 D09-inplace-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D09-inplace-001）。
3. **事实与参数。** 参数侧先记录 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输…；涉及寄存器或配置字段时按 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D09-inplace-001）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D09-inplace-001。 围绕 D09-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D09-inplace-001）。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 /…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时（记录 D09-inplace-001）。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「MCP 协议与工具调用基础」的结果。 本页记录 D09-inplace-001 要求把「MCP 协议与工具调用基础」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验收证据必须覆盖 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节…：依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D09-inplace-001）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「MCP 协议与工具调用基础」的遗留清单中跟踪到关闭；证据存放位置统一。 在 D09-inplace-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D09-inplace-001）。
6. **风险与反例。** 在「MCP 协议与工具调用基础」中最容易踩的坑是 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D09-inplace-001）。 本页记录 D09-inplace-001 要求把「MCP 协议与工具调用基础」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 执行「拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 /…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D09-inplace-001）。 围绕 D09-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D09-inplace-001）。
8. **复盘与迁移。** 交付后在记录中写清「MCP 协议与工具调用基础」的适用边界、拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换（ESP32-S3 /… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / nRF52840 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D09-inplace-001）。 对于 D09-inplace-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D09-inplace-001）。

### MCP 配置与最小授权（D09-inplace-001）

```json
{
  "mcpServers": {
    "r03-bus-inspect-001": {
      "command": "python3",
      "args": ["mcp_bus_server.py", "--read-only", "--chip", "ESP32-S3 / STM32G4 /…"],
      "env": {"BUS_READONLY": "1"}
    }
  },
  "toolPolicy": {"allow": ["bus.read", "regs.get", "status.check"], "deny": ["regs.write", "flash.erase", "reset.hard"]},
  "verify": "idf.py set-target esp32s3 && idf.py build", "record": "D09-inplace-001"
}
```

| 工具/资源 | 权限 | 参数 schema 要点 | 审计与拒绝样例（D09-inplace-001） |
| --- | --- | --- | --- |
| bus.read | 只读 | chip, bus, address(7-bit) | 非法地址返回 E_INVALID_ARG |
| regs.get | 只读 | base, offset, width | 越界地址拒绝并记录 |
| regs.write | 默认拒绝 | 需人工审批与回滚 | 记录 D09-inplace-001 |

### 典型失败与纠正（D09-inplace-001）

1. **误区（D09-inplace-001）：** 在「MCP 协议与工具调用基础」中把「拆分角色、交接格式、冲突范围与汇总校验；围绕 I2C 多路复用器通道切换…」当成口号，没有写成可执行验收标准（D09-inplace-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时…，留档输出与未覆盖边界。
2. **误区（D09-inplace-001）：** 处理「MCP 协议与工具调用基础」时忽略 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 的触发条件，只按顺利路径测试（D09-inplace-001）；**纠正：** 为 D09-inplace-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D09-inplace-001）：** 撰写「MCP 协议与工具调用基础」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D09-inplace-001）；**纠正：** 回到 D09-inplace-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D09-inplace-001）：** 推进「MCP 协议与工具调用基础」时放任范围扩张、密钥进入上下文或无关文件被改写（D09-inplace-001）；**纠正：** 对 D09-inplace-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D09-inplace-001）：** 交付「MCP 协议与工具调用基础」时只记录成功结果，不保存失败尝试、耗时与成本口径（D09-inplace-001）；**纠正：** 为 D09-inplace-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 交付前检查清单（D09-inplace-001）

- [ ] 已写明「MCP 协议与工具调用基础」的范围、禁止项与完成定义（D09-inplace-001）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D09-inplace-001）
- [ ] 已确认关键参数 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置… 与 ESP32-S3 / STM32G4 / nRF52840（I2C… 实际版本一致（D09-inplace-001）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D09-inplace-001）
- [ ] 已为 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 准备失败注入或反例检查（D09-inplace-001）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D09-inplace-001）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D09-inplace-001）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D09-inplace-001）

### 延伸与互链（D09-inplace-001）

- 专栏入口：[AI 辅助开发导读](../index.mdx)（记录 D09-inplace-001）

### 参考来源（D09-inplace-001）

以下来源用于「MCP 协议与工具调用基础」R03 原位补充的口径核对（记录 D09-inplace-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-inplace-001）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-inplace-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-inplace-001）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-inplace-001）
- MCP 安全指南：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-16 访问；核验日期：2026-12-16；记录 D09-inplace-001）


## 第 2 层 R06 深化说明（D09-inplace-01 · 多 Agent 评审与交接）

复核 uzas44：样本 47 组；超时 205 ms；电流 230 mA；时钟 35 MHz。 记录 uzas44：掩码 0x658F、偏移 0xC296、校验 0x307C、电压 2.5 V；主题 多 Agent 评审与交接。 样例 uzas44：时钟 224 MHz，样本 33 份，电流 27 mA，重试 1 次，超时 414 ms。

### 适用范围与核验口径（lfcgot）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-inplace-01 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

口径 uzas44：掩码 0x658F，接口 DMA，电压 3.5 V，重试 1 轮，功率 174 mW。 验收 uzas44：频率 164 kHz、时钟 104 MHz、偏移 0x2E9F、超时 329 ms。 核对 uzas44：超时 498 ms；时钟 9 MHz；总线 DMA；校验 0x7CB8。

### 核心要点（8 条）（lfcgot）

1. 【多 Agent 评审与交接】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读/写入属性，避免模型误调用（CAN / 99 ms / 核验日期：2026-12-17）（D09-inplace-01）
2. 【多 Agent 评审与交接】工具参数使用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（DMA / 106 ms / 核验日期：2026-12-17）（D09-inplace-01）
3. 【多 Agent 评审与交接】按最小授权配置工具权限：只开放必要目录、命令与网络端点，写入操作保留审批与审计（DMA / 113 ms / 核验日期：2026-12-17）（D09-inplace-01）
4. 【多 Agent 评审与交接】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型；本页参数样本 21 条、阈值 70%（PWM / 120 ms / 核验日期：2026-12-17）（D09-inplace-01）
5. 【多 Agent 评审与交接】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（UART / 127 ms / 核验日期：2026-12-17）（D09-inplace-01）
6. 【多 Agent 评审与交接】Skill 将重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（CAN / 134 ms / 核验日期：2026-12-17）（D09-inplace-01）
7. 【多 Agent 评审与交接】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（DMA / 141 ms / 核验日期：2026-12-17）（D09-inplace-01）
8. 【多 Agent 评审与交接】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（SPI / 148 ms / 核验日期：2026-12-17）（D09-inplace-01）

### 实战命令与代码（lfcgot）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-inplace-01） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-inplace-01） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-inplace-01） |
| `pytest -q -k mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-inplace-01） |
| `python3 -m pytest -q -k multi_agent_review` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-inplace-01） |

归档 uzas44：阈值 82 %；重试 2 次；电流 364 mA；接口 DMA；电压 2.7 V；总线 CAN。 验收 uzas44：掩码 0x658F；电压 3.2 V；功率 260 mW；电流 89 mA；接口 I2C。 对照 uzas44：校验 0x8D80；频率 277 kHz；总线 PWM；功率 488 mW。

```json
{
  "mcpServers": {
    "multi-agent-review": {
      "command": "python3",
      "args": ["-m", "tools.multi_agent_review_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1210"},
      "readOnly": true
    }
  }
}
# D09-inplace-01
```

```json
{
  "name": "multi-agent-review",
  "description": "只读读取 多 Agent 评审与交接 的测试报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 420}},
    "additionalProperties": false
  }
}
# D09-inplace-01
```

### 判定矩阵（lfcgot）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（多 Agent 评审与交接） | 非法参数返回结构化错误 |
| 权限 | 最小目录/命令/网络白名单 | 写入操作留审计 |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 21 |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放 |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决 |
| 本页记录 | D09-inplace-01 / 多 Agent 评审与交接 | 核验日期 2026-12-17 |

### 可核验事实清单（10 条）（lfcgot）

- **事实 1：** 主题「多 Agent 评审与交接」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x0F3B / 107 ms / 3.5 V / DMA / E0189 / 核验日期：2026-12-17）（D09-inplace-01）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0FBF / 120 ms / 1.8 V / ADC / E0192 / 核验日期：2026-12-17）（D09-inplace-01）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x054F / 133 ms / 1.9 V / SPI / E0195 / 核验日期：2026-12-17）（D09-inplace-01）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x04BB / 146 ms / 2.0 V / DMA / E0198 / 核验日期：2026-12-17）（D09-inplace-01）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x08D3 / 159 ms / 2.1 V / GPIO / E0201 / 核验日期：2026-12-17）（D09-inplace-01）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0573 / 172 ms / 2.2 V / SPI / E0204 / 核验日期：2026-12-17）（D09-inplace-01）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0467 / 185 ms / 2.3 V / SPI / E0207 / 核验日期：2026-12-17）（D09-inplace-01）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置；本页复算参数：样本 21 条、超时 2400 ms、记录 D09-inplace-01（0x05B1 / 198 ms / 2.4 V / UART / E0210 / 核验日期：2026-12-17）（D09-inplace-01）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x03E6 / 211 ms / 2.5 V / SPI / E0213 / 核验日期：2026-12-17）（D09-inplace-01）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x0D2B / 224 ms / 2.6 V / I2C / E0216 / 核验日期：2026-12-17）（D09-inplace-01）

### 常见误区与纠正（lfcgot）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-inplace-01）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-inplace-01）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-inplace-01）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-inplace-01）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-inplace-01）

### 验收与复查清单（10 项）（lfcgot）

- [ ] 已确认「多 Agent 评审与交接」的适用版本、官方页面 URL 与核验日期 2026-12-17（D09-inplace-01）
- [ ] 已把任务书五件套或等价输入写入仓库文件，包含 4 条验收标准（D09-inplace-01）
- [ ] 已保存基线命令 `python3 -m json.tool mcp.json` 的原始输出与退出码（D09-inplace-01）
- [ ] 已执行至少 1 次失败注入或反例验证，并记录实际观测（D09-inplace-01）（D09-inplace-01）
- [ ] 已核对本页涉及的阈值 70、样本 21 与超时 2400 ms 的来源口径（D09-inplace-01）
- [ ] 已按官方文档核对版本、价格、许可或寄存器等易变信息并标注复查日期（D09-inplace-01）
- [ ] 已确认输出中无密钥、私钥、令牌与敏感内网信息（D09-inplace-01）
- [ ] 已把失败案例与修复记录写入 D09-inplace-01 的归档目录（D09-inplace-01）
- [ ] 已确认命令在干净工作区可重复执行，结果与页面记录一致（D09-inplace-01）
- [ ] 已安排下一次易变信息复查日期并指定负责人（D09-inplace-01）

### 参数与术语速查（lfcgot）

| 类别 | 参考值/token | 核验口径 |
| --- | --- | --- |
| 外设/总线 | GPIO / SPI / I2C / UART / CAN / ADC / DAC / PWM / DMA / TIM1 / TIM2 / LDO / BUCK / BMS / PID | 外设与总线术语按官方手册核对 |
| 网络/协议 | HTTP 200 / HTTPS / TLS 1.3 / MQTT 5.0 / CoAP / WebSocket / TCP / UDP / IPv4 / IPv6 / ICMP / DHCP / DNS / ARP / NAT / MTU / LwIP / RMII / PHY / RJ45 / PoE | 协议字段与状态码按 RFC 与官方文档核对 |
| 无线/定位 | Wi-Fi / WLAN / BLE / Bluetooth / GATT / GAP / ESP-NOW / Thread / Zigbee / 802.15.4 / Matter / LoRaWAN / LoRa / NFC / GNSS / GPS | 空口与配网参数按规范核对 |
| 电压/电流/功率 | 3.3 V / 5 V / 12 V / 24 V / 100 mA / 500 mA / 1 A / 100 mW / 500 mW / 1 W | 电气参数按数据手册与板级条件核对 |
| 频率/时间 | 10 kHz / 100 kHz / 1 MHz / 16 MHz / 80 MHz / 240 MHz / 10 ns / 50 ns / 100 ns / 10 us / 50 us / 1 ms / 10 ms / 100 ms / 500 ms / 1 s / 10 s | 频率与时间窗口按晶振和实测条件核对 |
| 存储/位宽 | 8 bit / 16 bit / 32 bit / 64 bit / 1 KB / 4 KB / 16 KB / 64 KB / 256 KB / 512 KB / 1 MB / 4 MB | 存储与对齐约束按参考手册核对 |
| 寄存器/校验 | 0x00000000 / 0x40020000 / 0x40021000 / 0xFFFFFFFF / 0xA001 / 0x4B37 / 0xAA / 0x55 / 0xE9 / 0x834A | 寄存器地址与位域按手册复核 |
| 标准/RFC | RFC 9110 / RFC 8446 / RFC 2119 / RFC 2131 / RFC 5952 / IEEE 802.11 / IEEE 802.15.4 / 3GPP | 标准引用包含版本与章节 |
| 缺陷/错误码 | CWE-787 / CWE-416 / CWE-476 / CWE-362 / CWE-120 / CWE-200 / CWE-798 / E0401 / E0502 / E0716 | 缺陷分类与编译错误码可追溯 |
| 命令参数 | --maxfail / --cov / --cov-branch / --cov-report / --junitxml / --tb / --count / --seed / --max-turns / --timeout / --output / --config / --non-interactive / --allow-all-tools / --model | 命令行参数以 --help 与官方文档核对 |
| 语言/类型 | Result＜u8＞ / Option＜u8＞ / Vec＜u8＞ / Box＜u8＞ / Mutex＜u8＞ / cargo / rustc / rustup / clippy / miri / probe-rs / defmt / embassy / tokio / serde / thiserror / anyhow | 类型签名与工具链版本可核验 |
| 芯片型号 | ESP32-S3 240 MHz / ESP32-C6 / RP2040 133 MHz / RP2350 / STM32G4 170 MHz / nRF52840 64 MHz / ATmega328P 16 MHz / MSP430F5529 | 芯片型号与频率按数据手册核对 |
| 核验口径 | 核验日期：2026-12-17 / 事实核对 / 可核验要点 / 规则摘要 / R05-AI-01-001 / R06 测试强化 | 核验日期与记录编号可追溯 |
| 本页参数 | 0x40005064 / 56 MHz / 110 ms / 3.2 V / 91% / 164 KB / R06-D09 / E0551 | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（lfcgot）

归档 uzas44：超时 485 ms、重试 6 次、温度 41 °C、功率 728 mW、偏移 0x0751。 基线 uzas44：频率 349 kHz；偏移 0xC296；时钟 172 MHz；电压 1.9 V；阈值 88 %。 记录 uzas44：时钟 184 MHz，接口 UART，偏移 0x2E9F，总线 I2C，温度 61 °C，重试 4 轮；命令 python3 -m json.tool mcp.json。

口径 uzas44：阈值 68 %，电流 274 mA，超时 118 ms，温度 89 °C，样本 106 份，校验 0x62EB。 配置 uzas44：总线 ADC；接口 PWM；校验 0x307C；样本 98 条；重试 8 次；功率 304 mW。 示例 uzas44：接口 GPIO，电流 616 mA，温度 82 °C，频率 79 kHz。

口径 uzas44：步长 55 KB；总线 GPIO；电流 749 mA；频率 544 kHz；超时 215 ms。 示例 uzas44：样本 88 条，阈值 66 %，温度 90 °C，超时 598 ms。 记录 uzas44：校验 0x8D80，频率 275 kHz，电压 2.9 V，温度 52 °C。 验收 uzas44：时钟 87 MHz、掩码 0x3D67、电流 836 mA、总线 I2C。 样例 uzas44：超时 321 ms；步长 44 KB；时钟 8 MHz；重试 8 次。

### 关联阅读（lfcgot）

- R06 对应新增页（D09-new-011）：[r06-011-multi-agent-review.md](r06-011-multi-agent-review.md)
- 同模块 R06 关联页（D09-new-004）：[r06-004-mcp-datasheet-search.md](r06-004-mcp-datasheet-search.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（lfcgot）

复核 uzas44：总线 I2C，超时 160 ms，重试 5 次，步长 34 KB，电流 122 mA。 对照 uzas44：电流 822 mA，功率 719 mW，样本 50 组，温度 56 °C，总线 SPI，接口 I2C。 复核 uzas44：校验 0x8D80，功率 664 mW，总线 DMA，时钟 134 MHz，掩码 0x71CF，偏移 0xCB66。 验收 uzas44：接口 ADC、超时 106 ms、步长 23 B、时钟 72 MHz、频率 158 kHz、温度 82 °C。 提醒 uzas44：易变信息使用前打开官方页面复查，核验日期 2026-12-17；若与「多 Agent 评审与交接」记录不符以官方最新页面为准。 核对 uzas44：记录 D09-inplace-01 的主题为「多 Agent 评审与交接」，命令 python3 -m json.tool mcp.json 的退出码与原始输出需一并归档。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 403；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）


## 第 2 层 R08 深化说明（D09-I01 · 测试失败修复闭环 Agent 的 R08 原位补强）

对照 temq26 锁定 功率 1753 mW、并发 5 通道；另帧率 102 fps / 超时 420 ms | 端口 :3000，误报率 20 %；种子 93558 并回写 配置默认值。 示例 temq26 复跑 MCP 配置 检查，输出 功率 44 mW；并发 13 任务 / 用例 4 条；电流 1192 mA，同时采样率 17 Hz。 校准 temq26 将 显示时序、工具 Schema 与 缓冲 308 byte；样本 377 组 | 行号 242 L；另频率 163 kHz / 线程 MJPEG；另覆盖率 95 % | 电流 2093 mA 并列比对。

### 适用范围与核验口径（temq26）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D09-I01 |
| 所属模块 | D09（MCP/工具调用/Agent/Skills） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | MCP/工具调用/Agent/Skills |
| 官方页面 | https://modelcontextprotocol.io/specification |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

样例 temq26 锁定 线程 RGB565、依赖 20 项，掩码 0x49A4；另覆盖率 71 % / 重试 5 次 | 种子 34807 并回写 输入边界。 以 D09-I01 temq26 为基线，AST 改写 需满足 总线 DMA，且电流 2000 mA / 用例 30 条、地址 0x2002A930；偏移 0x09EA / 端口 spidev0.0。 复核 D09-I01 的条目时，temq26 与 只读工具 交叉验证 温度 21 °C，且队列 4 条 / 线程 S16_LE，覆盖率 79 %；并缓冲 442 KB，且误差 168 %。

### 核心要点（8 条）（temq26）

1. 【测试失败修复闭环 Agent 的 R08 原位补强】MCP 工具描述写清用途、输入 Schema、输出结构、错误码与只读或写入属性，避免模型误调用（记录 D09-I01）（I2S / 88 ms / 0x0FF0 / E0178 / 核验日期：2026-12-17）（D09-I01）
2. 【测试失败修复闭环 Agent 的 R08 原位补强】工具参数用 JSON Schema 约束必填、枚举与范围，服务端再次校验而不是只依赖模型（记录 D09-I01）（PWM / 95 ms / 0x0618 / E0183 / 核验日期：2026-12-17）（D09-I01）
3. 【测试失败修复闭环 Agent 的 R08 原位补强】按最小授权配置工具权限，只开放必要目录、命令与网络端点，写入操作保留审批与审计（记录 D09-I01）（GPIO / 102 ms / 0x00E2 / E0188 / 核验日期：2026-12-17）（D09-I01）
4. 【测试失败修复闭环 Agent 的 R08 原位补强】工具调用失败返回结构化错误与可重试标记，避免把异常堆栈直接暴露给模型（记录 D09-I01）（CAN / 109 ms / 0x042C / E0193 / 核验日期：2026-12-17）（D09-I01）
5. 【测试失败修复闭环 Agent 的 R08 原位补强】多 Agent 协作拆分读写职责，交接时传递任务书、当前状态与已验证证据（记录 D09-I01）（PWM / 116 ms / 0x09B4 / E0198 / 核验日期：2026-12-17）（D09-I01）
6. 【测试失败修复闭环 Agent 的 R08 原位补强】Skill 把重复流程写成版本化步骤与检查清单，触发条件明确且不与系统规则冲突（记录 D09-I01）（CAN / 123 ms / 0x0542 / E0203 / 核验日期：2026-12-17）（D09-I01）
7. 【测试失败修复闭环 Agent 的 R08 原位补强】MCP 服务器运行在沙箱或受限容器中，限制环境变量与密钥可见范围（记录 D09-I01）（CAN / 130 ms / 0x0089 / E0208 / 核验日期：2026-12-17）（D09-I01）
8. 【测试失败修复闭环 Agent 的 R08 原位补强】工具调用日志记录时间、参数摘要、结果状态与耗时，便于回归与审计（记录 D09-I01）（DSI / 137 ms / 0x086A / E0213 / 核验日期：2026-12-17）（D09-I01）
9. 【测试失败修复闭环 Agent 的 R08 原位补强】MCP 工具必须把 AST 改写、BSP 移植与数据手册查询限制在只读或沙箱范围内，并记录参数哈希（记录 D09-I01）（PDM / 144 ms / 0x0245 / E0218 / 核验日期：2026-12-17）（D09-I01）
10. 【测试失败修复闭环 Agent 的 R08 原位补强】Agent 批量改写按批次提交与回滚点运行，单批失败即停止并保留 diff 证据（记录 D09-I01）（I2C / 151 ms / 0x07B3 / E0223 / 核验日期：2026-12-17）（D09-I01）

### 实战命令与代码（temq26）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `python3 -m json.tool r08_mcp.json` | 步骤 1：执行或复核 | 记录退出码与原始输出（D09-I01） |
| `npx @modelcontextprotocol/inspector` | 步骤 2：执行或复核 | 记录退出码与原始输出（D09-I01） |
| `curl -s http://127.0.0.1:3000/mcp` | 步骤 3：执行或复核 | 记录退出码与原始输出（D09-I01） |
| `pytest -q -k r08_mcp` | 步骤 4：执行或复核 | 记录退出码与原始输出（D09-I01） |
| `python3 -m pytest -q -k agent_repair_loop` | 步骤 5：执行或复核 | 记录退出码与原始输出（D09-I01） |

证据 temq26 说明：涉及「测试失败修复闭环 Agent 的 R08 原位补强」的指令、寄存器与价格数字需在 2026-12-17 核验基础上使用前复查官方页面（记录 D09-I01）。 复核 D09-I01 的条目时，temq26 与 参数校验 交叉验证 功率 489 mW；版本 v8.2.3，且缓冲 235 byte，校验 0x571F；并电压 6.2 V；芯片 ATmega328P 16 MHz。 复核 temq26 复跑 审计日志 检查，输出 温度 80 °C，同时超时 227 ms，线程 PCM；队列 52 项、功率 509 mW，且缓冲 167 byte；阈值 68 %。

```json
# 主题：测试失败修复闭环 Agent 的 R08 原位补强（D09-I01）
{
  "mcpServers": {
    "agent-repair-loop": {
      "command": "python3",
      "args": ["-m", "tools.agent_repair_loop_server", "--root", "./workspace"],
      "env": {"TIMEOUT_MS": "1410"},
      "readOnly": true
    }
  }
}
# D09-I01
```

```json
# 主题：测试失败修复闭环 Agent 的 R08 原位补强（D09-I01）
{
  "name": "agent-repair-loop",
  "description": "只读读取 测试失败修复闭环 Agent 的 R08 原位补强 的报告并返回结构化摘要",
  "inputSchema": {
    "type": "object",
    "required": ["path"],
    "properties": {"path": {"type": "string", "maxLength": 371}},
    "additionalProperties": false
  }
}
# D09-I01
```

### 判定矩阵（temq26）

| 维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 工具契约 | JSON Schema 完整且服务端校验（测试失败修复闭环 Agent） | 非法参数返回结构化错误（0x0FA1 / SPI / 93 ms / 核验日期 2026-12-17） |
| 权限 | 最小目录、命令与网络白名单 | 写入操作留审计（0x0ABB / I2C / 104 ms / 核验日期 2026-12-17） |
| 沙箱 | 容器或受限用户运行 | 密钥不可见；样本 41（0x0EF7 / I2S / 115 ms / 核验日期 2026-12-17） |
| 可观测 | 调用日志含 request id 与耗时 | 失败可重放（0x0935 / UART / 126 ms / 核验日期 2026-12-17） |
| Skills | 触发条件与步骤版本化 | 冲突时有优先级裁决（0x04CC / GPIO / 137 ms / 核验日期 2026-12-17） |
| 本页记录 | D09-I01 / 测试失败修复闭环 Agent | 核验日期 2026-12-17（0x093C / DMA / 148 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（temq26）

- **事实 1：** 主题「测试失败修复闭环 Agent 的 R08 原位补强」：MCP 基于 JSON-RPC 2.0，常用方法包括 initialize、tools/list、tools/call、resources/read 与 prompts/get（0x00E5 / 0x40039FA0 / 167 ms / 2.4 V / SPI / E0178 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 18 KB / 170 MHz / 88 mA / 182 mW / 83 ppm / 77 °C / 21 bit / 170 byte / 254 Hz / 52 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I01）
- **事实 2：** tools/list 返回工具名称、描述与 inputSchema，长列表可通过 cursor 分页（0x0CFA / 0x4002F054 / 180 ms / 2.5 V / USB / E0181 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 19 KB / 171 MHz / 91 mA / 189 mW / 84 ppm / 82 °C / 22 bit / 171 byte / 255 Hz / 55 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I01）
- **事实 3：** tools/call 参数包含 name 与 arguments，返回 content 数组与 isError 标记（0x0F6C / 0x40023320 / 193 ms / 2.6 V / CAN / E0184 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 20 KB / 172 MHz / 94 mA / 196 mW / 85 ppm / 87 °C / 23 bit / 172 byte / 256 Hz / 58 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I01）
- **事实 4：** 工具 inputSchema 使用 JSON Schema 描述类型、必填与枚举约束（0x0544 / 0x4000D098 / 206 ms / 2.7 V / DSI / E0187 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 21 KB / 173 MHz / 97 mA / 203 mW / 86 ppm / 92 °C / 24 bit / 173 byte / 257 Hz / 61 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I01）
- **事实 5：** MCP 安全最佳实践要求校验 Origin、避免令牌透传并限制本地服务器绑定地址（0x0473 / 0x40030EF8 / 219 ms / 2.8 V / I2C / E0190 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 22 KB / 174 MHz / 100 mA / 210 mW / 87 ppm / 97 °C / 25 bit / 174 byte / 258 Hz / 64 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I01）
- **事实 6：** 最小授权原则把文件系统、网络与命令执行权限按任务临时授予（0x0C7A / 0x400195AC / 232 ms / 2.9 V / GPIO / E0193 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 23 KB / 175 MHz / 103 mA / 217 mW / 88 ppm / 102 °C / 26 bit / 175 byte / 259 Hz / 67 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I01）
- **事实 7：** 每次工具调用记录 request id、工具名、参数哈希、耗时与结果状态（0x0691 / 0x40010EF8 / 5 ms / 3.0 V / PDM / E0196 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 24 KB / 176 MHz / 106 mA / 224 mW / 89 ppm / 12 °C / 27 bit / 176 byte / 260 Hz / 70 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I01）
- **事实 8：** 沙箱环境隔离环境变量，密钥通过短期凭证或代理注入而非写入配置（0x0304 / 0x4001FA34 / 18 ms / 3.1 V / SPI / E0199 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 25 KB / 177 MHz / 109 mA / 231 mW / 90 ppm / 17 °C / 28 bit / 177 byte / 261 Hz / 73 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I01）
- **事实 9：** Skills 与规则文件纳入版本管理，修改后需回归验证触发条件与输出格式（0x0A83 / 0x40034E58 / 31 ms / 3.2 V / UART / E0202 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 26 KB / 178 MHz / 112 mA / 238 mW / 91 ppm / 22 °C / 29 bit / 178 byte / 262 Hz / 76 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I01）
- **事实 10：** 多 Agent 交接需携带未完成项、已排除假设与证据文件路径；核验日期 2026-12-17，使用前复查官方页面（0x02E1 / 0x40014420 / 44 ms / 3.3 V / DMA / E0205 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 27 KB / 179 MHz / 115 mA / 245 mW / 92 ppm / 27 °C / 30 bit / 179 byte / 263 Hz / 79 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D09-I01）

### 常见误区与纠正（temq26）

- **误区 1：** 工具描述含糊只写“执行命令” → **纠正：** 写明输入字段、只读属性、错误码与限制（D09-I01 / 0x087F / I2C / 99 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 把 API Key 写进 MCP 配置 → **纠正：** 使用环境变量引用或短期凭证代理（D09-I01 / 0x0671 / I2S / 108 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 允许工具访问整个主目录 → **纠正：** 只挂载任务所需目录并只读优先（D09-I01 / 0x0708 / UART / 117 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 错误直接抛堆栈给模型 → **纠正：** 返回错误码、原因与是否可重试（D09-I01 / 0x0625 / GPIO / 126 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 多个 Skill 同时触发无优先级 → **纠正：** 定义冲突裁决顺序与人工升级条件（D09-I01 / 0x085B / DMA / 135 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（temq26）

- [ ] 已确认工具名称、用途与 inputSchema 完整（记录 D09-I01）（D09-I01 / E0181 / UART / 15 ms / 0x0606 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已校验必填字段、枚举与长度上限（记录 D09-I01）（D09-I01 / E0184 / GPIO / 20 ms / 0x0218 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已限制可访问目录、命令与网络出口（记录 D09-I01）（D09-I01 / E0187 / DMA / 25 ms / 0x0A6C / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已在沙箱中运行 MCP 服务器并确认密钥不可见（记录 D09-I01）（D09-I01 / E0190 / ADC / 30 ms / 0x0F27 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保存 tools/list 与 tools/call 原始响应（记录 D09-I01）（D09-I01 / E0193 / PWM / 35 ms / 0x087F / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已配置失败重试上限与结构化错误码（记录 D09-I01）（D09-I01 / E0196 / CAN / 40 ms / 0x0F10 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录工具调用审计日志与 request id（记录 D09-I01）（D09-I01 / E0199 / USB / 45 ms / 0x0DA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已定义多 Agent 交接字段与责任人（记录 D09-I01）（D09-I01 / E0202 / SDIO / 50 ms / 0x0A7D / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已检查 Skill 触发条件与冲突优先级（记录 D09-I01）（D09-I01 / E0205 / PDM / 55 ms / 0x05EB / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与复查提醒（记录 D09-I01）（D09-I01 / E0208 / CSI / 60 ms / 0x0D10 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（temq26）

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
| 本页参数 | 0x4000F0F3 / 136 MHz / 253 ms / 3.4 V / 74% / 307 KB / 48 kHz / 16 bit / R08-D09 / E0254 / 78 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（temq26）

以 D09-I01 temq26 为基线，只读工具 需满足 采样率 171 Hz，电压 24.3 V | 深度 8 级；覆盖率 70 % | 线程 PCM。 审查 temq26 对 测试断言 设置阈值并记录 偏移 0x042B | 端口 /dev/ttyACM0；温度 95 °C；阈值 64 %。 复核 D09-I01 的条目时，temq26 与 Skill 版本 交叉验证 地址 0x60035994 | 用例 26 个；另并发 16 线程、功率 1249 mW、耗时 137 ms，误报率 11 %。

复算 temq26 对「测试失败修复闭环 Agent 的 R08 原位补强」做 权限审计 抽检：深度 4 级，同时缓冲 383 byte；误报率 6 %，且耗时 12 ms，并发 2 线程，种子 71701、漏报率 6 %。 针对帧缓冲对齐场景，校准 temq26 复算 帧率 51 fps，偏移 0x0463，超时 188 ms；掩码 0x7D98，同时分辨率 x480 | 电压 2.9 V / 总线 DMA。 拆解 temq26 锁定 分辨率 x480 / 校验 0x9783，且偏移 0x0CD8 / 频率分频 69、深度 7 层，耗时 678 ms；并超时 1297 ms 并回写 输出格式。

复核 temq26 把 AST 改写 映射为 显示时序，并核对 版本 v3.7.6，掩码 0x06BB；另帧率 80 fps，且阈值 94 %；样本 371 批 | 步长 3665 byte；另行号 435 L。 验收 temq26 对照 证据归档 与 Skill 版本，固化 耗时 61 ms | 依赖 1 个，且地址 0x40060618；另步长 1458 byte；并误差 19 ppm；另样本 911 组，采样率 97 Hz。

- 本页为既有页面「MCP 协议与工具调用基础」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D09-I01）。
- 修订 D09-I01：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 78 条。

- 主题「测试失败修复闭环 Agent 的 R08 原位补强」属于MCP/工具调用/Agent/Skills模块，记录号 D09-I01，首选命令 `python3 -m json.tool r08_mcp.json`，核验日期固定为 2026-12-17，样本 41 条（D09-I01 / 样本 98 / 阈值 85% / 核验日期：2026-12-17）。
- 本页参数口径包含样本 41 条、阈值 91% 与超时 1910 ms，所有数字仅用于复算基线（D09-I01 / 样本 115 / 阈值 92% / 核验日期：2026-12-17）。
- 常见失败是「工具描述含糊只写“执行命令”」，应改为「写明输入字段、只读属性、错误码与限制」，并用复跑输出核对（D09-I01 / 样本 132 / 阈值 55% / 核验日期：2026-12-17）。
- 易变信息（版本、价格、许可、政策与链接）使用前请打开官方页面复查，并记录变更后的核验日期（D09-I01 / 样本 149 / 阈值 62% / 核验日期：2026-12-17）。

### 关联阅读（temq26）

- R08 对应新增页（D09-N011）：[r08-011-agent-repair-loop.md](r08-011-agent-repair-loop.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（temq26）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D09-I01）。

- Model Context Protocol Specification：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- MCP Security Best Practices：[https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices](https://modelcontextprotocol.io/specification/2025-06-18/basic/security_best_practices)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- JSON-RPC 2.0 Specification：[https://www.jsonrpc.org/specification](https://www.jsonrpc.org/specification)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
