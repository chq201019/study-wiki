---
title: "深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南"
description: "模板改写与迁移指南：围绕「PWM 死区项目指标看板与趋势指南」补充 PWM 死区与互补输出场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d19-evaluation-improvement/r04-005-metrics-dashboard.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# PWM 死区项目指标看板与趋势指南——模板改写与迁移指南

「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」的讨论对象是 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D19-deepen-005：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 事实速查表：深化：PWM 死区项目指标看板与趋势…（D19-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D19-deepen-005 |
| 主题焦点 | 模板改写与迁移指南：围绕「PWM 死区项目指标看板与趋势指南」补充 PWM 死区与互补输出场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-005 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D19-deepen-005 · 记录 D19-deepen-005 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D19-deepen-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-deepen-005 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D19-deepen-005） · 记录 D19-deepen-005 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D19-deepen-005…；核验日期：2026-12-16 · 记录 D19-deepen-005 |

## 本页事实清单（D19-deepen-005）

- **事实 1：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- **事实 2：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- **事实 4：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- **事实 5：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- **事实 6：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- **事实 7：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- **事实 8：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1504/4095、Vref 3300 mV 换算约 1212 mV；PWM 周期 2696 tick、占空比 184‰ 对应比较值 496（D19-deepen-005）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）

## 场景拆解与适用边界：深化：PWM 死区项目指标看板与趋势…（D19-deepen-005）

本页处理「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」中的具体环节——「模板改写与迁移指南：围绕「PWM 死区项目指标看板与趋势指南」补充 PWM 死区与互补输出…」，所有建议都落到命令、表格、代码块或检查项上。

本页 metrics-dashboard-template 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及模板改写与迁移指南：围绕「PWM 死区项目指标看板与趋势指南」补充 PWM 死区与互补输出… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D19-deepen-005）。

页面 D19-deepen-005 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 1504/4095、Vref 3300 mV → 1212 mV；周期 2696 tick、占空比 184‰ → 比较值 496；296 mA 经 56 mΩ 检流 → 165 mV；输入 2796 token、输出 896 token 按 0.30/1.20 美元每百万 token 估算 \$0.001914。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）。

## 实践要点速览（D19-deepen-005）

1. **范围与完成定义。** 面向「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」，先签任务卡再动手：完成条件为双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…，禁止修改与 PWM 死区与互补输出的规格、实现、测试与验收证据（D19-deepen-005） 无关的文件、配置与依赖。记录 D19-deepen-005 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出的规格、实现、测试与验收证据（D19-deepen-005）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040… 的版本过滤；与模板改写与迁移指南：围绕「PWM 死区项目指标看板与趋势指南」补充 PWM 死区与互补输出… 无关的长日志先裁剪成带路径的索引。本页输入标识 metrics-dashboard-template，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 核对复位值与写后读回（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）。核验口径 D19-deepen-005：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）。步骤记录 D19-deepen-005：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）。通过标准（D19-deepen-005）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）。反例记录（D19-deepen-005）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）。边界记录（D19-deepen-005）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM… 未退化后再切换并保留回滚路径（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）。复查安排（D19-deepen-005）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）。

### 评测样例与评分表（D19-deepen-005）

```yaml
#  评测任务样例（D19-deepen-005）
eval_id: 
task: "模板改写与迁移指南：围绕「PWM 死区项目指标看板与趋势指南」补充 PWM 死区与互补输出 场景的失败证据、对比维度…"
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

| 评分维度 | 权重 | 评分依据 | 记录（D19-deepen-005） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-deepen-005 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-deepen-005 |

## 证据与判定表：深化：PWM 死区项目指标看板与趋势…（D19-deepen-005）

| 检查维度 | 「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-deepen-005） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-deepen-005） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-deepen-005） |
| 风险样例 | 是否覆盖死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D19-deepen-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-deepen-005 |

## 失败样例（D19-deepen-005）

1. **误区（D19-deepen-005）：** 在「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」中把「模板改写与迁移指南：围绕「PWM 死区项目指标看板与趋势指南」补充 PWM…」当口号，没有写成可执行验收标准（D19-deepen-005）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D19-deepen-005）：** 处理「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」时忽略死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D19-deepen-005）；**纠正：** 为 D19-deepen-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-deepen-005）：** 撰写「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D19-deepen-005）；**纠正：** 回到 D19-deepen-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D19-deepen-005）：** 推进「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-deepen-005）；**纠正：** 对 D19-deepen-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-deepen-005）：** 交付「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-deepen-005）；**纠正：** 为 D19-deepen-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D19-deepen-005）

- [ ] 已写明「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」的范围、禁止项与完成定义（D19-deepen-005）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- [ ] 已为死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）

## 相关页面（D19-deepen-005）

- 基础页：[r04-005-metrics-dashboard.md](r04-005-metrics-dashboard.md)
- 同模块关联：[r04-deepen-011-firmware-domain-eval-boundary.md](r04-deepen-011-firmware-domain-eval-boundary.md)
- 跨模块阅读 D02：[r04-001-task-brief-adc-sample.md](../d02-context-prompting/r04-001-task-brief-adc-sample.md)（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）

## 来源与核验日期（D19-deepen-005）

以下来源用于「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指…」口径核对（记录 D19-deepen-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-005）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-005）（补充：见「深化：PWM 死区项目指标看板与趋势指南——模板改写与迁移指南」）

---

**上一篇**：[专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录](./r04-deepen-004-failure-postmortem-measured-note.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[升级后再评测与回滚：电量计均衡实战——检查清单与验收门禁](./r04-deepen-006-upgrade-eval-rollback-checklist.md)
