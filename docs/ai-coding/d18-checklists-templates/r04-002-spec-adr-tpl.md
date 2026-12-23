---
title: "PWM 死区与互补输出场景下的规格与 ADR 模板库"
description: "PRD、接口契约、ADR、验收标准与变更申请模板；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "pwm-deadtime"]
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

# PWM 死区与互补输出场景下的规格与 ADR 模板库

「PWM 死区与互补输出场景下的规格与 ADR 模板库」面向需要交付结果的读者：读完应能说清对象 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…、关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20… 与如何证明结果正确。本页记录 D18-new-002：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 事实速查表：PWM 死区与互补输出场景下的规格与…（D18-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D18-new-002 |
| 主题焦点 | PRD、接口契约、ADR、验收标准与变更申请模板；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据 · 记录 D18-new-002 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D18-new-002 · 记录 D18-new-002 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D18-new-002 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D18-new-002 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D18-new-002） · 记录 D18-new-002 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D18-new-002）；核验日期：2026-12-16 · 记录 D18-new-002 |

## 本页事实清单（D18-new-002）

- **事实 1：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- **事实 2：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- **事实 3：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- **事实 4：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- **事实 5：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- **事实 7：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- **事实 8：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 191/4095、Vref 3300 mV 换算约 153 mV；PWM 周期 1383 tick、占空比 473‰ 对应比较值 654（D18-new-002）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）

## 场景拆解与适用边界：PWM 死区与互补输出场景下的规格与…（D18-new-002）

本页处理「PWM 死区与互补输出场景下的规格与 ADR 模板库」中的具体环节——「PRD、接口契约、ADR、验收标准与变更申请模板；结合 PWM 死区与互补输出…」，所有建议都落到命令、表格、代码块或检查项上。

团队复用时，把 spec-adr-tpl 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D18-new-002），避免同类问题在 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /… 上重复出现。

若本页 spec-adr-tpl 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D18-new-002 中写明旧结论、新结论与复查日期。

## 实践要点速览（D18-new-002）

1. **范围与完成定义。** 处理「PWM 死区与互补输出场景下的规格与 ADR 模板库」时先把完成定义落成可执行条件：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；改动范围限定在 PWM 死区与互补输出的规格、实现、测试与验收证据（D18-new-002），不顺手重构无关模块。记录 D18-new-002 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出的规格、实现、测试与验收证据（D18-new-002）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040… 的版本过滤；与 PRD、接口契约、ADR、验收标准与变更申请模板；结合 PWM 死区与互补输出… 无关的长日志先裁剪成带路径的索引。本页输入标识 spec-adr-tpl，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 核对复位值与写后读回（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）。核验口径 D18-new-002：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）。步骤记录 D18-new-002：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「PWM 死区与互补输出场景下的规格与 ADR 模板库」的验收把双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…。通过标准（D18-new-002）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）。反例记录（D18-new-002）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「PWM 死区与互补输出场景下的规格与 ADR 模板库」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D18-new-002）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）。
8. **归档复查与迁移。** 交付后写清「PWM 死区与互补输出场景下的规格与 ADR 模板库」的适用边界、PRD、接口契约、ADR、验收标准与变更申请模板；结合 PWM 死区与互补输出… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D18-new-002）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）。

### 模板与检查清单（D18-new-002）

```markdown
#  清单模板（D18-new-002）
- [ ] 范围与禁止项已写清：PRD、接口契约、ADR、验收标准与变更申请模板；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 /…
- [ ] 对象版本已记录：STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM…
- [ ] 引脚/寄存器/时序已对照来源：PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs）…
- [ ] 主验证命令可运行：`idf.py set-target esp32s3 && idf.py build`
- [ ] 失败注入覆盖：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足
- [ ] 证据归档：命令输出 + diff + 日志/波形 + 来源日期
- [ ] 权限最小化与数据脱敏已确认
- [ ] 验收结论：通过 / 需复核 / 驳回（附负责人与日期）
```

| 模板字段 | 必填/可选 | 填写口径 | 证据位置（D18-new-002） |
| --- | --- | --- | --- |
| 目标与边界 | 必填 | 单一目标+禁止项 | 任务卡（D18-new-002） |
| 环境与版本 | 必填 | OS/工具/芯片/手册版本 | 页内事实表 |
| 验收命令 | 必填 | 可复跑且附退出码 | 命令日志 |
| 风险与回滚 | 必填 | 失败注入+回滚提交 | 记录 D18-new-002 |

## 证据与判定表：PWM 死区与互补输出场景下的规格与…（D18-new-002）

| 检查维度 | 「PWM 死区与互补输出场景下的规格与 ADR 模板库」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D18-new-002） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D18-new-002） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D18-new-002） |
| 风险样例 | 是否覆盖死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D18-new-002 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D18-new-002 |

## 反模式提醒（D18-new-002）

1. **误区（D18-new-002）：** 在「PWM 死区与互补输出场景下的规格与 ADR 模板库」中把「PRD、接口契约、ADR、验收标准与变更申请模板；结合 PWM…」当口号，没有写成可执行验收标准（D18-new-002）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D18-new-002）：** 处理「PWM 死区与互补输出场景下的规格与 ADR 模板库」时忽略死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D18-new-002）；**纠正：** 为 D18-new-002 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D18-new-002）：** 撰写「PWM 死区与互补输出场景下的规格与 ADR 模板库」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D18-new-002）；**纠正：** 回到 D18-new-002 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D18-new-002）：** 推进「PWM 死区与互补输出场景下的规格与 ADR 模板库」时放任范围扩张、密钥进入上下文或无关文件被改写（D18-new-002）；**纠正：** 对 D18-new-002 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D18-new-002）：** 交付「PWM 死区与互补输出场景下的规格与 ADR 模板库」时只记录成功结果，不保存失败尝试、耗时与成本口径（D18-new-002）；**纠正：** 为 D18-new-002 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D18-new-002）

- [ ] 已写明「PWM 死区与互补输出场景下的规格与 ADR 模板库」的范围、禁止项与完成定义（D18-new-002）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- [ ] 已为死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）

## 相关页面（D18-new-002）

- 配套深化页：[r04-deepen-002-spec-adr-tpl-cross-tool.md](r04-deepen-002-spec-adr-tpl-cross-tool.md)
- 同模块关联：[r04-009-rules-hooks-tpl.md](r04-009-rules-hooks-tpl.md)
- 跨模块阅读 D01：[r04-001-tool-01-capability.md](../d01-overview-tools/r04-001-tool-01-capability.md)（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）

## 来源与核验日期（D18-new-002）

以下来源用于「PWM 死区与互补输出场景下的规格与 ADR 模板库」口径核对（记录 D18-new-002），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-002）（补充：见「PWM 死区与互补输出场景下的规格与 ADR 模板库」）

---

**上一篇**：[任务书模板与字段裁剪：DAC 波形实战](./r04-001-task-brief-tpl.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[代码与安全审查清单——面向电量计均衡的操作与验收](./r04-003-review-checklists.md)
