---
title: "PWM 死区项目指标看板与趋势指南"
description: "跟踪通过率、返工、耗时、token、缺陷密度与证据率；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# PWM 死区项目指标看板与趋势指南

本页处理「PWM 死区项目指标看板与趋势指南」中的具体环节——「跟踪通过率、返工、耗时、token、缺陷密度与证据率；结合 PWM 死区与互补输出（STM32G4…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D19-new-005：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 场景锚点与输入事实：PWM 死区项目指标看板与趋势指南（D19-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D19-new-005 |
| 主题焦点 | 跟踪通过率、返工、耗时、token、缺陷密度与证据率；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据 · 记录 D19-new-005 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D19-new-005 · 记录 D19-new-005 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D19-new-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-new-005 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D19-new-005） · 记录 D19-new-005 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D19-new-005）；核验日期：2026-12-16 · 记录 D19-new-005 |

## 具体事实（10 项）（D19-new-005）

- **事实 1：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- **事实 2：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- **事实 3：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- **事实 4：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- **事实 5：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- **事实 7：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- **事实 8：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1491/4095、Vref 3300 mV 换算约 1201 mV；PWM 周期 2683 tick、占空比 171‰ 对应比较值 459（D19-new-005）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）

## 场景拆解与适用边界：PWM 死区项目指标看板与趋势指南（D19-new-005）

这是一页可以照着执行的「PWM 死区项目指标看板与趋势指南」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理跟踪通过率、返工、耗时、token、缺陷密度与证据率；结合 PWM 死区与互补输出…。若出现死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足，停止叠加补丁，回到最小复现并对照官方来源修正（metrics-dashboard）。

若本页 metrics-dashboard 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D19-new-005 中写明旧结论、新结论与复查日期。

## 关键要点（8 条）（D19-new-005）

1. **范围与完成定义。** 在「PWM 死区项目指标看板与趋势指南」开始前固定范围：对象是 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，验收以「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」为唯一完成定义，超出部分记录到后续清单。记录 D19-new-005 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出的规格、实现、测试与验收证据（D19-new-005）。
2. **输入证据与上下文。** 整理「PWM 死区项目指标看板与趋势指南」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…，按需层只给与 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 metrics-dashboard，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…），再引用 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 与 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「PWM 死区项目指标看板与趋势指南」）。核验口径 D19-new-005：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 落地「PWM 死区项目指标看板与趋势指南」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D19-new-005：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「PWM 死区项目指标看板与趋势指南」的验收把双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…。通过标准（D19-new-005）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「PWM 死区项目指标看板与趋势指南」）。
6. **失败模式与纠偏。** 重点检查死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「PWM 死区项目指标看板与趋势指南」）。反例记录（D19-new-005）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「PWM 死区项目指标看板与趋势指南」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「PWM 死区项目指标看板与趋势指南」）。边界记录（D19-new-005）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）。
8. **归档复查与迁移。** 交付后写清「PWM 死区项目指标看板与趋势指南」的适用边界、跟踪通过率、返工、耗时、token、缺陷密度与证据率；结合 PWM 死区与互补输出… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D19-new-005）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「PWM 死区项目指标看板与趋势指南」）。

### 评测样例与评分表（D19-new-005）

```yaml
#  评测任务样例（D19-new-005）
eval_id: 
task: "跟踪通过率、返工、耗时、token、缺陷密度与证据率；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 /…"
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
    - "死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 无回归"
      weight: 0.5
regression_gate:
  min_pass_rate: 0.9
  max_cost_increase_pct: 15
  on_fail: rollback_model_or_prompt_version
```

| 评分维度 | 权重 | 评分依据 | 记录（D19-new-005） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-new-005 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-new-005 |

## 核对矩阵：PWM 死区项目指标看板与趋势指南（D19-new-005）

| 检查维度 | 「PWM 死区项目指标看板与趋势指南」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-new-005） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-new-005） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-new-005） |
| 风险样例 | 是否覆盖死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D19-new-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-new-005 |

## 反例与修正（D19-new-005）

1. **误区（D19-new-005）：** 在「PWM 死区项目指标看板与趋势指南」中把「跟踪通过率、返工、耗时、token、缺陷密度与证据率；结合 PWM…」当口号，没有写成可执行验收标准（D19-new-005）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D19-new-005）：** 处理「PWM 死区项目指标看板与趋势指南」时忽略死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D19-new-005）；**纠正：** 为 D19-new-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-new-005）：** 撰写「PWM 死区项目指标看板与趋势指南」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D19-new-005）；**纠正：** 回到 D19-new-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D19-new-005）：** 推进「PWM 死区项目指标看板与趋势指南」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-new-005）；**纠正：** 对 D19-new-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-new-005）：** 交付「PWM 死区项目指标看板与趋势指南」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-new-005）；**纠正：** 为 D19-new-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D19-new-005）

- [ ] 已写明「PWM 死区项目指标看板与趋势指南」的范围、禁止项与完成定义（D19-new-005）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- [ ] 已为死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）

## 延伸阅读（D19-new-005）

- 配套深化页：[r04-deepen-005-metrics-dashboard-template.md](r04-deepen-005-metrics-dashboard-template.md)
- 同模块关联：[r04-006-upgrade-eval-rollback.md](r04-006-upgrade-eval-rollback.md)（补充：见「PWM 死区项目指标看板与趋势指南」）
- 跨模块阅读 D02：[r04-001-task-brief-adc-sample.md](../d02-context-prompting/r04-001-task-brief-adc-sample.md)（补充：见「PWM 死区项目指标看板与趋势指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「PWM 死区项目指标看板与趋势指南」）

## 来源与核验日期（D19-new-005）

以下来源用于「PWM 死区项目指标看板与趋势指南」口径核对（记录 D19-new-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-005）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-005）（补充：见「PWM 死区项目指标看板与趋势指南」）

---

**上一篇**：[专题：失败复盘与改进项（DAC 波形）](./r04-004-failure-postmortem.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[升级后再评测与回滚：电量计均衡实战](./r04-006-upgrade-eval-rollback.md)
