---
title: "深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异"
description: "双模型复核差异：围绕「PRD 规格包模板：PWM 死区驱动规格包」补规格变更、证据链、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r04-007-pwm-deadtime-prd.md"
manual_ref: "STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异

围绕「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「双模型复核差异：围绕「PRD 规格包模板：PWM 死区驱动规格包」补规格变更、证据链、追踪矩阵与反例」。本页记录 D03-deepen-007：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：深化：PRD 规格包模板：PWM…（D03-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D03-deepen-007 |
| 主题焦点 | 双模型复核差异：围绕「PRD 规格包模板：PWM 死区驱动规格包」补规格变更、证据链、追踪矩阵与反例 · 记录 D03-deepen-007 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D03-deepen-007 · 记录 D03-deepen-007 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D03-deepen-007 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-007 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D03-deepen-007） · 记录 D03-deepen-007 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D03-deepen-007…；核验日期：2026-12-16 · 记录 D03-deepen-007 |

## 数据与来源事实（D03-deepen-007）

- **事实 1：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- **事实 2：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- **事实 3：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- **事实 4：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- **事实 5：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- **事实 6：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- **事实 7：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- **事实 8：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3719/4095、Vref 3300 mV 换算约 2996 mV；PWM 周期 4719 tick、占空比 615‰ 对应比较值 2902（D03-deepen-007）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）

## 场景拆解与适用边界：深化：PRD 规格包模板：PWM…（D03-deepen-007）

面对「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「双模型复核差异：围绕「PRD 规格包模板：PWM 死区驱动规格包」补规格变更、证据链…」展开。

若要把本页 pwm-deadtime-prd-dual-review 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（D03-deepen-007）。

场景补充（pwm-deadtime-prd-dual-review）：对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /…，当前核验版本与日期是 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-007） 记录（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）。

## 方法要点（8 条）（D03-deepen-007）

1. **范围与完成定义。** 「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」的第一项约束是写清目标与禁止项：只围绕双模型复核差异：围绕「PRD 规格包模板：PWM 死区驱动规格包」补规格变更、证据链… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D03-deepen-007 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出的规格、实现、测试与验收证据（D03-deepen-007）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）。本页输入标识 pwm-deadtime-prd-dual-review，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D03-deepen-007：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 落地「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D03-deepen-007：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…：保留规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…，口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）。通过标准（D03-deepen-007）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）。反例记录（D03-deepen-007）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）。边界记录（D03-deepen-007）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）。复查安排（D03-deepen-007）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）。

### 规格模板：PRD 规格包（D03-deepen-007）

```markdown
# PRD 规格包（D03-deepen-007）：深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异
## 背景与目标
- 目标：PWM 死区与互补输出 在 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM 上可重复验证
- 非目标：不修改与「双模型复核差异：围绕「PRD 规格包模板：PWM…」无关的模块
## 需求与事实
- 引脚/电气：PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100 nF–1…
- 寄存器/外设：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3…
- 手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…
- 时序：PWM 20 kHz（周期 50 µs），互补死区 200–500 ns，故障拉低后显示硬件封波…
## 约束、风险与范围
- 只改允许目录；风险清单：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足
- 数据与权限：不外发固件与密钥，不可逆操作人工确认
## 验收与交付
- 主验证命令 `idf.py set-target esp32s3 && idf.py build`；证据：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰…
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-007）

| 阶段 | 「深化：PRD 规格包模板：PWM 死区驱动规格包——…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM），手册：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档… | 记录 D03-deepen-007 |
| Plan | 先核对 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-007 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-007 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-007 |
| Verify | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰…；人工复核死区过小造成直通、互补通道同时有效… | 记录 D03-deepen-007 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100 nF–1 µF，FAULT/BKIN 故障输入上拉（D03-deepen-007） |
| 寄存器/地址/位域 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR（D03-deepen-007） |
| 时序约束 | PWM 20 kHz（周期 50 µs），互补死区 200–500 ns，故障拉低后显示硬件封波，0%/100% 边界不翻转（D03-deepen-007） |
| 手册依据与版本 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节（D03-deepen-007） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-007） |

## 风险与证据矩阵：深化：PRD 规格包模板：PWM…（D03-deepen-007）

| 检查维度 | 「深化：PRD 规格包模板：PWM 死区驱动规格包——双模…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-007） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-007） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-007） |
| 风险样例 | 是否覆盖死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D03-deepen-007 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-007 |

## 常见误区（D03-deepen-007）

1. **误区（D03-deepen-007）：** 在「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差…」中把「双模型复核差异：围绕「PRD 规格包模板：PWM 死区驱动规格包」补规格变更…」当口号，没有写成可执行验收标准（D03-deepen-007）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D03-deepen-007）：** 处理「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差…」时忽略死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D03-deepen-007）；**纠正：** 为 D03-deepen-007 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-007）：** 撰写「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-deepen-007）；**纠正：** 回到 D03-deepen-007 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-deepen-007）：** 推进「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-007）；**纠正：** 对 D03-deepen-007 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-007）：** 交付「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-007）；**纠正：** 为 D03-deepen-007 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D03-deepen-007）

- [ ] 已写明「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」的范围、禁止项与完成定义（D03-deepen-007）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- [ ] 已为死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）

## 关联阅读（D03-deepen-007）

- 基础页：[r04-007-pwm-deadtime-prd.md](r04-007-pwm-deadtime-prd.md)
- 同模块关联：[r04-deepen-005-adc-sample-testplan-timing-budget.md](r04-deepen-005-adc-sample-testplan-timing-budget.md)（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）

## 来源与核验日期（D03-deepen-007）

以下来源用于「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复…」口径核对（记录 D03-deepen-007），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-007）（补充：见「深化：PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异」）

---

**上一篇**：[PWM 死区与互补输出接口契约规格：规格与验收——规格评审反例](./r04-deepen-006-pwm-deadtime-contract-review-counter.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订](./r04-deepen-008-pwm-deadtime-adr-rollback-spec.md)
