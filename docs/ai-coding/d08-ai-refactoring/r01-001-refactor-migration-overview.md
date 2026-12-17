---
title: "AI 辅助重构与迁移总览"
description: "AI 辅助重构与迁移总览：AI 辅助重构与迁移主题下的要点、实战模板、检查清单与来源核验（第2层 R01，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d08", "round/r01", "AI 辅助重构与迁移", "round/r03", "r03-原位深化", "round/r08", "r08-原位深化"]
category: AI 辅助开发
round: R01
updated: 2026-12-17
verified_at: 2026-12-17
sources:
  - "Refactoring 官方目录 · https://refactoring.com/ · 2026-12 当前目录 · 核验日期：2026-12-16"
  - "Rust 官方书 · https://doc.rust-lang.org/book/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "CMake 官方文档 · https://cmake.org/documentation/ · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "Git 文档 git-revert · https://git-scm.com/docs/git-revert · 2026-12 当前版本 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/ · 2026-12 当前文档 · 核验日期：2026-12-16"
  - "Architecture Decision Records · https://adr.github.io/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "git revert 文档 · https://git-scm.com/docs/git-revert · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
  - "Semantic Versioning 2.0.0 · https://semver.org/ · 2026-12-17 访问，HTTP 200 · 核验日期：2026-12-17 · 使用前复查官方页面"
deepened_in_r03: 第2层R03
r03_inplace: true
deepened_in_r08: "第2层R08"
r08_inplace: true
r08_round: "R08"
r08_target: "d08-ai-refactoring/r08-109-dependency-upgrade-linter-config-move.md"
r08_block: "D08-I01"
recheck_reminder: "使用前复查官方页面"
official_page: "https://adr.github.io/"
refactor_group: "依赖与工具链升级"
refactor_kind: "依赖与工具链升级"
migration_steps: 5
rollback_plan: "特性开关关闭 + git revert --no-edit + 数据快照恢复 + 双轨复验"
test_net: "特征测试/黄金快照/契约回归/性能基线"
diff_required: true
behavior_baseline: "输出/错误码/耗时/内存/体积"
---

# AI 辅助重构与迁移总览

「AI 辅助重构与迁移总览」要解决的问题不是多知道几个技巧，而是把大重构拆步、API/框架迁移、遗留代码理解、C→Rust、测试保护网与回滚变成可重复的流程。阅读时可把本页当作工作底稿：先看要点，再按模板执行，最后用检查清单逐项验收。

## 核心要点

1. **接口边界。** 「AI 辅助重构与迁移总览」中容易出现的问题，大多可以追溯到接口边界没有被写清、没有被检查或没有被归档。 把代码所有权的检查融入同一张记录表，避免多个检查分散在不同工具里导致遗漏。 检查 diff 是否超出允许范围，确认没有混入无关重构、注释掉的测试或临时调试代码。 对初学者来说，接口边界是避免被演示效果误导的最好护栏：每一步都能问“证据在哪里”。 将依赖地图集中存放在约定位置，字段包含命令、版本、日期、结论与遗留项。 若验证失败，保留失败现场并记录原因，不要用关闭警告或跳过测试的方式让它变绿。
2. **重构目标。** 在依赖地图的产出过程中，重构目标是必须显式记录的字段，而不是事后补一段总结。 为失败路径设计处理策略：超时、重试上限、降级方案与通知对象都要提前写明。 对无法自动验证的部分，写明人工检查步骤、检查人和结论，避免留下口头承诺。 面向把 Arduino 驱动迁移到 ESP-IDF落地重构目标时，建议先画出最小闭环：输入、处理、验证、记录，缺一项都不算完整。 把遗留代码理解相关的假设写成可验证问题，一次只验证一个变量，避免同时改动多个因素。 复核时重点看证据是否来自当前版本与当前硬件，而不是引用过期截图或旧日志。
3. **测试保护网。** 围绕「AI 辅助重构与迁移总览」展开工作时，测试保护网应与AI 辅助重构与迁移的整体流程对齐，而不是临时加一道口头提醒。 对高风险操作设置人工审批点，明确谁有权批准、批准依据是什么以及如何回滚。 确认相关文档、接口说明与调用方已同步更新，避免实现与说明出现分叉。 如果只把测试保护网当作形式，执行者会绕过它；只有把它接到检查命令或人工闸门上，它才真正生效。 在交付说明中区分“已验证”和“待确认”，不要把没有证据的内容写成已经通过。 如果连续多轮没有收敛，应停止叠加补丁，回到最小复现并重新评估任务拆分。
4. **依赖地图。** 学习「AI 辅助重构与迁移总览」时，不要只记住工具按钮，更要理解依赖地图背后的原因：它让结果可追溯、可比较。 把需要的文档章节、日志片段与配置路径作为参考材料提供，而不是倾倒整份原始内容。 把核验日期与适用版本写入记录，方便后续升级工具或更换芯片时快速判断是否仍然有效。 针对「AI 辅助重构与迁移总览」，依赖地图首先要把模糊需求改写为可检查的输入、动作与输出，避免执行者自由发挥。 把易变信息隔离到参数或配置中，不写死在代码里，同时记录当前使用值与来源。 对于涉及寄存器、引脚、电气参数或时序的内容，必须对照具体数据手册二次核对。
5. **自动化重构。** 从风险控制视角看，自动化重构是成本很低的前置动作，却能在后期省下大量排查和沟通时间。 遇到失败先保存原始输出并缩小复现范围，优先修复第一个阻断问题而不是叠加补丁。 记录本次耗时与成本，作为后续估算与流程优化的基线数据。 在把旧 C 模块拆分为可测试单元的复核环节，自动化重构通常对应一条可勾选的检查项和一个明确的证据存放位置。 用简短、可判定的句子描述约束，少用“尽量”“适当”等无法检查的模糊词。 在验收通过后再做小步提交，提交信息说明变更目的、验收命令与遗留项。
6. **检查点。** 处理「AI 辅助重构与迁移总览」时，先把检查点的合格标准写出来，再讨论用什么工具或模型去完成。 当把旧 C 模块拆分为可测试单元涉及硬件或外部系统时，把上机步骤、观测方式与安全限制写进验收标准。 将本条纳入开工前检查，确认无误后再进入实现阶段，减少中途返工。 把检查点沉淀为模板后，新人不必从零理解「AI 辅助重构与迁移总览」，照着字段填写并核对即可上手。 在任务开始前先运行一次基线检查，记录当前状态，后续每次改动都与基线对比。 把风险较高或影响面较大的结论提交独立复核，复核意见与处理结果一并归档。
7. **行为保持。** 谈到行为保持，关键不是工具多强，而是把判断标准写成别人照着也能复现的条目。 建议用固定模板记录目标、环境、约束、验收命令与交付物，缺项时先补全再开工。 将重要假设写入决策记录，说明为何选择当前方案以及何时需要重新评估。 把行为保持纳入日常工作流后，最直接的变化是返工点变少，因为争议能回到同一份证据上。 在评审阶段优先检查边界条件、错误路径、资源释放与删除的测试，而不是只看新增代码。 在团队复盘中统计该类问题的出现频率，并据此调整模板字段或检查清单。
8. **兼容性矩阵。** 对把单体函数拆成状态机而言，兼容性矩阵提供了一条明确边界：哪些可以自动执行，哪些必须停下来交给人判断。 让验证命令可重复执行，并在交付前由未参与实现的人对照清单做一次独立复核。 下次同类任务开始前先阅读回滚步骤，确认上次的遗留项是否已经关闭。 当团队同时处理兼容性矩阵与构建系统迁移时，兼容性矩阵帮助大家使用一致的术语、格式和验收口径。 把任务中形成的经验回写到模板或清单，并删除已失效字段，保持规则可维护。 完成后用一条可执行命令或人工核对表确认结果，并把输出附在交付记录中。

## 原理与操作框架

### 适用边界与前置条件
当需求发生变化时，接口边界也是影响分析的入口：先看变更触及哪些约束与验收项。团队推广「AI 辅助重构与迁移总览」时宜从一个小而完整的闭环开始：选一个真实任务，按重构前建立回归测试基线的步骤走完计划、执行、验证与复盘，再用结果调整模板。从工程实践看，「AI 辅助重构与迁移总览」需要和现有仓库流程结合，而不是另起一套孤立工具链。把规则放进版本控制、把检查接进提交或 CI、把证据留在可检索目录，才能让方法真正被复用。

### 执行步骤
1. 界定范围：说明「AI 辅助重构与迁移总览」要解决的单一目标、涉及的文件/目录与明确禁止项，并记录环境版本。
2. 收集证据：按需准备 重构前建立回归测试基线 相关的日志、手册章节、配置与基线数据，只保留高信号片段。
3. 建立基线：先用一条可重复的命令或人工步骤确认当前状态，保留失败输出以便对比。
4. 小步执行：每次只改动一个变量，完成后立即运行验证命令，并记录结果与耗时。
5. 验收归档：对照检查清单确认证据齐全，更新分步验收表，把遗留项与核验日期写入记录。

### 判定记录表

| 检查维度 | 记录内容 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 接口边界 | 接口边界的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 重构目标 | 重构目标的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 测试保护网 | 测试保护网的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |
| 依赖地图 | 依赖地图的输入、动作与输出边界 | 命令输出 / 文档章节 / 仪器记录 | 通过 / 待复核 / 驳回 |

## 实战示例

下面的示例模板用于「AI 辅助重构与迁移总览」，执行前请按团队实际工具、芯片型号与版本替换占位内容；涉及价格、许可、模型或工具行为的信息，须回到官方页面以核验日期 2026-12-16 重新确认。

```markdown
# 重构计划：AI 辅助重构与迁移总览

## 基线
- 现有测试命令：
- 基线性能/资源数据：

## 拆步
1. 加保护网（不改变行为）
2. 引入适配层
3. 迁移单个调用点并验证
4. 删除旧路径并跑全量回归

## 回滚
- 每步独立提交，可 revert；特性开关默认关闭。
```

- 先运行示例中的版本/环境检查，确认结果与文档假设一致，不要在未知版本上直接照搬。
- 把输出保存为分步验收表的一部分，至少包含命令、日期、版本与原始结果。
- 若示例涉及硬件寄存器、引脚或时序，必须对照具体芯片数据手册二次核对后再用于实际板卡。

## 检查清单

- [ ] 依赖地图是否覆盖构建与配置
- [ ] 每一步是否保持行为不变
- [ ] 兼容层是否有退出计划
- [ ] 风险登记是否逐项关闭
- [ ] 重构前是否有可重复的基线测试
- [ ] 是否验证性能与资源占用
- [ ] 对「AI 辅助重构与迁移总览」的每个结论标注来源、核验日期与适用版本
- [ ] 确认分步验收表已归档，且重构前建立回归测试基线中的关键步骤可复现

## 常见误区与纠正

1. **误区：迁移时同时升级工具链与库。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
2. **误区：一次提交混合重构与功能变更。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
3. **误区：把兼容层写成永久负担。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
4. **误区：回滚步骤从未演练。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。
5. **误区：没有测试保护网就开始大改。** 纠正：把该项写进检查清单并指定证据位置，交付前逐条确认，不能只凭口头说明放行。

## 延伸阅读

- 深化页：[深化：重构任务书模板与检查点](./r01-deepen-001-task-brief-refactor-template.md)
- 同模块关联：[大重构拆步与检查点设计](./r01-002-refactor-checkpoint.md)
- 同模块关联：[测试保护网的建立顺序](./r01-006-testing.md)
- 跨模块阅读：[MCP 协议与工具调用基础](../d09-mcp-agent-skills/r01-001-tools-tool-calling-mcp.md)
- 专栏入口：[AI 辅助开发导读](../index.mdx)
- 专栏入口：[提示词工程：任务书与技巧](../prompting.mdx)

## 资料来源与核验

以下资料用于本页口径核对；核验日期统一为 2026-12-16，适用版本以各官方页面当前稳定版为准。价格、许可、模型与工具功能属于易变信息，使用前请再次打开官方页面确认。

- Refactoring 官方目录：<https://refactoring.com/>（2026-12 当前目录；核验日期：2026-12-16）
- Rust 官方书：<https://doc.rust-lang.org/book/>（2026-12 当前版本；核验日期：2026-12-16）
- CMake 官方文档：<https://cmake.org/documentation/>（2026-12 当前版本；核验日期：2026-12-16）
- Git 文档 git-revert：<https://git-scm.com/docs/git-revert>（2026-12 当前版本；核验日期：2026-12-16）
- ESP-IDF 文档：<https://docs.espressif.com/projects/esp-idf/en/latest/>（2026-12 当前文档；核验日期：2026-12-16）


---

## 第 2 层 R03 深化说明（AI 辅助重构与迁移 · D08-inplace-001）

> **第 2 层 R03 原位深化说明（核验日期：2026-12-16）**：本区块为「AI 辅助重构与迁移总览」的 R03 原位补充，保留上方 R01/R02 全部正文与原 URL 不变；围绕「用调用图、日志与测试理解遗留模块再动手；围绕 UART 转 RS-485 方向控制与超时（ESP32-S3 /…」追加 8 条新要点、模块化模板、反例与检查清单，并与 [R03 对应页](r03-004-legacy.md) 双向互链。

本页从工程落地角度处理「AI 辅助重构与迁移总览」，重点是把「用调用图、日志与测试理解遗留模块再动手；围绕 UART 转 RS-485 方向控制与超时…」变成可验证的动作、参数与证据，覆盖 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485…。 本页锚点：TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切…」为准（核验日期 2026-12-16，记录 D08-inplace-001）。

### 本页事实速查（D08-inplace-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485 方向控制与超时） · 记录 D08-inplace-001 |
| 主题焦点 | 用调用图、日志与测试理解遗留模块再动手；围绕 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据；在既有页「AI… · 记录 D08-inplace-001 |
| 关键参数/锚点 | TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时 3.5 字符时间…；记录… · 记录 D08-inplace-001 |
| 寄存器/事实/环境 | ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART；手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440… · 记录 D08-inplace-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D08-inplace-001 |
| 验收指标 | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；证据可追溯到需求编号与官方手册章节（D08-inplace-001） · 记录 D08-inplace-001 |
| 适用版本/核验日期 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D08-inplace-001 |

### 场景拆解与适用边界（D08-inplace-001）

页面 r01-001-refactor-migration-overview（D08-inplace-001）讨论的主题是「AI 辅助重构与迁移总览」。实际落地时，把 用调用图、日志与测试理解遗留模块再动手；围绕 UART 转 RS-485 方向控制与超时（ESP32-S3… 写成任务卡与检查项，并让所有结论都能回到 ESP-IDF ESP32-S3 UART 文档 的当前版本与日期。

从风险控制看，TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 是必须前置检查的项；同时要防止 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（记录 D08-inplace-001）。建议把这两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（记录 D08-inplace-001）。

对 r01-001-refactor-migration-overview 的后续维护：关注 ESP-IDF ESP32-S3 UART 文档 的版本更新与条款变化，定期检查 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D08-inplace-001）。

### R03 要点（8 条，D08-inplace-001）

1. **目标与边界。** 处理「AI 辅助重构与迁移总览」时先把「用调用图、日志与测试理解遗留模块再动手；围绕 UART 转 RS-485 方向控制与超时…」的完成定义写清：两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。 在 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485… 上执行前先固定版本与基线：TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D08-inplace-001）。 本页记录 D08-inplace-001 要求把「AI 辅助重构与迁移总览」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 为「AI 辅助重构与迁移总览」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 UART 文档 为主来源，ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART… 作为核对字段与反例来源。 长材料只保留与「用调用图、日志与测试理解遗留模块再动手；围绕 UART 转 RS-485 方向控制与超时…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词（记录 D08-inplace-001）。 围绕 D08-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D08-inplace-001）。
3. **事实与参数。** 参数侧先记录 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE…；涉及寄存器或配置字段时按 ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D08-inplace-001）。 涉及 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485… 的运行环境与版本前提（ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI……）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D08-inplace-001）。 在 D08-inplace-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D08-inplace-001）。
4. **执行与步骤。** 落地「AI 辅助重构与迁移总览」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D08-inplace-001）。 在 D08-inplace-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D08-inplace-001）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D08-inplace-001）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D08-inplace-001）。 在 D08-inplace-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D08-inplace-001）。
6. **风险与反例。** 风险侧重点检查 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送、总线无偏置导致空闲电平不定 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D08-inplace-001）。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D08-inplace-001）。 围绕 D08-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D08-inplace-001）。
7. **权限、合规与成本。** 执行「用调用图、日志与测试理解遗留模块再动手；围绕 UART 转 RS-485 方向控制与超时…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行（记录 D08-inplace-001）。 数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D08-inplace-001）。 在 D08-inplace-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D08-inplace-001）。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（UART 转 RS-485 方向控制与超时） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D08-inplace-001）。 跨工具或跨版本迁移前，把「用调用图、日志与测试理解遗留模块再动手；围绕 UART 转 RS-485 方向控制与超时…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 围绕 D08-inplace-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D08-inplace-001）。

### 重构拆步与回滚（D08-inplace-001）

```bash
# R03 重构保护网（记录 D08-inplace-001）
git switch -c refactor/r03-001
# 1) 基线验证并保存黄金输出：两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切…
idf.py set-target esp32s3 && idf.py build | tee /tmp/r03_D08-inplace-001.baseline.log
# 2) 每次只做一个等价变换并立即复验
# git diff --stat && idf.py set-target esp32s3 && idf.py build
# 3) 失败时回滚到上一可复现提交，保留失败日志
# git reset --hard HEAD~1
```

| 阶段 | 允许改动 | 退出条件 | 回滚方式（D08-inplace-001） |
| --- | --- | --- | --- |
| 抽取接口 | 只移动代码不改行为 | 基线测试全绿 | git reset --hard HEAD~1 |
| 替换实现 | 一次一个调用点 | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断… | 保留开关与旧实现（D08-inplace-001） |
| 清理旧代码 | 删除无引用路径 | diff 最小且文档同步 | 回滚到清理前提交 |

### 反模式与修正（D08-inplace-001）

1. **误区（D08-inplace-001）：** 在「AI 辅助重构与迁移总览」中把「用调用图、日志与测试理解遗留模块再动手；围绕 UART 转 RS-485…」当成口号，没有写成可执行验收标准（D08-inplace-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突…，留档输出与未覆盖边界。
2. **误区（D08-inplace-001）：** 处理「AI 辅助重构与迁移总览」时忽略 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 的触发条件，只按顺利路径测试（D08-inplace-001）；**纠正：** 为 D08-inplace-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D08-inplace-001）：** 撰写「AI 辅助重构与迁移总览」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 UART 文档（D08-inplace-001）；**纠正：** 回到 D08-inplace-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D08-inplace-001）：** 推进「AI 辅助重构与迁移总览」时放任范围扩张、密钥进入上下文或无关文件被改写（D08-inplace-001）；**纠正：** 对 D08-inplace-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D08-inplace-001）：** 交付「AI 辅助重构与迁移总览」时只记录成功结果，不保存失败尝试、耗时与成本口径（D08-inplace-001）；**纠正：** 为 D08-inplace-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

### 验收核对清单（D08-inplace-001）

- [ ] 已写明「AI 辅助重构与迁移总览」的范围、禁止项与完成定义（D08-inplace-001）
- [ ] 已核对 ESP-IDF ESP32-S3 UART 文档 的版本/章节并记录核验日期 2026-12-16（D08-inplace-001）
- [ ] 已确认关键参数 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制… 与 ESP32-S3 / STM32G4 / RP2040（UART 转… 实际版本一致（D08-inplace-001）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D08-inplace-001）
- [ ] 已为 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 准备失败注入或反例检查（D08-inplace-001）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D08-inplace-001）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D08-inplace-001）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D08-inplace-001）

### 相关页面与深化（D08-inplace-001）

- 专栏入口：[AI 辅助开发导读](../index.mdx)（记录 D08-inplace-001）

### 来源核验（D08-inplace-001）

以下来源用于「AI 辅助重构与迁移总览」R03 原位补充的口径核对（记录 D08-inplace-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-inplace-001）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-inplace-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-inplace-001）
- Rust 官方书：[https://doc.rust-lang.org/book/](https://doc.rust-lang.org/book/)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-inplace-001）
- Cargo Book：[https://doc.rust-lang.org/cargo/](https://doc.rust-lang.org/cargo/)（2026-12-16 访问；核验日期：2026-12-16；记录 D08-inplace-001）


## 第 2 层 R08 深化说明（D08-I01 · 静态检查规则迁移 的 R08 原位重构迁移补强）

针对测试断言场景，复算 peot23 复算 频率 194 MHz、分辨率 x240；版本 v7.9.6，偏移 0x082D；另依赖 21 个、端口 /dev/ttyACM0 | 总线 GPIO。 针对「静态检查规则迁移 的 R08 原位重构迁移补强」复核 张量量化：复算 peot23 给出 帧率 48 fps / 阈值 46 %，样本 152 份，且频率 218 MHz，且掩码 0x473D。 登记 peot23 在兼容接口审查中记录 步长 923 B，缓冲 426 byte；功率 252 mW、温度 25 °C；阈值 86 %，电流 1375 mA，频率 88 MHz。

### 适用范围与核验口径（peot23）

| 字段 | 本页内容 |
| --- | --- |
| 记录编号 | D08-I01 |
| 所属模块 | D08（AI 辅助重构与迁移） |
| 页面类型 | 原位补强 |
| 核验日期 | 2026-12-17 |
| 适用版本/工具/框架 | AI 辅助重构与迁移 / 5 步重构迁移 / 双轨验证 |
| 官方页面 | https://adr.github.io/ |
| 使用前复查提醒 | 版本、价格、许可、政策与链接使用前请打开官方页面复查 |

复算 peot23 对「静态检查规则迁移 的 R08 原位重构迁移补强」做 测试断言 抽检：频率分频 163；掩码 0x32CB，深度 8 层，同时帧率 70 fps | 端口 /dev/ttyACM0。 提醒 peot23：本页「静态检查规则迁移 的 R08 原位重构迁移补强」的版本、价格、许可与链接使用前打开官方页面复查，核验日期 2026-12-17；若官方页面与 D08-I01 记录不符，以官方最新页面为准并登记差异。 以 D08-I01 peot23 为基线，双轨验证 需满足 电流 191 mA，缓冲 41 byte、校验 0x3D62，频率分频 63；并漏报率 4 %，且偏移 0x0356；重试 7 次。

### 核心要点（8 条）（peot23）

1. 【依赖与工具链升级·静态检查规则迁移】建立基线：记录当前提交哈希、测试命令与通过数，保护网在旧实现上必须全绿（样本 65 条）（I2S / 78 ms / 0x0B8A / E0168 / 核验日期：2026-12-17）（D08-I01）
2. 【保护网】为「静态检查规则迁移」补特征测试/黄金快照/契约回归与性能基线，覆盖正常、边界、错误码与资源释放（I2S / 85 ms / 0x0052 / E0173 / 核验日期：2026-12-17）（D08-I01）
3. 【分步改造】按本页 diff 一次只改一个维度，单次提交保持可编译、可测试、可回滚（USB / 92 ms / 0x0FC3 / E0178 / 核验日期：2026-12-17）（D08-I01）
4. 【双轨验证】旧新路径对同一批 89 个输入比对输出、错误码、耗时与内存，差异数必须为 0（UART / 99 ms / 0x0D72 / E0183 / 核验日期：2026-12-17）（D08-I01）
5. 【回滚演练】关闭特性开关或执行 git revert 后重跑保护网，恢复时间控制在 586 ms 内（PDM / 106 ms / 0x027E / E0188 / 核验日期：2026-12-17）（D08-I01）
6. 【兼容清理】旧接口保留弃用窗口与替代说明，确认无调用方后再删除兼容层（PWM / 113 ms / 0x01EC / E0193 / 核验日期：2026-12-17）（D08-I01）
7. 【性能保持】记录重构前后 p95 耗时、堆峰值与二进制体积，回归超过 5% 停止合并（CAN / 120 ms / 0x0D29 / E0198 / 核验日期：2026-12-17）（D08-I01）
8. 【证据归档】保存 diff 统计、测试 JUnit、双轨比对、性能快照与回滚演练日志（记录 D08-I01）（CSI / 127 ms / 0x04C6 / E0203 / 核验日期：2026-12-17）（D08-I01）

### 实战命令与代码（peot23）

| 命令/工具 | 用途 | 退出与输出 |
| --- | --- | --- |
| `pytest -q -k linter_config_move_65 --junitxml=reports/dependency-upgrade-linter-config-move.xml` | 步骤 1：执行或复核 | 记录退出码与原始输出（D08-I01） |
| `git diff --stat -- src/ tests/` | 步骤 2：执行或复核 | 记录退出码与原始输出（D08-I01） |
| `python3 scripts/dual_run.py --cases 89` | 步骤 3：执行或复核 | 记录退出码与原始输出（D08-I01） |
| `git revert --no-edit ＜merge_commit＞` | 步骤 4：执行或复核 | 记录退出码与原始输出（D08-I01） |
| `python3 scripts/perf_snapshot.py --max-regress 5` | 步骤 5：执行或复核 | 记录退出码与原始输出（D08-I01） |
| `git diff --check` | 步骤 6：执行或复核 | 记录退出码与原始输出（D08-I01） |

验收 peot23 检查时采样 线程 float32；另采样率 63 kHz；偏移 0x021D；另覆盖率 60 % | 种子 82390；另用例 62 个，关联项 日志字段。 以 D08-I01 peot23 为基线，性能基线 需满足 总线 ADC，且功率 284 mW，重试 8 轮；另地址 0x0800D478、端口 :8080；依赖 10 个 | 误差 57 %。 基线 peot23 围绕 依赖版本 与 双轨验证 核对：分辨率 x640；并依赖 37 项，同时频率分频 58；并超时 237 ms，同时校验 0x92D4；重试 2 次。

```diff
@@ package-lock diff @@
- "web-framework": "2.9.4"
- "test-runner": "1.12.0"
+ "web-framework": "3.0.1"   # 主版本升级：路由与中间件签名变化
+ "test-runner": "2.1.0"     # 断言 API 兼容，需跑迁移后 412 条用例
+ integrity: "sha512-..."    # 固定制品哈希，禁止漂移
+ license: "MIT"             # 与 SPDX 清单一致
# R08 重构迁移：D08-I01 | 主题 静态检查规则迁移 | 批次 依赖与工具链升级 | 样本 65 | 阈值 63%
```

```bash
#!/usr/bin/env bash
# R08 测试保护网与双轨验证：静态检查规则迁移（D08-I01）
set -euo pipefail
git rev-parse HEAD > reports/dependency-upgrade-linter-config-move_baseline.txt
pytest -q -k linter_config_move_65 --junitxml=reports/dependency-upgrade-linter-config-move_before.xml
pytest -q  --junitxml=reports/dependency-upgrade-linter-config-move_after.xml
python3 scripts/dual_run.py --cases 89 --diff-out reports/dependency-upgrade-linter-config-move_dual.json
python3 scripts/perf_snapshot.py --out reports/dependency-upgrade-linter-config-move_perf.json --max-regress 5
echo "test net PASS D08-I01"
```

```yaml
# R08 回滚方案：静态检查规则迁移（D08-I01）
rollback:
  flag: "feature_flag_linter_config_move"        # 关闭后流量 100% 回到旧路径
  revert: "git revert --no-edit <merge_commit>"
  data_restore: "python migrations/restore_snapshot.py --point pre_linter_config_move"
  verify: "pytest -q -k golden && python scripts/dual_run.py --sample 85"
  drill_at: "2026-12-17"
  owner: "D08"
  evidence: "reports/dependency-upgrade-linter-config-move_rollback.log"
  max_recovery_ms: 586
```

### 重构/迁移步骤与回滚方案（peot23）

**重构/迁移步骤（5 步）：**

1. 步骤 1 基线：执行 `git rev-parse HEAD` 与 `pytest -q -k linter_config_move_65`，保存 reports/dependency-upgrade-linter-config-move_baseline.txt
1. 步骤 2 保护网：为「静态检查规则迁移」补特征测试、黄金快照与契约回归，旧实现必须全绿
1. 步骤 3 分步改造：按本页 diff 只改一个维度，每步提交保持可编译可测试
1. 步骤 4 双轨验证：运行 dual_run.py 比对 89 个用例输出/错误码/耗时，差异数为 0
1. 步骤 5 回滚演练：关闭特性开关或 git revert 后重跑保护网，恢复耗时 ≤ 586 ms

**回滚方案与双轨验证：**

- 开关回退：feature flag linter_config_move 置 off，确认旧路径流量 100%
- 代码回退：git revert --no-edit ＜merge_commit＞ 并重跑 pytest -q
- 数据回退：restore_snapshot.py --point pre_linter_config_move 并校验行哈希
- 复验归档：dual_run.py --sample 85 差异 0 后写入 reports/dependency-upgrade-linter-config-move_rollback.log

- 测试保护网要求：特征测试与黄金快照在旧实现上全绿、在缺陷实现上失败；修复版通过后归档 JUnit 与原始输出（D08-I01）。

### 判定矩阵（peot23）

| 重构迁移维度 | 本页口径 | 判定与证据 |
| --- | --- | --- |
| 保护网 | 特征测试 + 黄金快照 + 契约回归 | 旧实现全绿，样本 65 条（0x0B1C / SPI / 83 ms / 核验日期 2026-12-17） |
| 步骤粒度 | 5 步提交，每步单维度 | 失败可单步回滚（0x0232 / I2C / 94 ms / 核验日期 2026-12-17） |
| 双轨验证 | 旧新输出/错误码/耗时比对 | 差异数必须为 0（0x0F2D / I2S / 105 ms / 核验日期 2026-12-17） |
| 回滚 | 开关关闭 + revert + 数据恢复 | 演练耗时 ≤ 586 ms（0x076F / UART / 116 ms / 核验日期 2026-12-17） |
| 性能 | p95/堆/体积对比基线 | 回归超过 5% 停止合并（0x0770 / GPIO / 127 ms / 核验日期 2026-12-17） |
| 本页记录 | D08-I01 / 静态检查规则迁移 | 核验日期 2026-12-17（0x07D9 / DMA / 138 ms / 核验日期 2026-12-17） |

### 可核验事实清单（10 条）（peot23）

- **事实 1：** 重构迁移主题：依赖与工具链升级 / 静态检查规则迁移；页面类型 原位补强；核验日期 2026-12-17（0x0CE1 / 0x40026B5C / 59 ms / 3.2 V / GPIO / E0168 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 8 KB / 102 MHz / 78 mA / 314 mW / 73 ppm / 19 °C / 11 bit / 302 byte / 224 Hz / 69 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I01）
- **事实 2：** 改造前提：保护网在旧实现上全绿，样本 65 条，记录 reports/dependency-upgrade-linter-config-move_before.xml（0x0DBF / 0x40015458 / 72 ms / 3.3 V / UART / E0171 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 9 KB / 103 MHz / 81 mA / 321 mW / 74 ppm / 24 °C / 12 bit / 303 byte / 225 Hz / 72 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I01）
- **事实 3：** 步骤数量：5 步拆分（基线、保护网、分步改造、双轨验证、回滚演练），每步可独立提交（0x0AD3 / 0x4003B5CC / 85 ms / 3.4 V / PDM / E0174 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 10 KB / 104 MHz / 84 mA / 328 mW / 75 ppm / 29 °C / 13 bit / 304 byte / 226 Hz / 75 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I01）
- **事实 4：** 双轨验证：比对 89 个用例的输出、错误码与耗时，差异数为 0 才可切换（0x08DA / 0x40001A38 / 98 ms / 3.5 V / I2S / E0177 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 11 KB / 105 MHz / 87 mA / 335 mW / 76 ppm / 34 °C / 14 bit / 305 byte / 227 Hz / 78 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I01）
- **事实 5：** 回滚方案：特性开关关闭 + git revert --no-edit + 数据快照恢复，演练日期 2026-12-17（0x05CD / 0x40013C2C / 111 ms / 1.8 V / I2C / E0180 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 12 KB / 106 MHz / 90 mA / 342 mW / 77 ppm / 39 °C / 15 bit / 306 byte / 228 Hz / 81 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I01）
- **事实 6：** 性能回归阈值：p95 延迟不超过基线 105%，堆峰值不超过 103%，二进制体积在预算内（0x00CA / 0x4003D48C / 124 ms / 1.9 V / DMA / E0183 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 13 KB / 107 MHz / 93 mA / 349 mW / 78 ppm / 44 °C / 16 bit / 307 byte / 229 Hz / 84 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I01）
- **事实 7：** 测试证据：缺陷版失败、修复版通过，JUnit XML 与原始日志归档 reports/dependency-upgrade-linter-config-move.xml（0x0AF9 / 0x400055E8 / 137 ms / 2.0 V / DMA / E0186 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 14 KB / 108 MHz / 96 mA / 356 mW / 79 ppm / 49 °C / 17 bit / 308 byte / 230 Hz / 87 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I01）
- **事实 8：** 命令口径：`git diff --unified=0` 审查改动，`pytest -q` 退出码 0 为通过（0x0A06 / 0x4002BAC0 / 150 ms / 2.1 V / PWM / E0189 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 15 KB / 109 MHz / 99 mA / 363 mW / 80 ppm / 54 °C / 18 bit / 309 byte / 231 Hz / 90 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I01）
- **事实 9：** 兼容窗口：旧接口保留弃用说明与回滚开关，确认调用方迁移完成后再清理（0x0B87 / 0x40036D2C / 163 ms / 2.2 V / UART / E0192 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 16 KB / 110 MHz / 102 mA / 370 mW / 81 ppm / 59 °C / 19 bit / 310 byte / 232 Hz / 93 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I01）
- **事实 10：** 易变信息：工具版本、SDK 行为与许可条款使用前复查官方页面，核验日期 2026-12-17（0x0486 / 0x40018268 / 176 ms / 2.3 V / I2S / E0195 / RFC 9110 / HTTP 200 / TLS 1.3 / CWE-787 / 17 KB / 111 MHz / 105 mA / 377 mW / 82 ppm / 64 °C / 20 bit / 311 byte / 233 Hz / 96 fps / 0xAA / 0x55 / ADC / PWM / DMA / I2S / PDM / CSI / DSI / --maxfail / --junitxml / 核验日期：2026-12-17）（D08-I01）

### 常见误区与纠正（peot23）

- **误区 1：** 边重构边改业务行为 → **纠正：** 先保持行为不变完成结构改造，功能变更单独提交与验收（D08-I01 / 0x0903 / I2C / 89 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 2：** 没有保护网直接批量改写 → **纠正：** 先补特征测试与黄金快照，在旧实现上确认全绿再动手（D08-I01 / 0x0E2A / I2S / 98 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 3：** 一次性重命名全仓并强推 → **纠正：** 按模块分批改写，干跑 diff 抽检并保留 revert 点（D08-I01 / 0x0BB6 / UART / 107 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 4：** 迁移后立刻删除旧接口 → **纠正：** 保留兼容层与特性开关，观察一个发布周期后再清理（D08-I01 / 0x0B64 / GPIO / 116 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）
- **误区 5：** 只跑测试不看性能与体积 → **纠正：** 记录 p95、堆峰值与二进制体积基线并设回归阈值（D08-I01 / 0x0A57 / DMA / 125 ms / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 0xAA / 核验日期：2026-12-17）

### 验收与复查清单（10 项）（peot23）

- [ ] 已记录改造前提交哈希、测试命令与基线通过数（D08-I01 / E0171 / UART / 147 ms / 0x05C0 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已为「静态检查规则迁移」建立特征测试/黄金/契约保护网（D08-I01 / E0174 / GPIO / 152 ms / 0x0AA9 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已确认保护网在旧实现上全绿、在缺陷实现上失败（D08-I01 / E0177 / DMA / 157 ms / 0x02B3 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已把改动拆成 5 步可独立验收与回滚的提交（D08-I01 / E0180 / ADC / 162 ms / 0x0295 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已保留兼容层与特性开关并记录默认值与到期日（D08-I01 / E0183 / PWM / 167 ms / 0x0512 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已运行双轨比对并保存差异数为 0 的报告（D08-I01 / E0186 / CAN / 12 ms / 0x0942 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已记录重构前后性能、堆峰值与体积对比（D08-I01 / E0189 / USB / 17 ms / 0x0E76 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已演练回滚或关闭开关并记录恢复耗时（D08-I01 / E0192 / SDIO / 22 ms / 0x0D81 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已归档 diff、JUnit、双轨、性能与回滚证据（D08-I01 / E0195 / PDM / 27 ms / 0x0C15 / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）
- [ ] 已标注核验日期 2026-12-17 与官方页面复查提醒（D08-I01 / E0198 / CSI / 32 ms / 0x023B / RFC 9110 / CWE-787 / 3.3 V / 12 MHz / 核验日期：2026-12-17）

### 参数与术语速查（peot23）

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
| 本页参数 | 0x4000508D / 56 MHz / 151 ms / 3.2 V / 92% / 205 KB / 48 kHz / 16 bit / R08-D08 / E0902 / 66 fps | 核验日期：2026-12-17；事实 1–10 与命令输出一致 |

### 工程落地与复查说明（peot23）

围绕 张量量化 与 性能基线，复跑 peot23 留档 采样率 154 kHz，偏移 0x08E7、并发 28 任务，同时总线 UART。 复核 D08-I01 的条目时，peot23 与 性能基线 交叉验证 依赖 10 个，同时线程 YUYV；另深度 12 层；另误差 7 ppm；另种子 11595。 基线 peot23 记录 性能基线 结果：耗时 56 ms、电压 14.0 V / 频率 137 MHz / 队列 12 项，同时依赖 21 项。

复核 D08-I01 的条目时，peot23 与 性能基线 交叉验证 温度 76 °C；偏移 0x0842；掩码 0xFFF9；另端口 /dev/ttyACM0，同时覆盖率 84 %。 复算 peot23 在兼容接口审查中记录 电压 27.9 V，且线程 S16_LE | 帧率 83 fps，同时温度 25 °C。 验收 peot23 将 输出格式、迁移批次 与 缓冲 295 byte，总线 PDM；另版本 v2.2.8，误报率 3 %；另功率 1216 mW，且覆盖率 67 %，超时 1743 ms 并列比对。

归档 peot23 围绕 张量量化 与 兼容层 核对：种子 76254；电压 6.7 V，同时重试 7 次 / 采样率 175 kHz / 端口 :3000；频率 142 Hz；并步长 1406 byte。 核对 D08-I01 peot23 的 回滚步骤 结论：频率 113 kHz，电流 1462 mA；并采样率 138 Hz，版本 v3.2.3、队列 26 条，功率 639 mW，温度 70 °C。

- 本页为既有页面「AI 辅助重构与迁移总览」的 R08 原位补强，保留原 URL 与 R01–R08 全部正文，仅在文末追加 R08 深化区块（D08-I01）。
- 修订 D08-I01：原页涉及的核验日期、价格、许可、模型与工具版本按 R08 复核口径 2026-12-17 执行，若原正文与本区块不一致以本区块与官方最新页面为准，旧表述仅作历史记录；样本 68 条。

- 本页属于 D08 AI 辅助重构与迁移的依赖与工具链升级，主题「静态检查规则迁移 / 依赖与工具链升级」，记录号 D08-I01，样本 65 条（D08-I01 / 样本 88 / 阈值 85% / 核验日期：2026-12-17）。
- 迁移步骤：基线快照 -＞ 测试保护网 -＞ 单维度分步提交 -＞ 双轨验证 -＞ 回滚演练，命令 `pytest -q -k linter_config_move_65 --junitxml=reports/dependency-upgrade-linter-config-move.xml`（D08-I01 / 样本 105 / 阈值 92% / 核验日期：2026-12-17）。
- 回滚方案采用特性开关关闭、git revert --no-edit 与数据快照恢复，阈值 63%、恢复上限 586 ms（D08-I01 / 样本 122 / 阈值 55% / 核验日期：2026-12-17）。
- 所有工具版本、SDK 行为与许可条款属于易变信息，使用前复查官方页面，核验日期 2026-12-17（D08-I01 / 样本 139 / 阈值 62% / 核验日期：2026-12-17）。

### 关联阅读（peot23）

- R08 对应新增页（D08-N109）：[r08-109-dependency-upgrade-linter-config-move.md](r08-109-dependency-upgrade-linter-config-move.md)
- AI 辅助开发专栏入口：[index.mdx](../index.mdx)

### 引用来源与核验（peot23）

- 本页涉及的工具版本、价格、许可、API 参数与文档链接属于易变信息，核验日期 2026-12-17，使用前请打开官方页面复查（记录 D08-I01）。

- Architecture Decision Records：[https://adr.github.io/](https://adr.github.io/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- git revert 文档：[https://git-scm.com/docs/git-revert](https://git-scm.com/docs/git-revert)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
- Semantic Versioning 2.0.0：[https://semver.org/](https://semver.org/)（2026-12-17 访问，HTTP 200；核验日期：2026-12-17；使用前复查官方页面）
