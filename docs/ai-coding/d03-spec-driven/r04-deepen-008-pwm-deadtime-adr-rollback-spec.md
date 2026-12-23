---
title: "深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订"
description: "失败回退规格修订：围绕「PWM 死区与互补输出 ADR 架构决策记录撰写指南」补规格变更、证据链、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r04-008-pwm-deadtime-adr.md"
manual_ref: "STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订

围绕「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「失败回退规格修订：围绕「PWM 死区与互补输出 ADR 架构决策记录撰写指南」补规格变更、证据链…」。本页记录 D03-deepen-008：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 本页事实锚点：深化：PWM 死区与互补输出 ADR…（D03-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D03-deepen-008 |
| 主题焦点 | 失败回退规格修订：围绕「PWM 死区与互补输出 ADR 架构决策记录撰写指南」补规格变更、证据链、追踪矩阵与反例 · 记录 D03-deepen-008 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D03-deepen-008 · 记录 D03-deepen-008 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D03-deepen-008 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-008 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D03-deepen-008） · 记录 D03-deepen-008 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D03-deepen-008…；核验日期：2026-12-16 · 记录 D03-deepen-008 |

## 可核验事实清单（D03-deepen-008）

- **事实 1：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- **事实 2：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- **事实 4：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- **事实 5：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- **事实 6：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- **事实 7：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- **事实 8：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3816/4095、Vref 3300 mV 换算约 3075 mV；PWM 周期 4816 tick、占空比 712‰ 对应比较值 3429（D03-deepen-008）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）

## 场景拆解与适用边界：深化：PWM 死区与互补输出 ADR…（D03-deepen-008）

「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」不假设读者已记住手册细节，因此把对象 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

从风险控制看，死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足必须前置检查；同时要防止规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）。

场景补充（pwm-deadtime-adr-rollback-spec）：对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /…，当前核验版本与日期是 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-008） 记录（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）。

## 核心操作要点（D03-deepen-008）

1. **范围与完成定义。** 把「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D03-deepen-008 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出的规格、实现、测试与验收证据（D03-deepen-008）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与失败回退规格修订：围绕「PWM 死区与互补输出 ADR 架构决策记录撰写指南」补规格变更… 直接相关的行号窗口。本页输入标识 pwm-deadtime-adr-rollback-spec，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」涉及的核心事实包括 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 与 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D03-deepen-008：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与失败回退规格修订：围绕「PWM 死区与互补输出 ADR 架构决策记录撰写指南」补规格变更… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D03-deepen-008：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」的通过标准不是“能跑”，而是双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D03-deepen-008）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）。反例记录（D03-deepen-008）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）。边界记录（D03-deepen-008）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）。
8. **归档复查与迁移。** 交付后写清「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」的适用边界、失败回退规格修订：围绕「PWM 死区与互补输出 ADR 架构决策记录撰写指南」补规格变更… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D03-deepen-008）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）。

### 规格模板：ADR 架构决策记录（D03-deepen-008）

```markdown
# ADR-008：深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订（D03-deepen-008）
- 状态：失败回退规格修订
- 背景：PWM 死区与互补输出 需要在 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM 上落地并形成可复核证据
- 决策：采用厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯阻塞轮询 / 未核验的第三方库 / 跳过上板验证
- 关键事实：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM…；时序 PWM 20 kHz（周期 50 µs），互补死区 200–500 ns，故障拉低后显示硬件封波，0%…
- 后果与风险：需补上板证据；若 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 出现则回滚到基线提交
- 回滚方式：保留基线分支与黄金输出，状态异常时恢复上一稳定版本
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-008）

| 阶段 | 「深化：PWM 死区与互补输出 ADR…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM），手册：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档… | 记录 D03-deepen-008 |
| Plan | 先核对 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-008 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-008 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-008 |
| Verify | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰…；人工复核死区过小造成直通、互补通道同时有效… | 记录 D03-deepen-008 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100 nF–1 µF，FAULT/BKIN 故障输入上拉（D03-deepen-008） |
| 寄存器/地址/位域 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR（D03-deepen-008） |
| 时序约束 | PWM 20 kHz（周期 50 µs），互补死区 200–500 ns，故障拉低后显示硬件封波，0%/100% 边界不翻转（D03-deepen-008） |
| 手册依据与版本 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节（D03-deepen-008） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-008） |

## 判定矩阵与证据：深化：PWM 死区与互补输出 ADR…（D03-deepen-008）

| 检查维度 | 「深化：PWM 死区与互补输出 ADR…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-008） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-008） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-008） |
| 风险样例 | 是否覆盖死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D03-deepen-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-008 |

## 反例与修正（D03-deepen-008）

1. **误区（D03-deepen-008）：** 在「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失…」中把「失败回退规格修订：围绕「PWM 死区与互补输出 ADR…」当口号，没有写成可执行验收标准（D03-deepen-008）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D03-deepen-008）：** 处理「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失…」时忽略死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D03-deepen-008）；**纠正：** 为 D03-deepen-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-008）：** 撰写「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-deepen-008）；**纠正：** 回到 D03-deepen-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-deepen-008）：** 推进「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-008）；**纠正：** 对 D03-deepen-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-008）：** 交付「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-008）；**纠正：** 为 D03-deepen-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D03-deepen-008）

- [ ] 已写明「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修…」的范围、禁止项与完成定义（D03-deepen-008）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- [ ] 已为死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）

## 关联页面（D03-deepen-008）

- 基础页：[r04-008-pwm-deadtime-adr.md](r04-008-pwm-deadtime-adr.md)
- 同模块关联：[r04-deepen-009-pwm-deadtime-acceptance-trace-matrix.md](r04-deepen-009-pwm-deadtime-acceptance-trace-matrix.md)（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）

## 来源与核验日期（D03-deepen-008）

以下来源用于「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南—…」口径核对（记录 D03-deepen-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-008）（补充：见「深化：PWM 死区与互补输出 ADR 架构决策记录撰写指南——失败回退规格修订」）

---

**上一篇**：[PRD 规格包模板：PWM 死区驱动规格包——双模型复核差异](./r04-deepen-007-pwm-deadtime-prd-dual-review.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从需求到证据：PWM 死区验收标准与追踪矩阵——追踪矩阵补全](./r04-deepen-009-pwm-deadtime-acceptance-trace-matrix.md)
