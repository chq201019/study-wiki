---
title: "深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包——规格变更与影响分析"
description: "规格变更与影响分析：围绕「SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r03-017-spi-dma-prd-adr.md"
manual_ref: "ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040 数据手册 DMA/SPI 章节"
sources:
  - "ESP-IDF ESP32-S3 SPI Flash 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包——规格变更与影响分析

本页从工程落地角度处理「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包——规格变更与影响分析」，重点是把「规格变更与影响分析：围绕「SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包：…」变成可验证的动作、参数与证据，覆盖 ESP32-S3 / STM32G4 / RP2040（SPI DMA…。本页锚点：CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效…」为准（核验日期 2026-12-16，记录 D03-deepen-017）。

## 本页事实速查（D03-deepen-017）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） · 记录 D03-deepen-017 |
| 主题焦点 | 规格变更与影响分析：围绕「SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例 · 记录 D03-deepen-017 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟 <10 µs，传输期间缓冲区不得复用，超时 50 ms；记录… · 记录 D03-deepen-017 |
| 寄存器/事实/环境 | ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR/PAR/MAR 与…；手册依据：ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h… · 记录 D03-deepen-017 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-017 |
| 验收指标 | 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；证据可追溯到需求编号与官方手册章节（D03-deepen-017） · 记录 D03-deepen-017 |
| 适用版本/核验日期 | ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040 数据手册…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-017 |

## 场景拆解与适用边界（D03-deepen-017）

这条页面的唯一标识是 spi-dma-prd-adr-change，主题为「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包——规格变更与影响分析」。它强调先写清范围与禁止项，再用规格变更与影响分析：围绕「SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包：… 驱动实现，避免把 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期… 的未验证假设写成既成事实。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D03-deepen-017）。对 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期… 而言，特别要检查栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未 clean… 与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D03-deepen-017）。

记录 D03-deepen-017 的复核提示：把 ESP-IDF ESP32-S3 SPI Flash 文档的章节号、本地命令输出与失败样本放在同一证据目录；涉及规格变更与影响分析：围绕「SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包：… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 spi-dma-prd-adr-change。

## 关键要点与操作口径（D03-deepen-017）

1. **目标与边界。** 围绕「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包——规格变更与影响分析」，本页把「规格变更与影响分析：围绕「SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 SPI DMA 传输与缓冲区生命周期的规格、任务拆解、实现与验收证据（D03-deepen-017），不顺手改写无关模块。在 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） 上执行前先固定版本与基线：CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D03-deepen-017）。本页记录 D03-deepen-017 要求把「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 SPI Flash 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D03-deepen-017）。长材料只保留与「规格变更与影响分析：围绕「SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据不进入主提示词。本页记录 D03-deepen-017 要求把「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 本页涉及的事实字段包括 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟… 与 ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D03-deepen-017）。涉及 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） 的运行环境与版本前提（ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D03-deepen-017）。本页记录 D03-deepen-017 要求把「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 落地「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包——规格变更与影响分析」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包——规格变更与影响分析」的结果。本页记录 D03-deepen-017 要求把「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验收证据必须覆盖发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；证据可追溯到需求编号与官方手册章节…：发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D03-deepen-017）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包——规格变更与影响分析」的遗留清单中跟踪到关闭；证据存放位置统一。本页记录 D03-deepen-017 要求把「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 在「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包——规格变更与影响分析」中最容易踩的坑是栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未 clean/invalidate、未按 4…；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 SPI Flash 文档对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D03-deepen-017）。对于 D03-deepen-017，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「规格变更与影响分析：围绕「SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D03-deepen-017）。本页记录 D03-deepen-017 要求把「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 将本页的规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（SPI DMA 传输与缓冲区生命周期） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D03-deepen-017）。换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D03-deepen-017）。围绕 D03-deepen-017 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。

## 规格模板（D03-deepen-017）

```markdown
# PRD + ADR 规格包（记录 D03-deepen-017）
## 背景与目标
- 目标：SPI DMA 传输与缓冲区生命周期 在 ESP32-S3 / STM32G4 / RP2040 上可重复验证
- 非目标：不修改与「规格变更与影响分析：围绕「SPI DMA…」无关的模块
## 需求字段
- 引脚：CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA…
- 寄存器：ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以…
- 手册依据：ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4…
- 时序：DMA 传输 1 KB ≤1 ms，完成中断延迟 <10 µs，传输期间缓冲区不得复用，超时…
## ADR-001：方案选择（D03-deepen-017）
- 状态：规格变更与影响分析
- 决策：厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯轮询 / 阻塞延时 / 未经验证的第三方库
- 后果：需补上板测试；若 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲… 出现则回滚到基线提交
## 验收与证据
- 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效
- 寄存器地址/位域逐条附手册章节与版本，未核验项标注待上板/待手册核对
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-017）

| 阶段 | 「深化：SPI DMA 传输与缓冲区生命周期 PRD 与…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h… | 记录 D03-deepen-017 |
| Plan | 先核对 ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-017 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-017 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-017 |
| Verify | 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA…；人工复核栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲… | 记录 D03-deepen-017 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部 RAM（D03-deepen-017） |
| 寄存器/地址/位域 | ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR/PAR/MAR 与 SPI_CR2…（D03-deepen-017） |
| 时序约束 | DMA 传输 1 KB ≤1 ms，完成中断延迟 <10 µs，传输期间缓冲区不得复用，超时 50 ms（D03-deepen-017） |
| 手册依据与版本 | ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040 数据手册 DMA/SPI 章节（D03-deepen-017） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-017） |

## 检查维度对照表（D03-deepen-017）

| 检查维度 | 「深化：SPI DMA 传输与缓冲区生命周期 PRD 与…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-017） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-017） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-017） |
| 风险样例 | 是否覆盖栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未… | 反例、日志或测试用例 | 记录 D03-deepen-017 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-017 |

## 反模式与修正（D03-deepen-017）

1. **误区（D03-deepen-017）：** 在「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR…」中把「规格变更与影响分析：围绕「SPI DMA 传输与缓冲区生命周期 PRD 与…」当成口号，没有写成可执行验收标准（D03-deepen-017）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA…，留档输出与未覆盖边界。
2. **误区（D03-deepen-017）：** 处理「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR…」时忽略栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache… 的触发条件，只按顺利路径测试（D03-deepen-017）；**纠正：** 为 D03-deepen-017 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-017）：** 撰写「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D03-deepen-017）；**纠正：** 回到 D03-deepen-017 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-deepen-017）：** 推进「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-017）；**纠正：** 对 D03-deepen-017 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-017）：** 交付「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-017）；**纠正：** 为 D03-deepen-017 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单（D03-deepen-017）

- [ ] 已写明「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR…」的范围、禁止项与完成定义（D03-deepen-017）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-017）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D03-deepen-017）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-017）
- [ ] 已为栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache… 准备失败注入或反例检查（D03-deepen-017）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-017）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-017）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-017）

## 相关页面与深化（D03-deepen-017）

- 基础页：[r03-017-spi-dma-prd-adr.md](r03-017-spi-dma-prd-adr.md)
- 同模块关联：[r03-deepen-002-i2c-sensor-prd-adr-evidence.md](r03-deepen-002-i2c-sensor-prd-adr-evidence.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-deepen-017）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-deepen-017）

## 来源核验（D03-deepen-017）

以下来源用于「深化：SPI DMA 传输与缓冲区生命周期 PRD 与 ADR…」口径核对（记录 D03-deepen-017），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）

---

**上一篇**：[SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退与规格修订](./r03-deepen-016-spi-dma-contract-rollback.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SPI DMA 传输与缓冲区生命周期验收标准与任务拆解——验收证据链与追踪矩阵](./r03-deepen-018-spi-dma-acceptance-evidence.md)
