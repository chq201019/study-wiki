---
title: "任务集与基准设计：R03 总线场景实战"
description: "按语言、总线驱动与故障类型构建分层任务集；围绕 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN）给出步骤、模板、反例与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r03", "评测与持续改进", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 TWAI(CAN) 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CAN 规范（ISO 11898） · https://www.iso.org/standard/63648.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel 文档 · https://docs.kernel.org/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 任务集与基准设计：R03 总线场景实战

本页解决「任务集与基准设计：R03 总线场景实战」中的具体环节——「按语言、总线驱动与故障类型构建分层任务集；围绕 CAN FD 位时序与仲裁段/数据段切换（STM32G4…」，所有建议都落到命令、表格、代码块或检查项上。 本页锚点：CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复…」为准（核验日期 2026-12-16，记录 D19-new-001）。

## 对象、参数与验收锚点（D19-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN（CAN FD… · 记录 D19-new-001 |
| 主题焦点 | 按语言、总线驱动与故障类型构建分层任务集；围绕 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN）给出步骤、模板… · 记录 D19-new-001 |
| 关键参数/锚点 | CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s，采样点 75–87.5%，与对端位时序参数逐项对齐…；记录 D19-new-001 · 记录 D19-new-001 |
| 寄存器/事实/环境 | STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD CiCON…；手册依据：STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3… · 记录 D19-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-new-001 |
| 验收指标 | 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；证据可追溯到需求编号与官方手册章节（D19-new-001） · 记录 D19-new-001 |
| 适用版本/核验日期 | STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）；ISO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D19-new-001 |

## 场景拆解与适用边界（D19-new-001）

页面 benchmark（D19-new-001）讨论的主题是「任务集与基准设计：R03 总线场景实战」。实际落地时，把 按语言、总线驱动与故障类型构建分层任务集；围绕 CAN FD 位时序与仲裁段/数据段切换（STM32G4… 写成任务卡与检查项，并让所有结论都能回到 STM32G4 参考手册 RM0440 的当前版本与日期。

团队复用时，把 benchmark 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80% 规则配置 TDC…、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D19-new-001），避免同类问题在 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux… 上重复出现。

记录 D19-new-001 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 按语言、总线驱动与故障类型构建分层任务集；围绕 CAN FD 位时序与仲裁段/数据段切换（STM32G4… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 benchmark。

## 方法要点（8 条）（D19-new-001）

1. **目标与边界。** 处理「任务集与基准设计：R03 总线场景实战」时先把「按语言、总线驱动与故障类型构建分层任务集；围绕 CAN FD 位时序与仲裁段/数据段切换…」的完成定义写清：两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。 对象是 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux…，所有结论都要落到 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D19-new-001）。 对于 D19-new-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D19-new-001）。
2. **输入与上下文。** 输入先准备 STM32G4 参考手册 RM0440 的版本/章节/访问记录，以及 STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D19-new-001）。 长材料只保留与「按语言、总线驱动与故障类型构建分层任务集；围绕 CAN FD 位时序与仲裁段/数据段切换…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词。 对于 D19-new-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D19-new-001）。
3. **事实与参数。** 参数侧先记录 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s…；涉及寄存器或配置字段时按 STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D19-new-001）。 在本页场景下，先确认 STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）… 与硬件/仓库实际版本一致，再引用 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D19-new-001）。 本页记录 D19-new-001 要求把「任务集与基准设计：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「按语言、总线驱动与故障类型构建分层任务集；围绕 CAN FD 位时序与仲裁段/数据段切换…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「任务集与基准设计：R03 总线场景实战」的结果。 本页记录 D19-new-001 要求把「任务集与基准设计：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验收证据必须覆盖 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；证据可追溯到需求编号与官方手册章节…：两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D19-new-001）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「任务集与基准设计：R03 总线场景实战」的遗留清单中跟踪到关闭；证据存放位置统一。 在 D19-new-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
6. **风险与反例。** 最常见失误是把 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80% 规则配置 TDC/SSP 当成小问题跳过，结果在 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux… 上表现为间歇性故障、重复返工或无法复现的回归（记录 D19-new-001）。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D19-new-001）。 本页记录 D19-new-001 要求把「任务集与基准设计：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 执行「按语言、总线驱动与故障类型构建分层任务集；围绕 CAN FD 位时序与仲裁段/数据段切换…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D19-new-001）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 围绕 D19-new-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
8. **复盘与迁移。** 复盘「按语言、总线驱动与故障类型构建分层任务集；围绕 CAN FD 位时序与仲裁段/数据段切换…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 跨工具或跨版本迁移前，把「按语言、总线驱动与故障类型构建分层任务集；围绕 CAN FD 位时序与仲裁段/数据段切换…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 本页记录 D19-new-001 要求把「任务集与基准设计：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 评测样例与评分表（D19-new-001）

```yaml
# R03 评测任务样例（记录 D19-new-001）
eval_id: R03-D19-001
task: "按语言、总线驱动与故障类型构建分层任务集；围绕 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN /…"
dataset_split: "private_holdout_v1"
scoring:
  auto_assertions:
    - name: build_passes
      command: "idf.py set-target esp32s3 && idf.py build"
      weight: 0.3
    - name: evidence_complete
      check: "diff + command_output + sources verified_at"
      weight: 0.2
  human_rubric:
    - "安全与正确性：数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80%… 无回归"
      weight: 0.5
regression_gate:
  min_pass_rate: 0.9
  max_cost_increase_pct: 15
  on_fail: rollback_model_or_prompt_version
```

| 评分维度 | 权重 | 评分依据 | 记录（D19-new-001） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-new-001 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-new-001 |

## 风险与证据矩阵（D19-new-001）

| 检查维度 | 「任务集与基准设计：R03 总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-new-001） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-new-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-new-001） |
| 风险样例 | 是否覆盖 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80%… | 反例、日志或测试用例 | 记录 D19-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-new-001 |

## 常见误区（D19-new-001）

1. **误区（D19-new-001）：** 在「任务集与基准设计：R03 总线场景实战」中把「按语言、总线驱动与故障类型构建分层任务集；围绕 CAN FD 位时序与仲裁段…」当成口号，没有写成可执行验收标准（D19-new-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配…，留档输出与未覆盖边界。
2. **误区（D19-new-001）：** 处理「任务集与基准设计：R03 总线场景实战」时忽略 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按… 的触发条件，只按顺利路径测试（D19-new-001）；**纠正：** 为 D19-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-new-001）：** 撰写「任务集与基准设计：R03 总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D19-new-001）；**纠正：** 回到 D19-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D19-new-001）：** 推进「任务集与基准设计：R03 总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-new-001）；**纠正：** 对 D19-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-new-001）：** 交付「任务集与基准设计：R03 总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-new-001）；**纠正：** 为 D19-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D19-new-001）

- [ ] 已写明「任务集与基准设计：R03 总线场景实战」的范围、禁止项与完成定义（D19-new-001）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D19-new-001）
- [ ] 已确认关键参数 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如… 与 STM32G4 FDCAN / ESP32-S3 外接 CAN FD… 实际版本一致（D19-new-001）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-new-001）
- [ ] 已为 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按… 准备失败注入或反例检查（D19-new-001）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-new-001）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-new-001）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D19-new-001）

## 关联阅读（D19-new-001）

- R03 配套深化页：[r03-deepen-001-benchmark-failure.md](r03-deepen-001-benchmark-failure.md)
- 同模块关联：[r03-009-cost-eval.md](r03-009-cost-eval.md)（记录 D19-new-001）
- 跨模块阅读 D02：[r03-001-task-brief-five-i2c.md](../d02-context-prompting/r03-001-task-brief-five-i2c.md)（记录 D19-new-001）
- 专栏入口：[index.mdx](../index.mdx)（记录 D19-new-001）

## 资料来源（D19-new-001）

以下来源用于「任务集与基准设计：R03 总线场景实战」口径核对（记录 D19-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-001）
- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-001）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-001）
- Linux Kernel 文档：[https://docs.kernel.org/](https://docs.kernel.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-001）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-001）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-001）
