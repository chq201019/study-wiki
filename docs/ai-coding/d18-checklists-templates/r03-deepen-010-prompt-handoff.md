---
title: "深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档"
description: "交接与知识库归档：围绕「提示模板与反例库：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r03", "清单与模板库", "深化"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R03
base_page: "d18-checklists-templates/r03-010-prompt.md"
sources:
  - "ESP-IDF ESP32-S3 SPI Flash 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档

本页从工程落地角度处理「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」，重点是把「交接与知识库归档：围绕「提示模板与反例库：R03 总线场景实战」补充失败证据、对比维度…」变成可验证的动作、参数与证据，覆盖 ESP32-S3 / STM32G4 / RP2040（SPI DMA…。 本页锚点：CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效…」为准（核验日期 2026-12-16，记录 D18-deepen-010）。

## 输入与约束锚点（D18-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） · 记录 D18-deepen-010 |
| 主题焦点 | 交接与知识库归档：围绕「提示模板与反例库：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录 · 记录 D18-deepen-010 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟 <10 µs，传输期间缓冲区不得复用，超时 50 ms；记录… · 记录 D18-deepen-010 |
| 寄存器/事实/环境 | ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR/PAR/MAR 与…；手册依据：ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h… · 记录 D18-deepen-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D18-deepen-010 |
| 验收指标 | 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；证据可追溯到需求编号与官方手册章节（D18-deepen-010） · 记录 D18-deepen-010 |
| 适用版本/核验日期 | ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040 数据手册…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D18-deepen-010 |

## 场景拆解与适用边界（D18-deepen-010）

prompt-handoff 页面（D18-deepen-010）回答的核心问题是：如何把「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」变成可验收的工程动作。答案包括固定对象 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期…、准备 ESP-IDF ESP32-S3 SPI Flash 文档 章节、记录命令与 diff，以及把 交接与知识库归档：围绕「提示模板与反例库：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录 纳入清单。

团队复用时，把 prompt-handoff 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未 clean…、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D18-deepen-010），避免同类问题在 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期… 上重复出现。

场景补充（prompt-handoff）：对象为 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期…，当前核验的版本与日期是 ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D18-deepen-010） 记录，超过上限先缩小任务或压缩上下文（记录 D18-deepen-010）。

## 核心结论（D18-deepen-010）

1. **目标与边界。** 围绕「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」，本页把「交接与知识库归档：围绕「提示模板与反例库：R03 总线场景实战」补充失败证据、对比维度…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 SPI DMA 传输与缓冲区生命周期 的规格、任务拆解、实现与验收证据（D18-deepen-010），不顺手改写无关模块。 在 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） 上执行前先固定版本与基线：CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D18-deepen-010）。 本页记录 D18-deepen-010 要求把「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 为「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 SPI Flash 文档 为主来源，ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR… 作为核对字段与反例来源。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」的每次判断都能回溯到原始证据。 本页记录 D18-deepen-010 要求把「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 参数侧先记录 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟…；涉及寄存器或配置字段时按 ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D18-deepen-010）。 在本页场景下，先确认 ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040… 与硬件/仓库实际版本一致，再引用 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D18-deepen-010）。 对于 D18-deepen-010，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「交接与知识库归档：围绕「提示模板与反例库：R03 总线场景实战」补充失败证据、对比维度…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」的结果。 本页记录 D18-deepen-010 要求把「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验收证据必须覆盖 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；证据可追溯到需求编号与官方手册章节…：发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D18-deepen-010）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」的遗留清单中跟踪到关闭；证据存放位置统一。 本页记录 D18-deepen-010 要求把「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 风险侧重点检查 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未 clean/invalidate、未按 4… 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D18-deepen-010）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「交接与知识库归档：围绕「提示模板与反例库：R03 总线场景实战」补充失败证据、对比维度…」补一条回归用例。 在 D18-deepen-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「交接与知识库归档：围绕「提示模板与反例库：R03 总线场景实战」补充失败证据、对比维度…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D18-deepen-010）。 本页记录 D18-deepen-010 要求把「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（SPI DMA 传输与缓冲区生命周期） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D18-deepen-010）。 本页结论只适用于已核验的 ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D18-deepen-010）。 围绕 D18-deepen-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。

## 模板与检查清单（D18-deepen-010）

```markdown
# R03 清单模板（记录 D18-deepen-010）
- [ ] 范围与禁止项已写清：交接与知识库归档：围绕「提示模板与反例库：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录
- [ ] 对象版本已记录：ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期）
- [ ] 引脚/寄存器/时序已对照来源：CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms…
- [ ] 主验证命令可运行：`idf.py set-target esp32s3 && idf.py build`
- [ ] 失败注入覆盖：栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未 clean…
- [ ] 证据归档：命令输出 + diff + 日志/波形 + 来源日期
- [ ] 权限最小化与数据脱敏已确认
- [ ] 验收结论：通过 / 需复核 / 驳回（附负责人与日期）
```

| 模板字段 | 必填/可选 | 填写口径 | 证据位置（D18-deepen-010） |
| --- | --- | --- | --- |
| 目标与边界 | 必填 | 单一目标+禁止项 | 任务卡（D18-deepen-010） |
| 环境与版本 | 必填 | OS/工具/芯片/手册版本 | 页内事实表 |
| 验收命令 | 必填 | 可复跑且附退出码 | 命令日志 |
| 风险与回滚 | 必填 | 失败注入+回滚提交 | 记录 D18-deepen-010 |

## 记录与判定表（D18-deepen-010）

| 检查维度 | 「深化：提示模板与反例库：R03 总线场景实战——交接与知识库…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D18-deepen-010） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D18-deepen-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D18-deepen-010） |
| 风险样例 | 是否覆盖 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未… | 反例、日志或测试用例 | 记录 D18-deepen-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D18-deepen-010 |

## 误区对照（D18-deepen-010）

1. **误区（D18-deepen-010）：** 在「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」中把「交接与知识库归档：围绕「提示模板与反例库：R03 总线场景实战」补充失败证据…」当成口号，没有写成可执行验收标准（D18-deepen-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA…，留档输出与未覆盖边界。
2. **误区（D18-deepen-010）：** 处理「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」时忽略 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache… 的触发条件，只按顺利路径测试（D18-deepen-010）；**纠正：** 为 D18-deepen-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D18-deepen-010）：** 撰写「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D18-deepen-010）；**纠正：** 回到 D18-deepen-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D18-deepen-010）：** 推进「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」时放任范围扩张、密钥进入上下文或无关文件被改写（D18-deepen-010）；**纠正：** 对 D18-deepen-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D18-deepen-010）：** 交付「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」时只记录成功结果，不保存失败尝试、耗时与成本口径（D18-deepen-010）；**纠正：** 为 D18-deepen-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D18-deepen-010）

- [ ] 已写明「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」的范围、禁止项与完成定义（D18-deepen-010）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档 的版本/章节并记录核验日期 2026-12-16（D18-deepen-010）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D18-deepen-010）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D18-deepen-010）
- [ ] 已为 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache… 准备失败注入或反例检查（D18-deepen-010）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D18-deepen-010）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D18-deepen-010）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D18-deepen-010）

## 延伸阅读（D18-deepen-010）

- R03 基础页：[r03-010-prompt.md](r03-010-prompt.md)
- 同模块关联：[r03-deepen-005-debug-template.md](r03-deepen-005-debug-template.md)（记录 D18-deepen-010）
- 跨模块阅读 D01：[r03-001-tool-01-selection.md](../d01-overview-tools/r03-001-tool-01-selection.md)（记录 D18-deepen-010）
- 专栏入口：[index.mdx](../index.mdx)（记录 D18-deepen-010）

## 来源（D18-deepen-010）

以下来源用于「深化：提示模板与反例库：R03 总线场景实战——交接与知识库归档」口径核对（记录 D18-deepen-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-010）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-010）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-010）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-010）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-010）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-010）
