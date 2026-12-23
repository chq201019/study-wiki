---
title: "深化：结构化输出 schema：SPI 外设驱动实战——few-shot 示例库整理"
description: "few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍；围绕「结构化输出 schema：SPI 外设驱动实战」给出对比表、模板与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "SPI 外设驱动"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r03-022-structured-output-spi.md"
sources:
  - "ESP-IDF ESP32-S3 SPI Flash 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 结构化输出 schema：SPI 外设驱动实战——few-shot 示例库整理

本页解决「深化：结构化输出 schema：SPI 外设驱动实战——few-shot 示例库整理」中的具体环节——「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍；围绕「结构化输出…」，所有建议都落到命令、表格、代码块或检查项上。本页锚点：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格）…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…」为准（核验日期 2026-12-16，记录 D02-deepen-022）。

## 场景锚点与输入事实（D02-deepen-022）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） · 记录 D02-deepen-022 |
| 主题焦点 | few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍；围绕「结构化输出 schema：SPI 外设驱动实战」给出对比表、模板与验收证据 · 记录 D02-deepen-022 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时…；记录 D02-deepen-022 · 记录 D02-deepen-022 |
| 寄存器/事实/环境 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI；手册依据：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h… · 记录 D02-deepen-022 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-022 |
| 验收指标 | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；证据可追溯到需求编号与官方手册章节（D02-deepen-022） · 记录 D02-deepen-022 |
| 适用版本/核验日期 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-deepen-022 |

## 场景拆解与适用边界（D02-deepen-022）

structured-output-spi-fewshot 页面（D02-deepen-022）回答的核心问题是：如何把「深化：结构化输出 schema：SPI 外设驱动实战——few-shot 示例库整理」变成可验收的工程动作。答案包括固定对象 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除）、准备 ESP-IDF ESP32-S3 SPI Flash 文档章节、记录命令与 diff，以及把 few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍；围绕「结构化输出… 纳入清单。

团队复用时，把 structured-output-spi-fewshot 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D02-deepen-022），避免同类问题在 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 上重复出现。

场景补充（structured-output-spi-fewshot）：对象为 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除），当前核验的版本与日期是 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D02-deepen-022） 记录，超过上限先缩小任务或压缩上下文（记录 D02-deepen-022）。

## 关键结论（8 条）（D02-deepen-022）

1. **目标与边界。** 围绕「深化：结构化输出 schema：SPI 外设驱动实战——few-shot 示例库整理」，本页把「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 SPI Flash 指令与读写擦除的规格、任务拆解、实现与验收证据（D02-deepen-022），不顺手改写无关模块。本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除），先对照 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040… 确认前提，再决定采用哪条命令、模板或规格（记录 D02-deepen-022）。围绕 D02-deepen-022 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-022）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 SPI Flash 文档的版本/章节/访问记录，以及 ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D02-deepen-022）。把未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据排除在主上下文之外，用文件路径和行号按需引用，保证「深化：结构化输出 schema：SPI 外设驱动实战——few-shot 示例库整理」的每次判断都能回溯到原始证据。围绕 D02-deepen-022 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-022）。
3. **事实与参数。** 参数侧先记录 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程…；涉及寄存器或配置字段时按 ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D02-deepen-022）。涉及 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 的运行环境与版本前提（ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D02-deepen-022）。围绕 D02-deepen-022 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-022）。
4. **执行与步骤。** 落地「深化：结构化输出 schema：SPI 外设驱动实战——few-shot 示例库整理」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：结构化输出 schema：SPI 外设驱动实战——few-shot 示例库整理」的结果。围绕 D02-deepen-022 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-022）。
5. **验证与证据。** 对「深化：结构化输出 schema：SPI 外设驱动实战——few-shot 示例库整理」的验收要把读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（SPI Flash 指令与读写擦除）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：结构化输出 schema：SPI 外设驱动实战——few-shot 示例库整理」的遗留清单中跟踪到关闭；证据存放位置统一。围绕 D02-deepen-022 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-022）。
6. **风险与反例。** 在「深化：结构化输出 schema：SPI 外设驱动实战——few-shot 示例库整理」中最容易踩的坑是未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍…」补一条回归用例（记录 D02-deepen-022）。本页记录 D02-deepen-022 要求把「深化：结构化输出 schema：SPI 外设驱动实战——few-shot…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「深化：结构化输出 schema：SPI 外设驱动实战——few-shot 示例库整理」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D02-deepen-022）。围绕 D02-deepen-022 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-022）。
8. **复盘与迁移。** 复盘「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。跨工具或跨版本迁移前，把「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径（记录 D02-deepen-022）。在 D02-deepen-022 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。

## 任务书五件套模板（D02-deepen-022）

```markdown
#  任务书模板：深化：结构化输出 schema：SPI 外设驱动  实战——few-shot…（记录 D02-deepen-022）
## 1. 目标（唯一可验收目标）
- 焦点：few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍；围绕「结构化输出 schema：SPI 外设驱动 …
- 对象：ESP32-S3 / STM32G4 / RP2040 / SPI Flash 指令与读写擦除；只允许修改驱动与测试目录
## 2. 环境与事实源
- 引脚与复用：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ，走线尽量短
- 寄存器/外设：ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4…
- 官方来源：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节…（2026-12-16 核对）
## 3. 约束与边界
- 时序：SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时 100 ms
- 禁止编造寄存器/API；禁止在 ISR 阻塞；禁止跳过测试；禁止输出密钥
## 4. 验收标准
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码
- 证据：读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

## 反例对照与上下文预算（D02-deepen-022）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把深化：结构化输出 schema：SPI 外设驱动… 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-deepen-022 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以… | D02-deepen-022 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-deepen-022 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 403 token |
| 任务书 | 五件套 + 验收命令 | 313 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 909 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 671 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

## 判定矩阵（D02-deepen-022）

| 检查维度 | 「深化：结构化输出 schema：SPI 外设驱动 …」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-deepen-022） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-deepen-022） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-deepen-022） |
| 风险样例 | 是否覆盖未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 | 反例、日志或测试用例 | 记录 D02-deepen-022 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-deepen-022 |

## 反例与纠偏（D02-deepen-022）

1. **误区（D02-deepen-022）：** 在「深化：结构化输出 schema：SPI 外设驱动 …」中把「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取…」当成口号，没有写成可执行验收标准（D02-deepen-022）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4…，留档输出与未覆盖边界。
2. **误区（D02-deepen-022）：** 处理「深化：结构化输出 schema：SPI 外设驱动 …」时忽略未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空的触发条件，只按顺利路径测试（D02-deepen-022）；**纠正：** 为 D02-deepen-022 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-deepen-022）：** 撰写「深化：结构化输出 schema：SPI 外设驱动 …」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D02-deepen-022）；**纠正：** 回到 D02-deepen-022 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-deepen-022）：** 推进「深化：结构化输出 schema：SPI 外设驱动 …」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-deepen-022）；**纠正：** 对 D02-deepen-022 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-deepen-022）：** 交付「深化：结构化输出 schema：SPI 外设驱动 …」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-deepen-022）；**纠正：** 为 D02-deepen-022 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D02-deepen-022）

- [ ] 已写明「深化：结构化输出 schema：SPI 外设驱动 …」的范围、禁止项与完成定义（D02-deepen-022）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档的版本/章节并记录核验日期 2026-12-16（D02-deepen-022）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D02-deepen-022）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-deepen-022）
- [ ] 已为未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空准备失败注入或反例检查（D02-deepen-022）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-deepen-022）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-deepen-022）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-deepen-022）

## 相关页面（D02-deepen-022）

- 基础页：[r03-022-structured-output-spi.md](r03-022-structured-output-spi.md)
- 同模块关联：[r03-deepen-060-datasheet-cite-generic-citation.md](r03-deepen-060-datasheet-cite-generic-citation.md)
- 跨模块阅读 D05：[r03-001-min-repro.md](../d05-ai-debugging/r03-001-min-repro.md)（记录 D02-deepen-022）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-deepen-022）

## 来源与核验日期（D02-deepen-022）

以下来源用于「深化：结构化输出 schema：SPI 外设驱动 …」口径核对（记录 D02-deepen-022），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-022）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-022）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-022）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-022）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-022）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-022）

---

**上一篇**：[结构化输出 schema：I2C 总线驱动实战——数据手册引用链核对](./r03-deepen-021-structured-output-i2c-citation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[结构化输出 schema：UART 串口协议实战——输出 schema 校验复盘](./r03-deepen-023-structured-output-uart-schema.md)
