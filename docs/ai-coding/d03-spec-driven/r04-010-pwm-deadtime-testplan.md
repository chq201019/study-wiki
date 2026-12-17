---
title: "PWM 死区项目 测试计划与红绿记录 字段与判定表"
description: "为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）编写 测试计划与红绿记录：测试层级、故障注入、夹具与回归门禁；寄存器/引脚/时序逐条附官方手册章节与版本（第2层 R04，核验日期 2026-12-16）。"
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

# PWM 死区项目 测试计划与红绿记录 字段与判定表

「PWM 死区项目 测试计划与红绿记录 字段与判定表」不假设读者已记住手册细节，因此把对象 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040… 的关键寄存器/命令、来源版本与失败样例都写在本页。 本页记录 D03-new-010：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 场景事实卡：PWM 死区项目 测试计划与红绿记录…（D03-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D03-new-010 |
| 主题焦点 | 为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）编写 测试计划与红绿记录：测试层级、故障注入、夹具与回归门禁；寄存器/引脚… · 记录 D03-new-010 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D03-new-010 · 记录 D03-new-010 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D03-new-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-010 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D03-new-010） · 记录 D03-new-010 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D03-new-010）；核验日期：2026-12-16 · 记录 D03-new-010 |

## 10 条具体事实（D03-new-010）

- **事实 1：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- **事实 2：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- **事实 3：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- **事实 4：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- **事实 5：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- **事实 6：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- **事实 7：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- **事实 8：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3997/4095、Vref 3300 mV 换算约 3221 mV；PWM 周期 4997 tick、占空比 893‰ 对应比较值 4462（D03-new-010）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）

## 场景拆解与适用边界：PWM 死区项目 测试计划与红绿记录…（D03-new-010）

用「PWM 死区项目 测试计划与红绿记录 字段与判定表」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

团队复用时，把 pwm-deadtime-testplan 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-new-010），避免同类问题在 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /… 上重复出现。

记录 D03-new-010 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 pwm-deadtime-testplan。

## 落地步骤要点（D03-new-010）

1. **范围与完成定义。** 面向「PWM 死区项目 测试计划与红绿记录 字段与判定表」，先签任务卡再动手：完成条件为 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…，禁止修改与 PWM 死区与互补输出 的规格、实现、测试与验收证据（D03-new-010） 无关的文件、配置与依赖。 记录 D03-new-010 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出 的规格、实现、测试与验收证据（D03-new-010）。
2. **输入证据与上下文。** 为「PWM 死区项目 测试计划与红绿记录 字段与判定表」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 pwm-deadtime-testplan，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 核对复位值与写后读回（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）。 核验口径 D03-new-010：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）。 步骤记录 D03-new-010：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…：保留 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…，口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）。 通过标准（D03-new-010）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）。
6. **失败模式与纠偏。** 重点检查 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）。 反例记录（D03-new-010）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）。 边界记录（D03-new-010）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）。
8. **归档复查与迁移。** 交付后写清「PWM 死区项目 测试计划与红绿记录 字段与判定表」的适用边界、为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D03-new-010）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）。

### 规格模板：测试计划与红绿记录（D03-new-010）

```yaml
# R04 测试计划与红绿记录（D03-new-010）
test_plan_id: R04-TP-010
target: "PWM 死区与互补输出 / STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM"
levels:
  - name: unit_host_model
    cmd: "python3 -m pytest -q"
    red: "首版断言失败，保存 rc=1 与失败尾行"
    green: "最小修复后全部通过，保存 rc=0"
  - name: integration
    cmd: "idf.py set-target esp32s3 && idf.py build"
    evidence: "双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界"
fault_injection:
  - scenario: "死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足"
    expected: "返回约定错误码，不静默继续运行"
regression_gate:
  required: [exit_code_0, evidence_archived, no_secret_in_log]
  source_check: "STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040…（2026-12-16）"
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-010）

| 阶段 | 「PWM 死区项目 测试计划与红绿记录 字段与判定表」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM），手册：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档… | 记录 D03-new-010 |
| Plan | 先核对 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-010 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-010 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-010 |
| Verify | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰…；人工复核 死区过小造成直通、互补通道同时有效… | 记录 D03-new-010 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100 nF–1 µF，FAULT/BKIN 故障输入上拉（D03-new-010） |
| 寄存器/地址/位域 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR（D03-new-010） |
| 时序约束 | PWM 20 kHz（周期 50 µs），互补死区 200–500 ns，故障拉低后显示硬件封波，0%/100% 边界不翻转（D03-new-010） |
| 手册依据与版本 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节（D03-new-010） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-010） |

## 验收判定表：PWM 死区项目 测试计划与红绿记录…（D03-new-010）

| 检查维度 | 「PWM 死区项目 测试计划与红绿记录 字段与判定表」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-010） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-010） |
| 风险样例 | 是否覆盖 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D03-new-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-010 |

## 失败样例（D03-new-010）

1. **误区（D03-new-010）：** 在「PWM 死区项目 测试计划与红绿记录 字段与判定表」中把「为 PWM 死区与互补输出（STM32G4 TIM1 互补 /…」当口号，没有写成可执行验收标准（D03-new-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D03-new-010）：** 处理「PWM 死区项目 测试计划与红绿记录 字段与判定表」时忽略 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D03-new-010）；**纠正：** 为 D03-new-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-010）：** 撰写「PWM 死区项目 测试计划与红绿记录 字段与判定表」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-new-010）；**纠正：** 回到 D03-new-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-new-010）：** 推进「PWM 死区项目 测试计划与红绿记录 字段与判定表」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-010）；**纠正：** 对 D03-new-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-010）：** 交付「PWM 死区项目 测试计划与红绿记录 字段与判定表」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-010）；**纠正：** 为 D03-new-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D03-new-010）

- [ ] 已写明「PWM 死区项目 测试计划与红绿记录 字段与判定表」的范围、禁止项与完成定义（D03-new-010）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已为 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）

## 延伸页面（D03-new-010）

- R04 配套深化页：[r04-deepen-010-pwm-deadtime-testplan-api-compat.md](r04-deepen-010-pwm-deadtime-testplan-api-compat.md)
- 同模块关联：[r04-005-adc-sample-testplan.md](r04-005-adc-sample-testplan.md)（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）

## 来源与核验日期（D03-new-010）

以下来源用于「PWM 死区项目 测试计划与红绿记录 字段与判定表」口径核对（记录 D03-new-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-010）（补充：见「PWM 死区项目 测试计划与红绿记录 字段与判定表」）
