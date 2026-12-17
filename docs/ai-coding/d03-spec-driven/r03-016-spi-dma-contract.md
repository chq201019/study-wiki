---
title: "SPI DMA 传输与缓冲区生命周期 接口契约规格：R03 总线驱动规格与验收"
description: "为 SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040）编写 接口契约规格：接口契约、寄存器/引脚映射、错误码与超时契约、schema；寄存器/引脚/时序逐条附官方手册章节与版本，走通 Spec→P（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r03", "规格驱动开发", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040 数据手册 DMA/SPI 章节"
sources:
  - "ESP-IDF ESP32-S3 SPI Flash 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# SPI DMA 传输与缓冲区生命周期 接口契约规格：R03 总线驱动规格与验收

面对「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03 总线驱动规格与验收」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「为 SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040）编写…」展开。 本页锚点：CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效…」为准（核验日期 2026-12-16，记录 D03-new-016）。

## 对象、参数与验收锚点（D03-new-016）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） · 记录 D03-new-016 |
| 主题焦点 | 为 SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040）编写 接口契约规格：接口契约、寄存器/引脚映射、错误码与超时契约、schema；寄存器/引脚/时序逐条附官方手册章节与版本… · 记录 D03-new-016 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟 <10 µs，传输期间缓冲区不得复用，超时 50 ms；记录 D03-new-016 · 记录 D03-new-016 |
| 寄存器/事实/环境 | ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR/PAR/MAR 与…；手册依据：ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h… · 记录 D03-new-016 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-016 |
| 验收指标 | 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；证据可追溯到需求编号与官方手册章节（D03-new-016） · 记录 D03-new-016 |
| 适用版本/核验日期 | ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040 数据手册…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-016 |

## 场景拆解与适用边界（D03-new-016）

以 spi-dma-contract 为检索标识的这篇 R03 页面聚焦「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03 总线驱动规格与验收」。读者应先看对象 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期… 与验收命令 idf.py set-target esp32s3 && idf.py build，再按 为 SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040）编写… 组织上下文，把每一步输出与官方文档章节一起归档（记录 D03-new-016）。

本页 spi-dma-contract 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及 为 SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040）编写… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 SPI Flash 文档 核对并标注验证方式（记录 D03-new-016）。

记录 D03-new-016 的复核提示：把 ESP-IDF ESP32-S3 SPI Flash 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 为 SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040）编写… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 spi-dma-contract。

## 方法要点（8 条）（D03-new-016）

1. **目标与边界。** 处理「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03 总线驱动规格与验收」时先把「为 SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040…」的完成定义写清：发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。 本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期），先对照 ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040… 确认前提，再决定采用哪条命令、模板或规格（记录 D03-new-016）。 围绕 D03-new-016 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-016）。
2. **输入与上下文。** 为「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03 总线驱动规格与验收」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 SPI Flash 文档 为主来源，ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR… 作为核对字段与反例来源。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「为 SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040…」直接相关的片段（记录 D03-new-016）。 本页记录 D03-new-016 要求把「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 关键事实以 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D03-new-016）。 在本页场景下，先确认 ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040… 与硬件/仓库实际版本一致，再引用 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D03-new-016）。 对于 D03-new-016，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-016）。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「为 SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「SPI DMA 传输与缓冲区生命周期 的规格、任务拆解、实现与验收证据（D03-new-016）」的原始目标重新拆分。 围绕 D03-new-016 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-016）。
5. **验证与证据。** 对「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03 总线驱动规格与验收」的验收要把 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（SPI DMA 传输与缓冲区生命周期）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D03-new-016）。 本页记录 D03-new-016 要求把「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 风险侧重点检查 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未 clean/invalidate、未按 4… 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D03-new-016）。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 SPI Flash 文档 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D03-new-016）。 本页记录 D03-new-016 要求把「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 执行「为 SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行（记录 D03-new-016）。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D03-new-016）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 对于 D03-new-016，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-016）。
8. **复盘与迁移。** 复盘「为 SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D03-new-016）。 本页记录 D03-new-016 要求把「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 规格模板（D03-new-016）

```yaml
# R03 接口契约（记录 D03-new-016）：SPI DMA 传输与缓冲区生命周期 接口契约规格：R03 总线驱动规格与验收
spec_id: R03-D03-016
interface:
  chip: "ESP32-S3 / STM32G4 / RP2040"
  pins: "CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…"
  registers: "ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5…"
  manual_ref: "ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节…"
  timing: "DMA 传输 1 KB ≤1 ms，完成中断延迟 <10 µs，传输期间缓冲区不得复用，超时 50 ms"
  error_contract:
    codes: [E_TIMEOUT, E_INVALID_ARG, E_BUSY, E_NACK, E_HW_FAULT]
    timeout_ms: 10
    retry: 3
acceptance:
  - id: AC-345
    given: "目标板、SDK 与手册版本已记录在 D03-new-016"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效"
  - id: AC-346
    given: "注入 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache…"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h…"]
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-016）

| 阶段 | 「SPI DMA 传输与缓冲区生命周期 接口契约规格…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h… | 记录 D03-new-016 |
| Plan | 先核对 ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-016 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-016 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-016 |
| Verify | 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA…；人工复核 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲… | 记录 D03-new-016 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部 RAM（D03-new-016） |
| 寄存器/地址/位域 | ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR/PAR/MAR 与 SPI_CR2…（D03-new-016） |
| 时序约束 | DMA 传输 1 KB ≤1 ms，完成中断延迟 <10 µs，传输期间缓冲区不得复用，超时 50 ms（D03-new-016） |
| 手册依据与版本 | ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040 数据手册 DMA/SPI 章节（D03-new-016） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-016） |

## 风险与证据矩阵（D03-new-016）

| 检查维度 | 「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-016） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-016） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-016） |
| 风险样例 | 是否覆盖 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未… | 反例、日志或测试用例 | 记录 D03-new-016 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-016 |

## 常见误区（D03-new-016）

1. **误区（D03-new-016）：** 在「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03…」中把「为 SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4…」当成口号，没有写成可执行验收标准（D03-new-016）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA…，留档输出与未覆盖边界。
2. **误区（D03-new-016）：** 处理「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03…」时忽略 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache… 的触发条件，只按顺利路径测试（D03-new-016）；**纠正：** 为 D03-new-016 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-016）：** 撰写「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D03-new-016）；**纠正：** 回到 D03-new-016 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-016）：** 推进「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-016）；**纠正：** 对 D03-new-016 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-016）：** 交付「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-016）；**纠正：** 为 D03-new-016 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D03-new-016）

- [ ] 已写明「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03 总线驱动规格与验收」的范围、禁止项与完成定义（D03-new-016）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档 的版本/章节并记录核验日期 2026-12-16（D03-new-016）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D03-new-016）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-016）
- [ ] 已为 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache… 准备失败注入或反例检查（D03-new-016）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-016）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-016）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D03-new-016）

## 关联阅读（D03-new-016）

- R03 配套深化页：[r03-deepen-016-spi-dma-contract-rollback.md](r03-deepen-016-spi-dma-contract-rollback.md)
- 同模块关联：[r03-012-spi-flash-cmd-acceptance.md](r03-012-spi-flash-cmd-acceptance.md)（记录 D03-new-016）
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-016）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-016）

## 资料来源（D03-new-016）

以下来源用于「SPI DMA 传输与缓冲区生命周期 接口契约规格：R03…」口径核对（记录 D03-new-016），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）
