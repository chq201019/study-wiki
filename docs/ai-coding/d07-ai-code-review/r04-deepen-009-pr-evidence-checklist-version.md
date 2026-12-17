---
title: "深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性"
description: "版本升级与兼容性：围绕「R04 专题：PR 审查证据附件清单（PWM 死区）」补充 PWM 死区与互补输出 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d07", "round/r04", "AI 辅助代码审查", "深化", "pwm-deadtime"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d07-ai-code-review/r04-009-pr-evidence-checklist.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OWASP LLM Top 10 · https://genai.owasp.org/llm-top-10/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "SPDX 许可证列表 · https://spdx.org/licenses/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性

这是一页可以照着执行的「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。 本页记录 D07-deepen-009：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 工程锚点表：深化：R04 专题：PR…（D07-deepen-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D07-deepen-009 |
| 主题焦点 | 版本升级与兼容性：围绕「R04 专题：PR 审查证据附件清单（PWM 死区）」补充 PWM 死区与互补输出 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D07-deepen-009 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D07-deepen-009 · 记录 D07-deepen-009 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D07-deepen-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D07-deepen-009 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D07-deepen-009） · 记录 D07-deepen-009 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D07-deepen-009…；核验日期：2026-12-16 · 记录 D07-deepen-009 |

## 核验事实列表（D07-deepen-009）

- **事实 1：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- **事实 2：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- **事实 3：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- **事实 4：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- **事实 5：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- **事实 6：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- **事实 7：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- **事实 8：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3853/4095、Vref 3300 mV 换算约 3104 mV；PWM 周期 4949 tick、占空比 840‰ 对应比较值 4157（D07-deepen-009）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）

## 场景拆解与适用边界：深化：R04 专题：PR…（D07-deepen-009）

用「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

团队复用时，把 pr-evidence-checklist-version 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D07-deepen-009），避免同类问题在 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /… 上重复出现。

若本页 pr-evidence-checklist-version 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D07-deepen-009 中写明旧结论、新结论与复查日期。

## 交付要点（8 条）（D07-deepen-009）

1. **范围与完成定义。** 处理「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」时先把完成定义落成可执行条件：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；改动范围限定在 PWM 死区与互补输出 的规格、实现、测试与验收证据（D07-deepen-009），不顺手重构无关模块。 记录 D07-deepen-009 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出 的规格、实现、测试与验收证据（D07-deepen-009）。
2. **输入证据与上下文。** 为「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 pr-evidence-checklist-version，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」涉及的核心事实包括 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 与 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D07-deepen-009：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）。 步骤记录 D07-deepen-009：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」的通过标准不是“能跑”，而是 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D07-deepen-009）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）。
6. **失败模式与纠偏。** 「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」的风险清单至少包含 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D07-deepen-009）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D07-deepen-009）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）。 复查安排（D07-deepen-009）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）。

### 审查证据与严重度判定（D07-deepen-009）

```diff
# R04 审查关注样例（D07-deepen-009）
-  return status;  # 反例：忽略错误码、单位与边界
+  if (status != 0) { log_err(status, "D07-deepen-009"); return status; }
+  if (!buf || len > MAX_LEN) return E_INVALID_ARG;
+  /* 证据：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…；审查员：@firmware-owner */
```

| 严重度 | 判定条件 | 处置 | 证据（D07-deepen-009） |
| --- | --- | --- | --- |
| 阻断 | 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 修复并补回归用例 | 命令输出+diff |
| 重要 | 边界/错误码/单位不一致 | 复核并记录结论 | 记录 D07-deepen-009 |
| 建议 | 可读性与命名 | 不阻断合并 | 评审意见 |
| 误报 | 无法复现或无证据 | 标注理由关闭 | 记录 D07-deepen-009 |

## 风险矩阵：深化：R04 专题：PR…（D07-deepen-009）

| 检查维度 | 「深化：R04 专题：PR 审查证据附件清单（PWM 死区…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D07-deepen-009） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D07-deepen-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D07-deepen-009） |
| 风险样例 | 是否覆盖 死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D07-deepen-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D07-deepen-009 |

## 常见误区（D07-deepen-009）

1. **误区（D07-deepen-009）：** 在「深化：R04 专题：PR 审查证据附件清单（PWM 死区…」中把「版本升级与兼容性：围绕「R04 专题：PR 审查证据附件清单（PWM 死区…」当口号，没有写成可执行验收标准（D07-deepen-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D07-deepen-009）：** 处理「深化：R04 专题：PR 审查证据附件清单（PWM 死区…」时忽略 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D07-deepen-009）；**纠正：** 为 D07-deepen-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D07-deepen-009）：** 撰写「深化：R04 专题：PR 审查证据附件清单（PWM 死区…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D07-deepen-009）；**纠正：** 回到 D07-deepen-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D07-deepen-009）：** 推进「深化：R04 专题：PR 审查证据附件清单（PWM 死区…」时放任范围扩张、密钥进入上下文或无关文件被改写（D07-deepen-009）；**纠正：** 对 D07-deepen-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D07-deepen-009）：** 交付「深化：R04 专题：PR 审查证据附件清单（PWM 死区…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D07-deepen-009）；**纠正：** 为 D07-deepen-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D07-deepen-009）

- [ ] 已写明「深化：R04 专题：PR 审查证据附件清单（PWM 死区…」的范围、禁止项与完成定义（D07-deepen-009）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- [ ] 已为 死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）

## 参考与互链（D07-deepen-009）

- R04 基础页：[r04-009-pr-evidence-checklist.md](r04-009-pr-evidence-checklist.md)
- 同模块关联：[r04-deepen-002-boundary-semantic-review-cross-tool.md](r04-deepen-002-boundary-semantic-review-cross-tool.md)
- 跨模块阅读 D10：[r04-001-chunking-code-fence.md](../d10-knowledge-rag/r04-001-chunking-code-fence.md)（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）

## 来源与核验日期（D07-deepen-009）

以下来源用于「深化：R04 专题：PR 审查证据附件清单（PWM 死区…」口径核对（记录 D07-deepen-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
- OWASP LLM Top 10：[https://genai.owasp.org/llm-top-10/](https://genai.owasp.org/llm-top-10/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-009）
- SPDX 许可证列表：[https://spdx.org/licenses/](https://spdx.org/licenses/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-009）（补充：见「深化：R04 专题：PR 审查证据附件清单（PWM 死区）——版本升级与兼容性」）
