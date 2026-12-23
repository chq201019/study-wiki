---
title: "ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵"
description: "用验收标准与任务拆解描述 ADC 采样、DMA 与滑动滤波：Given-When-Then 验收 / 任务拆解 / 追踪矩阵 / 证据清单；走通 Spec→Plan→Tasks→Implement→Verify（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵

本页解决「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」中的一个具体环节——「用验收标准与任务拆解描述 ADC 采样、DMA 与滑动滤波…」，所有建议都尽量落到命令、表格或检查项上。本页锚点：模拟输入引脚、参考电压 VREF+/VDDA、传感器输出阻抗与 RC 抗混叠；采样率 10 kSPS，DMA…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性…」为准（核验日期 2026-12-16）（记录 D03-new-039）。

## 本页事实速查

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC1+DMA / ESP32-S3 ADC1 / RP2040 ADC（ADC 采样、DMA 与滑动滤波） · 记录 D03-new-039 |
| 主题焦点 | 用验收标准与任务拆解描述 ADC 采样、DMA 与滑动滤波：Given-When-Then 验收 / 任务拆解 / 追踪矩阵 / 证据清单；走通 Spec→Plan→Tasks→Implement→Verify · 记录 D03-new-039 |
| 关键参数/锚点 | 模拟输入引脚、参考电压 VREF+/VDDA、传感器输出阻抗与 RC 抗混叠；采样率 10 kSPS，DMA 半缓冲 128 点，滑动平均窗口 8，首次转换稳定时间 ≥ 2… · 记录 D03-new-039 |
| 寄存器/事实/环境 | ADC_CR/CFGR/SQR/DR、DMA_CCR/CNDTR/PAR/MAR、ADC1_CONF（ESP-IDF）、ADC_CS/ADC_FIFO（RP2040） · 记录 D03-new-039 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-039 |
| 验收指标 | 输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性/噪声/丢点；注入 DMA…；证据可追溯到需求编号 · 记录 D03-new-039 |
| 适用版本/核验日期 | 规格驱动批次；STM32G4 ADC1+DMA / ESP32-S3 ADC1 / RP2040 ADC 文档版本以页内来源为准，核验日期 2026-12-16；核验日期：2026-12-16 · 记录 D03-new-039 |

## 关键要点与操作口径

1. **目标与边界。** 「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」的目标不是堆更多技巧，而是让「用验收标准与任务拆解描述 ADC 采样、DMA 与滑动滤波…」变成可检查、可复现、可交付的流程，范围限定在 ADC 采样、DMA 与滑动滤波的规格、任务拆解、实现与验收证据。本页的适用对象为 STM32G4 ADC1+DMA / ESP32-S3 ADC1 /…，先对照规格驱动批次；STM32G4 ADC1+DMA /… 确认前提，再决定采用哪条命令或模板（记录 D03-new-039）。若过程涉及 VDDA 噪声、采样时间不足高阻源、DMA… 或规格只存在聊天记录或口头约定，未形成带版本号的可追踪…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D03-new-039）。
2. **输入与上下文。** 为「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」收集证据时优先给路径、章节号与版本：STM32G4 参考手册 RM0440 为主来源，ADC_CR/CFGR/SQR/DR、DMA_CCR/CNDTR… 作为核对字段。与本页无关的内容如未标注版本的旧手册、无关聊天记录与整段原始日志应裁剪或摘要成带路径的索引；长材料只保留与「用验收标准与任务拆解描述 ADC 采样、DMA 与滑动滤波…」直接相关的片段。这些输入共同服务于 STM32G4 ADC1+DMA / ESP32-S3…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D03-new-039）。
3. **事实与参数。** 关键事实以模拟输入引脚、参考电压 VREF+/VDDA、传感器输出阻抗与 RC 抗混叠；采样率 10 kSPS… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D03-new-039）。在本页场景下，先确认规格驱动批次；STM32G4 ADC1+DMA /… 与硬件/仓库实际版本一致，再引用模拟输入引脚、参考电压 VREF+/VDDA、传感器输出阻抗与 RC… 的数字或条款（记录 D03-new-039）。把「用验收标准与任务拆解描述 ADC 采样、DMA…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核。
4. **执行与步骤。** 落地「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「ADC 采样、DMA 与滑动滤波的规格、任务拆解…」的原始目标重新拆分，而不是继续扩大修改面（记录 D03-new-039）。
5. **验证与证据。** 验收证据必须覆盖输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性/噪声/丢点；注入…：输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性/噪声/丢点；注入 DMA…；口头“应该可以”不算通过，命令输出、测试计数或波形才是证据（记录 D03-new-039）。复验时对照验收标准逐条可执行，测试/证据映射覆盖 100%；关键时序与参数以 STM32G4…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D03-new-039）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」的遗留清单中跟踪到关闭。
6. **风险与反例。** 在「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」中最容易踩的坑是 VDDA 噪声、采样时间不足高阻源、DMA 缓冲区未对齐或被覆盖…；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：把规格只存在聊天记录或口头约定，未形成带版本号的可追踪文件… 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-new-039）。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」的检查清单。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D03-new-039）。成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D03-new-039）。
8. **复盘与迁移。** 将本页的规格 YAML/Markdown、测试输出… 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D03-new-039）。跨工具或跨版本迁移前，把「用验收标准与任务拆解描述 ADC 采样、DMA…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「ADC 采样、DMA 与滑动滤波的规格、任务拆解…」时直接复用而不是重新摸索（记录 D03-new-039）。

## Spec→Plan→Tasks→Implement→Verify 对照

| 阶段 | 「ADC 采样、DMA 与滑动滤波…」产物 |
| --- | --- |
| Spec | 规格对象：ADC 采样、DMA 与滑动滤波（STM32G4 ADC1+DMA / ESP32-S3 ADC1 / RP2040 ADC） |
| Plan | 先核对 ADC_CR/CFGR/SQR/DR、DMA_CCR/CNDTR/PAR/MAR… 与来源版本 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，逐项给验收命令 idf.py set-target esp32s3 && idf.py build |
| Implement | 仅改允许目录，保留 diff 与失败日志 |
| Verify | 输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性/噪声/丢点；注入 DMA…；人工复核 VDDA 噪声、采样时间不足高阻源、DMA… |

## 示例脚本与模板

```gherkin
Feature: ADC 采样、DMA 与滑动滤波 验收标准与任务拆解：Given-When-Then 到追踪矩阵
  Scenario: 正常路径（AC-01）
    Given STM32G4 ADC1+DMA / ESP32-S3 ADC1 / RP2040 ADC 已按 模拟输入引脚、参考电压 VREF+/VDDA… 接线并记录版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 ADC 采样、DMA 与滑动滤波 场景
    Then 输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性/噪声/丢点；注入 DMA…
    And 保存命令输出与退出码到证据目录
  Scenario: 边界与故障（AC-02）
    Given 注入 VDDA 噪声、采样时间不足高阻源、DMA 缓冲区未对齐或被覆盖…
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID 与测试 ID 在追踪矩阵中双向可查
# 追踪矩阵：REQ-01→AC-01→TEST-01→提交哈希→证据文件
```

- 以上命令/模板针对 STM32G4 ADC1+DMA / ESP32-S3 ADC1 /…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D03-new-039）。
- 执行顺序建议（记录 D03-new-039）：先核对 STM32G4 参考手册 RM0440 的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D03-new-039）。

## 检查维度对照表

| 检查维度 | 「ADC 采样、DMA 与滑动滤波验收标准与任务拆解…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 VDDA 噪声、采样时间不足高阻源、DMA… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 反模式与修正

1. **误区：** 在「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」中把「用验收标准与任务拆解描述 ADC 采样、DMA…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」时忽略 VDDA 噪声、采样时间不足高阻源、DMA… 的触发条件，只按顺利路径测试；**纠正：** 为「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440；**纠正：** 回到「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 STM32G4 ADC1+DMA /…）；**纠正：** 为「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单

- [ ] 已写明「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」的范围、禁止项与完成定义
- [ ] 已核对「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」所用 STM32G4 参考手册 RM0440 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」关键参数模拟输入引脚、参考电压 VREF+/VDDA… 与 STM32G4 ADC1+DMA / ESP32-S3 ADC1 / RP2040 ADC（ADC 采样、DMA 与滑动滤波） 实际版本一致
- [ ] 已运行「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」的 VDDA 噪声、采样时间不足高阻源、DMA… 准备失败注入或反例检查
- [ ] 已确认「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「ADC 采样、DMA 与滑动滤波验收标准与任务拆解：Given-When-Then 到追踪矩阵」与相关页面互链并在团队模板/记录中归档

## 相关页面与深化

- 配套深化页：[r02-deepen-039-adc-dma-acceptance-failure.md](r02-deepen-039-adc-dma-acceptance-failure.md)
- 同模块关联：[r02-092-rtos-tasks-prd-adr.md](r02-092-rtos-tasks-prd-adr.md)
- 跨模块阅读 D05：[r02-001-min-repro.md](../d05-ai-debugging/r02-001-min-repro.md)（记录 D03-new-039）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-039）

## 来源核验

以下来源用于「ADC 采样、DMA 与滑动滤波验收标准与任务拆解…」口径核对（记录 D03-new-039），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-039）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-039）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-039）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-039）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-039）

---

**上一篇**：[ADC 采样、DMA 与滑动滤波 PRD 与 ADR 规格包：决策、约束与风险](./r02-038-adc-dma-prd-adr.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[DAC 波形输出与定时触发接口契约规格：从寄存器/引脚到可执行验收](./r02-040-dac-waveform-contract.md)
