---
title: "PWM 死区与互补输出 接口契约规格：R04 规格与验收"
description: "为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）编写 接口契约规格：引脚、寄存器、时序、错误码与 schema 契约；寄存器/引脚/时序逐条附官方手册章节与版本（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r04", "规格驱动开发", "新写", "pwm-deadtime"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# PWM 死区与互补输出 接口契约规格：R04 规格与验收

围绕「PWM 死区与互补输出 接口契约规格：R04 规格与验收」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM /…」。 本页记录 D03-new-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 场景事实卡：PWM 死区与互补输出 接口契约规格…（D03-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D03-new-006 |
| 主题焦点 | 为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）编写 接口契约规格：引脚、寄存器、时序、错误码与 schema 契约；寄存器/引脚… · 记录 D03-new-006 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D03-new-006 · 记录 D03-new-006 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D03-new-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-006 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D03-new-006） · 记录 D03-new-006 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D03-new-006）；核验日期：2026-12-16 · 记录 D03-new-006 |

## 10 条具体事实（D03-new-006）

- **事实 1：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- **事实 2：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- **事实 3：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- **事实 4：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- **事实 5：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- **事实 6：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- **事实 7：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- **事实 8：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3609/4095、Vref 3300 mV 换算约 2908 mV；PWM 周期 4609 tick、占空比 505‰ 对应比较值 2328（D03-new-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）

## 场景拆解与适用边界：PWM 死区与互补输出 接口契约规格…（D03-new-006）

把「PWM 死区与互补输出 接口契约规格：R04 规格与验收」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

团队复用时，把 pwm-deadtime-contract 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-new-006），避免同类问题在 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /… 上重复出现。

若本页 pwm-deadtime-contract 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D03-new-006 中写明旧结论、新结论与复查日期。

## 落地步骤要点（D03-new-006）

1. **范围与完成定义。** 把「PWM 死区与互补输出 接口契约规格：R04 规格与验收」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。 记录 D03-new-006 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出 的规格、实现、测试与验收证据（D03-new-006）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）。 本页输入标识 pwm-deadtime-contract，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「PWM 死区与互补输出 接口契约规格：R04 规格与验收」涉及的核心事实包括 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 与 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D03-new-006：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 执行「PWM 死区与互补输出 接口契约规格：R04 规格与验收」时先把 为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。 步骤记录 D03-new-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）。 通过标准（D03-new-006）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）。
6. **失败模式与纠偏。** 重点检查 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）。 反例记录（D03-new-006）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）。 边界记录（D03-new-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM… 未退化后再切换并保留回滚路径（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）。 复查安排（D03-new-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）。

### 规格模板：接口契约规格（D03-new-006）

```yaml
# R04 接口契约（D03-new-006）：PWM 死区与互补输出 接口契约规格：R04 规格与验收
spec_id: R04-D03-006
interface:
  chip: "STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM"
  pins: "PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100 nF–1 µF…"
  registers: "STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040…"
  manual_ref: "STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节"
  timing: "PWM 20 kHz（周期 50 µs），互补死区 200–500 ns，故障拉低后显示硬件封波，0%/100% 边界不翻转"
  error_contract:
    codes: [E_TIMEOUT, E_INVALID_ARG, E_BUSY, E_RANGE, E_HW_FAULT]
    retry: 3
acceptance:
  - id: AC-225
    given: "目标板与 SDK/手册版本已记录在 D03-new-006"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界"
  - id: AC-226
    given: "注入 死区过小造成直通、互补通道同时有效、故障未锁存反复重启…"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档…"]
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-006）

| 阶段 | 「PWM 死区与互补输出 接口契约规格：R04…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM），手册：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档… | 记录 D03-new-006 |
| Plan | 先核对 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-006 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-006 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-006 |
| Verify | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰…；人工复核 死区过小造成直通、互补通道同时有效… | 记录 D03-new-006 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100 nF–1 µF，FAULT/BKIN 故障输入上拉（D03-new-006） |
| 寄存器/地址/位域 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR（D03-new-006） |
| 时序约束 | PWM 20 kHz（周期 50 µs），互补死区 200–500 ns，故障拉低后显示硬件封波，0%/100% 边界不翻转（D03-new-006） |
| 手册依据与版本 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节（D03-new-006） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-006） |

## 验收判定表：PWM 死区与互补输出 接口契约规格…（D03-new-006）

| 检查维度 | 「PWM 死区与互补输出 接口契约规格：R04 规格与验收」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-006） |
| 风险样例 | 是否覆盖 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D03-new-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-006 |

## 反例与修正（D03-new-006）

1. **误区（D03-new-006）：** 在「PWM 死区与互补输出 接口契约规格：R04 规格与验收」中把「为 PWM 死区与互补输出（STM32G4 TIM1 互补 /…」当口号，没有写成可执行验收标准（D03-new-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D03-new-006）：** 处理「PWM 死区与互补输出 接口契约规格：R04 规格与验收」时忽略 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D03-new-006）；**纠正：** 为 D03-new-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-006）：** 撰写「PWM 死区与互补输出 接口契约规格：R04 规格与验收」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-new-006）；**纠正：** 回到 D03-new-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-new-006）：** 推进「PWM 死区与互补输出 接口契约规格：R04 规格与验收」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-006）；**纠正：** 对 D03-new-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-006）：** 交付「PWM 死区与互补输出 接口契约规格：R04 规格与验收」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-006）；**纠正：** 为 D03-new-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D03-new-006）

- [ ] 已写明「PWM 死区与互补输出 接口契约规格：R04 规格与验收」的范围、禁止项与完成定义（D03-new-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- [ ] 已为 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）

## 延伸页面（D03-new-006）

- R04 配套深化页：[r04-deepen-006-pwm-deadtime-contract-review-counter.md](r04-deepen-006-pwm-deadtime-contract-review-counter.md)
- R04 原位补强原页：[r01-006-given-when-then.md](r01-006-given-when-then.md)
- 同模块关联：[r04-018-battery-charge-adr.md](r04-018-battery-charge-adr.md)（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）

## 来源与核验日期（D03-new-006）

以下来源用于「PWM 死区与互补输出 接口契约规格：R04 规格与验收」口径核对（记录 D03-new-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-006）（补充：见「PWM 死区与互补输出 接口契约规格：R04 规格与验收」）
