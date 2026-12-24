---
title: "token 预算测算——面向PWM 死区与互补输出的可验收写法"
description: "按输入输出与工具返回估算 token 并预留重试余量；以 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）为场景，给出任务书五件套、模板、反例与验收口径（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# token 预算测算——面向PWM 死区与互补输出的可验收写法

本页从工程落地角度拆解「token 预算测算——面向PWM 死区与互补输出的可验收写法」，把「按输入输出与工具返回估算 token 并预留重试余量；以 PWM 死区与互补输出（STM32G4…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…。本页记录 D02-new-012：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：token 预算测算——面向PWM…（D02-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D02-new-012 |
| 主题焦点 | 按输入输出与工具返回估算 token 并预留重试余量；以 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）为场景，给出任务书五件套、模板… · 记录 D02-new-012 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D02-new-012 · 记录 D02-new-012 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D02-new-012 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-012 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D02-new-012） · 记录 D02-new-012 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D02-new-012）；核验日期：2026-12-16 · 记录 D02-new-012 |

## 数据与来源事实（D02-new-012）

- **事实 1：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- **事实 2：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- **事实 3：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- **事实 4：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- **事实 5：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- **事实 6：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- **事实 7：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- **事实 8：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3182/4095、Vref 3300 mV 换算约 2564 mV；PWM 周期 4182 tick、占空比 879‰ 对应比较值 3676（D02-new-012）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）

## 场景拆解与适用边界：token 预算测算——面向PWM…（D02-new-012）

把「token 预算测算——面向PWM 死区与互补输出的可验收写法」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

从风险控制看，死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足必须前置检查；同时要防止规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）。

页面 D02-new-012 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 3182/4095、Vref 3300 mV → 2564 mV；周期 4182 tick、占空比 879‰ → 比较值 3676；3382 mA 经 42 mΩ 检流 → 1420 mV；输入 1482 token、输出 682 token 按 0.30/1.20 美元每百万 token 估算 \$0.001263。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）。

## 方法要点（8 条）（D02-new-012）

1. **范围与完成定义。** 在「token 预算测算——面向PWM 死区与互补输出的可验收写法」开始前固定范围：对象是 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，验收以「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」为唯一完成定义，超出部分记录到后续清单。记录 D02-new-012 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出的规格、实现、测试与验收证据（D02-new-012）。
2. **输入证据与上下文。** 整理「token 预算测算——面向PWM 死区与互补输出的可验收写法」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…，按需层只给与 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 token-budget-pwm-deadtime，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；寄存器/配置项按 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）。核验口径 D02-new-012：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 执行「token 预算测算——面向PWM 死区与互补输出的可验收写法」时先把按输入输出与工具返回估算 token 并预留重试余量；以 PWM 死区与互补输出… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D02-new-012：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「token 预算测算——面向PWM 死区与互补输出的可验收写法」的验收把双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…。通过标准（D02-new-012）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）。反例记录（D02-new-012）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D02-new-012） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）。边界记录（D02-new-012）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）。复查安排（D02-new-012）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）。

### 任务书五件套与预算测算：PWM 死区（D02-new-012）

```markdown
#  任务书模板（D02-new-012）：token 预算测算——面向PWM 死区与互补输出的可验收写法
## 1. 目标（单句可验收）
- 场景：按输入输出与工具返回估算 token 并预留重试余量；以 PWM 死区与互补输出（STM32G4 TIM1 互补 /…
- 对象：STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM / PWM 死区与互补输出；仅允许修改驱动、测试与文档目录
## 2. 环境与事实来源
- 引脚与电气：PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100 nF–1 µF，FAULT/BKIN 故障输入上拉
- 寄存器/外设：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…
- 手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节（2026-12-16 核对）
## 3. 约束与禁止项
- 时序：PWM 20 kHz（周期 50 µs），互补死区 200–500 ns，故障拉低后显示硬件封波，0%/100% 边界不翻转
- 禁止编造寄存器/API、禁止跳过测试、禁止密钥与未脱敏日志进入上下文
## 4. 验收标准（可执行）
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与日志
- 证据：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

### 上下文预算与反例对照（D02-new-012）

| 预算项 | 估算方式 | D02-new-012 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规范与禁止项按需加载 | 322 token |
| 任务书 | 五件套 + 验收命令 | 332 token |
| 证据片段 | 只放 20–40 行错误窗口或手册章节 | 894 token |
| 输出预算 | diff + 测试摘要 | 430 token |
| 重试余量 | 预留 20% 防返工 | 20% |

| 维度 | 坏提示/反例 | 修复后的好提示 | 本页落点 |
| --- | --- | --- | --- |
| 目标 | “把 token 预算测算——面向PWM… 改好” | 单一目标 + 允许目录 + 禁止项 + 验收命令 | D02-new-012 |
| 事实 | 粘贴整份旧手册或聊天截图 | 给 STM32G4 参考手册 RM0440 章节/版本：STM32G4 TIM1_CCMR/CCER/CCR… | D02-new-012 |
| 输出 | 只给自然语言描述 | 要求 unified diff 与可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验证 | “应该没问题” | 断言：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存… | 失败日志原样保留 |

## 风险与证据矩阵：token 预算测算——面向PWM…（D02-new-012）

| 检查维度 | 「token 预算测算——面向PWM 死区与互补输出的可验…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-new-012） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-new-012） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-new-012） |
| 风险样例 | 是否覆盖死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D02-new-012 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-new-012 |

## 反例与修正（D02-new-012）

1. **误区（D02-new-012）：** 在「token 预算测算——面向PWM 死区与互补输出的可验收写法」中把「按输入输出与工具返回估算 token 并预留重试余量；以 PWM…」当口号，没有写成可执行验收标准（D02-new-012）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D02-new-012）：** 处理「token 预算测算——面向PWM 死区与互补输出的可验收写法」时忽略死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D02-new-012）；**纠正：** 为 D02-new-012 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-new-012）：** 撰写「token 预算测算——面向PWM 死区与互补输出的可验收写法」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D02-new-012）；**纠正：** 回到 D02-new-012 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D02-new-012）：** 推进「token 预算测算——面向PWM 死区与互补输出的可验收写法」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-new-012）；**纠正：** 对 D02-new-012 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-new-012）：** 交付「token 预算测算——面向PWM 死区与互补输出的可验收写法」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-new-012）；**纠正：** 为 D02-new-012 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D02-new-012）

- [ ] 已写明「token 预算测算——面向PWM 死区与互补输出的可验收写法」的范围、禁止项与完成定义（D02-new-012）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- [ ] 已为死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）

## 关联阅读（D02-new-012）

- 配套深化页：[r04-deepen-012-token-budget-pwm-deadtime-version-recheck.md](r04-deepen-012-token-budget-pwm-deadtime-version-recheck.md)
- 同模块关联：[r04-018-few-shot-buck-power.md](r04-018-few-shot-buck-power.md)（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- 跨模块阅读 D05：[r04-001-adc-noise-repro.md](../d05-ai-debugging/r04-001-adc-noise-repro.md)（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）

## 来源与核验日期（D02-new-012）

以下来源用于「token 预算测算——面向PWM 死区与互补输出的可验收写…」口径核对（记录 D02-new-012），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-012）（补充：见「token 预算测算——面向PWM 死区与互补输出的可验收写法」）

---

**上一篇**：[ADC 采样与校准项目如何做token 预算测算](./r04-011-token-budget-adc-sample.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Buck/LDO 电源树与纹波场景的token 预算测算核对表](./r04-013-token-budget-buck-power.md)
