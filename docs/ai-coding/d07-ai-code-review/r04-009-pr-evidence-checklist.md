---
title: "R04 专题：PR 审查证据附件清单（PWM 死区）"
description: "要求附命令输出、测试计数、波形/日志与风险回滚说明；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r04", "AI 辅助代码审查", "新写", "pwm-deadtime"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SPDX 许可证列表 · https://spdx.org/licenses/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# R04 专题：PR 审查证据附件清单（PWM 死区）

围绕「R04 专题：PR 审查证据附件清单（PWM 死区）」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「要求附命令输出、测试计数、波形/日志与风险回滚说明；结合 PWM 死区与互补输出（STM32G4…」。 本页记录 D07-new-009：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 本页信息卡：R04 专题：PR 审查证据附件清单…（D07-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D07-new-009 |
| 主题焦点 | 要求附命令输出、测试计数、波形/日志与风险回滚说明；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据 · 记录 D07-new-009 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D07-new-009 · 记录 D07-new-009 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D07-new-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D07-new-009 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D07-new-009） · 记录 D07-new-009 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D07-new-009）；核验日期：2026-12-16 · 记录 D07-new-009 |

## 可核验事实清单（10 项）（D07-new-009）

- **事实 1：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- **事实 2：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- **事实 4：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- **事实 5：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- **事实 6：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- **事实 7：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- **事实 8：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3840/4095、Vref 3300 mV 换算约 3094 mV；PWM 周期 4936 tick、占空比 827‰ 对应比较值 4082（D07-new-009）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）

## 场景拆解与适用边界：R04 专题：PR 审查证据附件清单…（D07-new-009）

把「R04 专题：PR 审查证据附件清单（PWM 死区）」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

本页 pr-evidence-checklist 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及 要求附命令输出、测试计数、波形/日志与风险回滚说明；结合 PWM 死区与互补输出… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D07-new-009）。

页面 D07-new-009 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 3840/4095、Vref 3300 mV → 3094 mV；周期 4936 tick、占空比 827‰ → 比较值 4082；3336 mA 经 46 mΩ 检流 → 1534 mV；输入 1036 token、输出 936 token 按 0.30/1.20 美元每百万 token 估算 $0.001434。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）。

## 关键结论与口径（D07-new-009）

1. **范围与完成定义。** 面向「R04 专题：PR 审查证据附件清单（PWM 死区）」，先签任务卡再动手：完成条件为 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…，禁止修改与 PWM 死区与互补输出 的规格、实现、测试与验收证据（D07-new-009） 无关的文件、配置与依赖。 记录 D07-new-009 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出 的规格、实现、测试与验收证据（D07-new-009）。
2. **输入证据与上下文。** 整理「R04 专题：PR 审查证据附件清单（PWM 死区）」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…，按需层只给与 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据 全部排除。 本页输入标识 pr-evidence-checklist，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「R04 专题：PR 审查证据附件清单（PWM 死区）」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。 核验口径 D07-new-009：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 落地「R04 专题：PR 审查证据附件清单（PWM 死区）」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。 步骤记录 D07-new-009：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「R04 专题：PR 审查证据附件清单（PWM 死区）」的验收把 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…。 通过标准（D07-new-009）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）。
6. **失败模式与纠偏。** 最常见失误是把 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 当成小问题跳过，结果在 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）。 反例记录（D07-new-009）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）。 边界记录（D07-new-009）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM… 未退化后再切换并保留回滚路径（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）。 复查安排（D07-new-009）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）。

### 审查证据与严重度判定（D07-new-009）

```diff
# R04 审查关注样例（D07-new-009）
-  return status;  # 反例：忽略错误码、单位与边界
+  if (status != 0) { log_err(status, "D07-new-009"); return status; }
+  if (!buf || len > MAX_LEN) return E_INVALID_ARG;
+  /* 证据：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…；审查员：@firmware-owner */
```

| 严重度 | 判定条件 | 处置 | 证据（D07-new-009） |
| --- | --- | --- | --- |
| 阻断 | 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 修复并补回归用例 | 命令输出+diff |
| 重要 | 边界/错误码/单位不一致 | 复核并记录结论 | 记录 D07-new-009 |
| 建议 | 可读性与命名 | 不阻断合并 | 评审意见 |
| 误报 | 无法复现或无证据 | 标注理由关闭 | 记录 D07-new-009 |

## 检查维度对照：R04 专题：PR 审查证据附件清单…（D07-new-009）

| 检查维度 | 「R04 专题：PR 审查证据附件清单（PWM 死区）」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D07-new-009） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D07-new-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D07-new-009） |
| 风险样例 | 是否覆盖 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D07-new-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D07-new-009 |

## 反例与修正（D07-new-009）

1. **误区（D07-new-009）：** 在「R04 专题：PR 审查证据附件清单（PWM 死区）」中把「要求附命令输出、测试计数、波形/日志与风险回滚说明；结合 PWM…」当口号，没有写成可执行验收标准（D07-new-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D07-new-009）：** 处理「R04 专题：PR 审查证据附件清单（PWM 死区）」时忽略 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D07-new-009）；**纠正：** 为 D07-new-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D07-new-009）：** 撰写「R04 专题：PR 审查证据附件清单（PWM 死区）」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D07-new-009）；**纠正：** 回到 D07-new-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D07-new-009）：** 推进「R04 专题：PR 审查证据附件清单（PWM 死区）」时放任范围扩张、密钥进入上下文或无关文件被改写（D07-new-009）；**纠正：** 对 D07-new-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D07-new-009）：** 交付「R04 专题：PR 审查证据附件清单（PWM 死区）」时只记录成功结果，不保存失败尝试、耗时与成本口径（D07-new-009）；**纠正：** 为 D07-new-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D07-new-009）

- [ ] 已写明「R04 专题：PR 审查证据附件清单（PWM 死区）」的范围、禁止项与完成定义（D07-new-009）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- [ ] 已为 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）

## 深化与延伸（D07-new-009）

- R04 配套深化页：[r04-deepen-009-pr-evidence-checklist-version.md](r04-deepen-009-pr-evidence-checklist-version.md)
- 同模块关联：[r04-005-resource-leak-review.md](r04-005-resource-leak-review.md)（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- 跨模块阅读 D10：[r04-001-chunking-code-fence.md](../d10-knowledge-rag/r04-001-chunking-code-fence.md)（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）

## 来源与核验日期（D07-new-009）

以下来源用于「R04 专题：PR 审查证据附件清单（PWM 死区）」口径核对（记录 D07-new-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-009）
- SPDX 许可证列表：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-009）（补充：见「R04 专题：PR 审查证据附件清单（PWM 死区）」）
