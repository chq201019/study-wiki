---
title: "深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录"
description: "实测数据与验证记录：围绕「R04 专题：失败复盘与改进项（DAC 波形）」补充 DAC 波形与滤波输出 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r04", "评测与持续改进", "深化", "dac-waveform"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d19-evaluation-improvement/r04-004-failure-postmortem.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录

本页处理「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」中的具体环节——「实测数据与验证记录：围绕「R04 专题：失败复盘与改进项（DAC 波形）」补充 DAC 波形与滤波输出…」，所有建议都落到命令、表格、代码块或检查项上。 本页记录 D19-deepen-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…」，核验日期 2026-12-16。

## 工程锚点表：深化：R04 专题：失败复盘与改进项…（D19-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S（DAC 波形与滤波输出） · 记录 D19-deepen-004 |
| 主题焦点 | 实测数据与验证记录：围绕「R04 专题：失败复盘与改进项（DAC 波形）」补充 DAC 波形与滤波输出 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-004 |
| 关键参数/锚点 | DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出 1 kHz，建立时间与负载满足缓冲器规格…；记录 D19-deepen-004 · 记录 D19-deepen-004 |
| 寄存器/事实/环境 | STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档 · 记录 D19-deepen-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-deepen-004 |
| 验收指标 | 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程；证据可追溯到需求编号与官方手册章节（D19-deepen-004） · 记录 D19-deepen-004 |
| 适用版本/核验日期 | STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档；核验日期 2026-12-16（D19-deepen-004）；核验日期：2026-12-16 · 记录 D19-deepen-004 |

## 核验事实列表（D19-deepen-004）

- **事实 1：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、RP2040 数据手册与 ESP-IDF v5.x（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- **事实 2：** STM32G4 DAC 支持 12 位右对齐/左对齐数据，DHR12R1 写入后由触发更新输出（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- **事实 3：** STM32G4 DAC 可由定时器 TRGO 触发并由 DMA 循环搬运波形表，降低 CPU 抖动（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- **事实 4：** RP2040 无内置 DAC，可用 PWM+RC 低通或外部 DAC 实现模拟输出，需核算滤波阶数（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- **事实 5：** ESP32-S3 无内置 DAC，可借助 MCPWM/PWM 或 I2S+外部器件实现波形输出（以官方文档为准）（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- **事实 6：** 64 点正弦表在 10 kHz 采样率下输出基波 10000/64=156.25 Hz，若需 1 kHz 需每周期 10 点或 640 点表（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- **事实 7：** DMA 循环模式传输半传输/传输完成中断计数用于监控欠载与断流（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- **事实 8：** 输出缓冲运放需按负载电阻与建立时间选型，避免直接带载造成幅值跌落（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1407/4095、Vref 3300 mV 换算约 1133 mV；PWM 周期 2599 tick、占空比 888‰ 对应比较值 2308（D19-deepen-004）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）

## 场景拆解与适用边界：深化：R04 专题：失败复盘与改进项…（D19-deepen-004）

这是一页可以照着执行的「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

团队复用时，把 failure-postmortem-measured-note 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D19-deepen-004），避免同类问题在 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3… 上重复出现。

记录 D19-deepen-004 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 实测数据与验证记录：围绕「R04 专题：失败复盘与改进项（DAC 波形）」补充 DAC… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 failure-postmortem-measured-note。

## 交付要点（8 条）（D19-deepen-004）

1. **范围与完成定义。** 面向「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」，先签任务卡再动手：完成条件为 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…，禁止修改与 DAC 波形与滤波输出 的规格、实现、测试与验收证据（D19-deepen-004） 无关的文件、配置与依赖。 记录 D19-deepen-004 的对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，范围为 DAC 波形与滤波输出 的规格、实现、测试与验收证据（D19-deepen-004）。
2. **输入证据与上下文。** 输入上下文先给路径、章节与版本：主来源 STM32G4 参考手册 RM0440，并附 STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4… 的最小事实集；缺失字段先补来源，不让模型凭记忆猜测（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）。 本页输入标识 failure-postmortem-measured-note，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4… 核对复位值与写后读回（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）。 核验口径 D19-deepen-004：参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；手册依据 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 实测数据与验证记录：围绕「R04 专题：失败复盘与改进项（DAC 波形）」补充 DAC… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D19-deepen-004：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」的通过标准不是“能跑”，而是 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D19-deepen-004）：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）。
6. **失败模式与纠偏。** 反例排查从 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）。 反例记录（D19-deepen-004）：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D19-deepen-004）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）。 复查安排（D19-deepen-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）。

### 评测样例与评分表（D19-deepen-004）

```yaml
# R04 评测任务样例（D19-deepen-004）
eval_id: R04-D19-004
task: "实测数据与验证记录：围绕「R04 专题：失败复盘与改进项（DAC 波形）」补充 DAC 波形与滤波输出 场景的失败证据…"
dataset_split: "private_holdout_v1"
scoring:
  auto_assertions:
    - name: build_passes
      command: "idf.py set-target esp32s3 && idf.py build"
      weight: 0.3
    - name: evidence_complete
      check: "diff + command_output + sources verified_at"
      weight: 0.2
  human_rubric:
    - "查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错 无回归"
      weight: 0.5
regression_gate:
  min_pass_rate: 0.9
  max_cost_increase_pct: 15
  on_fail: rollback_model_or_prompt_version
```

| 评分维度 | 权重 | 评分依据 | 记录（D19-deepen-004） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-deepen-004 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-deepen-004 |

## 风险矩阵：深化：R04 专题：失败复盘与改进项…（D19-deepen-004）

| 检查维度 | 「深化：R04 专题：失败复盘与改进项（DAC 波形…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-deepen-004） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-deepen-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-deepen-004） |
| 风险样例 | 是否覆盖 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | 反例、日志或测试用例 | 记录 D19-deepen-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-deepen-004 |

## 误区与纠正（D19-deepen-004）

1. **误区（D19-deepen-004）：** 在「深化：R04 专题：失败复盘与改进项（DAC 波形…」中把「实测数据与验证记录：围绕「R04 专题：失败复盘与改进项（DAC 波形…」当口号，没有写成可执行验收标准（D19-deepen-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0…，留档输出与未覆盖边界。
2. **误区（D19-deepen-004）：** 处理「深化：R04 专题：失败复盘与改进项（DAC 波形…」时忽略 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 的触发条件，只按顺利路径测试（D19-deepen-004）；**纠正：** 为 D19-deepen-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-deepen-004）：** 撰写「深化：R04 专题：失败复盘与改进项（DAC 波形…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D19-deepen-004）；**纠正：** 回到 D19-deepen-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D19-deepen-004）：** 推进「深化：R04 专题：失败复盘与改进项（DAC 波形…」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-deepen-004）；**纠正：** 对 D19-deepen-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-deepen-004）：** 交付「深化：R04 专题：失败复盘与改进项（DAC 波形…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-deepen-004）；**纠正：** 为 D19-deepen-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D19-deepen-004）

- [ ] 已写明「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」的范围、禁止项与完成定义（D19-deepen-004）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- [ ] 已确认关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM… 与 STM32G4 DAC+DMA / RP2040 PWM /… 实际版本一致（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- [ ] 已为 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 准备失败注入或反例检查（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）

## 参考与互链（D19-deepen-004）

- R04 基础页：[r04-004-failure-postmortem.md](r04-004-failure-postmortem.md)
- 同模块关联：[r04-deepen-008-judge-bias-security.md](r04-deepen-008-judge-bias-security.md)
- 跨模块阅读 D02：[r04-001-task-brief-adc-sample.md](../d02-context-prompting/r04-001-task-brief-adc-sample.md)（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）

## 来源与核验日期（D19-deepen-004）

以下来源用于「深化：R04 专题：失败复盘与改进项（DAC 波形…」口径核对（记录 D19-deepen-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-004）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-004）（补充：见「深化：R04 专题：失败复盘与改进项（DAC 波形）——实测数据与验证记录」）
