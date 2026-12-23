---
title: "从需求到证据：PWM 死区验收标准与追踪矩阵"
description: "为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）编写验收标准与追踪矩阵：Given-When-Then、需求编号与证据映射；寄存器/引脚/时序逐条附官方手册章节与版本（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "pwm-deadtime"]
category: AI 辅助开发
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

# 从需求到证据：PWM 死区验收标准与追踪矩阵

本页处理「从需求到证据：PWM 死区验收标准与追踪矩阵」中的具体环节——「为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM /…」，所有建议都落到命令、表格、代码块或检查项上。本页记录 D03-new-009：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 本页事实锚点：从需求到证据：PWM 死区…（D03-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D03-new-009 |
| 主题焦点 | 为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）编写验收标准与追踪矩阵：Given-When-Then、需求编号与证据映射；寄存器/引脚… · 记录 D03-new-009 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D03-new-009 · 记录 D03-new-009 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D03-new-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-009 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D03-new-009） · 记录 D03-new-009 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D03-new-009）；核验日期：2026-12-16 · 记录 D03-new-009 |

## 可核验事实清单（D03-new-009）

- **事实 1：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- **事实 2：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- **事实 3：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- **事实 4：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- **事实 5：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- **事实 6：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- **事实 7：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- **事实 8：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3900/4095、Vref 3300 mV 换算约 3142 mV；PWM 周期 4900 tick、占空比 796‰ 对应比较值 3900（D03-new-009）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）

## 场景拆解与适用边界：从需求到证据：PWM 死区…（D03-new-009）

面对「从需求到证据：PWM 死区验收标准与追踪矩阵」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM…」展开。

记录 D03-new-009 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D03-new-009）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

对 pwm-deadtime-acceptance 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D03-new-009）。

## 核心操作要点（D03-new-009）

1. **范围与完成定义。** 处理「从需求到证据：PWM 死区验收标准与追踪矩阵」时先把完成定义落成可执行条件：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；改动范围限定在 PWM 死区与互补输出的规格、实现、测试与验收证据（D03-new-009），不顺手重构无关模块。记录 D03-new-009 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出的规格、实现、测试与验收证据（D03-new-009）。
2. **输入证据与上下文。** 整理「从需求到证据：PWM 死区验收标准与追踪矩阵」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…，按需层只给与 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 pwm-deadtime-acceptance，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 核对复位值与写后读回（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）。核验口径 D03-new-009：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 落地「从需求到证据：PWM 死区验收标准与追踪矩阵」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D03-new-009：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…：保留规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…，口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）。通过标准（D03-new-009）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）。
6. **失败模式与纠偏。** 重点检查死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）。反例记录（D03-new-009）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）。边界记录（D03-new-009）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）。复查安排（D03-new-009）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）。

### 规格模板：验收标准与追踪矩阵（D03-new-009）

```gherkin
Feature: 从需求到证据：PWM 死区 验收标准与追踪矩阵（D03-new-009）
  Scenario: 正常路径（AC-01）
    Given STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM 已按 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 PWM 死区与互补输出 场景
    Then 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界
    And 保存命令输出、退出码与证据文件到记录 D03-new-009 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID REQ-009 与测试 ID 在追踪矩阵中双向可查
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-009）

| 阶段 | 「从需求到证据：PWM 死区验收标准与追踪矩阵」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM），手册：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档… | 记录 D03-new-009 |
| Plan | 先核对 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-009 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-009 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-009 |
| Verify | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰…；人工复核死区过小造成直通、互补通道同时有效… | 记录 D03-new-009 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100 nF–1 µF，FAULT/BKIN 故障输入上拉（D03-new-009） |
| 寄存器/地址/位域 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR（D03-new-009） |
| 时序约束 | PWM 20 kHz（周期 50 µs），互补死区 200–500 ns，故障拉低后显示硬件封波，0%/100% 边界不翻转（D03-new-009） |
| 手册依据与版本 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节（D03-new-009） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-009） |

## 判定矩阵与证据：从需求到证据：PWM 死区…（D03-new-009）

| 检查维度 | 「从需求到证据：PWM 死区验收标准与追踪矩阵」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-009） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-009） |
| 风险样例 | 是否覆盖死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D03-new-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-009 |

## 常见误区（D03-new-009）

1. **误区（D03-new-009）：** 在「从需求到证据：PWM 死区验收标准与追踪矩阵」中把「为 PWM 死区与互补输出（STM32G4 TIM1 互补 /…」当口号，没有写成可执行验收标准（D03-new-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D03-new-009）：** 处理「从需求到证据：PWM 死区验收标准与追踪矩阵」时忽略死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D03-new-009）；**纠正：** 为 D03-new-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-009）：** 撰写「从需求到证据：PWM 死区验收标准与追踪矩阵」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-new-009）；**纠正：** 回到 D03-new-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-new-009）：** 推进「从需求到证据：PWM 死区验收标准与追踪矩阵」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-009）；**纠正：** 对 D03-new-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-009）：** 交付「从需求到证据：PWM 死区验收标准与追踪矩阵」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-009）；**纠正：** 为 D03-new-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D03-new-009）

- [ ] 已写明「从需求到证据：PWM 死区验收标准与追踪矩阵」的范围、禁止项与完成定义（D03-new-009）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- [ ] 已为死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）

## 关联页面（D03-new-009）

- 配套深化页：[r04-deepen-009-pwm-deadtime-acceptance-trace-matrix.md](r04-deepen-009-pwm-deadtime-acceptance-trace-matrix.md)
- 同模块关联：[r04-002-adc-sample-prd.md](r04-002-adc-sample-prd.md)（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）

## 来源与核验日期（D03-new-009）

以下来源用于「从需求到证据：PWM 死区验收标准与追踪矩阵」口径核对（记录 D03-new-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-009）（补充：见「从需求到证据：PWM 死区验收标准与追踪矩阵」）

---

**上一篇**：[PWM 死区与互补输出 ADR 架构决策记录撰写指南](./r04-008-pwm-deadtime-adr.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PWM 死区项目测试计划与红绿记录字段与判定表](./r04-010-pwm-deadtime-testplan.md)
