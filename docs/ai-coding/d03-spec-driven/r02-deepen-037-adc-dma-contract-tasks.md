---
title: "深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖"
description: "任务拆解与依赖：把规格拆成可独立验证的小任务，标注依赖、负责人、验收命令与回滚点；对象为「ADC 采样、DMA 与滑动滤波接口契约规格：从寄存器/引脚到可执行验收」（核验日期 2026-12-16）。"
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

# ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖

面对「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」，更可靠的做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「任务拆解与依赖：把规格拆成可独立验证的小任务，标注依赖、负责人、验收命令与回滚点…」展开。本页锚点：模拟输入引脚、参考电压 VREF+/VDDA、传感器输出阻抗与 RC 抗混叠；采样率 10 kSPS，DMA…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性…」为准（核验日期 2026-12-16）（记录 D03-deepen-037）。

## 输入与约束锚点

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC1+DMA / ESP32-S3 ADC1 / RP2040 ADC（ADC 采样、DMA 与滑动滤波） · 记录 D03-deepen-037 |
| 主题焦点 | 任务拆解与依赖：把规格拆成可独立验证的小任务，标注依赖、负责人、验收命令与回滚点；对象为「ADC 采样、DMA 与滑动滤波接口契约规格：从寄存器/引脚到可执行验收」 · 记录 D03-deepen-037 |
| 关键参数/锚点 | 模拟输入引脚、参考电压 VREF+/VDDA、传感器输出阻抗与 RC 抗混叠；采样率 10 kSPS，DMA 半缓冲 128 点，滑动平均窗口 8，首次转换稳定时间 ≥ 2… · 记录 D03-deepen-037 |
| 寄存器/事实/环境 | ADC_CR/CFGR/SQR/DR、DMA_CCR/CNDTR/PAR/MAR、ADC1_CONF（ESP-IDF）、ADC_CS/ADC_FIFO（RP2040） · 记录 D03-deepen-037 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-037 |
| 验收指标 | 输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性/噪声/丢点；注入 DMA…；证据可追溯到需求编号 · 记录 D03-deepen-037 |
| 适用版本/核验日期 | 规格驱动批次；STM32G4 ADC1+DMA / ESP32-S3 ADC1 / RP2040 ADC 文档版本以页内来源为准，核验日期 2026-12-16；核验日期：2026-12-16 · 记录 D03-deepen-037 |

## 核心结论

1. **目标与边界。** 处理「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」时先把「任务拆解与依赖：把规格拆成可独立验证的小任务，标注依赖、负责人…」的完成定义写清：输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性/噪声/丢点…；范围之外的优化另开任务。在 STM32G4 ADC1+DMA / ESP32-S3 ADC1 /… 上执行前先固定版本与基线：模拟输入引脚、参考电压 VREF+/VDDA、传感器输出阻抗与 RC 抗混叠；采样率…，并在任务卡写明退出条件与回滚方式（记录 D03-deepen-037）。若过程涉及 VDDA 噪声、采样时间不足高阻源、DMA… 或规格只存在聊天记录或口头约定，未形成带版本号的可追踪…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D03-deepen-037）。
2. **输入与上下文。** 输入先准备 STM32G4 参考手册 RM0440 的版本/章节或访问记录，以及 ADC_CR/CFGR/SQR/DR、DMA_CCR/CNDTR/PAR/MAR… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D03-deepen-037）。与本页无关的内容如未标注版本的旧手册、无关聊天记录与整段原始日志应裁剪或摘要成带路径的索引；长材料只保留与「任务拆解与依赖：把规格拆成可独立验证的小任务，标注依赖、负责人…」直接相关的片段（记录 D03-deepen-037）。这些输入共同服务于 STM32G4 ADC1+DMA / ESP32-S3…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D03-deepen-037）。
3. **事实与参数。** 本页涉及的事实字段包括模拟输入引脚、参考电压 VREF+/VDDA、传感器输出阻抗与 RC 抗混叠；采样率 10… 与 ADC_CR/CFGR/SQR/DR、DMA_CCR/CNDTR/PAR…；引用官方文档时保留章节或 URL 与核验日期 2026-12-16（记录 D03-deepen-037）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本规格驱动批次；STM32G4 ADC1+DMA /… 与复查日期，不把某一时点信息当永久结论（记录 D03-deepen-037）。把「任务拆解与依赖：把规格拆成可独立验证的小任务，标注依赖…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核（记录 D03-deepen-037）。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「任务拆解与依赖：把规格拆成可独立验证的小任务，标注依赖、负责人…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码与输出摘要（记录 D03-deepen-037）。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「ADC 采样、DMA 与滑动滤波的规格、任务拆解…」的原始目标重新拆分，而不是继续扩大修改面（记录 D03-deepen-037）。
5. **验证与证据。** 对「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」的验收要把输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性/噪声/丢点；注入 DMA… 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入规格 YAML/Markdown、测试输出…。复验时对照验收标准逐条可执行，测试/证据映射覆盖 100%；关键时序与参数以 STM32G4…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D03-deepen-037）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」的遗留清单中跟踪到关闭。
6. **风险与反例。** 风险侧重点检查 VDDA 噪声、采样时间不足高阻源、DMA 缓冲区未对齐或被覆盖… 与规格只存在聊天记录或口头约定，未形成带版本号的可追踪文件与验…：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D03-deepen-037）。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「任务拆解与依赖：把规格拆成可独立验证的小任务，标注依赖…」补一条回归用例（记录 D03-deepen-037）。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」的检查清单。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「任务拆解与依赖：把规格拆成可独立验证的小任务…」所需的文件与端点，其他网络与外发默认拒绝（记录 D03-deepen-037）。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D03-deepen-037）。成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D03-deepen-037）。
8. **复盘与迁移。** 复盘「任务拆解与依赖：把规格拆成可独立验证的小任务，标注依赖…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进（记录 D03-deepen-037）。换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比验收标准逐条可执行，测试/证据映射覆盖 100%；关键时序与参数以… 是否退化，再决定是否迁移并更新来源日期（记录 D03-deepen-037）。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「ADC 采样、DMA 与滑动滤波的规格、任务拆解…」时直接复用而不是重新摸索（记录 D03-deepen-037）。

## Spec→Plan→Tasks→Implement→Verify 对照

| 阶段 | 「深化：ADC 采样、DMA 与滑动滤波…」产物 |
| --- | --- |
| Spec | 规格对象：ADC 采样、DMA 与滑动滤波（STM32G4 ADC1+DMA / ESP32-S3 ADC1 / RP2040 ADC） |
| Plan | 先核对 ADC_CR/CFGR/SQR/DR、DMA_CCR/CNDTR/PAR/MAR… 与来源版本 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，逐项给验收命令 idf.py set-target esp32s3 && idf.py build |
| Implement | 仅改允许目录，保留 diff 与失败日志 |
| Verify | 输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性/噪声/丢点；注入 DMA…；人工复核 VDDA 噪声、采样时间不足高阻源、DMA… |

## 实战示例

```yaml
# 深化：ADC 采样、DMA 与滑动滤波 接口契约规格·任务拆解与依赖（）
spec_id: 
interface:
  chip: "STM32G4 ADC1+DMA / ESP32-S3 ADC1 / RP2040 ADC"
  pins: "模拟输入引脚、参考电压 VREF+/VDDA、传感器输出阻抗与 RC 抗混叠"
  registers: "ADC_CR/CFGR/SQR/DR、DMA_CCR/CNDTR/PAR/MAR…"
  timing: "采样率 10 kSPS，DMA 半缓冲 128 点，滑动平均窗口 8，首次转换稳定时间 ≥ 2 µs"
  error_contract:
    codes: [E_TIMEOUT, E_INVALID_ARG, E_BUSY, E_HW_FAULT]
    timeout_ms: 10
    retry: 3
acceptance:
  - id: AC-01
    given: "目标板与 SDK 版本已记录"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性/噪声/丢点；注入…"
  - id: AC-02
    given: "注入 VDDA 噪声、采样时间不足高阻源、DMA…"
    when: "重复执行 50 次测试"
    then: "失败可复现且返回约定错误码"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "核对来源 STM32G4 参考手册 RM0440"]
```

- 以上命令/模板针对 STM32G4 ADC1+DMA / ESP32-S3 ADC1 /…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D03-deepen-037）。
- 执行顺序建议（记录 D03-deepen-037）：先核对 STM32G4 参考手册 RM0440 的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D03-deepen-037）。

## 记录与判定表

| 检查维度 | 「深化：ADC 采样、DMA 与滑动滤波…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 VDDA 噪声、采样时间不足高阻源、DMA… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 误区对照

1. **误区：** 在「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」中把「任务拆解与依赖：把规格拆成可独立验证的小任务…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」时忽略 VDDA 噪声、采样时间不足高阻源、DMA… 的触发条件，只按顺利路径测试；**纠正：** 为「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440；**纠正：** 回到「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 STM32G4 ADC1+DMA /…）；**纠正：** 为「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单

- [ ] 已写明「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」的范围、禁止项与完成定义
- [ ] 已核对「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」所用 STM32G4 参考手册 RM0440 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」关键参数模拟输入引脚、参考电压 VREF+/VDDA… 与 STM32G4 ADC1+DMA / ESP32-S3 ADC1 / RP2040 ADC（ADC 采样、DMA 与滑动滤波） 实际版本一致
- [ ] 已运行「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」的 VDDA 噪声、采样时间不足高阻源、DMA… 准备失败注入或反例检查
- [ ] 已确认「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「深化：ADC 采样、DMA 与滑动滤波接口契约规格·任务拆解与依赖」与相关页面互链并在团队模板/记录中归档

## 延伸阅读

- 基础页：[r02-037-adc-dma-contract.md](r02-037-adc-dma-contract.md)
- 同模块关联：[r02-deepen-089-bootloader-jump-prd-adr-drift.md](r02-deepen-089-bootloader-jump-prd-adr-drift.md)
- 跨模块阅读 D05：[r02-001-min-repro.md](../d05-ai-debugging/r02-001-min-repro.md)（记录 D03-deepen-037）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-deepen-037）

## 来源

以下来源用于「深化：ADC 采样、DMA 与滑动滤波…」口径核对（记录 D03-deepen-037），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-037）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-037）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-037）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-037）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-037）

---

**上一篇**：[SPI Flash 读写与擦写寿命验收标准与任务拆解·规格评审清单](./r02-deepen-036-spi-flash-acceptance-review.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ADC 采样、DMA 与滑动滤波 PRD 与 ADR 规格包·验收证据链](./r02-deepen-038-adc-dma-prd-adr-evidence.md)
