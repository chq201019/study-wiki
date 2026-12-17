---
title: "R04 专题：批处理与离线队列（PWM 死区）"
description: "非交互任务批量排队并限制并发与失败重试；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d12", "round/r04", "成本与配额管理", "新写", "pwm-deadtime"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# R04 专题：批处理与离线队列（PWM 死区）

围绕「R04 专题：批处理与离线队列（PWM 死区）」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「非交互任务批量排队并限制并发与失败重试；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 /…」。 本页记录 D12-new-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：R04 专题：批处理与离线队列…（D12-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D12-new-004 |
| 主题焦点 | 非交互任务批量排队并限制并发与失败重试；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据 · 记录 D12-new-004 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D12-new-004 · 记录 D12-new-004 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D12-new-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D12-new-004 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D12-new-004） · 记录 D12-new-004 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D12-new-004）；核验日期：2026-12-16 · 记录 D12-new-004 |

## 数据与来源事实（D12-new-004）

- **事实 1：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- **事实 2：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- **事实 3：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- **事实 4：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- **事实 5：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- **事实 7：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- **事实 8：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2523/4095、Vref 3300 mV 换算约 2033 mV；PWM 周期 3523 tick、占空比 220‰ 对应比较值 775（D12-new-004）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）

## 场景拆解与适用边界：R04 专题：批处理与离线队列…（D12-new-004）

面对「R04 专题：批处理与离线队列（PWM 死区）」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「非交互任务批量排队并限制并发与失败重试；结合 PWM 死区与互补输出（STM32G4…」展开。

记录 D12-new-004 的成本与权限边界：评审工时、回归测试时间与代理上下文 token 预算（D12-new-004）；只开放完成任务必需的目录与网络端点，敏感日志先脱敏，超出预算先缩小范围而不是无限重试。

对 batch-offline 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D12-new-004）。

## 方法要点（8 条）（D12-new-004）

1. **范围与完成定义。** 处理「R04 专题：批处理与离线队列（PWM 死区）」时先把完成定义落成可执行条件：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；改动范围限定在 PWM 死区与互补输出 的规格、实现、测试与验收证据（D12-new-004），不顺手重构无关模块。 记录 D12-new-004 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出 的规格、实现、测试与验收证据（D12-new-004）。
2. **输入证据与上下文。** 为「R04 专题：批处理与离线队列（PWM 死区）」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 batch-offline，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 核对复位值与写后读回（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）。 核验口径 D12-new-004：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 执行「R04 专题：批处理与离线队列（PWM 死区）」时先把 非交互任务批量排队并限制并发与失败重试；结合 PWM 死区与互补输出（STM32G4… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。 步骤记录 D12-new-004：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「R04 专题：批处理与离线队列（PWM 死区）」的通过标准不是“能跑”，而是 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D12-new-004）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）。
6. **失败模式与纠偏。** 重点检查 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）。 反例记录（D12-new-004）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）。 边界记录（D12-new-004）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM… 未退化后再切换并保留回滚路径（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）。 复查安排（D12-new-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）。

### 预算计算与门禁（D12-new-004）

```python
# R04 Token/成本预算（D12-new-004）
INPUT_PRICE_PER_M = 0.30   # 示例单价（美元/百万输入 token），按实际模型价目替换
OUTPUT_PRICE_PER_M = 1.20  # 示例单价（美元/百万输出 token）
input_tokens = 3423
output_tokens = 923
cache_hit_ratio = 0.35
cost = input_tokens / 1e6 * INPUT_PRICE_PER_M * (1 - cache_hit_ratio * 0.9) + output_tokens / 1e6 * OUTPUT_PRICE_PER_M
print("est_cost_usd=", round(cost, 6))
# 门禁：超过任务审批预算先压缩上下文或换小模型；验证命令 idf.py set-target esp32s3 && idf.py build
```

| 成本项 | 估算公式 | 本页参考值（D12-new-004） | 超限动作 |
| --- | --- | --- | --- |
| 输入 token | 系统规则 + 任务书 + 证据片段 | 3423 token | 裁剪证据窗口 |
| 输出 token | diff + 测试摘要 | 923 token | 要求结构化短输出 |
| 缓存收益 | 命中率×折扣 | 35%（示例） | 稳定前缀放前面 |
| 人工工时 | 评审与返工 | 按任务记录 | 超限停止重试并复盘 |

## 风险与证据矩阵：R04 专题：批处理与离线队列…（D12-new-004）

| 检查维度 | 「R04 专题：批处理与离线队列（PWM 死区）」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D12-new-004） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D12-new-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D12-new-004） |
| 风险样例 | 是否覆盖 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D12-new-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D12-new-004 |

## 易错点对照（D12-new-004）

1. **误区（D12-new-004）：** 在「R04 专题：批处理与离线队列（PWM 死区）」中把「非交互任务批量排队并限制并发与失败重试；结合 PWM 死区与互补输出…」当口号，没有写成可执行验收标准（D12-new-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D12-new-004）：** 处理「R04 专题：批处理与离线队列（PWM 死区）」时忽略 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D12-new-004）；**纠正：** 为 D12-new-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D12-new-004）：** 撰写「R04 专题：批处理与离线队列（PWM 死区）」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D12-new-004）；**纠正：** 回到 D12-new-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D12-new-004）：** 推进「R04 专题：批处理与离线队列（PWM 死区）」时放任范围扩张、密钥进入上下文或无关文件被改写（D12-new-004）；**纠正：** 对 D12-new-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D12-new-004）：** 交付「R04 专题：批处理与离线队列（PWM 死区）」时只记录成功结果，不保存失败尝试、耗时与成本口径（D12-new-004）；**纠正：** 为 D12-new-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D12-new-004）

- [ ] 已写明「R04 专题：批处理与离线队列（PWM 死区）」的范围、禁止项与完成定义（D12-new-004）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- [ ] 已为 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）

## 关联阅读（D12-new-004）

- R04 配套深化页：[r04-deepen-004-batch-offline-measured-note.md](r04-deepen-004-batch-offline-measured-note.md)
- 同模块关联：[r04-009-anomaly-alert.md](r04-009-anomaly-alert.md)
- 跨模块阅读 D15：[r04-001-firmware-brief.md](../d15-embedded-hardware/r04-001-firmware-brief.md)（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）

## 来源与核验日期（D12-new-004）

以下来源用于「R04 专题：批处理与离线队列（PWM 死区）」口径核对（记录 D12-new-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-004）（补充：见「R04 专题：批处理与离线队列（PWM 死区）」）
