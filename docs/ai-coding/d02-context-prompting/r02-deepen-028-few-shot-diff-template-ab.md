---
title: "深化：Few-shot diff 风格样本——模板 A/B 对比与评测"
description: "对同一任务比较两版提示模板，列出通过率、返工点与保留/删除字段；围绕「Few-shot diff 风格样本」给出模板、反例对照与嵌入式任务书实例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# Few-shot diff 风格样本——模板 A/B 对比与评测

围绕「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」，下面给出一套可直接复用的输入、示例、核对表与验收口径，核心焦点是「对同一任务比较两版提示模板，列出通过率、返工点与保留/删除字段；围绕「Few-shot…」。本页锚点：模拟输入引脚、参考电压 VREF+/VDDA、传感器输出阻抗与 RC 抗混叠；采样率 10 kSPS，DMA…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性…」为准（核验日期 2026-12-16）（记录 D02-deepen-028）。

## 场景锚点与输入事实

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC1+DMA / ESP32-S3 ADC1 / RP2040 ADC（ADC 采样、DMA 与滑动滤波） · 记录 D02-deepen-028 |
| 主题焦点 | 对同一任务比较两版提示模板，列出通过率、返工点与保留/删除字段；围绕「Few-shot diff 风格样本」给出模板、反例对照与嵌入式任务书实例 · 记录 D02-deepen-028 |
| 关键参数/锚点 | 模拟输入引脚、参考电压 VREF+/VDDA、传感器输出阻抗与 RC 抗混叠；采样率 10 kSPS，DMA 半缓冲 128 点，滑动平均窗口 8，首次转换稳定时间 ≥ 2… · 记录 D02-deepen-028 |
| 寄存器/事实/环境 | ADC_CR/CFGR/SQR/DR、DMA_CCR/CNDTR/PAR/MAR、ADC1_CONF（ESP-IDF）、ADC_CS/ADC_FIFO（RP2040） · 记录 D02-deepen-028 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-028 |
| 验收指标 | 输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性/噪声/丢点；注入 DMA…；证据可追溯到需求编号 · 记录 D02-deepen-028 |
| 适用版本/核验日期 | 规格驱动批次；STM32G4 ADC1+DMA / ESP32-S3 ADC1 / RP2040 ADC 文档版本以页内来源为准，核验日期 2026-12-16；核验日期：2026-12-16 · 记录 D02-deepen-028 |

## 八个关键结论

1. **目标与边界。** 本页围绕「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」把「对同一任务比较两版提示模板，列出通过率、返工点与保留/删除字段…」落成输入、执行、验证与归档四段闭环，默认不顺手改动范围外的模块。对象是 STM32G4 ADC1+DMA / ESP32-S3 ADC1 /…，所有结论都要能落到模拟输入引脚、参考电压 VREF+/VDDA、传感器输出阻抗与 RC 抗混叠；采样率… 与一条可重复执行的命令上，而不是停在概念解释（记录 D02-deepen-028）。若过程涉及 VDDA 噪声、采样时间不足高阻源、DMA… 或规格只存在聊天记录或口头约定，未形成带版本号的可追踪…，必须在开工前标出风险等级与人工复核点，避免交付后靠口头解释补救（记录 D02-deepen-028）。
2. **输入与上下文。** 上下文从 STM32G4 参考手册 RM0440 与本地仓库/日志窗口构建，先给出事实索引与文件路径，避免把整份手册或整段会话倾倒进去（记录 D02-deepen-028）。与本页无关的内容如未标注版本的旧手册、无关聊天记录与整段原始日志应裁剪或摘要成带路径的索引；长材料只保留与「对同一任务比较两版提示模板，列出通过率、返工点与保留/删除字段…」直接相关的片段（记录 D02-deepen-028）。这些输入共同服务于 STM32G4 ADC1+DMA / ESP32-S3…，任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D02-deepen-028）。
3. **事实与参数。** 参数侧先记录模拟输入引脚、参考电压 VREF+/VDDA、传感器输出阻抗与 RC 抗混叠；采样率 10 kSPS…；涉及寄存器或配置字段时按 ADC_CR/CFGR/SQR/DR、DMA_CCR/CNDTR/PAR… 逐项核对复位值、写值与副作用（记录 D02-deepen-028）。涉及 STM32G4 ADC1+DMA / ESP32-S3… 的运行环境与版本前提（规格驱动批次；STM32G4 ADC1+DMA /…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D02-deepen-028）。把「对同一任务比较两版提示模板，列出通过率、返工点与保留…」相关的事实整理成表格：字段、值、来源、核验日期、适用版本五列缺一不可，便于后续页面复用与独立复核（记录 D02-deepen-028）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「对同一任务比较两版提示模板，列出通过率、返工点与保留…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态（记录 D02-deepen-028）。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」的结果。若连续多轮未收敛，停止叠加补丁，回到最小复现与「ADC 采样、DMA 与滑动滤波的规格、任务拆解…」的原始目标重新拆分，而不是继续扩大修改面（记录 D02-deepen-028）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录验收标准逐条可执行，测试/证据映射覆盖 100%；关键时序与参数以 STM32G4…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D02-deepen-028）。复验时对照验收标准逐条可执行，测试/证据映射覆盖 100%；关键时序与参数以 STM32G4…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D02-deepen-028）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」的遗留清单中跟踪到关闭。
6. **风险与反例。** 最常见失误是把 VDDA 噪声、采样时间不足高阻源、DMA 缓冲区未对齐或被覆盖… 当成小问题跳过，结果在 STM32G4 ADC1+DMA /… 上表现为间歇性故障、重复返工或无法复现的回归（记录 D02-deepen-028）。反例：未经核验就采信模型生成的命令或参数；纠正方式是回到 STM32G4 参考手册 RM0440 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D02-deepen-028）。对已经发生的失败保留原始日志与回退命令，区分“理解错、上下文缺失、工具失败、验证缺失、环境差异”五类原因，回写到「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」的检查清单。
7. **权限、合规与成本。** 执行「对同一任务比较两版提示模板，列出通过率、返工点与保留…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行（记录 D02-deepen-028）。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D02-deepen-028）。成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试（记录 D02-deepen-028）。
8. **复盘与迁移。** 交付后在记录中写清「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」的适用边界、对同一任务比较两版提示模板，列出通过率、返工点与保留… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。本页结论只适用于已核验的规格驱动批次；STM32G4 ADC1+DMA /…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D02-deepen-028）。把本页与相关模块页面互链，形成“问题→模板→验证→复盘”的闭环，供团队在处理「ADC 采样、DMA 与滑动滤波的规格、任务拆解…」时直接复用而不是重新摸索（记录 D02-deepen-028）。

## 可执行示例与命令模板

```markdown
# 嵌入式任务书 / 提示模板（ D02-028）
角色：你是嵌入式工程师，只修改允许目录，先读来源再动手。
环境：STM32G4 ADC1+DMA / ESP32-S3 ADC1 / RP2040 ADC；模拟输入引脚、参考电压 VREF+/VDDA、传感器输出阻抗与 RC…；引脚/寄存器：ADC_CR/CFGR/SQR/DR、DMA_CCR/CNDTR/PAR/MAR…
目标：对同一任务比较两版提示模板，列出通过率、返工点与保留/删除字段；围绕「Few-shot diff…
约束：
- 必须引用 STM32G4 参考手册 RM0440（标注章节/版本）；禁止编造寄存器或 API。
- 时序：采样率 10 kSPS，DMA 半缓冲 128 点，滑动平均窗口 8…；禁止在 ISR 中阻塞。
验收命令：idf.py set-target esp32s3 && idf.py build
验收证据：输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性/噪声/丢点；注入…
交付物：diff + 命令输出 + 失败/修复记录 + 未验证项清单。
禁止项：不得改无关文件；不得跳过测试；不得写入密钥；不得自动执行烧录/eFuse 操作。
```

- 以上命令/模板针对 STM32G4 ADC1+DMA / ESP32-S3 ADC1 /…；运行前替换为你的实际路径、设备名、模型版本与端口（记录 D02-deepen-028）。
- 执行顺序建议（记录 D02-deepen-028）：先核对 STM32G4 参考手册 RM0440 的版本/章节，再运行 `idf.py set-target esp32s3 && idf.py build` 保存原始输出，最后对照清单归档。
- 若结果涉及寄存器、引脚、电气参数或工具价格许可，必须回到官方来源二次核对并记录核验日期 2026-12-16（记录 D02-deepen-028）。

## 反例对照（坏提示 → 好提示）

| 维度 | 坏提示/常见反例 | 好提示/修复方式 | 在本页「深化：Few-shot diff…」的落点 |
| --- | --- | --- | --- |
| 目标 | “对同一任务比较两版提示模板，列出通过率…，帮我改好” | 写清单一目标、允许目录与禁止项 | 对象=ADC 采样、DMA 与滑动滤波，范围=仅驱动文件 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：ADC_CR/CFGR/SQR/DR、DMA_CCR… | 只保留 20 行错误窗口与手册页码 |
| 输出 | 自然语言说“输出代码” | 要求 unified diff + 验收命令输出 | 命令 `idf.py set-target esp32s3 && idf.py build` |
| 验收 | “应该可以了” | 可执行断言：输入 0 V/中点/VREF 直流与 1 kHz 正弦… | 失败日志必须原样保留 |

## 嵌入式任务书实例（可直接复制）

```markdown
# 任务书示例：深化：Few-shot diff 风格样本——模板 A/B…
- 硬件：STM32G4 ADC1+DMA / ESP32-S3 ADC1 / RP2040 ADC；引脚与复用：模拟输入引脚、参考电压 VREF+/VDDA、传感器输出阻抗与 RC 抗混叠
- 寄存器/外设：ADC_CR/CFGR/SQR/DR、DMA_CCR/CNDTR/PAR/MAR…
- 时序约束：采样率 10 kSPS，DMA 半缓冲 128 点，滑动平均窗口 8…
- 上下文材料：STM32G4 参考手册 RM0440 指定章节；只读参考文件路径 ./docs/
- 目标：对同一任务比较两版提示模板，列出通过率、返工点与保留/删除字段；围绕「Few-shot…
- 验收：运行 idf.py set-target esp32s3 && idf.py build；输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性/噪声/丢点；注入…
- 证据：diff、命令输出、失败/修复记录、未验证项
- 禁止：改写无关目录、跳过测试、编造寄存器、把密钥放提示词
```

## 判定矩阵

| 检查维度 | 「深化：Few-shot diff 风格样本——模板 A/B…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核 |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核 |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核 |
| 风险样例 | 是否覆盖 VDDA 噪声、采样时间不足高阻源、DMA… | 反例、日志或测试用例 | 通过 / 需复核 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 通过 / 需复核 |

## 反例与纠偏

1. **误区：** 在「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」中把「对同一任务比较两版提示模板，列出通过率、返工点与保留…」当成一句口号，没有写成可执行的验收标准；**纠正：** 改写为“运行 `idf.py set-target esp32s3 && idf.py build` 并通过输入 0 V/中点/VREF 直流与 1 kHz 正弦，检查线性…”，同时留档输出与未覆盖边界。
2. **误区：** 处理「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」时忽略 VDDA 噪声、采样时间不足高阻源、DMA… 的触发条件，只按顺利路径测试；**纠正：** 为「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区：** 撰写「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440；**纠正：** 回到「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」所列官方来源核对版本/章节/日期，把不确定项标为需复核，不写成既成事实。
4. **误区：** 推进「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」时放任范围扩张、密钥进入上下文或无关文件被改写；**纠正：** 对「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区：** 交付「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」时只记录成功结果，不保存失败尝试、耗时与成本口径（对象 STM32G4 ADC1+DMA /…）；**纠正：** 为「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单

- [ ] 已写明「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」的范围、禁止项与完成定义
- [ ] 已核对「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」所用 STM32G4 参考手册 RM0440 的版本/日期并记录核验日期 2026-12-16
- [ ] 已确认「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」关键参数模拟输入引脚、参考电压 VREF+/VDDA… 与 STM32G4 ADC1+DMA / ESP32-S3 ADC1 / RP2040 ADC（ADC 采样、DMA 与滑动滤波） 实际版本一致
- [ ] 已运行「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」的 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据
- [ ] 已为「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」的 VDDA 噪声、采样时间不足高阻源、DMA… 准备失败注入或反例检查
- [ ] 已确认「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」工具权限为最小授权、敏感数据已脱敏、未泄露密钥
- [ ] 已记录「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」的人工耗时/调用次数等成本口径与未解决遗留项
- [ ] 已将「深化：Few-shot diff 风格样本——模板 A/B 对比与评测」与相关页面互链并在团队模板/记录中归档

## 相关页面

- 基础页：[r02-028-few-shot-diff.md](r02-028-few-shot-diff.md)
- 同模块关联：[r02-deepen-016-task-brief-ci-lint-counterexample.md](r02-deepen-016-task-brief-ci-lint-counterexample.md)
- 跨模块阅读 D04：[r02-001-claude-settings-permissions.md](../d04-editor-cli-agents/r02-001-claude-settings-permissions.md)（记录 D02-deepen-028）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-deepen-028）

## 来源与核验日期

以下来源用于「深化：Few-shot diff 风格样本——模板 A/B…」口径核对（记录 D02-deepen-028），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-028）
- ESP-IDF 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-028）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-028）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-028）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-028）

---

**上一篇**：[Few-shot 寄存器配置对照样本——嵌入式任务书实例](./r02-deepen-027-few-shot-register-embedded-brief.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[输出格式：JSON Schema 约束——跨工具规则迁移](./r02-deepen-029-format-json-schema-rules-port.md)
