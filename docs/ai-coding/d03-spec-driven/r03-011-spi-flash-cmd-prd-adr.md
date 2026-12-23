---
title: "SPI Flash 指令与读写擦除 PRD 与 ADR 规格包：总线驱动规格与验收"
description: "为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）编写 PRD 与 ADR 规格包：背景目标、非目标、方案决策、替代方案、风险与验收；寄存器/引脚/时序逐条附官方手册章节与版本，走通 Spec→（核验日期 2026-12-16）。"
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

# SPI Flash 指令与读写擦除 PRD 与 ADR 规格包：总线驱动规格与验收

本页从工程落地角度处理「SPI Flash 指令与读写擦除 PRD 与 ADR 规格包：总线驱动规格与验收」，重点是把「为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）编写…」变成可验证的动作、参数与证据，覆盖 ESP32-S3 / STM32G4 / RP2040（SPI Flash…。本页锚点：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格）…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…」为准（核验日期 2026-12-16，记录 D03-new-011）。

## 本页锚点与事实参数（D03-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） · 记录 D03-new-011 |
| 主题焦点 | 为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）编写 PRD 与 ADR 规格包：背景目标、非目标、方案决策、替代方案、风险与验收；寄存器/引脚… · 记录 D03-new-011 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时…；记录 D03-new-011 · 记录 D03-new-011 |
| 寄存器/事实/环境 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI；手册依据：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h… · 记录 D03-new-011 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-011 |
| 验收指标 | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；证据可追溯到需求编号与官方手册章节（D03-new-011） · 记录 D03-new-011 |
| 适用版本/核验日期 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-011 |

## 场景拆解与适用边界（D03-new-011）

这条页面的唯一标识是 spi-flash-cmd-prd-adr，主题为「SPI Flash 指令与读写擦除 PRD 与 ADR 规格包：总线驱动规格与验收」。它强调先写清范围与禁止项，再用为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040）编写 PRD… 驱动实现，避免把 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 的未验证假设写成既成事实。

团队复用时，把 spi-flash-cmd-prd-adr 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-new-011），避免同类问题在 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 上重复出现。

场景补充（spi-flash-cmd-prd-adr）：对象为 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除），当前核验的版本与日期是 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-new-011） 记录，超过上限先缩小任务或压缩上下文（记录 D03-new-011）。

## 核心要点（D03-new-011）

1. **目标与边界。** 「SPI Flash 指令与读写擦除 PRD 与 ADR 规格包：总线驱动规格与验收」的目标不是堆叠术语，而是把「为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040…」变成可复跑的动作、参数与证据，默认只改允许目录。在 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 上执行前先固定版本与基线：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D03-new-011）。围绕 D03-new-011 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-011）。
2. **输入与上下文。** 为「SPI Flash 指令与读写擦除 PRD 与 ADR 规格包：总线驱动规格与验收」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 SPI Flash 文档为主来源，ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI… 作为核对字段与反例来源。与本页无关的内容如未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据应裁剪或摘要成带路径的索引；长材料只保留与「为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040…」直接相关的片段。在 D03-new-011 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-011）。
3. **事实与参数。** 关键事实以 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D03-new-011）。涉及 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 的运行环境与版本前提（ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D03-new-011）。本页记录 D03-new-011 要求把「SPI Flash 指令与读写擦除 PRD 与 ADR 规格包：…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态（记录 D03-new-011）。执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D03-new-011）。对于 D03-new-011，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-011）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D03-new-011）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「SPI Flash 指令与读写擦除 PRD 与 ADR 规格包：总线驱动规格与验收」的遗留清单中跟踪到关闭；证据存放位置统一。对于 D03-new-011，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-011）。
6. **风险与反例。** 最常见失误是把未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D03-new-011）。反例：把规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-new-011）。围绕 D03-new-011 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-011）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「SPI Flash 指令与读写擦除 PRD 与 ADR 规格包：总线驱动规格与验收」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D03-new-011）。在 D03-new-011 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-011）。
8. **复盘与迁移。** 将本页的规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（SPI Flash 指令与读写擦除） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D03-new-011）。本页结论只适用于已核验的 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D03-new-011）。本页记录 D03-new-011 要求把「SPI Flash 指令与读写擦除 PRD 与 ADR 规格包：…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 规格模板（D03-new-011）

```markdown
# PRD + ADR 规格包（记录 D03-new-011）
## 背景与目标
- 目标：SPI Flash 指令与读写擦除 在 ESP32-S3 / STM32G4 / RP2040 上可重复验证
- 非目标：不修改与「为 SPI Flash 指令与读写擦除（ESP32-S3 /…」无关的模块
## 需求字段
- 引脚：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10…
- 寄存器：ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5…
- 手册依据：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440…
- 时序：SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十…
## ADR-001：方案选择（D03-new-011）
- 状态：提议/已接受（按评审记录）
- 决策：厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯轮询 / 阻塞延时 / 未经验证的第三方库
- 后果：需补上板测试；若 未先擦后写、4 字节地址模式未切换导致高地址回卷… 出现则回滚到基线提交
## 验收与证据
- 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…
- 寄存器地址/位域逐条附手册章节与版本，未核验项标注待上板/待手册核对
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-011）

| 阶段 | 「SPI Flash 指令与读写擦除 PRD 与 ADR…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4… | 记录 D03-new-011 |
| Plan | 先核对 ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-011 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-011 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-011 |
| Verify | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案…；人工复核未先擦后写、4 字节地址模式未切换导致高地址回卷… | 记录 D03-new-011 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ，走线尽量短（D03-new-011） |
| 寄存器/地址/位域 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI（D03-new-011） |
| 时序约束 | SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时 100 ms（D03-new-011） |
| 手册依据与版本 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI/SSI 章节（D03-new-011） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-011） |

## 对照表与判定矩阵（D03-new-011）

| 检查维度 | 「SPI Flash 指令与读写擦除 PRD 与 ADR…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-011） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-011） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-011） |
| 风险样例 | 是否覆盖未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 | 反例、日志或测试用例 | 记录 D03-new-011 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-011 |

## 常见误区与纠正（D03-new-011）

1. **误区（D03-new-011）：** 在「SPI Flash 指令与读写擦除 PRD 与 ADR 规格包…」中把「为 SPI Flash 指令与读写擦除（ESP32-S3 / STM32G4 /…」当成口号，没有写成可执行验收标准（D03-new-011）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4…，留档输出与未覆盖边界。
2. **误区（D03-new-011）：** 处理「SPI Flash 指令与读写擦除 PRD 与 ADR 规格包…」时忽略未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空的触发条件，只按顺利路径测试（D03-new-011）；**纠正：** 为 D03-new-011 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-011）：** 撰写「SPI Flash 指令与读写擦除 PRD 与 ADR 规格包…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D03-new-011）；**纠正：** 回到 D03-new-011 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-011）：** 推进「SPI Flash 指令与读写擦除 PRD 与 ADR 规格包…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-011）；**纠正：** 对 D03-new-011 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-011）：** 交付「SPI Flash 指令与读写擦除 PRD 与 ADR 规格包…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-011）；**纠正：** 为 D03-new-011 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D03-new-011）

- [ ] 已写明「SPI Flash 指令与读写擦除 PRD 与 ADR 规格包：…」的范围、禁止项与完成定义（D03-new-011）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档的版本/章节并记录核验日期 2026-12-16（D03-new-011）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D03-new-011）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-011）
- [ ] 已为未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空准备失败注入或反例检查（D03-new-011）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-011）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-011）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-new-011）

## 延伸阅读（D03-new-011）

- 配套深化页：[r03-deepen-011-spi-flash-cmd-prd-adr-testfirst.md](r03-deepen-011-spi-flash-cmd-prd-adr-testfirst.md)
- 同模块关联：[r03-027-can-filter-acceptance.md](r03-027-can-filter-acceptance.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-011）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-011）

## 资料来源与核验（D03-new-011）

以下来源用于「SPI Flash 指令与读写擦除 PRD 与 ADR 规格包…」口径核对（记录 D03-new-011），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-011）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-011）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-011）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-011）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-011）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-011）

---

**上一篇**：[SPI Flash 指令与读写擦除接口契约规格：总线驱动规格与验收](./r03-010-spi-flash-cmd-contract.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SPI Flash 指令与读写擦除验收标准与任务拆解：总线驱动规格与验收](./r03-012-spi-flash-cmd-acceptance.md)
