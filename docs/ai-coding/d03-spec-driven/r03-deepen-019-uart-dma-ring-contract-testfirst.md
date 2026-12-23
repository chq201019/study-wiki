---
title: "深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红绿记录"
description: "测试先行与红绿记录：围绕「UART DMA 与环形缓冲接收接口契约规格：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r03-019-uart-dma-ring-contract.md"
manual_ref: "ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART 章节"
sources:
  - "ESP-IDF ESP32-S3 UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# UART DMA 与环形缓冲接收接口契约规格——测试先行与红绿记录

本页从工程落地角度处理「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红绿记录」，重点是把「测试先行与红绿记录：围绕「UART DMA 与环形缓冲接收接口契约规格：…」变成可验证的动作、参数与证据，覆盖 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收…。本页锚点：TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零…」为准（核验日期 2026-12-16，记录 D03-deepen-019）。

## 输入与约束锚点（D03-deepen-019）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） · 记录 D03-deepen-019 |
| 主题焦点 | 测试先行与红绿记录：围绕「UART DMA 与环形缓冲接收接口契约规格：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例 · 记录 D03-deepen-019 |
| 关键参数/锚点 | TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测 1 字符时间，DMA 缓冲 ≥256 B，环形缓冲容量…；记录… · 记录 D03-deepen-019 |
| 寄存器/事实/环境 | ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR/RDR/DMAR…；手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4… · 记录 D03-deepen-019 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-019 |
| 验收指标 | 环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零；证据可追溯到需求编号与官方手册章节（D03-deepen-019） · 记录 D03-deepen-019 |
| 适用版本/核验日期 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART 章节；核验日期 2026-12-16（D03-deepen-019…；核验日期：2026-12-16 · 记录 D03-deepen-019 |

## 场景拆解与适用边界（D03-deepen-019）

在标识 uart-dma-ring-contract-testfirst 的记录中，我们围绕「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红绿记录」给出一条可复跑路径：先固定 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） 的版本，再把测试先行与红绿记录：围绕「UART DMA 与环形缓冲接收接口契约规格：… 拆成最小步骤，最后用证据表判断通过还是驳回。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D03-deepen-019）。对 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） 而言，特别要检查 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死… 与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D03-deepen-019）。

记录 D03-deepen-019 的复核提示：把 ESP-IDF ESP32-S3 UART 文档的章节号、本地命令输出与失败样本放在同一证据目录；涉及测试先行与红绿记录：围绕「UART DMA 与环形缓冲接收接口契约规格：… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 uart-dma-ring-contract-testfirst。

## 核心结论（D03-deepen-019）

1. **目标与边界。** 围绕「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红绿记录」，本页把「测试先行与红绿记录：围绕「UART DMA 与环形缓冲接收接口契约规格：…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 UART DMA 与环形缓冲接收的规格、任务拆解、实现与验收证据（D03-deepen-019），不顺手改写无关模块。本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收），先对照 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART 章节… 确认前提，再决定采用哪条命令、模板或规格（记录 D03-deepen-019）。本页记录 D03-deepen-019 要求把「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红绿记录」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 为「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红绿记录」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 UART 文档为主来源，ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR… 作为核对字段与反例来源。与本页无关的内容如未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据应裁剪或摘要成带路径的索引；长材料只保留与「测试先行与红绿记录：围绕「UART DMA 与环形缓冲接收接口契约规格：…」直接相关的片段。在 D03-deepen-019 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-019）。
3. **事实与参数。** 本页涉及的事实字段包括 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测… 与 ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D03-deepen-019）。涉及 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） 的运行环境与版本前提（ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART 章节…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D03-deepen-019）。本页记录 D03-deepen-019 要求把「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红绿记录」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 落地「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红绿记录」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红绿记录」的结果。对于 D03-deepen-019，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-deepen-019）。
5. **验证与证据。** 对「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红绿记录」的验收要把环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（UART DMA 与环形缓冲接收）。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D03-deepen-019）。在 D03-deepen-019 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-019）。
6. **风险与反例。** 在「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红绿记录」中最容易踩的坑是 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死、环形缓冲满覆盖未读数据；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：把规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-deepen-019）。对于 D03-deepen-019，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-deepen-019）。
7. **权限、合规与成本。** 执行「测试先行与红绿记录：围绕「UART DMA 与环形缓冲接收接口契约规格：…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-019）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。对于 D03-deepen-019，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-deepen-019）。
8. **复盘与迁移。** 将本页的规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（UART DMA 与环形缓冲接收） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D03-deepen-019）。换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D03-deepen-019）。在 D03-deepen-019 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-019）。

## 规格模板（D03-deepen-019）

```yaml
#  接口契约（记录 D03-deepen-019）：深化：UART DMA 与环形缓冲接收 接口契约规格——测试先行与红绿记录
spec_id: 
interface:
  chip: "ESP32-S3 / STM32G4 / RP2040"
  pins: "TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…"
  registers: "ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与…"
  manual_ref: "ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART 章节"
  timing: "115200 8N1 每字节约 87 µs，空闲检测 1 字符时间，DMA 缓冲 ≥256 B，环形缓冲容量…"
  error_contract:
    codes: [E_TIMEOUT, E_INVALID_ARG, E_BUSY, E_NACK, E_HW_FAULT]
    timeout_ms: 10
    retry: 3
acceptance:
  - id: AC-378
    given: "目标板、SDK 与手册版本已记录在 D03-deepen-019"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零"
  - id: AC-379
    given: "注入 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE…"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440…"]
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-019）

| 阶段 | 「深化：UART DMA 与环形缓冲接收…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：UART DMA 与环形缓冲接收（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440… | 记录 D03-deepen-019 |
| Plan | 先核对 ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-019 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-019 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-019 |
| Verify | 环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配…；人工复核 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输… | 记录 D03-deepen-019 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS/CTS（D03-deepen-019） |
| 寄存器/地址/位域 | ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR/RDR/DMAR；RP2040 UART…（D03-deepen-019） |
| 时序约束 | 115200 8N1 每字节约 87 µs，空闲检测 1 字符时间，DMA 缓冲 ≥256 B，环形缓冲容量 ≥2×最大帧（D03-deepen-019） |
| 手册依据与版本 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART 章节（D03-deepen-019） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-019） |

## 记录与判定表（D03-deepen-019）

| 检查维度 | 「深化：UART DMA 与环形缓冲接收…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-019） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 UART 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-019） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-019） |
| 风险样例 | 是否覆盖 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE… | 反例、日志或测试用例 | 记录 D03-deepen-019 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-019 |

## 误区对照（D03-deepen-019）

1. **误区（D03-deepen-019）：** 在「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红…」中把「测试先行与红绿记录：围绕「UART DMA 与环形缓冲接收接口契约规格：…」当成口号，没有写成可执行验收标准（D03-deepen-019）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配…，留档输出与未覆盖边界。
2. **误区（D03-deepen-019）：** 处理「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红…」时忽略 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE… 的触发条件，只按顺利路径测试（D03-deepen-019）；**纠正：** 为 D03-deepen-019 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-019）：** 撰写「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 UART 文档（D03-deepen-019）；**纠正：** 回到 D03-deepen-019 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-deepen-019）：** 推进「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-019）；**纠正：** 对 D03-deepen-019 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-019）：** 交付「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-019）；**纠正：** 为 D03-deepen-019 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D03-deepen-019）

- [ ] 已写明「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行与红绿记录」的范围、禁止项与完成定义（D03-deepen-019）
- [ ] 已核对 ESP-IDF ESP32-S3 UART 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-019）
- [ ] 已确认关键参数 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1… 与 ESP32-S3 / STM32G4 / RP2040（UART… 实际版本一致（D03-deepen-019）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-019）
- [ ] 已为 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE… 准备失败注入或反例检查（D03-deepen-019）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-019）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-019）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-019）

## 延伸阅读（D03-deepen-019）

- 基础页：[r03-019-uart-dma-ring-contract.md](r03-019-uart-dma-ring-contract.md)
- 同模块关联：[r03-deepen-008-i2c-recovery-prd-adr-rollback.md](r03-deepen-008-i2c-recovery-prd-adr-rollback.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-deepen-019）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-deepen-019）

## 来源（D03-deepen-019）

以下来源用于「深化：UART DMA 与环形缓冲接收接口契约规格——测试先行…」口径核对（记录 D03-deepen-019），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-019）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-019）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-019）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-019）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-019）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-019）

---

**上一篇**：[SPI DMA 传输与缓冲区生命周期验收标准与任务拆解——验收证据链与追踪矩阵](./r03-deepen-018-spi-dma-acceptance-evidence.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[UART DMA 与环形缓冲接收 PRD 与 ADR 规格包——错误码与超时契约细化](./r03-deepen-020-uart-dma-ring-prd-adr-errorcontract.md)
