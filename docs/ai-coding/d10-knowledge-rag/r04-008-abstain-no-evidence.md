---
title: "RAG 防幻觉与拒答——面向PWM 死区的操作与验收"
description: "证据不足时拒答并给出下一步核对建议；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RAG 原始论文 · https://arxiv.org/abs/2005.11401 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# RAG 防幻觉与拒答——面向PWM 死区的操作与验收

「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」的讨论对象是 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D10-new-008：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 事实速查表：RAG 防幻觉与拒答——面向PWM…（D10-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D10-new-008 |
| 主题焦点 | 证据不足时拒答并给出下一步核对建议；结合 PWM 死区与互补输出（STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM）给出可执行步骤、模板、反例与验收证据 · 记录 D10-new-008 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D10-new-008 · 记录 D10-new-008 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D10-new-008 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D10-new-008 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D10-new-008） · 记录 D10-new-008 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D10-new-008）；核验日期：2026-12-16 · 记录 D10-new-008 |

## 本页事实清单（D10-new-008）

- **事实 1：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- **事实 2：** PWM 频率 20 kHz 对应周期 50 µs，占空比千分比 0–1000 映射比较值 0–周期（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- **事实 3：** 死区典型 200–500 ns，必须保证 2×deadtime 小于最小周期（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- **事实 4：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- **事实 5：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- **事实 7：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- **事实 8：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 893/4095、Vref 3300 mV 换算约 719 mV；PWM 周期 1893 tick、占空比 192‰ 对应比较值 363（D10-new-008）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）

## 场景拆解与适用边界：RAG 防幻觉与拒答——面向PWM…（D10-new-008）

「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」面向需要交付结果的读者：读完应能说清对象 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /…、关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 与如何证明结果正确。

本页 abstain-no-evidence 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及证据不足时拒答并给出下一步核对建议；结合 PWM 死区与互补输出（STM32G4 TIM1… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D10-new-008）。

对 abstain-no-evidence 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D10-new-008）。

## 实践要点速览（D10-new-008）

1. **范围与完成定义。** 在「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」开始前固定范围：对象是 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，验收以「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」为唯一完成定义，超出部分记录到后续清单。记录 D10-new-008 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出的规格、实现、测试与验收证据（D10-new-008）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）。本页输入标识 abstain-no-evidence，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…），再引用 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 与 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）。核验口径 D10-new-008：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 落地「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D10-new-008：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）。通过标准（D10-new-008）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）。
6. **失败模式与纠偏。** 最常见失误是把死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足当成小问题跳过，结果在 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）。反例记录（D10-new-008）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）。边界记录（D10-new-008）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）。
8. **归档复查与迁移。** 把规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出… 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）。复查安排（D10-new-008）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）。

### RAG 索引与引用策略（D10-new-008）

```yaml
#  RAG 配置（D10-new-008）
chunks:
  size_tokens: 600
  overlap: 80
  split_by: [heading, code_fence, register_table, timing_table]
metadata:
  required: [chip, doc_version, section, url, verified_at]
filter: "domain == 'pwm-deadtime' and doc_version != ''"
retrieval:
  hybrid: true
  top_k: 8
  rerank: true
answer_policy:
  require_citation: true
  abstain_if_no_evidence: true
verify: "idf.py set-target esp32s3 && idf.py build"
```

| 切分对象 | 元数据字段 | 引用要求 | 拒答条件（D10-new-008） |
| --- | --- | --- | --- |
| 寄存器/时序表 | chip/manual_version/section/url | 附章节与页码 | 版本或地址缺失时拒答 |
| 数据手册段落 | doc_version/verified_at | 引用原文片段 | 检索分数低于阈值时拒答（D10-new-008） |
| 代码与日志 | repo/path/commit | 附路径与行号 | 未脱敏或越权文档不返回 |

## 证据与判定表：RAG 防幻觉与拒答——面向PWM…（D10-new-008）

| 检查维度 | 「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D10-new-008） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D10-new-008） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D10-new-008） |
| 风险样例 | 是否覆盖死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D10-new-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D10-new-008 |

## 误区与纠正（D10-new-008）

1. **误区（D10-new-008）：** 在「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」中把「证据不足时拒答并给出下一步核对建议；结合 PWM 死区与互补输出…」当口号，没有写成可执行验收标准（D10-new-008）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D10-new-008）：** 处理「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」时忽略死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D10-new-008）；**纠正：** 为 D10-new-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D10-new-008）：** 撰写「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D10-new-008）；**纠正：** 回到 D10-new-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D10-new-008）：** 推进「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」时放任范围扩张、密钥进入上下文或无关文件被改写（D10-new-008）；**纠正：** 对 D10-new-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D10-new-008）：** 交付「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」时只记录成功结果，不保存失败尝试、耗时与成本口径（D10-new-008）；**纠正：** 为 D10-new-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D10-new-008）

- [ ] 已写明「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」的范围、禁止项与完成定义（D10-new-008）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- [ ] 已为死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）

## 相关页面（D10-new-008）

- 配套深化页：[r04-deepen-008-abstain-no-evidence-security.md](r04-deepen-008-abstain-no-evidence-security.md)
- 同模块关联：[r04-009-rag-eval-set.md](r04-009-rag-eval-set.md)（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- 跨模块阅读 D13：[r04-001-secret-isolation.md](../d13-security-compliance/r04-001-secret-isolation.md)（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）

## 来源与核验日期（D10-new-008）

以下来源用于「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」口径核对（记录 D10-new-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- RAG 原始论文：[https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-008）（补充：见「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」）

---

**上一篇**：[DAC 波形与滤波输出场景下的离线索引与增量更新](./r04-007-offline-incremental.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：RAG 评测集与指标（电量计均衡）](./r04-009-rag-eval-set.md)
