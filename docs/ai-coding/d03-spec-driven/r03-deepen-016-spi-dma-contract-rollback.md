---
title: "深化：SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退与规格修订"
description: "失败回退与规格修订：围绕「SPI DMA 传输与缓冲区生命周期接口契约规格：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r03-016-spi-dma-contract.md"
manual_ref: "ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040 数据手册 DMA/SPI 章节"
sources:
  - "ESP-IDF ESP32-S3 SPI Flash 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退与规格修订

本页解决「深化：SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退与规格修订」中的具体环节——「失败回退与规格修订：围绕「SPI DMA 传输与缓冲区生命周期接口契约规格：…」，所有建议都落到命令、表格、代码块或检查项上。本页锚点：CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效…」为准（核验日期 2026-12-16，记录 D03-deepen-016）。

## 本页锚点与事实参数（D03-deepen-016）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） · 记录 D03-deepen-016 |
| 主题焦点 | 失败回退与规格修订：围绕「SPI DMA 传输与缓冲区生命周期接口契约规格：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例 · 记录 D03-deepen-016 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟 <10 µs，传输期间缓冲区不得复用，超时 50 ms；记录… · 记录 D03-deepen-016 |
| 寄存器/事实/环境 | ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR/PAR/MAR 与…；手册依据：ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h… · 记录 D03-deepen-016 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-016 |
| 验收指标 | 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；证据可追溯到需求编号与官方手册章节（D03-deepen-016） · 记录 D03-deepen-016 |
| 适用版本/核验日期 | ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040 数据手册…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-016 |

## 场景拆解与适用边界（D03-deepen-016）

页面 spi-dma-contract-rollback（D03-deepen-016）讨论的主题是「深化：SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退与规格修订」。实际落地时，把失败回退与规格修订：围绕「SPI DMA 传输与缓冲区生命周期接口契约规格：… 写成任务卡与检查项，并让所有结论都能回到 ESP-IDF ESP32-S3 SPI Flash 文档的当前版本与日期。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则执行失败回退与规格修订：围绕「SPI DMA 传输与缓冲区生命周期接口契约规格：…。若出现栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未 clean…，停止叠加补丁，回到最小复现并对照官方来源修正（编号 spi-dma-contract-rollback）。

场景补充（spi-dma-contract-rollback）：对象为 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期…，当前核验的版本与日期是 ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-016） 记录，超过上限先缩小任务或压缩上下文（记录 D03-deepen-016）。

## 核心要点（D03-deepen-016）

1. **目标与边界。** 围绕「深化：SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退与规格修订」，本页把「失败回退与规格修订：围绕「SPI DMA 传输与缓冲区生命周期接口契约规格：…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 SPI DMA 传输与缓冲区生命周期的规格、任务拆解、实现与验收证据（D03-deepen-016），不顺手改写无关模块。在 ESP32-S3 / STM32G4 / RP2040（SPI DMA 传输与缓冲区生命周期） 上执行前先固定版本与基线：CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D03-deepen-016）。本页记录 D03-deepen-016 要求把「深化：SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退与规格修订」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 为「深化：SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退与规格修订」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 SPI Flash 文档为主来源，ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR… 作为核对字段与反例来源。把未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据排除在主上下文之外，用文件路径和行号按需引用，保证「深化：SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退与规格修订」的每次判断都能回溯到原始证据。本页记录 D03-deepen-016 要求把「深化：SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退与规格修订」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 本页涉及的事实字段包括 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟… 与 ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D03-deepen-016）。在本页场景下，先确认 ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040… 与硬件/仓库实际版本一致，再引用 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部…；DMA 传输 1 KB ≤1 ms，完成中断延迟… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D03-deepen-016）。在 D03-deepen-016 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-016）。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「失败回退与规格修订：围绕「SPI DMA 传输与缓冲区生命周期接口契约规格：…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D03-deepen-016）。在 D03-deepen-016 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-016）。
5. **验证与证据。** 验收证据必须覆盖发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；证据可追溯到需求编号与官方手册章节…：发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D03-deepen-016）。复验时对照验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D03-deepen-016）。本页记录 D03-deepen-016 要求把「深化：SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退与规格修订」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 风险侧重点检查栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未 clean/invalidate、未按 4… 与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D03-deepen-016）。反例：把规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-deepen-016）。对于 D03-deepen-016，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「失败回退与规格修订：围绕「SPI DMA 传输与缓冲区生命周期接口契约规格：…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-016）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。在 D03-deepen-016 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-016）。
8. **复盘与迁移。** 将本页的规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（SPI DMA 传输与缓冲区生命周期） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D03-deepen-016）。跨工具或跨版本迁移前，把「失败回退与规格修订：围绕「SPI DMA 传输与缓冲区生命周期接口契约规格：…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。围绕 D03-deepen-016 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。

## 规格模板（D03-deepen-016）

```yaml
#  接口契约（记录 D03-deepen-016）：深化：SPI DMA 传输与缓冲区生命周期 接口契约规格——失败回退与规格修订
spec_id: 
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
  - id: AC-375
    given: "目标板、SDK 与手册版本已记录在 D03-deepen-016"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA 完成前未被释放且缓存已失效"
  - id: AC-376
    given: "注入 栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache…"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h…"]
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-016）

| 阶段 | 「深化：SPI DMA 传输与缓冲区生命周期…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：SPI DMA 传输与缓冲区生命周期（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h… | 记录 D03-deepen-016 |
| Plan | 先核对 ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-016 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-016 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-016 |
| Verify | 发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA…；人工复核栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲… | 记录 D03-deepen-016 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA 缓冲区地址对齐与是否放在内部 RAM（D03-deepen-016） |
| 寄存器/地址/位域 | ESP32-S3 GDMA 与 SPI2 控制器（GDMA 基址 0x6003A000，寄存器以 ESP-IDF v5.5 gdma_reg.h 为准）；STM32G4 DMA_CCR/CNDTR/PAR/MAR 与 SPI_CR2…（D03-deepen-016） |
| 时序约束 | DMA 传输 1 KB ≤1 ms，完成中断延迟 <10 µs，传输期间缓冲区不得复用，超时 50 ms（D03-deepen-016） |
| 手册依据与版本 | ESP32-S3 TRM GDMA/SPI 章节与 ESP-IDF v5.5 gdma_reg.h/spi_reg.h；STM32G4 RM0440 DMA/SPI 章节；RP2040 数据手册 DMA/SPI 章节（D03-deepen-016） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-016） |

## 对照表与判定矩阵（D03-deepen-016）

| 检查维度 | 「深化：SPI DMA 传输与缓冲区生命周期…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-016） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-016） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-016） |
| 风险样例 | 是否覆盖栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache 未… | 反例、日志或测试用例 | 记录 D03-deepen-016 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-016 |

## 常见误区与纠正（D03-deepen-016）

1. **误区（D03-deepen-016）：** 在「深化：SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退…」中把「失败回退与规格修订：围绕「SPI DMA 传输与缓冲区生命周期接口契约规格…」当成口号，没有写成可执行验收标准（D03-deepen-016）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过发送 4 KB 递增图案校验完整性，注入传输错误/中止，检查缓冲区在 DMA…，留档输出与未覆盖边界。
2. **误区（D03-deepen-016）：** 处理「深化：SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退…」时忽略栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache… 的触发条件，只按顺利路径测试（D03-deepen-016）；**纠正：** 为 D03-deepen-016 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-016）：** 撰写「深化：SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D03-deepen-016）；**纠正：** 回到 D03-deepen-016 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-deepen-016）：** 推进「深化：SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-016）；**纠正：** 对 D03-deepen-016 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-016）：** 交付「深化：SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-016）；**纠正：** 为 D03-deepen-016 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D03-deepen-016）

- [ ] 已写明「深化：SPI DMA 传输与缓冲区生命周期接口契约规格——失败回退与规格修订」的范围、禁止项与完成定义（D03-deepen-016）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-016）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 与 3.3 V 供电，注明 DMA… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D03-deepen-016）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-016）
- [ ] 已为栈缓冲区出作用域、CPU 与 DMA 同时写同一缓冲、D-Cache… 准备失败注入或反例检查（D03-deepen-016）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-016）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-016）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-016）

## 延伸阅读（D03-deepen-016）

- 基础页：[r03-016-spi-dma-contract.md](r03-016-spi-dma-contract.md)
- 同模块关联：[r03-deepen-023-uart-rs485-prd-adr-dualreview.md](r03-deepen-023-uart-rs485-prd-adr-dualreview.md)（记录 D03-deepen-016）
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-deepen-016）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-deepen-016）

## 资料来源与核验（D03-deepen-016）

以下来源用于「深化：SPI DMA 传输与缓冲区生命周期…」口径核对（记录 D03-deepen-016），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-016）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-016）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-016）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-016）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-016）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-016）

---

**上一篇**：[SPI 显示屏初始化与时序验收标准与任务拆解——双模型复核与差异记录](./r03-deepen-015-spi-display-acceptance-dualreview.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SPI DMA 传输与缓冲区生命周期 PRD 与 ADR 规格包——规格变更与影响分析](./r03-deepen-017-spi-dma-prd-adr-change.md)
