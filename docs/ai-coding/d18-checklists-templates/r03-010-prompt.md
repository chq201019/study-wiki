---
title: "提示模板与反例库：R03 总线场景实战"
description: "任务书五件套、结构化输出、few-shot 与反例对照模板；围绕 SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r03", "清单与模板库", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 SPI Flash 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 提示模板与反例库：R03 总线场景实战

「提示模板与反例库：R03 总线场景实战」面向需要交付结果的读者：读完应能说清对象 ESP32-S3 / STM32G4 / RP2040（SPI DMA…、关键参数与如何证明结果正确。 本页锚点：CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效…」为准（核验日期 2026-12-16，记录 D18-new-010）。

## 对象、参数与验收锚点（D18-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） · 记录 D18-new-010 |
| 主题焦点 | 任务书五件套、结构化输出、few-shot 与反例对照模板；围绕 SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据 · 记录 D18-new-010 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟 <10 µs，传输期间缓冲区不得复用，超时 50 ms；记录 D18-new-010 · 记录 D18-new-010 |
| 寄存器/事实/环境 | ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR/PAR/MAR 与…；手册依据：ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h… · 记录 D18-new-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D18-new-010 |
| 验收指标 | 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；证据可追溯到需求编号与官方手册章节（D18-new-010） · 记录 D18-new-010 |
| 适用版本/核验日期 | ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040 数据手册…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D18-new-010 |

## 场景拆解与适用边界（D18-new-010）

以 prompt 为检索标识的这篇 R03 页面聚焦「提示模板与反例库：R03 总线场景实战」。读者应先看对象 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期… 与验收命令 idf.py set-target esp32s3 && idf.py build，再按 任务书五件套、结构化输出、few-shot 与反例对照模板；围绕 SPI DMA 传输与缓冲区生命周期… 组织上下文，把每一步输出与官方文档章节一起归档。

若要把本页 prompt 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未 clean… 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（记录 D18-new-010）。

记录 D18-new-010 的复核提示：把 ESP-IDF ESP32-S3 SPI Flash 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 任务书五件套、结构化输出、few-shot 与反例对照模板；围绕 SPI DMA 传输与缓冲区生命周期… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 prompt。

## 方法要点（8 条）（D18-new-010）

1. **目标与边界。** 「提示模板与反例库：R03 总线场景实战」的目标不是堆叠术语，而是把「任务书五件套、结构化输出、few-shot 与反例对照模板；围绕 SPI DMA…」变成可复跑的动作、参数与证据，默认只改允许目录。 在 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） 上执行前先固定版本与基线：CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D18-new-010）。 在 D18-new-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D18-new-010）。
2. **输入与上下文。** 为「提示模板与反例库：R03 总线场景实战」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 SPI Flash 文档 为主来源，ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR… 作为核对字段与反例来源。 长材料只保留与「任务书五件套、结构化输出、few-shot 与反例对照模板；围绕 SPI DMA…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词。 本页记录 D18-new-010 要求把「提示模板与反例库：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 参数侧先记录 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟…；涉及寄存器或配置字段时按 ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D18-new-010）。 在本页场景下，先确认 ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040… 与硬件/仓库实际版本一致，再引用 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D18-new-010）。 本页记录 D18-new-010 要求把「提示模板与反例库：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「任务书五件套、结构化输出、few-shot 与反例对照模板；围绕 SPI DMA…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「SPI DMA 传输与缓冲区生命周期 的规格、任务拆解、实现与验收证据（D18-new-010）」的原始目标重新拆分。 在 D18-new-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D18-new-010）。
5. **验证与证据。** 验收证据必须覆盖 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；证据可追溯到需求编号与官方手册章节…：发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D18-new-010）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D18-new-010）。 在 D18-new-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D18-new-010）。
6. **风险与反例。** 最常见失误是把 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未 clean/invalidate、未按 4… 当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D18-new-010）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「任务书五件套、结构化输出、few-shot 与反例对照模板；围绕 SPI DMA…」补一条回归用例。 本页记录 D18-new-010 要求把「提示模板与反例库：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「提示模板与反例库：R03 总线场景实战」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D18-new-010）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 对于 D18-new-010，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
8. **复盘与迁移。** 交付后在记录中写清「提示模板与反例库：R03 总线场景实战」的适用边界、任务书五件套、结构化输出、few-shot 与反例对照模板；围绕 SPI DMA… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 跨工具或跨版本迁移前，把「任务书五件套、结构化输出、few-shot 与反例对照模板；围绕 SPI DMA…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 在 D18-new-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D18-new-010）。

## 模板与检查清单（D18-new-010）

```markdown
# R03 清单模板（记录 D18-new-010）
- [ ] 范围与禁止项已写清：任务书五件套、结构化输出、few-shot 与反例对照模板；围绕 SPI DMA 传输与缓冲区生命周期（ESP32-S3 /…
- [ ] 对象版本已记录：ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期）
- [ ] 引脚/寄存器/时序已对照来源：CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms…
- [ ] 主验证命令可运行：`idf.py set-target esp32s3 && idf.py build`
- [ ] 失败注入覆盖：栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未 clean…
- [ ] 证据归档：命令输出 + diff + 日志/波形 + 来源日期
- [ ] 权限最小化与数据脱敏已确认
- [ ] 验收结论：通过 / 需复核 / 驳回（附负责人与日期）
```

| 模板字段 | 必填/可选 | 填写口径 | 证据位置（D18-new-010） |
| --- | --- | --- | --- |
| 目标与边界 | 必填 | 单一目标+禁止项 | 任务卡（D18-new-010） |
| 环境与版本 | 必填 | OS/工具/芯片/手册版本 | 页内事实表 |
| 验收命令 | 必填 | 可复跑且附退出码 | 命令日志 |
| 风险与回滚 | 必填 | 失败注入+回滚提交 | 记录 D18-new-010 |

## 风险与证据矩阵（D18-new-010）

| 检查维度 | 「提示模板与反例库：R03 总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D18-new-010） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D18-new-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D18-new-010） |
| 风险样例 | 是否覆盖 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未… | 反例、日志或测试用例 | 记录 D18-new-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D18-new-010 |

## 常见误区（D18-new-010）

1. **误区（D18-new-010）：** 在「提示模板与反例库：R03 总线场景实战」中把「任务书五件套、结构化输出、few-shot 与反例对照模板；围绕 SPI DMA…」当成口号，没有写成可执行验收标准（D18-new-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA…，留档输出与未覆盖边界。
2. **误区（D18-new-010）：** 处理「提示模板与反例库：R03 总线场景实战」时忽略 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache… 的触发条件，只按顺利路径测试（D18-new-010）；**纠正：** 为 D18-new-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D18-new-010）：** 撰写「提示模板与反例库：R03 总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D18-new-010）；**纠正：** 回到 D18-new-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D18-new-010）：** 推进「提示模板与反例库：R03 总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D18-new-010）；**纠正：** 对 D18-new-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D18-new-010）：** 交付「提示模板与反例库：R03 总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D18-new-010）；**纠正：** 为 D18-new-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D18-new-010）

- [ ] 已写明「提示模板与反例库：R03 总线场景实战」的范围、禁止项与完成定义（D18-new-010）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档 的版本/章节并记录核验日期 2026-12-16（D18-new-010）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D18-new-010）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D18-new-010）
- [ ] 已为 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache… 准备失败注入或反例检查（D18-new-010）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D18-new-010）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D18-new-010）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D18-new-010）

## 关联阅读（D18-new-010）

- R03 配套深化页：[r03-deepen-010-prompt-handoff.md](r03-deepen-010-prompt-handoff.md)
- 同模块关联：[r03-002-spec.md](r03-002-spec.md)（记录 D18-new-010）
- 跨模块阅读 D01：[r03-001-tool-01-selection.md](../d01-overview-tools/r03-001-tool-01-selection.md)（记录 D18-new-010）
- 专栏入口：[index.mdx](../index.mdx)（记录 D18-new-010）

## 资料来源（D18-new-010）

以下来源用于「提示模板与反例库：R03 总线场景实战」口径核对（记录 D18-new-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-010）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-010）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-010）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-010）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-010）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-010）
