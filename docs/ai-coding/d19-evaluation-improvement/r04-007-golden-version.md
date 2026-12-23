---
title: "过流/过温保护状态机场景下的黄金数据集版本管理"
description: "给评测集打版本、脱敏并记录变更原因；结合过流/过温保护状态机（STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "power-protect"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 过流/过温保护状态机场景下的黄金数据集版本管理

「过流/过温保护状态机场景下的黄金数据集版本管理」的讨论对象是 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D19-new-007：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：过流/过温保护状态机场景下的黄金数据…（D19-new-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP（过流… · 记录 D19-new-007 |
| 主题焦点 | 给评测集打版本、脱敏并记录变更原因；结合过流/过温保护状态机（STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM Fault / nRF52840 COMP）给出可执行步骤、模板… · 记录 D19-new-007 |
| 关键参数/锚点 | 分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs，软件过温响应 <10 ms，恢复需人工确认或温度低于阈值 5 °C…；记录 D19-new-007 · 记录 D19-new-007 |
| 寄存器/事实/环境 | STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据：STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节 · 记录 D19-new-007 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-new-007 |
| 验收指标 | 注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间；证据可追溯到需求编号与官方手册章节（D19-new-007） · 记录 D19-new-007 |
| 适用版本/核验日期 | STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书 COMP 章节；核验日期 2026-12-16（D19-new-007…；核验日期：2026-12-16 · 记录 D19-new-007 |

## 数据与来源事实（D19-new-007）

- **事实 1：** 故障状态机至少包含 NORMAL、FAULT_LATCHED、COOLDOWN、RECOVER 四态（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- **事实 2：** 保护动作应记录故障码、发生时间与关键寄存器快照，禁止只清标志继续运行（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x MCPWM 文档与 nRF52840 PS（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- **事实 4：** STM32G4 内置比较器 COMP 可通过 COMP_CSR 配置输入源、阈值与输出极性（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- **事实 5：** STM32G4 TIM1_BKIN 可接收比较器/外部故障信号，触发 BDTR 刹车并关闭互补输出（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- **事实 6：** ESP32-S3 MCPWM 文档提供 fault 检测与 trip/brake 机制，用于过流封波（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- **事实 7：** nRF52840 COMP 比较器可配置参考与迟滞，适合低功耗阈值检测（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- **事实 8：** 硬件过流封波目标 <1 µs，软件过温轮询仅作慢速备份且响应目标 <10 ms（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1685/4095、Vref 3300 mV 换算约 1357 mV；PWM 周期 2877 tick、占空比 365‰ 对应比较值 1050（D19-new-007）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）

## 场景拆解与适用边界：过流/过温保护状态机场景下的黄金数据…（D19-new-007）

「过流/过温保护状态机场景下的黄金数据集版本管理」面向需要交付结果的读者：读完应能说清对象 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…、关键参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs… 与如何证明结果正确。

团队复用时，把 golden-version 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D19-new-007），避免同类问题在 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM… 上重复出现。

场景补充（golden-version）：对象为 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，当前核验版本与日期是 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D19-new-007） 记录（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）。

## 方法要点（8 条）（D19-new-007）

1. **范围与完成定义。** 「过流/过温保护状态机场景下的黄金数据集版本管理」的第一项约束是写清目标与禁止项：只围绕给评测集打版本、脱敏并记录变更原因；结合过流/过温保护状态机（STM32G4… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D19-new-007 的对象为 STM32G4 COMP+ADC+BKIN / ESP32-S3 MCPWM…，范围为过流/过温保护状态机的规格、实现、测试与验收证据（D19-new-007）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 COMP_CSR 与 TIM1_BKIN/BDTR；ESP32-S3 MCPWM 故障检测与刹车；nRF52840 COMP 阈值配置；手册依据… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）。本页输入标识 golden-version，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「过流/过温保护状态机场景下的黄金数据集版本管理」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D19-new-007：参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与 MCU 复位…；硬件过流封波 <1 µs…；手册依据 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）。步骤记录 D19-new-007：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「过流/过温保护状态机场景下的黄金数据集版本管理」的通过标准不是“能跑”，而是注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D19-new-007）：注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（过流/过温保护状态机）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）。
6. **失败模式与纠偏。** 重点检查仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）。反例记录（D19-new-007）：仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）。边界记录（D19-new-007）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）。复查安排（D19-new-007）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 COMP/TIM1 与 ADC 章节；ESP-IDF ESP32-S3 MCPWM 文档；nRF52840 产品规格书…（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）。

### 评测样例与评分表（D19-new-007）

```yaml
#  评测任务样例（D19-new-007）
eval_id: 
task: "给评测集打版本、脱敏并记录变更原因；结合 过流/过温保护状态机（STM32G4 COMP+ADC+BKIN /…"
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
    - "仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流、比较器迟滞不足 无回归"
      weight: 0.5
regression_gate:
  min_pass_rate: 0.9
  max_cost_increase_pct: 15
  on_fail: rollback_model_or_prompt_version
```

| 评分维度 | 权重 | 评分依据 | 记录（D19-new-007） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-new-007 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-new-007 |

## 风险与证据矩阵：过流/过温保护状态机场景下的黄金数据…（D19-new-007）

| 检查维度 | 「过流/过温保护状态机场景下的黄金数据集版本管理」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-new-007） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-new-007） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-new-007） |
| 风险样例 | 是否覆盖仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… | 反例、日志或测试用例 | 记录 D19-new-007 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-new-007 |

## 反例与修正（D19-new-007）

1. **误区（D19-new-007）：** 在「过流/过温保护状态机场景下的黄金数据集版本管理」中把「给评测集打版本、脱敏并记录变更原因；结合过流/过温保护状态机…」当口号，没有写成可执行验收标准（D19-new-007）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过注入过流/短路/过温/堵转，验证封波锁存、故障码上报与恢复条件，示波器记录响应时间…，留档输出与未覆盖边界。
2. **误区（D19-new-007）：** 处理「过流/过温保护状态机场景下的黄金数据集版本管理」时忽略仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 的触发条件，只按顺利路径测试（D19-new-007）；**纠正：** 为 D19-new-007 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-new-007）：** 撰写「过流/过温保护状态机场景下的黄金数据集版本管理」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D19-new-007）；**纠正：** 回到 D19-new-007 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D19-new-007）：** 推进「过流/过温保护状态机场景下的黄金数据集版本管理」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-new-007）；**纠正：** 对 D19-new-007 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-new-007）：** 交付「过流/过温保护状态机场景下的黄金数据集版本管理」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-new-007）；**纠正：** 为 D19-new-007 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D19-new-007）

- [ ] 已写明「过流/过温保护状态机场景下的黄金数据集版本管理」的范围、禁止项与完成定义（D19-new-007）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- [ ] 已确认关键参数分流电阻与比较器输入、NTC 分压、MOSFET 栅极驱动、FAULT 锁存与… 与 STM32G4 COMP+ADC+BKIN /… 实际版本一致（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- [ ] 已为仅靠软件轮询导致延迟过大、故障只清标志不锁存、重启即再次过流… 准备失败注入或反例检查（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）

## 关联阅读（D19-new-007）

- 配套深化页：[r04-deepen-007-golden-version-cost.md](r04-deepen-007-golden-version-cost.md)
- 同模块关联：[r04-012-tool-call-eval.md](r04-012-tool-call-eval.md)（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- 跨模块阅读 D02：[r04-001-task-brief-adc-sample.md](../d02-context-prompting/r04-001-task-brief-adc-sample.md)（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）

## 来源与核验日期（D19-new-007）

以下来源用于「过流/过温保护状态机场景下的黄金数据集版本管理」口径核对（记录 D19-new-007），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-007）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-007）（补充：见「过流/过温保护状态机场景下的黄金数据集版本管理」）

---

**上一篇**：[升级后再评测与回滚：电量计均衡实战](./r04-006-upgrade-eval-rollback.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LLM 评审偏差与校准——面向ADC 采样校准的操作与验收](./r04-008-judge-bias.md)
