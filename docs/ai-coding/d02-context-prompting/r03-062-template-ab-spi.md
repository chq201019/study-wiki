---
title: "模板 A/B 评测：SPI 外设驱动 R03 实战"
description: "固定任务集对比两版模板的通过率、返工与 token；场景为 SPI 外设驱动（SPI Flash 指令与读写擦除），给出任务书五件套、模板、反例与验收口径（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r03", "上下文与提示工程", "新写", "SPI 外设驱动"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 SPI Flash 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 模板 A/B 评测：SPI 外设驱动 R03 实战

本页从工程落地角度处理「模板 A/B 评测：SPI 外设驱动 R03 实战」，重点是把「固定任务集对比两版模板的通过率、返工与 token；场景为 SPI 外设驱动（SPI Flash…」变成可验证的动作、参数与证据，覆盖 ESP32-S3 / STM32G4 / RP2040（SPI Flash…。 本页锚点：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格）…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…」为准（核验日期 2026-12-16，记录 D02-new-062）。

## 对象、参数与验收锚点（D02-new-062）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） · 记录 D02-new-062 |
| 主题焦点 | 固定任务集对比两版模板的通过率、返工与 token；场景为 SPI 外设驱动（SPI Flash 指令与读写擦除），给出任务书五件套、模板、反例与验收口径 · 记录 D02-new-062 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时…；记录 D02-new-062 · 记录 D02-new-062 |
| 寄存器/事实/环境 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI；手册依据：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h… · 记录 D02-new-062 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-062 |
| 验收指标 | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；证据可追溯到需求编号与官方手册章节（D02-new-062） · 记录 D02-new-062 |
| 适用版本/核验日期 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-new-062 |

## 场景拆解与适用边界（D02-new-062）

以 template-ab-spi 为检索标识的这篇 R03 页面聚焦「模板 A/B 评测：SPI 外设驱动 R03 实战」。读者应先看对象 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 与验收命令 idf.py set-target esp32s3 && idf.py build，再按 固定任务集对比两版模板的通过率、返工与 token；场景为 SPI 外设驱动（SPI Flash… 组织上下文，把每一步输出与官方文档章节一起归档。

团队复用时，把 template-ab-spi 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D02-new-062），避免同类问题在 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 上重复出现。

对 template-ab-spi 的后续维护：关注 ESP-IDF ESP32-S3 SPI Flash 文档 的版本更新与条款变化，定期检查 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D02-new-062）。

## 方法要点（8 条）（D02-new-062）

1. **目标与边界。** 「模板 A/B 评测：SPI 外设驱动 R03 实战」的目标不是堆叠术语，而是把「固定任务集对比两版模板的通过率、返工与 token；场景为 SPI 外设驱动（SPI Flash…」变成可复跑的动作、参数与证据，默认只改允许目录。 本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除），先对照 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040… 确认前提，再决定采用哪条命令、模板或规格（记录 D02-new-062）。 本页记录 D02-new-062 要求把「模板 A/B 评测：SPI 外设驱动 R03 实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 为「模板 A/B 评测：SPI 外设驱动 R03 实战」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 SPI Flash 文档 为主来源，ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI… 作为核对字段与反例来源。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「固定任务集对比两版模板的通过率、返工与 token；场景为 SPI 外设驱动（SPI Flash…」直接相关的片段。 围绕 D02-new-062 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
3. **事实与参数。** 参数侧先记录 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程…；涉及寄存器或配置字段时按 ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D02-new-062）。 在本页场景下，先确认 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040… 与硬件/仓库实际版本一致，再引用 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D02-new-062）。 对于 D02-new-062，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-new-062）。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「固定任务集对比两版模板的通过率、返工与 token；场景为 SPI 外设驱动（SPI Flash…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「模板 A/B 评测：SPI 外设驱动 R03 实战」的结果。 在 D02-new-062 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-new-062）。
5. **验证与证据。** 验收证据必须覆盖 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入…：读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D02-new-062）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D02-new-062）。 在 D02-new-062 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-new-062）。
6. **风险与反例。** 在「模板 A/B 评测：SPI 外设驱动 R03 实战」中最容易踩的坑是 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 SPI Flash 文档 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D02-new-062）。 本页记录 D02-new-062 要求把「模板 A/B 评测：SPI 外设驱动 R03 实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 执行「固定任务集对比两版模板的通过率、返工与 token；场景为 SPI 外设驱动（SPI Flash…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D02-new-062）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 对于 D02-new-062，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-new-062）。
8. **复盘与迁移。** 交付后在记录中写清「模板 A/B 评测：SPI 外设驱动 R03 实战」的适用边界、固定任务集对比两版模板的通过率、返工与 token；场景为 SPI 外设驱动（SPI Flash… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 本页结论只适用于已核验的 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D02-new-062）。 在 D02-new-062 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-new-062）。

## 任务书五件套模板（D02-new-062）

```markdown
# R03 任务书模板：模板 A/B 评测：SPI 外设驱动 R03 实战（记录 D02-new-062）
## 1. 目标（唯一可验收目标）
- 焦点：固定任务集对比两版模板的通过率、返工与 token；场景为 SPI 外设驱动（SPI Flash 指令与读写擦除），给出任务书五件套、模板…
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

## 反例对照与上下文预算（D02-new-062）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把 模板 A/B 评测：SPI 外设驱动 R03… 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-new-062 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以… | D02-new-062 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-new-062 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 353 token |
| 任务书 | 五件套 + 验收命令 | 333 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 1099 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 581 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

## 风险与证据矩阵（D02-new-062）

| 检查维度 | 「模板 A/B 评测：SPI 外设驱动 R03 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-new-062） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-new-062） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-new-062） |
| 风险样例 | 是否覆盖 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 | 反例、日志或测试用例 | 记录 D02-new-062 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-new-062 |

## 常见误区（D02-new-062）

1. **误区（D02-new-062）：** 在「模板 A/B 评测：SPI 外设驱动 R03 实战」中把「固定任务集对比两版模板的通过率、返工与 token；场景为 SPI 外设驱动…」当成口号，没有写成可执行验收标准（D02-new-062）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4…，留档输出与未覆盖边界。
2. **误区（D02-new-062）：** 处理「模板 A/B 评测：SPI 外设驱动 R03 实战」时忽略 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 的触发条件，只按顺利路径测试（D02-new-062）；**纠正：** 为 D02-new-062 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-new-062）：** 撰写「模板 A/B 评测：SPI 外设驱动 R03 实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D02-new-062）；**纠正：** 回到 D02-new-062 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-new-062）：** 推进「模板 A/B 评测：SPI 外设驱动 R03 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-new-062）；**纠正：** 对 D02-new-062 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-new-062）：** 交付「模板 A/B 评测：SPI 外设驱动 R03 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-new-062）；**纠正：** 为 D02-new-062 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D02-new-062）

- [ ] 已写明「模板 A/B 评测：SPI 外设驱动 R03 实战」的范围、禁止项与完成定义（D02-new-062）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档 的版本/章节并记录核验日期 2026-12-16（D02-new-062）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D02-new-062）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-new-062）
- [ ] 已为 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 准备失败注入或反例检查（D02-new-062）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-new-062）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-new-062）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D02-new-062）

## 关联阅读（D02-new-062）

- R03 配套深化页：[r03-deepen-062-template-ab-spi-schema.md](r03-deepen-062-template-ab-spi-schema.md)
- 同模块关联：[r03-015-token-budget-generic.md](r03-015-token-budget-generic.md)
- 跨模块阅读 D05：[r03-001-min-repro.md](../d05-ai-debugging/r03-001-min-repro.md)（记录 D02-new-062）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-new-062）

## 资料来源（D02-new-062）

以下来源用于「模板 A/B 评测：SPI 外设驱动 R03 实战」口径核对（记录 D02-new-062），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-062）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-062）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-062）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-062）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-062）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-062）
