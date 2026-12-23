---
title: "SPI Flash 指令与读写擦除接口契约规格：总线驱动规格与验收"
description: "为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）编写接口契约规格：接口契约、寄存器/引脚映射、错误码与超时契约、schema；寄存器/引脚/时序逐条附官方手册章节与版本，走通 Spec→Pl（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI/SSI 章节"
sources:
  - "ESP-IDF ESP32-S3 SPI Flash 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# SPI Flash 指令与读写擦除接口契约规格：总线驱动规格与验收

面对「SPI Flash 指令与读写擦除接口契约规格：总线驱动规格与验收」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）编写…」展开。本页锚点：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格）…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…」为准（核验日期 2026-12-16，记录 D03-new-010）。

## 本页事实速查（D03-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） · 记录 D03-new-010 |
| 主题焦点 | 为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）编写接口契约规格：接口契约、寄存器/引脚映射、错误码与超时契约、schema；寄存器/引脚/时序逐条附官方手册章节与版本… · 记录 D03-new-010 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时…；记录 D03-new-010 · 记录 D03-new-010 |
| 寄存器/事实/环境 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI；手册依据：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h… · 记录 D03-new-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-010 |
| 验收指标 | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；证据可追溯到需求编号与官方手册章节（D03-new-010） · 记录 D03-new-010 |
| 适用版本/核验日期 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-010 |

## 场景拆解与适用边界（D03-new-010）

页面 spi-flash-cmd-contract（D03-new-010）讨论的主题是「SPI Flash 指令与读写擦除接口契约规格：总线驱动规格与验收」。实际落地时，把为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）编写… 写成任务卡与检查项，并让所有结论都能回到 ESP-IDF ESP32-S3 SPI Flash 文档的当前版本与日期。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则执行为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）编写…。若出现未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空，停止叠加补丁，回到最小复现并对照官方来源修正（编号 spi-flash-cmd-contract）。

记录 D03-new-010 的复核提示：把 ESP-IDF ESP32-S3 SPI Flash 文档的章节号、本地命令输出与失败样本放在同一证据目录；涉及为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）编写… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 spi-flash-cmd-contract。

## 关键要点与操作口径（D03-new-010）

1. **目标与边界。** 「SPI Flash 指令与读写擦除接口契约规格：总线驱动规格与验收」的目标不是堆叠术语，而是把「为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040…」变成可复跑的动作、参数与证据，默认只改允许目录。在 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 上执行前先固定版本与基线：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D03-new-010）。围绕 D03-new-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-010）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 SPI Flash 文档的版本/章节/访问记录，以及 ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D03-new-010）。长材料只保留与「为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据不进入主提示词。在 D03-new-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-010）。
3. **事实与参数。** 关键事实以 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D03-new-010）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D03-new-010。本页记录 D03-new-010 要求把「SPI Flash 指令与读写擦除接口契约规格：总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 落地「SPI Flash 指令与读写擦除接口契约规格：总线驱动规格与验收」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D03-new-010）。对于 D03-new-010，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-010）。
5. **验证与证据。** 对「SPI Flash 指令与读写擦除接口契约规格：总线驱动规格与验收」的验收要把读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（SPI Flash 指令与读写擦除）。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D03-new-010）。在 D03-new-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-010）。
6. **风险与反例。** 风险侧重点检查未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D03-new-010）。反例：把规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-new-010）。围绕 D03-new-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-010）。
7. **权限、合规与成本。** 执行「为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D03-new-010）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。对于 D03-new-010，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-010）。
8. **复盘与迁移。** 交付后在记录中写清「SPI Flash 指令与读写擦除接口契约规格：总线驱动规格与验收」的适用边界、为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D03-new-010）。在 D03-new-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-010）。

## 规格模板（D03-new-010）

```yaml
#  接口契约（记录 D03-new-010）：SPI Flash 指令与读写擦除 接口契约规格： 总线驱动规格与验收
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
  - id: AC-339
    given: "目标板、SDK 与手册版本已记录在 D03-new-010"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…"
  - id: AC-340
    given: "注入 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h…"]
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-010）

| 阶段 | 「SPI Flash 指令与读写擦除接口契约规格：…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4… | 记录 D03-new-010 |
| Plan | 先核对 ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-010 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-010 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-010 |
| Verify | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案…；人工复核未先擦后写、4 字节地址模式未切换导致高地址回卷… | 记录 D03-new-010 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ，走线尽量短（D03-new-010） |
| 寄存器/地址/位域 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI（D03-new-010） |
| 时序约束 | SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时 100 ms（D03-new-010） |
| 手册依据与版本 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI/SSI 章节（D03-new-010） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-010） |

## 检查维度对照表（D03-new-010）

| 检查维度 | 「SPI Flash 指令与读写擦除接口契约规格：…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-010） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-010） |
| 风险样例 | 是否覆盖未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 | 反例、日志或测试用例 | 记录 D03-new-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-010 |

## 反模式与修正（D03-new-010）

1. **误区（D03-new-010）：** 在「SPI Flash 指令与读写擦除接口契约规格：…」中把「为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 /…」当成口号，没有写成可执行验收标准（D03-new-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4…，留档输出与未覆盖边界。
2. **误区（D03-new-010）：** 处理「SPI Flash 指令与读写擦除接口契约规格：…」时忽略未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空的触发条件，只按顺利路径测试（D03-new-010）；**纠正：** 为 D03-new-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-010）：** 撰写「SPI Flash 指令与读写擦除接口契约规格：…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D03-new-010）；**纠正：** 回到 D03-new-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-010）：** 推进「SPI Flash 指令与读写擦除接口契约规格：…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-010）；**纠正：** 对 D03-new-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-010）：** 交付「SPI Flash 指令与读写擦除接口契约规格：…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-010）；**纠正：** 为 D03-new-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单（D03-new-010）

- [ ] 已写明「SPI Flash 指令与读写擦除接口契约规格：总线驱动规格与验收」的范围、禁止项与完成定义（D03-new-010）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档的版本/章节并记录核验日期 2026-12-16（D03-new-010）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D03-new-010）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-010）
- [ ] 已为未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空准备失败注入或反例检查（D03-new-010）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-010）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-010）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-new-010）

## 相关页面与深化（D03-new-010）

- 配套深化页：[r03-deepen-010-spi-flash-cmd-contract-evidence.md](r03-deepen-010-spi-flash-cmd-contract-evidence.md)
- 同模块关联：[r03-024-uart-rs485-acceptance.md](r03-024-uart-rs485-acceptance.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-010）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-010）

## 来源核验（D03-new-010）

以下来源用于「SPI Flash 指令与读写擦除接口契约规格：…」口径核对（记录 D03-new-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-010）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-010）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-010）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-010）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-010）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-010）

---

**上一篇**：[I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：总线驱动规格与验收](./r03-009-i2c-recovery-acceptance.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SPI Flash 指令与读写擦除 PRD 与 ADR 规格包：总线驱动规格与验收](./r03-011-spi-flash-cmd-prd-adr.md)
