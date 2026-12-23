---
title: "SPI Flash 指令与读写擦除验收标准与任务拆解：总线驱动规格与验收"
description: "为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）编写验收标准与任务拆解：Given-When-Then 用例、追踪矩阵、证据清单与回归门禁；寄存器/引脚/时序逐条附官方手册章节与版本，走通 （核验日期 2026-12-16）。"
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

# SPI Flash 指令与读写擦除验收标准与任务拆解：总线驱动规格与验收

本页从工程落地角度处理「SPI Flash 指令与读写擦除验收标准与任务拆解：总线驱动规格与验收」，重点是把「为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）编写…」变成可验证的动作、参数与证据，覆盖 ESP32-S3 / STM32G4 / RP2040（SPI Flash…。本页锚点：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格）…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…」为准（核验日期 2026-12-16，记录 D03-new-012）。

## 对象、参数与验收锚点（D03-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） · 记录 D03-new-012 |
| 主题焦点 | 为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）编写验收标准与任务拆解：Given-When-Then 用例、追踪矩阵、证据清单与回归门禁；寄存器/引脚… · 记录 D03-new-012 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时…；记录 D03-new-012 · 记录 D03-new-012 |
| 寄存器/事实/环境 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI；手册依据：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h… · 记录 D03-new-012 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-012 |
| 验收指标 | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；证据可追溯到需求编号与官方手册章节（D03-new-012） · 记录 D03-new-012 |
| 适用版本/核验日期 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-012 |

## 场景拆解与适用边界（D03-new-012）

spi-flash-cmd-acceptance 页面（D03-new-012）回答的核心问题是：如何把「SPI Flash 指令与读写擦除验收标准与任务拆解：总线驱动规格与验收」变成可验收的工程动作。答案包括固定对象 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除）、准备 ESP-IDF ESP32-S3 SPI Flash 文档章节、记录命令与 diff，以及把为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）编写… 纳入清单。

若要把本页 spi-flash-cmd-acceptance 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（记录 D03-new-012）。

场景补充（spi-flash-cmd-acceptance）：对象为 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除），当前核验的版本与日期是 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-new-012） 记录，超过上限先缩小任务或压缩上下文（记录 D03-new-012）。

## 方法要点（8 条）（D03-new-012）

1. **目标与边界。** 处理「SPI Flash 指令与读写擦除验收标准与任务拆解：总线驱动规格与验收」时先把「为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040…」的完成定义写清：读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入…；范围之外的优化另开任务并保留基线。本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除），先对照 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040… 确认前提，再决定采用哪条命令、模板或规格（记录 D03-new-012）。对于 D03-new-012，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 SPI Flash 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D03-new-012）。把未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据排除在主上下文之外，用文件路径和行号按需引用，保证「SPI Flash 指令与读写擦除验收标准与任务拆解：总线驱动规格与验收」的每次判断都能回溯到原始证据。本页记录 D03-new-012 要求把「SPI Flash 指令与读写擦除验收标准与任务拆解：总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 关键事实以 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D03-new-012）。在本页场景下，先确认 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040… 与硬件/仓库实际版本一致，再引用 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D03-new-012）。在 D03-new-012 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-012）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态（记录 D03-new-012）。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「SPI Flash 指令与读写擦除的规格、任务拆解、实现与验收证据（D03-new-012）」的原始目标重新拆分。围绕 D03-new-012 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-012）。
5. **验证与证据。** 对「SPI Flash 指令与读写擦除验收标准与任务拆解：总线驱动规格与验收」的验收要把读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（SPI Flash 指令与读写擦除）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「SPI Flash 指令与读写擦除验收标准与任务拆解：总线驱动规格与验收」的遗留清单中跟踪到关闭；证据存放位置统一。在 D03-new-012 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-012）。
6. **风险与反例。** 在「SPI Flash 指令与读写擦除验收标准与任务拆解：总线驱动规格与验收」中最容易踩的坑是未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 SPI Flash 文档对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D03-new-012）。围绕 D03-new-012 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-012）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D03-new-012）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。本页记录 D03-new-012 要求把「SPI Flash 指令与读写擦除验收标准与任务拆解：总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 复盘「为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。本页结论只适用于已核验的 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D03-new-012）。本页记录 D03-new-012 要求把「SPI Flash 指令与读写擦除验收标准与任务拆解：总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 规格模板（D03-new-012）

```gherkin
Feature: SPI Flash 指令与读写擦除 验收标准与任务拆解： 总线驱动规格与验收（记录 D03-new-012）
  Scenario: 正常路径（AC-01）
    Given ESP32-S3 / STM32G4 / RP2040 已按 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 SPI Flash 指令与读写擦除 场景
    Then 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…
    And 保存命令输出、退出码与证据文件到记录 D03-new-012 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID 与测试 ID 在追踪矩阵中双向可查
# 追踪矩阵：REQ-012→AC-012→TEST-012→提交哈希→证据文件（D03-new-012）
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-012）

| 阶段 | 「SPI Flash 指令与读写擦除验收标准与任务拆解…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4… | 记录 D03-new-012 |
| Plan | 先核对 ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-012 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-012 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-012 |
| Verify | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案…；人工复核未先擦后写、4 字节地址模式未切换导致高地址回卷… | 记录 D03-new-012 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ，走线尽量短（D03-new-012） |
| 寄存器/地址/位域 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI（D03-new-012） |
| 时序约束 | SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时 100 ms（D03-new-012） |
| 手册依据与版本 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI/SSI 章节（D03-new-012） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-012） |

## 风险与证据矩阵（D03-new-012）

| 检查维度 | 「SPI Flash 指令与读写擦除验收标准与任务拆解…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-012） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-012） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-012） |
| 风险样例 | 是否覆盖未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 | 反例、日志或测试用例 | 记录 D03-new-012 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-012 |

## 常见误区（D03-new-012）

1. **误区（D03-new-012）：** 在「SPI Flash 指令与读写擦除验收标准与任务拆解：…」中把「为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 /…」当成口号，没有写成可执行验收标准（D03-new-012）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4…，留档输出与未覆盖边界。
2. **误区（D03-new-012）：** 处理「SPI Flash 指令与读写擦除验收标准与任务拆解：…」时忽略未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空的触发条件，只按顺利路径测试（D03-new-012）；**纠正：** 为 D03-new-012 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-012）：** 撰写「SPI Flash 指令与读写擦除验收标准与任务拆解：…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D03-new-012）；**纠正：** 回到 D03-new-012 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-012）：** 推进「SPI Flash 指令与读写擦除验收标准与任务拆解：…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-012）；**纠正：** 对 D03-new-012 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-012）：** 交付「SPI Flash 指令与读写擦除验收标准与任务拆解：…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-012）；**纠正：** 为 D03-new-012 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D03-new-012）

- [ ] 已写明「SPI Flash 指令与读写擦除验收标准与任务拆解：…」的范围、禁止项与完成定义（D03-new-012）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档的版本/章节并记录核验日期 2026-12-16（D03-new-012）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D03-new-012）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-012）
- [ ] 已为未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空准备失败注入或反例检查（D03-new-012）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-012）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-012）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-new-012）

## 关联阅读（D03-new-012）

- 配套深化页：[r03-deepen-012-spi-flash-cmd-acceptance-errorcontract.md](r03-deepen-012-spi-flash-cmd-acceptance-errorcontract.md)
- 同模块关联：[r03-030-can-fd-timing-acceptance.md](r03-030-can-fd-timing-acceptance.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-012）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-012）

## 资料来源（D03-new-012）

以下来源用于「SPI Flash 指令与读写擦除验收标准与任务拆解：…」口径核对（记录 D03-new-012），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-012）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-012）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-012）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-012）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-012）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-012）

---

**上一篇**：[SPI Flash 指令与读写擦除 PRD 与 ADR 规格包：总线驱动规格与验收](./r03-011-spi-flash-cmd-prd-adr.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SPI 显示屏初始化与时序接口契约规格：总线驱动规格与验收](./r03-013-spi-display-contract.md)
