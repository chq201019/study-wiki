---
title: "PWM 死区与互补输出 ADR 架构决策记录撰写指南"
description: "为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）编写 ADR 架构决策记录：方案决策、替代方案、后果与回滚；寄存器/引脚/时序逐条附官方手册章节与版本（核验日期 2026-12-16）。"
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

# PWM 死区与互补输出 ADR 架构决策记录撰写指南

把「PWM 死区与互补输出 ADR 架构决策记录撰写指南」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。本页记录 D03-new-008：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 场景事实卡：PWM 死区与互补输出 ADR…（D03-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D03-new-008 |
| 主题焦点 | 为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）编写 ADR 架构决策记录：方案决策、替代方案、后果与回滚；寄存器/引脚… · 记录 D03-new-008 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D03-new-008 · 记录 D03-new-008 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D03-new-008 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-008 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D03-new-008） · 记录 D03-new-008 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D03-new-008）；核验日期：2026-12-16 · 记录 D03-new-008 |

## 10 条具体事实（D03-new-008）

- **事实 1：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- **事实 2：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- **事实 3：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- **事实 4：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- **事实 5：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- **事实 7：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- **事实 8：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3803/4095、Vref 3300 mV 换算约 3064 mV；PWM 周期 4803 tick、占空比 699‰ 对应比较值 3357（D03-new-008）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）

## 场景拆解与适用边界：PWM 死区与互补输出 ADR…（D03-new-008）

「PWM 死区与互补输出 ADR 架构决策记录撰写指南」不假设读者已记住手册细节，因此把对象 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

团队复用时，把 pwm-deadtime-adr 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-new-008），避免同类问题在 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /… 上重复出现。

场景补充（pwm-deadtime-adr）：对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /…，当前核验版本与日期是 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-new-008） 记录（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）。

## 落地步骤要点（D03-new-008）

1. **范围与完成定义。** 把「PWM 死区与互补输出 ADR 架构决策记录撰写指南」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D03-new-008 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出的规格、实现、测试与验收证据（D03-new-008）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040… 的版本过滤；与为 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM… 无关的长日志先裁剪成带路径的索引。本页输入标识 pwm-deadtime-adr，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「PWM 死区与互补输出 ADR 架构决策记录撰写指南」涉及的核心事实包括 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 与 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D03-new-008：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）。步骤记录 D03-new-008：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）。通过标准（D03-new-008）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足做一次故障注入，确认失败可复现且修复真实生效（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）。反例记录（D03-new-008）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「PWM 死区与互补输出 ADR 架构决策记录撰写指南」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D03-new-008）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）。复查安排（D03-new-008）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）。

### 规格模板：ADR 架构决策记录（D03-new-008）

```markdown
# ADR-008：PWM 死区与互补输出 ADR 架构决策记录撰写指南（D03-new-008）
- 状态：提议 / 待评审
- 背景：PWM 死区与互补输出 需要在 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM 上落地并形成可复核证据
- 决策：采用厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯阻塞轮询 / 未核验的第三方库 / 跳过上板验证
- 关键事实：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM…；时序 PWM 20 kHz（周期 50 µs），互补死区 200–500 ns，故障拉低后显示硬件封波，0%…
- 后果与风险：需补上板证据；若 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 出现则回滚到基线提交
- 回滚方式：保留基线分支与黄金输出，状态异常时恢复上一稳定版本
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-008）

| 阶段 | 「PWM 死区与互补输出 ADR 架构决策记录撰写指南」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM），手册：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档… | 记录 D03-new-008 |
| Plan | 先核对 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-008 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-008 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-008 |
| Verify | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰…；人工复核死区过小造成直通、互补通道同时有效… | 记录 D03-new-008 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100 nF–1 µF，FAULT/BKIN 故障输入上拉（D03-new-008） |
| 寄存器/地址/位域 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR（D03-new-008） |
| 时序约束 | PWM 20 kHz（周期 50 µs），互补死区 200–500 ns，故障拉低后显示硬件封波，0%/100% 边界不翻转（D03-new-008） |
| 手册依据与版本 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节（D03-new-008） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-008） |

## 验收判定表：PWM 死区与互补输出 ADR…（D03-new-008）

| 检查维度 | 「PWM 死区与互补输出 ADR 架构决策记录撰写指南」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-008） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-008） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-008） |
| 风险样例 | 是否覆盖死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D03-new-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-008 |

## 误区与纠正（D03-new-008）

1. **误区（D03-new-008）：** 在「PWM 死区与互补输出 ADR 架构决策记录撰写指南」中把「为 PWM 死区与互补输出（STM32G4 TIM1 互补 /…」当口号，没有写成可执行验收标准（D03-new-008）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D03-new-008）：** 处理「PWM 死区与互补输出 ADR 架构决策记录撰写指南」时忽略死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D03-new-008）；**纠正：** 为 D03-new-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-008）：** 撰写「PWM 死区与互补输出 ADR 架构决策记录撰写指南」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-new-008）；**纠正：** 回到 D03-new-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-new-008）：** 推进「PWM 死区与互补输出 ADR 架构决策记录撰写指南」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-008）；**纠正：** 对 D03-new-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-008）：** 交付「PWM 死区与互补输出 ADR 架构决策记录撰写指南」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-008）；**纠正：** 为 D03-new-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D03-new-008）

- [ ] 已写明「PWM 死区与互补输出 ADR 架构决策记录撰写指南」的范围、禁止项与完成定义（D03-new-008）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- [ ] 已为死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）

## 延伸页面（D03-new-008）

- 配套深化页：[r04-deepen-008-pwm-deadtime-adr-rollback-spec.md](r04-deepen-008-pwm-deadtime-adr-rollback-spec.md)
- 同模块关联：[r04-024-motor-encoder-acceptance.md](r04-024-motor-encoder-acceptance.md)（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）

## 来源与核验日期（D03-new-008）

以下来源用于「PWM 死区与互补输出 ADR 架构决策记录撰写指南」口径核对（记录 D03-new-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-008）（补充：见「PWM 死区与互补输出 ADR 架构决策记录撰写指南」）

---

**上一篇**：[PRD 规格包模板：PWM 死区驱动规格包](./r04-007-pwm-deadtime-prd.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从需求到证据：PWM 死区验收标准与追踪矩阵](./r04-009-pwm-deadtime-acceptance.md)
