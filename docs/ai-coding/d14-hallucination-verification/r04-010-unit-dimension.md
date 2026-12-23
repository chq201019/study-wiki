---
title: "PWM 死区项目单位、量纲与数值错误检查指南"
description: "检查 ms/µs、kHz/MHz、位宽与十六进制边界；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d14", "幻觉与事实核验", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# PWM 死区项目单位、量纲与数值错误检查指南

面对「PWM 死区项目单位、量纲与数值错误检查指南」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「检查 ms/µs、kHz/MHz、位宽与十六进制边界；结合 PWM 死区与互补输出（STM32G4…」展开。本页记录 D14-new-010：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 本页信息卡：PWM 死区项目单位、量纲与数值错误…（D14-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D14-new-010 |
| 主题焦点 | 检查 ms/µs、kHz/MHz、位宽与十六进制边界；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据 · 记录 D14-new-010 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D14-new-010 · 记录 D14-new-010 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D14-new-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D14-new-010 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D14-new-010） · 记录 D14-new-010 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D14-new-010）；核验日期：2026-12-16 · 记录 D14-new-010 |

## 可核验事实清单（10 项）（D14-new-010）

- **事实 1：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- **事实 2：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- **事实 3：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- **事实 4：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- **事实 5：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- **事实 7：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- **事实 8：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1027/4095、Vref 3300 mV 换算约 827 mV；PWM 周期 2123 tick、占空比 417‰ 对应比较值 885（D14-new-010）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）

## 场景拆解与适用边界：PWM 死区项目单位、量纲与数值错误…（D14-new-010）

把「PWM 死区项目单位、量纲与数值错误检查指南」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

团队复用时，把 unit-dimension 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D14-new-010），避免同类问题在 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /… 上重复出现。

对 unit-dimension 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D14-new-010）。

## 关键结论与口径（D14-new-010）

1. **范围与完成定义。** 面向「PWM 死区项目单位、量纲与数值错误检查指南」，先签任务卡再动手：完成条件为双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…，禁止修改与 PWM 死区与互补输出的规格、实现、测试与验收证据（D14-new-010） 无关的文件、配置与依赖。记录 D14-new-010 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出的规格、实现、测试与验收证据（D14-new-010）。
2. **输入证据与上下文。** 整理「PWM 死区项目单位、量纲与数值错误检查指南」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…，按需层只给与 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 unit-dimension，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 核对复位值与写后读回（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）。核验口径 D14-new-010：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）。步骤记录 D14-new-010：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…：保留规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…，口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）。通过标准（D14-new-010）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）。反例记录（D14-new-010）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「PWM 死区项目单位、量纲与数值错误检查指南」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D14-new-010）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）。
8. **归档复查与迁移。** 交付后写清「PWM 死区项目单位、量纲与数值错误检查指南」的适用边界、检查 ms/µs、kHz/MHz、位宽与十六进制边界；结合 PWM 死区与互补输出… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D14-new-010）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）。

### 事实核验记录与验证阶梯（D14-new-010）

```yaml
#  事实核验记录（D14-new-010）
claim: "检查 ms/µs、kHz/MHz、位宽与十六进制边界；结合 PWM 死区与互补输出（STM32G4 TIM1…"
sources:
  - name: "STM32G4 参考手册 RM0440"
    verified_at: "2026-12-16"
    version_section: "STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040…"
checks:
  - level: L1_compile
    action: "本地编译/静态检查"
    evidence: "退出码与告警摘要"
  - level: L2_test
    command: "idf.py set-target esp32s3 && idf.py build"
    expected: "双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…"
  - level: L3_host_model
    action: "主机模型/协议模拟验证"
    note: "未上板不得写成上板通过"
  - level: L4_board
    action: "目标板波形/寄存器读回"
    note: "高风险寄存器与电气项必须人工签字"
human_review: "待上板/待手册核对项单独列出"
```

| 核验阶梯 | 适用事实 | 证据 | 结论（D14-new-010） |
| --- | --- | --- | --- |
| L1 编译 | API/类型/签名 | 编译器退出码 | 记录 D14-new-010 |
| L2 测试 | 行为与边界 | 测试计数与日志 | 通过/驳回 |
| L3 主机模型 | 协议/状态机 | 可复现实验记录 | 不等于上板 |
| L4 上板 | 时序/电气/寄存器 | 波形与读回 | 需人工签字 |

## 检查维度对照：PWM 死区项目单位、量纲与数值错误…（D14-new-010）

| 检查维度 | 「PWM 死区项目单位、量纲与数值错误检查指南」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D14-new-010） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D14-new-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D14-new-010） |
| 风险样例 | 是否覆盖死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D14-new-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D14-new-010 |

## 失败样例（D14-new-010）

1. **误区（D14-new-010）：** 在「PWM 死区项目单位、量纲与数值错误检查指南」中把「检查 ms/µs、kHz/MHz、位宽与十六进制边界；结合 PWM…」当口号，没有写成可执行验收标准（D14-new-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D14-new-010）：** 处理「PWM 死区项目单位、量纲与数值错误检查指南」时忽略死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D14-new-010）；**纠正：** 为 D14-new-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D14-new-010）：** 撰写「PWM 死区项目单位、量纲与数值错误检查指南」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D14-new-010）；**纠正：** 回到 D14-new-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D14-new-010）：** 推进「PWM 死区项目单位、量纲与数值错误检查指南」时放任范围扩张、密钥进入上下文或无关文件被改写（D14-new-010）；**纠正：** 对 D14-new-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D14-new-010）：** 交付「PWM 死区项目单位、量纲与数值错误检查指南」时只记录成功结果，不保存失败尝试、耗时与成本口径（D14-new-010）；**纠正：** 为 D14-new-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D14-new-010）

- [ ] 已写明「PWM 死区项目单位、量纲与数值错误检查指南」的范围、禁止项与完成定义（D14-new-010）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- [ ] 已为死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）

## 深化与延伸（D14-new-010）

- 配套深化页：[r04-deepen-010-unit-dimension-handoff.md](r04-deepen-010-unit-dimension-handoff.md)
- 同模块关联：[r04-005-validation-ladder.md](r04-005-validation-ladder.md)
- 跨模块阅读 D17：[r04-001-adc-scale.md](../d17-case-studies/r04-001-adc-scale.md)（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）

## 来源与核验日期（D14-new-010）

以下来源用于「PWM 死区项目单位、量纲与数值错误检查指南」口径核对（记录 D14-new-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-010）（补充：见「PWM 死区项目单位、量纲与数值错误检查指南」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-010）

---

**上一篇**：[专题：版本漂移与旧资料识别（DAC 波形）](./r04-009-version-drift.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[价格与许可事实核验：电量计均衡实战](./r04-011-price-license-check.md)
