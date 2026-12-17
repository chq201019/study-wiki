---
title: "R04 专题：失败复盘与改进项（DAC 波形）"
description: "归纳失败模式并分配改进责任人与复查日期；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r04", "评测与持续改进", "新写", "dac-waveform"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# R04 专题：失败复盘与改进项（DAC 波形）

这是一页可以照着执行的「R04 专题：失败复盘与改进项（DAC 波形）」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。 本页记录 D19-new-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…」，核验日期 2026-12-16。

## 输入与约束锚点：R04 专题：失败复盘与改进项…（D19-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S（DAC 波形与滤波输出） · 记录 D19-new-004 |
| 主题焦点 | 归纳失败模式并分配改进责任人与复查日期；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S）给出可执行步骤、模板、反例与验收证据 · 记录 D19-new-004 |
| 关键参数/锚点 | DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出 1 kHz，建立时间与负载满足缓冲器规格…；记录 D19-new-004 · 记录 D19-new-004 |
| 寄存器/事实/环境 | STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档 · 记录 D19-new-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-new-004 |
| 验收指标 | 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程；证据可追溯到需求编号与官方手册章节（D19-new-004） · 记录 D19-new-004 |
| 适用版本/核验日期 | STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档；核验日期 2026-12-16（D19-new-004）；核验日期：2026-12-16 · 记录 D19-new-004 |

## 事实与参数记录（D19-new-004）

- **事实 1：** 输出缓冲运放需按负载电阻与建立时间选型，避免直接带载造成幅值跌落（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- **事实 2：** RC 低通截止频率需低于采样率/2 并按目标谐波衰减计算阶数（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- **事实 3：** 验收记录频率、幅值、失真与直流偏置，并注明示波器探头与负载条件（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- **事实 4：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、RP2040 数据手册与 ESP-IDF v5.x（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- **事实 5：** STM32G4 DAC 支持 12 位右对齐/左对齐数据，DHR12R1 写入后由触发更新输出（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- **事实 6：** STM32G4 DAC 可由定时器 TRGO 触发并由 DMA 循环搬运波形表，降低 CPU 抖动（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- **事实 7：** RP2040 无内置 DAC，可用 PWM+RC 低通或外部 DAC 实现模拟输出，需核算滤波阶数（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- **事实 8：** ESP32-S3 无内置 DAC，可借助 MCPWM/PWM 或 I2S+外部器件实现波形输出（以官方文档为准）（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1394/4095、Vref 3300 mV 换算约 1123 mV；PWM 周期 2586 tick、占空比 875‰ 对应比较值 2263（D19-new-004）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）

## 场景拆解与适用边界：R04 专题：失败复盘与改进项…（D19-new-004）

围绕「R04 专题：失败复盘与改进项（DAC 波形）」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「归纳失败模式并分配改进责任人与复查日期；结合 DAC 波形与滤波输出（STM32G4…」。

本页 failure-postmortem 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及 归纳失败模式并分配改进责任人与复查日期；结合 DAC 波形与滤波输出（STM32G4… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D19-new-004）。

记录 D19-new-004 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 归纳失败模式并分配改进责任人与复查日期；结合 DAC 波形与滤波输出（STM32G4… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 failure-postmortem。

## 操作要点（8 条）（D19-new-004）

1. **范围与完成定义。** 面向「R04 专题：失败复盘与改进项（DAC 波形）」，先签任务卡再动手：完成条件为 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…，禁止修改与 DAC 波形与滤波输出 的规格、实现、测试与验收证据（D19-new-004） 无关的文件、配置与依赖。 记录 D19-new-004 的对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，范围为 DAC 波形与滤波输出 的规格、实现、测试与验收证据（D19-new-004）。
2. **输入证据与上下文。** 为「R04 专题：失败复盘与改进项（DAC 波形）」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 failure-postmortem，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「R04 专题：失败复盘与改进项（DAC 波形）」涉及的核心事实包括 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 与 STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D19-new-004：参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；手册依据 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。
4. **执行步骤与复现。** 落地「R04 专题：失败复盘与改进项（DAC 波形）」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。 步骤记录 D19-new-004：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「R04 专题：失败复盘与改进项（DAC 波形）」的通过标准不是“能跑”，而是 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D19-new-004）：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）。
6. **失败模式与纠偏。** 「R04 专题：失败复盘与改进项（DAC 波形）」的风险清单至少包含 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D19-new-004）：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）。 边界记录（D19-new-004）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 DAC+DMA / RP2040 PWM /… 未退化后再切换并保留回滚路径（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）。 复查安排（D19-new-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）。

### 评测样例与评分表（D19-new-004）

```yaml
# R04 评测任务样例（D19-new-004）
eval_id: R04-D19-004
task: "归纳失败模式并分配改进责任人与复查日期；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA / RP2040…"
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

| 评分维度 | 权重 | 评分依据 | 记录（D19-new-004） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-new-004 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-new-004 |

## 记录与判定表：R04 专题：失败复盘与改进项…（D19-new-004）

| 检查维度 | 「R04 专题：失败复盘与改进项（DAC 波形）」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-new-004） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-new-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-new-004） |
| 风险样例 | 是否覆盖 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | 反例、日志或测试用例 | 记录 D19-new-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-new-004 |

## 反模式提醒（D19-new-004）

1. **误区（D19-new-004）：** 在「R04 专题：失败复盘与改进项（DAC 波形）」中把「归纳失败模式并分配改进责任人与复查日期；结合 DAC 波形与滤波输出…」当口号，没有写成可执行验收标准（D19-new-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0…，留档输出与未覆盖边界。
2. **误区（D19-new-004）：** 处理「R04 专题：失败复盘与改进项（DAC 波形）」时忽略 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 的触发条件，只按顺利路径测试（D19-new-004）；**纠正：** 为 D19-new-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-new-004）：** 撰写「R04 专题：失败复盘与改进项（DAC 波形）」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D19-new-004）；**纠正：** 回到 D19-new-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D19-new-004）：** 推进「R04 专题：失败复盘与改进项（DAC 波形）」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-new-004）；**纠正：** 对 D19-new-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-new-004）：** 交付「R04 专题：失败复盘与改进项（DAC 波形）」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-new-004）；**纠正：** 为 D19-new-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D19-new-004）

- [ ] 已写明「R04 专题：失败复盘与改进项（DAC 波形）」的范围、禁止项与完成定义（D19-new-004）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- [ ] 已确认关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM… 与 STM32G4 DAC+DMA / RP2040 PWM /… 实际版本一致（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- [ ] 已为 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 准备失败注入或反例检查（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）

## 相关条目（D19-new-004）

- R04 配套深化页：[r04-deepen-004-failure-postmortem-measured-note.md](r04-deepen-004-failure-postmortem-measured-note.md)
- 同模块关联：[r04-002-auto-human-score.md](r04-002-auto-human-score.md)（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- 跨模块阅读 D02：[r04-001-task-brief-adc-sample.md](../d02-context-prompting/r04-001-task-brief-adc-sample.md)（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）

## 来源与核验日期（D19-new-004）

以下来源用于「R04 专题：失败复盘与改进项（DAC 波形）」口径核对（记录 D19-new-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-004）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-004）（补充：见「R04 专题：失败复盘与改进项（DAC 波形）」）
