---
title: "深化：SPI Flash 指令与读写擦除接口契约规格——验收证据链与追踪矩阵"
description: "验收证据链与追踪矩阵：围绕「SPI Flash 指令与读写擦除接口契约规格：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r03-010-spi-flash-cmd-contract.md"
manual_ref: "ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI/SSI 章节"
sources:
  - "ESP-IDF ESP32-S3 SPI Flash 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# SPI Flash 指令与读写擦除接口契约规格——验收证据链与追踪矩阵

面对「深化：SPI Flash 指令与读写擦除接口契约规格——验收证据链与追踪矩阵」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「验收证据链与追踪矩阵：围绕「SPI Flash 指令与读写擦除接口契约规格：…」展开。本页锚点：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格）…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…」为准（核验日期 2026-12-16，记录 D03-deepen-010）。

## 输入与约束锚点（D03-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） · 记录 D03-deepen-010 |
| 主题焦点 | 验收证据链与追踪矩阵：围绕「SPI Flash 指令与读写擦除接口契约规格：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例 · 记录 D03-deepen-010 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时…；记录 D03-deepen-010 · 记录 D03-deepen-010 |
| 寄存器/事实/环境 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI；手册依据：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h… · 记录 D03-deepen-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-010 |
| 验收指标 | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；证据可追溯到需求编号与官方手册章节（D03-deepen-010） · 记录 D03-deepen-010 |
| 适用版本/核验日期 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-010 |

## 场景拆解与适用边界（D03-deepen-010）

页面 spi-flash-cmd-contract-evidence（D03-deepen-010）讨论的主题是「深化：SPI Flash 指令与读写擦除接口契约规格——验收证据链与追踪矩阵」。实际落地时，把验收证据链与追踪矩阵：围绕「SPI Flash 指令与读写擦除接口契约规格：… 写成任务卡与检查项，并让所有结论都能回到 ESP-IDF ESP32-S3 SPI Flash 文档的当前版本与日期。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D03-deepen-010）。对 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 而言，特别要检查未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D03-deepen-010）。

记录 D03-deepen-010 的复核提示：把 ESP-IDF ESP32-S3 SPI Flash 文档的章节号、本地命令输出与失败样本放在同一证据目录；涉及验收证据链与追踪矩阵：围绕「SPI Flash 指令与读写擦除接口契约规格：… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 spi-flash-cmd-contract-evidence。

## 核心结论（D03-deepen-010）

1. **目标与边界。** 「深化：SPI Flash 指令与读写擦除接口契约规格——验收证据链与追踪矩阵」的目标不是堆叠术语，而是把「验收证据链与追踪矩阵：围绕「SPI Flash 指令与读写擦除接口契约规格：…」变成可复跑的动作、参数与证据，默认只改允许目录。本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除），先对照 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040… 确认前提，再决定采用哪条命令、模板或规格（记录 D03-deepen-010）。围绕 D03-deepen-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-deepen-010）。
2. **输入与上下文。** 为「深化：SPI Flash 指令与读写擦除接口契约规格——验收证据链与追踪矩阵」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 SPI Flash 文档为主来源，ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI… 作为核对字段与反例来源。把未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据排除在主上下文之外，用文件路径和行号按需引用，保证「深化：SPI Flash 指令与读写擦除接口契约规格——验收证据链与追踪矩阵」的每次判断都能回溯到原始证据。围绕 D03-deepen-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-deepen-010）。
3. **事实与参数。** 参数侧先记录 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程…；涉及寄存器或配置字段时按 ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D03-deepen-010）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D03-deepen-010。对于 D03-deepen-010，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「验收证据链与追踪矩阵：围绕「SPI Flash 指令与读写擦除接口契约规格：…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「SPI Flash 指令与读写擦除的规格、任务拆解、实现与验收证据（D03-deepen-010）」的原始目标重新拆分。围绕 D03-deepen-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-deepen-010）。
5. **验证与证据。** 验收证据必须覆盖读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入…：读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D03-deepen-010）。复验时对照验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D03-deepen-010）。围绕 D03-deepen-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-deepen-010）。
6. **风险与反例。** 在「深化：SPI Flash 指令与读写擦除接口契约规格——验收证据链与追踪矩阵」中最容易踩的坑是未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「验收证据链与追踪矩阵：围绕「SPI Flash 指令与读写擦除接口契约规格：…」补一条回归用例。本页记录 D03-deepen-010 要求把「深化：SPI Flash 指令与读写擦除接口契约规格——验收证据链与追踪矩阵」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「验收证据链与追踪矩阵：围绕「SPI Flash 指令与读写擦除接口契约规格：…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D03-deepen-010）。在 D03-deepen-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
8. **复盘与迁移。** 交付后在记录中写清「深化：SPI Flash 指令与读写擦除接口契约规格——验收证据链与追踪矩阵」的适用边界、验收证据链与追踪矩阵：围绕「SPI Flash 指令与读写擦除接口契约规格：… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。跨工具或跨版本迁移前，把「验收证据链与追踪矩阵：围绕「SPI Flash 指令与读写擦除接口契约规格：…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。本页记录 D03-deepen-010 要求把「深化：SPI Flash 指令与读写擦除接口契约规格——验收证据链与追踪矩阵」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 规格模板（D03-deepen-010）

```yaml
#  接口契约（记录 D03-deepen-010）：深化：SPI Flash 指令与读写擦除 接口契约规格——验收证据链与追踪矩阵
spec_id: 
interface:
  chip: "ESP32-S3 / STM32G4 / RP2040"
  pins: "CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…"
  registers: "ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4…"
  manual_ref: "ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040…"
  timing: "SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时 100 ms"
  error_contract:
    codes: [E_TIMEOUT, E_INVALID_ARG, E_BUSY, E_NACK, E_HW_FAULT]
    timeout_ms: 10
    retry: 3
acceptance:
  - id: AC-369
    given: "目标板、SDK 与手册版本已记录在 D03-deepen-010"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…"
  - id: AC-370
    given: "注入 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h…"]
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-010）

| 阶段 | 「深化：SPI Flash 指令与读写擦除…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4… | 记录 D03-deepen-010 |
| Plan | 先核对 ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-010 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-010 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-010 |
| Verify | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案…；人工复核未先擦后写、4 字节地址模式未切换导致高地址回卷… | 记录 D03-deepen-010 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ，走线尽量短（D03-deepen-010） |
| 寄存器/地址/位域 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI（D03-deepen-010） |
| 时序约束 | SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时 100 ms（D03-deepen-010） |
| 手册依据与版本 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI/SSI 章节（D03-deepen-010） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-010） |

## 记录与判定表（D03-deepen-010）

| 检查维度 | 「深化：SPI Flash 指令与读写擦除…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-010） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-010） |
| 风险样例 | 是否覆盖未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 | 反例、日志或测试用例 | 记录 D03-deepen-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-010 |

## 误区对照（D03-deepen-010）

1. **误区（D03-deepen-010）：** 在「深化：SPI Flash 指令与读写擦除接口契约规格——验收证据链…」中把「验收证据链与追踪矩阵：围绕「SPI Flash 指令与读写擦除接口契约规格…」当成口号，没有写成可执行验收标准（D03-deepen-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4…，留档输出与未覆盖边界。
2. **误区（D03-deepen-010）：** 处理「深化：SPI Flash 指令与读写擦除接口契约规格——验收证据链…」时忽略未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空的触发条件，只按顺利路径测试（D03-deepen-010）；**纠正：** 为 D03-deepen-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-010）：** 撰写「深化：SPI Flash 指令与读写擦除接口契约规格——验收证据链…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D03-deepen-010）；**纠正：** 回到 D03-deepen-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-deepen-010）：** 推进「深化：SPI Flash 指令与读写擦除接口契约规格——验收证据链…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-010）；**纠正：** 对 D03-deepen-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-010）：** 交付「深化：SPI Flash 指令与读写擦除接口契约规格——验收证据链…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-010）；**纠正：** 为 D03-deepen-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D03-deepen-010）

- [ ] 已写明「深化：SPI Flash 指令与读写擦除接口契约规格——验收证据链与追踪矩阵」的范围、禁止项与完成定义（D03-deepen-010）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-010）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D03-deepen-010）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-010）
- [ ] 已为未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空准备失败注入或反例检查（D03-deepen-010）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-010）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-010）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-010）

## 延伸阅读（D03-deepen-010）

- 基础页：[r03-010-spi-flash-cmd-contract.md](r03-010-spi-flash-cmd-contract.md)
- 同模块关联：[r03-deepen-004-i2c-mux-contract-errorcontract.md](r03-deepen-004-i2c-mux-contract-errorcontract.md)（记录 D03-deepen-010）
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-deepen-010）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-deepen-010）

## 来源（D03-deepen-010）

以下来源用于「深化：SPI Flash 指令与读写擦除…」口径核对（记录 D03-deepen-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-010）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-010）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-010）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-010）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-010）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-010）

---

**上一篇**：[I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解——规格变更与影响分析](./r03-deepen-009-i2c-recovery-acceptance-change.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SPI Flash 指令与读写擦除 PRD 与 ADR 规格包——测试先行与红绿记录](./r03-deepen-011-spi-flash-cmd-prd-adr-testfirst.md)
