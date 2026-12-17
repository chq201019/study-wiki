---
title: "任务书模板与字段裁剪：DAC 波形 R04 实战"
description: "通用、嵌入式、Bug、重构与审查任务书模板；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r04", "清单与模板库", "新写", "dac-waveform"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 MCPWM 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 任务书模板与字段裁剪：DAC 波形 R04 实战

本页从工程落地角度拆解「任务书模板与字段裁剪：DAC 波形 R04 实战」，把「通用、嵌入式、Bug、重构与审查任务书模板；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…。 本页记录 D18-new-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…」，核验日期 2026-12-16。

## 本页事实锚点：任务书模板与字段裁剪：DAC 波形…（D18-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S（DAC 波形与滤波输出） · 记录 D18-new-001 |
| 主题焦点 | 通用、嵌入式、Bug、重构与审查任务书模板；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S）给出可执行步骤、模板、反例与验收证据 · 记录 D18-new-001 |
| 关键参数/锚点 | DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出 1 kHz，建立时间与负载满足缓冲器规格…；记录 D18-new-001 · 记录 D18-new-001 |
| 寄存器/事实/环境 | STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档 · 记录 D18-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D18-new-001 |
| 验收指标 | 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程；证据可追溯到需求编号与官方手册章节（D18-new-001） · 记录 D18-new-001 |
| 适用版本/核验日期 | STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档；核验日期 2026-12-16（D18-new-001）；核验日期：2026-12-16 · 记录 D18-new-001 |

## 可核验事实清单（D18-new-001）

- **事实 1：** 输出缓冲运放需按负载电阻与建立时间选型，避免直接带载造成幅值跌落（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- **事实 2：** RC 低通截止频率需低于采样率/2 并按目标谐波衰减计算阶数（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- **事实 3：** 验收记录频率、幅值、失真与直流偏置，并注明示波器探头与负载条件（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- **事实 4：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、RP2040 数据手册与 ESP-IDF v5.x（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- **事实 5：** STM32G4 DAC 支持 12 位右对齐/左对齐数据，DHR12R1 写入后由触发更新输出（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- **事实 6：** STM32G4 DAC 可由定时器 TRGO 触发并由 DMA 循环搬运波形表，降低 CPU 抖动（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- **事实 7：** RP2040 无内置 DAC，可用 PWM+RC 低通或外部 DAC 实现模拟输出，需核算滤波阶数（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- **事实 8：** ESP32-S3 无内置 DAC，可借助 MCPWM/PWM 或 I2S+外部器件实现波形输出（以官方文档为准）（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 94/4095、Vref 3300 mV 换算约 75 mV；PWM 周期 1286 tick、占空比 376‰ 对应比较值 484（D18-new-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）

## 场景拆解与适用边界：任务书模板与字段裁剪：DAC 波形…（D18-new-001）

「任务书模板与字段裁剪：DAC 波形 R04 实战」的讨论对象是 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。

本页 task-brief-tpl 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及 通用、嵌入式、Bug、重构与审查任务书模板；结合 DAC 波形与滤波输出（STM32G4… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D18-new-001）。

场景补充（task-brief-tpl）：对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，当前核验版本与日期是 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D18-new-001） 记录（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）。

## 核心操作要点（D18-new-001）

1. **范围与完成定义。** 把「任务书模板与字段裁剪：DAC 波形 R04 实战」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。 记录 D18-new-001 的对象为 STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3…，范围为 DAC 波形与滤波输出 的规格、实现、测试与验收证据（D18-new-001）。
2. **输入证据与上下文。** 为「任务书模板与字段裁剪：DAC 波形 R04 实战」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 task-brief-tpl，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；寄存器/配置项按 STM32G4 DAC_CR/DHR12R1 与 TIM6 触发、DMA 循环模式；RP2040 PWM 占空比与 PWM_CSR；手册依据：STM32G4… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）。 核验口径 D18-new-001：参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10…；手册依据 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…。
4. **执行步骤与复现。** 用 `git diff --stat && git diff --check && idf.py…` 确认起始状态后，仅修改允许目录内文件；每次修改立即运行 `idf.py set-target esp32s3 && idf.py build` 并记录耗时与失败原因，连续两轮不收敛就回到最小复现（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）。 步骤记录 D18-new-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「任务书模板与字段裁剪：DAC 波形 R04 实战」的验收把 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…。 通过标准（D18-new-001）：示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0/满量程…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（DAC 波形与滤波输出…（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）。
6. **失败模式与纠偏。** 「任务书模板与字段裁剪：DAC 波形 R04 实战」的风险清单至少包含 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D18-new-001）：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）。 边界记录（D18-new-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）。
8. **归档复查与迁移。** 交付后写清「任务书模板与字段裁剪：DAC 波形 R04 实战」的适用边界、通用、嵌入式、Bug、重构与审查任务书模板；结合 DAC 波形与滤波输出（STM32G4… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D18-new-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 DAC/DMA/TIM 章节；RP2040 数据手册 PWM 章节；ESP-IDF ESP32-S3 MCPWM 文档…（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）。

### 模板与检查清单（D18-new-001）

```markdown
# R04 清单模板（D18-new-001）
- [ ] 范围与禁止项已写清：通用、嵌入式、Bug、重构与审查任务书模板；结合 DAC 波形与滤波输出（STM32G4 DAC+DMA /…
- [ ] 对象版本已记录：STM32G4 DAC+DMA / RP2040 PWM / ESP32-S3 MCPWM/I2S…
- [ ] 引脚/寄存器/时序已对照来源：DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM 模拟输出需更高阶滤波；查表 64 点正弦，采样率 10 kHz 输出…
- [ ] 主验证命令可运行：`idf.py set-target esp32s3 && idf.py build`
- [ ] 失败注入覆盖：查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC 截止频率算错
- [ ] 证据归档：命令输出 + diff + 日志/波形 + 来源日期
- [ ] 权限最小化与数据脱敏已确认
- [ ] 验收结论：通过 / 需复核 / 驳回（附负责人与日期）
```

| 模板字段 | 必填/可选 | 填写口径 | 证据位置（D18-new-001） |
| --- | --- | --- | --- |
| 目标与边界 | 必填 | 单一目标+禁止项 | 任务卡（D18-new-001） |
| 环境与版本 | 必填 | OS/工具/芯片/手册版本 | 页内事实表 |
| 验收命令 | 必填 | 可复跑且附退出码 | 命令日志 |
| 风险与回滚 | 必填 | 失败注入+回滚提交 | 记录 D18-new-001 |

## 判定矩阵与证据：任务书模板与字段裁剪：DAC 波形…（D18-new-001）

| 检查维度 | 「任务书模板与字段裁剪：DAC 波形 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D18-new-001） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D18-new-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D18-new-001） |
| 风险样例 | 是否覆盖 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… | 反例、日志或测试用例 | 记录 D18-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D18-new-001 |

## 误区与纠正（D18-new-001）

1. **误区（D18-new-001）：** 在「任务书模板与字段裁剪：DAC 波形 R04 实战」中把「通用、嵌入式、Bug、重构与审查任务书模板；结合 DAC 波形与滤波输出…」当口号，没有写成可执行验收标准（D18-new-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 示波器/频谱测频率、幅值、失真与直流偏置，检查 DMA 下溢/欠载计数与边界码 0…，留档输出与未覆盖边界。
2. **误区（D18-new-001）：** 处理「任务书模板与字段裁剪：DAC 波形 R04 实战」时忽略 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 的触发条件，只按顺利路径测试（D18-new-001）；**纠正：** 为 D18-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D18-new-001）：** 撰写「任务书模板与字段裁剪：DAC 波形 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D18-new-001）；**纠正：** 回到 D18-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D18-new-001）：** 推进「任务书模板与字段裁剪：DAC 波形 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D18-new-001）；**纠正：** 对 D18-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D18-new-001）：** 交付「任务书模板与字段裁剪：DAC 波形 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D18-new-001）；**纠正：** 为 D18-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D18-new-001）

- [ ] 已写明「任务书模板与字段裁剪：DAC 波形 R04 实战」的范围、禁止项与完成定义（D18-new-001）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- [ ] 已确认关键参数 DAC 输出经运放缓冲与 RC 低通，负载电阻与隔直电容；PWM… 与 STM32G4 DAC+DMA / RP2040 PWM /… 实际版本一致（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- [ ] 已为 查表位宽与对齐错误、DMA 循环未配、输出无缓冲带载跌落、RC… 准备失败注入或反例检查（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）

## 关联页面（D18-new-001）

- R04 配套深化页：[r04-deepen-001-task-brief-tpl-failure.md](r04-deepen-001-task-brief-tpl-failure.md)
- R04 配套深化页：[r04-deepen-013-task-brief-tpl-workflow.md](r04-deepen-013-task-brief-tpl-workflow.md)
- 同模块关联：[r04-006-release-rollback-tpl.md](r04-006-release-rollback-tpl.md)
- 跨模块阅读 D01：[r04-001-tool-01-capability.md](../d01-overview-tools/r04-001-tool-01-capability.md)（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）

## 来源与核验日期（D18-new-001）

以下来源用于「任务书模板与字段裁剪：DAC 波形 R04 实战」口径核对（记录 D18-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- ESP-IDF ESP32-S3 MCPWM 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/mcpwm.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-001）（补充：见「任务书模板与字段裁剪：DAC 波形 R04 实战」）
