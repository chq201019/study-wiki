---
title: "深化：上下文分层与预算：SPI 外设驱动 R03 实战——token 预算测算复盘"
description: "token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正；围绕「上下文分层与预算：SPI 外设驱动 R03 实战」给出对比表、模板与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r03", "上下文与提示工程", "深化", "SPI 外设驱动"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R03
base_page: "d02-context-prompting/r03-007-context-layers-spi.md"
sources:
  - "ESP-IDF ESP32-S3 SPI Flash 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：上下文分层与预算：SPI 外设驱动 R03 实战——token 预算测算复盘

「深化：上下文分层与预算：SPI 外设驱动 R03 实战——token 预算测算复盘」面向需要交付结果的读者：读完应能说清对象 ESP32-S3 / STM32G4 / RP2040（SPI Flash…、关键参数与如何证明结果正确。 本页锚点：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格）…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…」为准（核验日期 2026-12-16，记录 D02-deepen-007）。

## 场景锚点与输入事实（D02-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） · 记录 D02-deepen-007 |
| 主题焦点 | token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正；围绕「上下文分层与预算：SPI 外设驱动 R03 实战」给出对比表、模板与验收证据 · 记录 D02-deepen-007 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时…；记录 D02-deepen-007 · 记录 D02-deepen-007 |
| 寄存器/事实/环境 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI；手册依据：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h… · 记录 D02-deepen-007 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-007 |
| 验收指标 | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；证据可追溯到需求编号与官方手册章节（D02-deepen-007） · 记录 D02-deepen-007 |
| 适用版本/核验日期 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-deepen-007 |

## 场景拆解与适用边界（D02-deepen-007）

以 context-layers-spi-budget 为检索标识的这篇 R03 页面聚焦「深化：上下文分层与预算：SPI 外设驱动 R03 实战——token 预算测算复盘」。读者应先看对象 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 与验收命令 idf.py set-target esp32s3 && idf.py build，再按 token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正；围绕「上下文分层与预算… 组织上下文，把每一步输出与官方文档章节一起归档。

从风险控制看，未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 是必须前置检查的项；同时要防止 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（记录 D02-deepen-007）。建议把这两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（记录 D02-deepen-007）。

对 context-layers-spi-budget 的后续维护：关注 ESP-IDF ESP32-S3 SPI Flash 文档 的版本更新与条款变化，定期检查 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D02-deepen-007）。

## 关键结论（8 条）（D02-deepen-007）

1. **目标与边界。** 「深化：上下文分层与预算：SPI 外设驱动 R03 实战——token 预算测算复盘」的目标不是堆叠术语，而是把「token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正…」变成可复跑的动作、参数与证据，默认只改允许目录。 在 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 上执行前先固定版本与基线：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D02-deepen-007）。 对于 D02-deepen-007，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-deepen-007）。
2. **输入与上下文。** 为「深化：上下文分层与预算：SPI 外设驱动 R03 实战——token 预算测算复盘」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 SPI Flash 文档 为主来源，ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI… 作为核对字段与反例来源。 长材料只保留与「token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词（记录 D02-deepen-007）。 对于 D02-deepen-007，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-deepen-007）。
3. **事实与参数。** 参数侧先记录 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程…；涉及寄存器或配置字段时按 ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D02-deepen-007）。 涉及 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 的运行环境与版本前提（ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D02-deepen-007）。 围绕 D02-deepen-007 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-007）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态（记录 D02-deepen-007）。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：上下文分层与预算：SPI 外设驱动 R03 实战——token 预算测算复盘」的结果。 对于 D02-deepen-007，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-deepen-007）。
5. **验证与证据。** 验收证据必须覆盖 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入…：读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D02-deepen-007）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D02-deepen-007）。 围绕 D02-deepen-007 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-007）。
6. **风险与反例。** 风险侧重点检查 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D02-deepen-007）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正…」补一条回归用例（记录 D02-deepen-007）。 对于 D02-deepen-007，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-deepen-007）。
7. **权限、合规与成本。** 执行「token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行（记录 D02-deepen-007）。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D02-deepen-007）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 本页记录 D02-deepen-007 要求把「深化：上下文分层与预算：SPI 外设驱动 R03 实战——token 预算测算复盘」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 复盘「token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进（记录 D02-deepen-007）。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D02-deepen-007）。 本页记录 D02-deepen-007 要求把「深化：上下文分层与预算：SPI 外设驱动 R03 实战——token 预算测算复盘」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 任务书五件套模板（D02-deepen-007）

```markdown
# R03 任务书模板：深化：上下文分层与预算：SPI 外设驱动 R03 实战——token 预算测算复盘（记录 D02-deepen-007）
## 1. 目标（唯一可验收目标）
- 焦点：token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正；围绕「上下文分层与预算：SPI 外设驱动 R03…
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

## 反例对照与上下文预算（D02-deepen-007）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把 深化：上下文分层与预算：SPI 外设驱动 R03… 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-deepen-007 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以… | D02-deepen-007 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-deepen-007 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 388 token |
| 任务书 | 五件套 + 验收命令 | 298 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 1134 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 566 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

## 判定矩阵（D02-deepen-007）

| 检查维度 | 「深化：上下文分层与预算：SPI 外设驱动 R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-deepen-007） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-deepen-007） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-deepen-007） |
| 风险样例 | 是否覆盖 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 | 反例、日志或测试用例 | 记录 D02-deepen-007 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-deepen-007 |

## 反例与纠偏（D02-deepen-007）

1. **误区（D02-deepen-007）：** 在「深化：上下文分层与预算：SPI 外设驱动 R03 实战——token…」中把「token 预算测算复盘：记录每轮输入输出 token…」当成口号，没有写成可执行验收标准（D02-deepen-007）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4…，留档输出与未覆盖边界。
2. **误区（D02-deepen-007）：** 处理「深化：上下文分层与预算：SPI 外设驱动 R03 实战——token…」时忽略 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 的触发条件，只按顺利路径测试（D02-deepen-007）；**纠正：** 为 D02-deepen-007 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-deepen-007）：** 撰写「深化：上下文分层与预算：SPI 外设驱动 R03 实战——token…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D02-deepen-007）；**纠正：** 回到 D02-deepen-007 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-deepen-007）：** 推进「深化：上下文分层与预算：SPI 外设驱动 R03 实战——token…」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-deepen-007）；**纠正：** 对 D02-deepen-007 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-deepen-007）：** 交付「深化：上下文分层与预算：SPI 外设驱动 R03 实战——token…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-deepen-007）；**纠正：** 为 D02-deepen-007 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D02-deepen-007）

- [ ] 已写明「深化：上下文分层与预算：SPI 外设驱动 R03 实战——token…」的范围、禁止项与完成定义（D02-deepen-007）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档 的版本/章节并记录核验日期 2026-12-16（D02-deepen-007）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D02-deepen-007）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-deepen-007）
- [ ] 已为 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 准备失败注入或反例检查（D02-deepen-007）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-deepen-007）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-deepen-007）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D02-deepen-007）

## 相关页面（D02-deepen-007）

- R03 基础页：[r03-007-context-layers-spi.md](r03-007-context-layers-spi.md)
- 同模块关联：[r03-deepen-015-token-budget-generic-brief.md](r03-deepen-015-token-budget-generic-brief.md)（记录 D02-deepen-007）
- 跨模块阅读 D05：[r03-001-min-repro.md](../d05-ai-debugging/r03-001-min-repro.md)（记录 D02-deepen-007）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-deepen-007）

## 来源与核验日期（D02-deepen-007）

以下来源用于「深化：上下文分层与预算：SPI 外设驱动 R03…」口径核对（记录 D02-deepen-007），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-007）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-007）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-007）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-007）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-007）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-007）
