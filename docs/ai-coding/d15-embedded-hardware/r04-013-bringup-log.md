---
title: "板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收"
description: "按电源、时钟、复位、调试口、ADC/PWM 顺序记录证据；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d15", "嵌入式与硬件开发场景", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收

用「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。本页记录 D15-new-013：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 场景事实卡：板级 Bring-up 日志与检查表…（D15-new-013）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D15-new-013 |
| 主题焦点 | 按电源、时钟、复位、调试口、ADC/PWM 顺序记录证据；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板… · 记录 D15-new-013 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D15-new-013 · 记录 D15-new-013 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D15-new-013 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D15-new-013 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D15-new-013） · 记录 D15-new-013 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D15-new-013）；核验日期：2026-12-16 · 记录 D15-new-013 |

## 10 条具体事实（D15-new-013）

- **事实 1：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- **事实 2：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- **事实 3：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- **事实 4：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- **事实 5：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- **事实 7：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- **事实 8：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2327/4095、Vref 3300 mV 换算约 1875 mV；PWM 周期 3423 tick、占空比 115‰ 对应比较值 394（D15-new-013）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）

## 场景拆解与适用边界：板级 Bring-up 日志与检查表…（D15-new-013）

把「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）。对 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /… 而言，特别要检查死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）。

对 bringup-log 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D15-new-013）。

## 落地步骤要点（D15-new-013）

1. **范围与完成定义。** 面向「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」，先签任务卡再动手：完成条件为双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…，禁止修改与 PWM 死区与互补输出的规格、实现、测试与验收证据（D15-new-013） 无关的文件、配置与依赖。记录 D15-new-013 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出的规格、实现、测试与验收证据（D15-new-013）。
2. **输入证据与上下文。** 为「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 bringup-log，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。核验口径 D15-new-013：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）。步骤记录 D15-new-013：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）。通过标准（D15-new-013）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）。
6. **失败模式与纠偏。** 「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」的风险清单至少包含死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。反例记录（D15-new-013）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D15-new-013）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）。复查安排（D15-new-013）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）。

### 数据手册协作任务书与硬件核对（D15-new-013）

```markdown
#  嵌入式任务书（D15-new-013）
- 芯片/封装/版本：STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（实际型号、封装与板卡 revision 在任务卡中填写具体值）
- 一手来源：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节
- 引脚与复用：PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100 nF–1 µF，FAULT/BKIN…
- 寄存器/地址/位域：STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…
- 时序/电气约束：PWM 20 kHz（周期 50 µs），互补死区 200–500 ns，故障拉低后显示硬件封波，0%/100% 边界不翻转
- 任务：按电源、时钟、复位、调试口、ADC/PWM 顺序记录证据；结合 PWM 死区与互补输出（STM32G4 TIM1 互补…
- 验收证据：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界
- 禁止：未标注手册版本的寄存器地址、凭记忆编造 API、跳过上板证据
- 核验命令：idf.py set-target esp32s3 && idf.py build
```

| 核对项 | 官方依据（章节/版本/日期） | 证据形式 | 状态（D15-new-013） |
| --- | --- | --- | --- |
| 引脚/复用 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档… | 原理图+寄存器读回 | 记录 D15-new-013 |
| 寄存器/位域 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM… | 手册章节+头文件对照 | 待上板核对 |
| 时序/电气 | PWM 20 kHz（周期 50 µs），互补死区 200–500 ns，故障拉低后显示硬件封波… | 示波器/逻辑分析仪 | 主机模型与上板分开标注 |
| 风险与边界 | 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例与故障注入 | 记录 D15-new-013 |

## 验收判定表：板级 Bring-up 日志与检查表…（D15-new-013）

| 检查维度 | 「板级 Bring-up 日志与检查表——面向PWM…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D15-new-013） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D15-new-013） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D15-new-013） |
| 风险样例 | 是否覆盖死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D15-new-013 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D15-new-013 |

## 易错点对照（D15-new-013）

1. **误区（D15-new-013）：** 在「板级 Bring-up 日志与检查表——面向PWM…」中把「按电源、时钟、复位、调试口、ADC/PWM 顺序记录证据；结合 PWM…」当口号，没有写成可执行验收标准（D15-new-013）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D15-new-013）：** 处理「板级 Bring-up 日志与检查表——面向PWM…」时忽略死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D15-new-013）；**纠正：** 为 D15-new-013 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D15-new-013）：** 撰写「板级 Bring-up 日志与检查表——面向PWM…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D15-new-013）；**纠正：** 回到 D15-new-013 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D15-new-013）：** 推进「板级 Bring-up 日志与检查表——面向PWM…」时放任范围扩张、密钥进入上下文或无关文件被改写（D15-new-013）；**纠正：** 对 D15-new-013 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D15-new-013）：** 交付「板级 Bring-up 日志与检查表——面向PWM…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D15-new-013）；**纠正：** 为 D15-new-013 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D15-new-013）

- [ ] 已写明「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」的范围、禁止项与完成定义（D15-new-013）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- [ ] 已为死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）

## 延伸页面（D15-new-013）

- 同模块关联：[r04-008-battery-bms.md](r04-008-battery-bms.md)（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- 跨模块阅读 D18：[r04-001-task-brief-tpl.md](../d18-checklists-templates/r04-001-task-brief-tpl.md)（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）

## 来源与核验日期（D15-new-013）

以下来源用于「板级 Bring-up 日志与检查表——面向PWM…」口径核对（记录 D15-new-013），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-013）（补充：见「板级 Bring-up 日志与检查表——面向PWM 死区的操作与验收」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-013）

---

**上一篇**：[DAC 波形与滤波输出场景下的量产测试、烧录与错料防护](./r04-012-production-test.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[固件编写任务书与边界：电机编码器实战——失败案例与反例复盘](./r04-deepen-001-firmware-brief-failure.md)
