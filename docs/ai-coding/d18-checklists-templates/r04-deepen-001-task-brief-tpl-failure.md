---
title: "深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘"
description: "失败案例与反例复盘：围绕「任务书模板与字段裁剪：DAC 波形 R04 实战」补充 DAC 波形与滤波输出 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r04", "清单与模板库", "深化", "dac-waveform"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d18-checklists-templates/r04-001-task-brief-tpl.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘

「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」面向需要交付结果的读者：读完应能说清对象 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…、关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64… 与如何证明结果正确。 本页记录 D18-deepen-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…」，核验日期 2026-12-16。

## 场景锚点与输入事实：深化：任务书模板与字段裁剪：DAC…（D18-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S（DAC 波形与滤波输出） · 记录 D18-deepen-001 |
| 主题焦点 | 失败案例与反例复盘：围绕「任务书模板与字段裁剪：DAC 波形 R04 实战」补充 DAC 波形与滤波输出 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D18-deepen-001 |
| 关键参数/锚点 | DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出 1 kHz，建立时间与负载满足缓冲器规格…；记录 D18-deepen-001 · 记录 D18-deepen-001 |
| 寄存器/事实/环境 | STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档 · 记录 D18-deepen-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D18-deepen-001 |
| 验收指标 | 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程；证据可追溯到需求编号与官方手册章节（D18-deepen-001） · 记录 D18-deepen-001 |
| 适用版本/核验日期 | STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档；核验日期 2026-12-16（D18-deepen-001）；核验日期：2026-12-16 · 记录 D18-deepen-001 |

## 具体事实（10 项）（D18-deepen-001）

- **事实 1：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、RP2040 数据手册与 ESP-IDF v5.x（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- **事实 2：** STM32G4 DAC 支持 12 位右对齐/左对齐数据，DHR12R1 写入后由触发更新输出（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- **事实 3：** STM32G4 DAC 可由定时器 TRGO 触发并由 DMA 循环搬运波形表，降低 CPU 抖动（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- **事实 4：** RP2040 无内置 DAC，可用 PWM+RC 低通或外部 DAC 实现模拟输出，需核算滤波阶数（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- **事实 5：** ESP32-S3 无内置 DAC，可借助 MCPWM/PWM 或 I2S+外部器件实现波形输出（以官方文档为准）（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- **事实 6：** 64 点正弦表在 10 kHz 采样率下输出基波 10000/64=156.25 Hz，若需 1 kHz 需每周期 10 点或 640 点表（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- **事实 7：** DMA 循环模式传输半传输/传输完成中断计数用于监控欠载与断流（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- **事实 8：** 输出缓冲运放需按负载电阻与建立时间选型，避免直接带载造成幅值跌落（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 107/4095、Vref 3300 mV 换算约 86 mV；PWM 周期 1299 tick、占空比 389‰ 对应比较值 505（D18-deepen-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）

## 场景拆解与适用边界：深化：任务书模板与字段裁剪：DAC…（D18-deepen-001）

「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」的讨论对象是 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。

团队复用时，把 task-brief-tpl-failure 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D18-deepen-001），避免同类问题在 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3… 上重复出现。

记录 D18-deepen-001 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 失败案例与反例复盘：围绕「任务书模板与字段裁剪：DAC 波形 R04 实战」补充 DAC… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 task-brief-tpl-failure。

## 关键要点（8 条）（D18-deepen-001）

1. **范围与完成定义。** 面向「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」，先签任务卡再动手：完成条件为 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…，禁止修改与 DAC 波形与滤波输出 的规格、实现、测试与验收证据（D18-deepen-001） 无关的文件、配置与依赖。 记录 D18-deepen-001 的对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，范围为 DAC 波形与滤波输出 的规格、实现、测试与验收证据（D18-deepen-001）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3… 的版本过滤；与 失败案例与反例复盘：围绕「任务书模板与字段裁剪：DAC 波形 R04 实战」补充 DAC… 无关的长日志先裁剪成带路径的索引。 本页输入标识 task-brief-tpl-failure，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；寄存器/配置项按 STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）。 核验口径 D18-deepen-001：参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；手册依据 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）。 步骤记录 D18-deepen-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」的通过标准不是“能跑”，而是 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D18-deepen-001）：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）。
6. **失败模式与纠偏。** 重点检查 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）。 反例记录（D18-deepen-001）：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）。 边界记录（D18-deepen-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）。
8. **归档复查与迁移。** 把 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出… 归档到约定目录，字段含命令、版本、日期、结论与遗留项；下次任务开始前先读上次记录避免重复踩坑（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）。 复查安排（D18-deepen-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）。

### 模板与检查清单（D18-deepen-001）

```markdown
# R04 清单模板（D18-deepen-001）
- [ ] 范围与禁止项已写清：失败案例与反例复盘：围绕「任务书模板与字段裁剪：DAC 波形 R04 实战」补充 DAC 波形与滤波输出 场景的失败证据…
- [ ] 对象版本已记录：STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S…
- [ ] 引脚/寄存器/时序已对照来源：DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出…
- [ ] 主验证命令可运行：`idf.py set-target esp32s3 && idf.py build`
- [ ] 失败注入覆盖：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错
- [ ] 证据归档：命令输出 + diff + 日志/波形 + 来源日期
- [ ] 权限最小化与数据脱敏已确认
- [ ] 验收结论：通过 / 需复核 / 驳回（附负责人与日期）
```

| 模板字段 | 必填/可选 | 填写口径 | 证据位置（D18-deepen-001） |
| --- | --- | --- | --- |
| 目标与边界 | 必填 | 单一目标+禁止项 | 任务卡（D18-deepen-001） |
| 环境与版本 | 必填 | OS/工具/芯片/手册版本 | 页内事实表 |
| 验收命令 | 必填 | 可复跑且附退出码 | 命令日志 |
| 风险与回滚 | 必填 | 失败注入+回滚提交 | 记录 D18-deepen-001 |

## 核对矩阵：深化：任务书模板与字段裁剪：DAC…（D18-deepen-001）

| 检查维度 | 「深化：任务书模板与字段裁剪：DAC 波形 R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D18-deepen-001） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D18-deepen-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D18-deepen-001） |
| 风险样例 | 是否覆盖 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | 反例、日志或测试用例 | 记录 D18-deepen-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D18-deepen-001 |

## 常见误区（D18-deepen-001）

1. **误区（D18-deepen-001）：** 在「深化：任务书模板与字段裁剪：DAC 波形 R04…」中把「失败案例与反例复盘：围绕「任务书模板与字段裁剪：DAC 波形 R04…」当口号，没有写成可执行验收标准（D18-deepen-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0…，留档输出与未覆盖边界。
2. **误区（D18-deepen-001）：** 处理「深化：任务书模板与字段裁剪：DAC 波形 R04…」时忽略 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 的触发条件，只按顺利路径测试（D18-deepen-001）；**纠正：** 为 D18-deepen-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D18-deepen-001）：** 撰写「深化：任务书模板与字段裁剪：DAC 波形 R04…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D18-deepen-001）；**纠正：** 回到 D18-deepen-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D18-deepen-001）：** 推进「深化：任务书模板与字段裁剪：DAC 波形 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D18-deepen-001）；**纠正：** 对 D18-deepen-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D18-deepen-001）：** 交付「深化：任务书模板与字段裁剪：DAC 波形 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D18-deepen-001）；**纠正：** 为 D18-deepen-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D18-deepen-001）

- [ ] 已写明「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」的范围、禁止项与完成定义（D18-deepen-001）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- [ ] 已确认关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM… 与 STM32G4 DAC+DMA / RP2040 PWM /… 实际版本一致（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- [ ] 已为 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 准备失败注入或反例检查（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）

## 延伸阅读（D18-deepen-001）

- R04 基础页：[r04-001-task-brief-tpl.md](r04-001-task-brief-tpl.md)（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- 同模块关联：[r04-deepen-003-review-checklists-team.md](r04-deepen-003-review-checklists-team.md)
- 跨模块阅读 D01：[r04-001-tool-01-capability.md](../d01-overview-tools/r04-001-tool-01-capability.md)（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）

## 来源与核验日期（D18-deepen-001）

以下来源用于「深化：任务书模板与字段裁剪：DAC 波形 R04…」口径核对（记录 D18-deepen-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-001）（补充：见「深化：任务书模板与字段裁剪：DAC 波形 R04 实战——失败案例与反例复盘」）
