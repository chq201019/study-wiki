---
title: "深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例"
description: "规格评审反例：围绕「PWM 死区与互补输出 接口契约规格：R04 规格与验收」补规格变更、证据链、追踪矩阵与反例（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r04", "规格驱动开发", "深化", "pwm-deadtime"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d03-spec-driven/r04-006-pwm-deadtime-contract.md"
manual_ref: "STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例

「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」的讨论对象是 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。 本页记录 D03-deepen-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 场景事实卡：深化：PWM 死区与互补输出…（D03-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D03-deepen-006 |
| 主题焦点 | 规格评审反例：围绕「PWM 死区与互补输出 接口契约规格：R04 规格与验收」补规格变更、证据链、追踪矩阵与反例 · 记录 D03-deepen-006 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D03-deepen-006 · 记录 D03-deepen-006 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D03-deepen-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-006 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D03-deepen-006） · 记录 D03-deepen-006 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D03-deepen-006…；核验日期：2026-12-16 · 记录 D03-deepen-006 |

## 10 条具体事实（D03-deepen-006）

- **事实 1：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- **事实 2：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- **事实 3：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- **事实 4：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- **事实 5：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- **事实 6：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- **事实 7：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- **事实 8：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3622/4095、Vref 3300 mV 换算约 2918 mV；PWM 周期 4622 tick、占空比 518‰ 对应比较值 2394（D03-deepen-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）

## 场景拆解与适用边界：深化：PWM 死区与互补输出…（D03-deepen-006）

围绕「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「规格评审反例：围绕「PWM 死区与互补输出 接口契约规格：R04 规格与验收」补规格变更…」。

记录 D03-deepen-006 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-006）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

场景补充（pwm-deadtime-contract-review-counter）：对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /…，当前核验版本与日期是 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-006） 记录（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）。

## 落地步骤要点（D03-deepen-006）

1. **范围与完成定义。** 在「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」开始前固定范围：对象是 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，验收以「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」为唯一完成定义，超出部分记录到后续清单。 记录 D03-deepen-006 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出 的规格、实现、测试与验收证据（D03-deepen-006）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040… 的版本过滤；与 规格评审反例：围绕「PWM 死区与互补输出 接口契约规格：R04 规格与验收」补规格变更… 无关的长日志先裁剪成带路径的索引。 本页输入标识 pwm-deadtime-contract-review-counter，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」涉及的核心事实包括 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 与 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D03-deepen-006：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）。 步骤记录 D03-deepen-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」的通过标准不是“能跑”，而是 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D03-deepen-006）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 做一次故障注入，确认失败可复现且修复真实生效（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）。 反例记录（D03-deepen-006）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-006） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）。 边界记录（D03-deepen-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）。
8. **归档复查与迁移。** 交付后写清「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」的适用边界、规格评审反例：围绕「PWM 死区与互补输出 接口契约规格：R04 规格与验收」补规格变更… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D03-deepen-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）。

### 规格模板：接口契约规格（D03-deepen-006）

```yaml
# R04 接口契约（D03-deepen-006）：深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例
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
  - id: AC-250
    given: "目标板与 SDK/手册版本已记录在 D03-deepen-006"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界"
  - id: AC-251
    given: "注入 死区过小造成直通、互补通道同时有效、故障未锁存反复重启…"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档…"]
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-006）

| 阶段 | 「深化：PWM 死区与互补输出 接口契约规格：R04…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM），手册：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档… | 记录 D03-deepen-006 |
| Plan | 先核对 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-006 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-006 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-006 |
| Verify | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰…；人工复核 死区过小造成直通、互补通道同时有效… | 记录 D03-deepen-006 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100 nF–1 µF，FAULT/BKIN 故障输入上拉（D03-deepen-006） |
| 寄存器/地址/位域 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR（D03-deepen-006） |
| 时序约束 | PWM 20 kHz（周期 50 µs），互补死区 200–500 ns，故障拉低后显示硬件封波，0%/100% 边界不翻转（D03-deepen-006） |
| 手册依据与版本 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节（D03-deepen-006） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-006） |

## 验收判定表：深化：PWM 死区与互补输出…（D03-deepen-006）

| 检查维度 | 「深化：PWM 死区与互补输出 接口契约规格：R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-006） |
| 风险样例 | 是否覆盖 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D03-deepen-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-006 |

## 反模式提醒（D03-deepen-006）

1. **误区（D03-deepen-006）：** 在「深化：PWM 死区与互补输出 接口契约规格：R04…」中把「规格评审反例：围绕「PWM 死区与互补输出 接口契约规格：R04…」当口号，没有写成可执行验收标准（D03-deepen-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D03-deepen-006）：** 处理「深化：PWM 死区与互补输出 接口契约规格：R04…」时忽略 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D03-deepen-006）；**纠正：** 为 D03-deepen-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-006）：** 撰写「深化：PWM 死区与互补输出 接口契约规格：R04…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-deepen-006）；**纠正：** 回到 D03-deepen-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-deepen-006）：** 推进「深化：PWM 死区与互补输出 接口契约规格：R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-006）；**纠正：** 对 D03-deepen-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-006）：** 交付「深化：PWM 死区与互补输出 接口契约规格：R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-006）；**纠正：** 为 D03-deepen-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D03-deepen-006）

- [ ] 已写明「深化：PWM 死区与互补输出 接口契约规格：R04…」的范围、禁止项与完成定义（D03-deepen-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- [ ] 已为 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）

## 延伸页面（D03-deepen-006）

- R04 基础页：[r04-006-pwm-deadtime-contract.md](r04-006-pwm-deadtime-contract.md)
- 同模块关联：[r04-deepen-002-adc-sample-prd-evidence-audit.md](r04-deepen-002-adc-sample-prd-evidence-audit.md)（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）

## 来源与核验日期（D03-deepen-006）

以下来源用于「深化：PWM 死区与互补输出 接口契约规格：R04…」口径核对（记录 D03-deepen-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-006）（补充：见「深化：PWM 死区与互补输出 接口契约规格：R04 规格与验收——规格评审反例」）
