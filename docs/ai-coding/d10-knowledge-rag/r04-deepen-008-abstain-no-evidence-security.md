---
title: "深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界"
description: "安全与权限边界：围绕「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」补充 PWM 死区与互补输出场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "pwm-deadtime"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d10-knowledge-rag/r04-008-abstain-no-evidence.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RAG 原始论文 · https://arxiv.org/abs/2005.11401 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Model Context Protocol 规范 · https://modelcontextprotocol.io/specification · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界

「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」不假设读者已记住手册细节，因此把对象 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040… 的关键寄存器/命令、来源版本与失败样例都写在本页。本页记录 D10-deepen-008：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…」，核验日期 2026-12-16。

## 场景事实卡：深化：RAG 防幻觉与拒答——面向P…（D10-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040 PWM（PWM 死区与互补输出） · 记录 D10-deepen-008 |
| 主题焦点 | 安全与权限边界：围绕「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」补充 PWM 死区与互补输出场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D10-deepen-008 |
| 关键参数/锚点 | PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50 µs），互补死区 200–500 ns…；记录 D10-deepen-008 · 记录 D10-deepen-008 |
| 寄存器/事实/环境 | STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC/PWM_CSR；手册依据：STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册… · 记录 D10-deepen-008 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D10-deepen-008 |
| 验收指标 | 双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界；证据可追溯到需求编号与官方手册章节（D10-deepen-008） · 记录 D10-deepen-008 |
| 适用版本/核验日期 | STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册 PWM 章节；核验日期 2026-12-16（D10-deepen-008…；核验日期：2026-12-16 · 记录 D10-deepen-008 |

## 10 条具体事实（D10-deepen-008）

- **事实 1：** 故障输入 FAULT/BKIN 拉低后应在硬件路径封波并锁存，不依赖软件轮询（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- **事实 2：** 示波器双通道测量上下管边沿间隔，探头地线接功率地、使用短接地弹簧（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 RP2040 数据手册（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- **事实 4：** 验收证据包含互补波形截图、故障封波时间与 0%/100% 占空比边界输出（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- **事实 5：** STM32G4 TIM1 为高级定时器，BDTR 寄存器配置死区与刹车输入 BKIN（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- **事实 6：** STM32G4 TIM1 死区发生器时钟来自定时器时钟，BDTR 中 DTG 位域编码死区时长（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- **事实 7：** ESP32-S3 MCPWM 文档提供 deadtime 与 fault/brake 配置，可用于半桥互补输出（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- **事实 8：** RP2040 PWM 有 16 个通道、8 个 PWM 切片，PWM_CC 寄存占空比比较值（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 906/4095、Vref 3300 mV 换算约 730 mV；PWM 周期 1906 tick、占空比 205‰ 对应比较值 391（D10-deepen-008）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）

## 场景拆解与适用边界：深化：RAG 防幻觉与拒答——面向P…（D10-deepen-008）

把「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。

团队复用时，把 abstain-no-evidence-security 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D10-deepen-008），避免同类问题在 STM32G4 TIM1 互补 / ESP32-S3 MCPWM /… 上重复出现。

页面 D10-deepen-008 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 906/4095、Vref 3300 mV → 730 mV；周期 1906 tick、占空比 205‰ → 比较值 391；1106 mA 经 16 mΩ 检流 → 176 mV；输入 1806 token、输出 206 token 按 0.30/1.20 美元每百万 token 估算 \$0.000789。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）。

## 落地步骤要点（D10-deepen-008）

1. **范围与完成定义。** 「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」的第一项约束是写清目标与禁止项：只围绕安全与权限边界：围绕「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」补充 PWM… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D10-deepen-008 的对象为 STM32G4 TIM1 互补 / ESP32-S3 MCPWM / RP2040…，范围为 PWM 死区与互补输出的规格、实现、测试与验收证据（D10-deepen-008）。
2. **输入证据与上下文。** 整理「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC…，按需层只给与 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 abstain-no-evidence-security，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 TIM1_CCMR/CCER/CCR/BDTR 与 TIMx_ARR；ESP32-S3 MCPWM 死区与故障配置；RP2040 PWM_CC… 核对复位值与写后读回（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）。核验口径 D10-deepen-008：参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容 100…；PWM 20 kHz（周期 50…；手册依据 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…。
4. **执行步骤与复现。** 执行「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」时先把安全与权限边界：围绕「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」补充 PWM… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D10-deepen-008：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 TIM1 互补 / ESP32-S3 MCPWM…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）。通过标准（D10-deepen-008）：双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比 0→1000‰ 边界…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（PWM 死区与互补输出…（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）。反例记录（D10-deepen-008）：死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D10-deepen-008） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）。边界记录（D10-deepen-008）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）。
8. **归档复查与迁移。** 交付后写清「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」的适用边界、安全与权限边界：围绕「RAG 防幻觉与拒答——面向PWM 死区的操作与验收」补充 PWM… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D10-deepen-008）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 TIM1 高级定时器与 BDTR 章节；ESP-IDF ESP32-S3 MCPWM 文档；RP2040 数据手册…（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）。

### RAG 索引与引用策略（D10-deepen-008）

```yaml
#  RAG 配置（D10-deepen-008）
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

| 切分对象 | 元数据字段 | 引用要求 | 拒答条件（D10-deepen-008） |
| --- | --- | --- | --- |
| 寄存器/时序表 | chip/manual_version/section/url | 附章节与页码 | 版本或地址缺失时拒答 |
| 数据手册段落 | doc_version/verified_at | 引用原文片段 | 检索分数低于阈值时拒答（D10-deepen-008） |
| 代码与日志 | repo/path/commit | 附路径与行号 | 未脱敏或越权文档不返回 |

## 验收判定表：深化：RAG 防幻觉与拒答——面向P…（D10-deepen-008）

| 检查维度 | 「深化：RAG 防幻觉与拒答——面向PWM…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D10-deepen-008） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D10-deepen-008） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D10-deepen-008） |
| 风险样例 | 是否覆盖死区过小造成直通、互补通道同时有效、故障未锁存反复重启、自举电容不足 | 反例、日志或测试用例 | 记录 D10-deepen-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D10-deepen-008 |

## 常见误区（D10-deepen-008）

1. **误区（D10-deepen-008）：** 在「深化：RAG 防幻觉与拒答——面向PWM…」中把「安全与权限边界：围绕「RAG 防幻觉与拒答——面向PWM…」当口号，没有写成可执行验收标准（D10-deepen-008）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过双通道示波器测上下管死区与互补性，注入 FAULT 故障确认封波锁存，扫描占空比…，留档输出与未覆盖边界。
2. **误区（D10-deepen-008）：** 处理「深化：RAG 防幻觉与拒答——面向PWM…」时忽略死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 的触发条件，只按顺利路径测试（D10-deepen-008）；**纠正：** 为 D10-deepen-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D10-deepen-008）：** 撰写「深化：RAG 防幻觉与拒答——面向PWM…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D10-deepen-008）；**纠正：** 回到 D10-deepen-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D10-deepen-008）：** 推进「深化：RAG 防幻觉与拒答——面向PWM…」时放任范围扩张、密钥进入上下文或无关文件被改写（D10-deepen-008）；**纠正：** 对 D10-deepen-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D10-deepen-008）：** 交付「深化：RAG 防幻觉与拒答——面向PWM…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D10-deepen-008）；**纠正：** 为 D10-deepen-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D10-deepen-008）

- [ ] 已写明「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」的范围、禁止项与完成定义（D10-deepen-008）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- [ ] 已确认关键参数 PWMH/PWML 接半桥栅极驱动，串联 10–100 Ω 栅极电阻，自举电容… 与 STM32G4 TIM1 互补 / ESP32-S3… 实际版本一致（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- [ ] 已为死区过小造成直通、互补通道同时有效、故障未锁存反复重启… 准备失败注入或反例检查（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）

## 延伸页面（D10-deepen-008）

- 基础页：[r04-008-abstain-no-evidence.md](r04-008-abstain-no-evidence.md)
- 同模块关联：[r04-deepen-012-schematic-net-rag-evidence.md](r04-deepen-012-schematic-net-rag-evidence.md)
- 跨模块阅读 D13：[r04-001-secret-isolation.md](../d13-security-compliance/r04-001-secret-isolation.md)（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）

## 来源与核验日期（D10-deepen-008）

以下来源用于「深化：RAG 防幻觉与拒答——面向PWM…」口径核对（记录 D10-deepen-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- RAG 原始论文：[https://arxiv.org/abs/2005.11401](https://arxiv.org/abs/2005.11401)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）
- Model Context Protocol 规范：[https://modelcontextprotocol.io/specification](https://modelcontextprotocol.io/specification)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-008）（补充：见「深化：RAG 防幻觉与拒答——面向PWM 死区的操作与验收——安全与权限边界」）

---

**上一篇**：[DAC 波形与滤波输出场景下的离线索引与增量更新——成本与配额复盘](./r04-deepen-007-offline-incremental-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：RAG 评测集与指标（电量计均衡）——版本升级与兼容性](./r04-deepen-009-rag-eval-set-version.md)
