---
title: "上线与回滚检查清单：R03 总线场景实战"
description: "构建、备份、发布、验证、观察与回滚步骤；围绕 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据（第2层 R03，核验日期 2026-12-16）。"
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

# 上线与回滚检查清单：R03 总线场景实战

「上线与回滚检查清单：R03 总线场景实战」面向需要交付结果的读者：读完应能说清对象 ESP32-S3 / STM32G4 / RP2040（SPI Flash…、关键参数与如何证明结果正确。 本页锚点：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格）…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…」为准（核验日期 2026-12-16，记录 D18-new-006）。

## 对象、参数与验收锚点（D18-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） · 记录 D18-new-006 |
| 主题焦点 | 构建、备份、发布、验证、观察与回滚步骤；围绕 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据 · 记录 D18-new-006 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时…；记录 D18-new-006 · 记录 D18-new-006 |
| 寄存器/事实/环境 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI；手册依据：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h… · 记录 D18-new-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D18-new-006 |
| 验收指标 | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；证据可追溯到需求编号与官方手册章节（D18-new-006） · 记录 D18-new-006 |
| 适用版本/核验日期 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D18-new-006 |

## 场景拆解与适用边界（D18-new-006）

本页标识 release（记录 D18-new-006）对应的工程场景是：上线与回滚检查清单：R03 总线场景实战。它的价值不在于堆叠术语，而在于把 构建、备份、发布、验证、观察与回滚步骤；围绕 SPI Flash 指令与读写擦除（ESP32-S3 /… 拆成可执行的输入、动作、证据与回滚，并明确 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 上的适用版本与边界。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D18-new-006）。对 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 而言，特别要检查 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D18-new-006）。

场景补充（release）：对象为 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除），当前核验的版本与日期是 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D18-new-006） 记录，超过上限先缩小任务或压缩上下文（记录 D18-new-006）。

## 方法要点（8 条）（D18-new-006）

1. **目标与边界。** 处理「上线与回滚检查清单：R03 总线场景实战」时先把「构建、备份、发布、验证、观察与回滚步骤；围绕 SPI Flash 指令与读写擦除…」的完成定义写清：读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入…；范围之外的优化另开任务并保留基线。 对象是 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除），所有结论都要落到 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D18-new-006）。 对于 D18-new-006，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D18-new-006）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 SPI Flash 文档 的版本/章节/访问记录，以及 ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D18-new-006）。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「构建、备份、发布、验证、观察与回滚步骤；围绕 SPI Flash 指令与读写擦除…」直接相关的片段。 在 D18-new-006 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D18-new-006）。
3. **事实与参数。** 本页涉及的事实字段包括 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程… 与 ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D18-new-006）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D18-new-006。 在 D18-new-006 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D18-new-006）。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「构建、备份、发布、验证、观察与回滚步骤；围绕 SPI Flash 指令与读写擦除…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「SPI Flash 指令与读写擦除 的规格、任务拆解、实现与验收证据（D18-new-006）」的原始目标重新拆分。 在 D18-new-006 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D18-new-006）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D18-new-006）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D18-new-006）。 对于 D18-new-006，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D18-new-006）。
6. **风险与反例。** 风险侧重点检查 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D18-new-006）。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 SPI Flash 文档 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D18-new-006）。 本页记录 D18-new-006 要求把「上线与回滚检查清单：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 执行「构建、备份、发布、验证、观察与回滚步骤；围绕 SPI Flash 指令与读写擦除…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D18-new-006）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 对于 D18-new-006，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D18-new-006）。
8. **复盘与迁移。** 交付后在记录中写清「上线与回滚检查清单：R03 总线场景实战」的适用边界、构建、备份、发布、验证、观察与回滚步骤；围绕 SPI Flash 指令与读写擦除… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D18-new-006）。 围绕 D18-new-006 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。

## 模板与检查清单（D18-new-006）

```markdown
# R03 清单模板（记录 D18-new-006）
- [ ] 范围与禁止项已写清：构建、备份、发布、验证、观察与回滚步骤；围绕 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 /…
- [ ] 对象版本已记录：ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除）
- [ ] 引脚/寄存器/时序已对照来源：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格）…
- [ ] 主验证命令可运行：`idf.py set-target esp32s3 && idf.py build`
- [ ] 失败注入覆盖：未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空
- [ ] 证据归档：命令输出 + diff + 日志/波形 + 来源日期
- [ ] 权限最小化与数据脱敏已确认
- [ ] 验收结论：通过 / 需复核 / 驳回（附负责人与日期）
```

| 模板字段 | 必填/可选 | 填写口径 | 证据位置（D18-new-006） |
| --- | --- | --- | --- |
| 目标与边界 | 必填 | 单一目标+禁止项 | 任务卡（D18-new-006） |
| 环境与版本 | 必填 | OS/工具/芯片/手册版本 | 页内事实表 |
| 验收命令 | 必填 | 可复跑且附退出码 | 命令日志 |
| 风险与回滚 | 必填 | 失败注入+回滚提交 | 记录 D18-new-006 |

## 风险与证据矩阵（D18-new-006）

| 检查维度 | 「上线与回滚检查清单：R03 总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D18-new-006） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D18-new-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D18-new-006） |
| 风险样例 | 是否覆盖 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 | 反例、日志或测试用例 | 记录 D18-new-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D18-new-006 |

## 常见误区（D18-new-006）

1. **误区（D18-new-006）：** 在「上线与回滚检查清单：R03 总线场景实战」中把「构建、备份、发布、验证、观察与回滚步骤；围绕 SPI Flash 指令与读写擦除…」当成口号，没有写成可执行验收标准（D18-new-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4…，留档输出与未覆盖边界。
2. **误区（D18-new-006）：** 处理「上线与回滚检查清单：R03 总线场景实战」时忽略 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 的触发条件，只按顺利路径测试（D18-new-006）；**纠正：** 为 D18-new-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D18-new-006）：** 撰写「上线与回滚检查清单：R03 总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D18-new-006）；**纠正：** 回到 D18-new-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D18-new-006）：** 推进「上线与回滚检查清单：R03 总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D18-new-006）；**纠正：** 对 D18-new-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D18-new-006）：** 交付「上线与回滚检查清单：R03 总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D18-new-006）；**纠正：** 为 D18-new-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D18-new-006）

- [ ] 已写明「上线与回滚检查清单：R03 总线场景实战」的范围、禁止项与完成定义（D18-new-006）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档 的版本/章节并记录核验日期 2026-12-16（D18-new-006）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D18-new-006）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D18-new-006）
- [ ] 已为 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 准备失败注入或反例检查（D18-new-006）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D18-new-006）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D18-new-006）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D18-new-006）

## 关联阅读（D18-new-006）

- R03 配套深化页：[r03-deepen-006-release-checklist.md](r03-deepen-006-release-checklist.md)
- 同模块关联：[r03-009-rules.md](r03-009-rules.md)（记录 D18-new-006）
- 跨模块阅读 D01：[r03-001-tool-01-selection.md](../d01-overview-tools/r03-001-tool-01-selection.md)（记录 D18-new-006）
- 专栏入口：[index.mdx](../index.mdx)（记录 D18-new-006）

## 资料来源（D18-new-006）

以下来源用于「上线与回滚检查清单：R03 总线场景实战」口径核对（记录 D18-new-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-006）
