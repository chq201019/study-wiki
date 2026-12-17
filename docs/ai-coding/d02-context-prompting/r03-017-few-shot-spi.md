---
title: "few-shot 示例设计：SPI 外设驱动 R03 实战"
description: "选择覆盖边界与反例的最小示例集合并标注期望输出；场景为 SPI 外设驱动（SPI Flash 指令与读写擦除），给出任务书五件套、模板、反例与验收口径（第2层 R03，核验日期 2026-12-16）。"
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

# few-shot 示例设计：SPI 外设驱动 R03 实战

面对「few-shot 示例设计：SPI 外设驱动 R03 实战」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「选择覆盖边界与反例的最小示例集合并标注期望输出；场景为 SPI 外设驱动（SPI Flash…」展开。 本页锚点：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格）…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…」为准（核验日期 2026-12-16，记录 D02-new-017）。

## 本页事实速查（D02-new-017）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） · 记录 D02-new-017 |
| 主题焦点 | 选择覆盖边界与反例的最小示例集合并标注期望输出；场景为 SPI 外设驱动（SPI Flash 指令与读写擦除），给出任务书五件套、模板、反例与验收口径 · 记录 D02-new-017 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时…；记录 D02-new-017 · 记录 D02-new-017 |
| 寄存器/事实/环境 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI；手册依据：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h… · 记录 D02-new-017 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-017 |
| 验收指标 | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；证据可追溯到需求编号与官方手册章节（D02-new-017） · 记录 D02-new-017 |
| 适用版本/核验日期 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-new-017 |

## 场景拆解与适用边界（D02-new-017）

以 few-shot-spi 为检索标识的这篇 R03 页面聚焦「few-shot 示例设计：SPI 外设驱动 R03 实战」。读者应先看对象 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 与验收命令 idf.py set-target esp32s3 && idf.py build，再按 选择覆盖边界与反例的最小示例集合并标注期望输出；场景为 SPI 外设驱动（SPI Flash 指令与读写擦除… 组织上下文，把每一步输出与官方文档章节一起归档。

团队复用时，把 few-shot-spi 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D02-new-017），避免同类问题在 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 上重复出现。

场景补充（few-shot-spi）：对象为 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除），当前核验的版本与日期是 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D02-new-017） 记录，超过上限先缩小任务或压缩上下文（记录 D02-new-017）。

## 关键要点与操作口径（D02-new-017）

1. **目标与边界。** 「few-shot 示例设计：SPI 外设驱动 R03 实战」的目标不是堆叠术语，而是把「选择覆盖边界与反例的最小示例集合并标注期望输出；场景为 SPI 外设驱动（SPI Flash…」变成可复跑的动作、参数与证据，默认只改允许目录。 对象是 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除），所有结论都要落到 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D02-new-017）。 本页记录 D02-new-017 要求把「few-shot 示例设计：SPI 外设驱动 R03 实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 为「few-shot 示例设计：SPI 外设驱动 R03 实战」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 SPI Flash 文档 为主来源，ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI… 作为核对字段与反例来源。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「few-shot 示例设计：SPI 外设驱动 R03 实战」的每次判断都能回溯到原始证据。 围绕 D02-new-017 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-new-017）。
3. **事实与参数。** 关键事实以 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D02-new-017）。 涉及 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 的运行环境与版本前提（ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D02-new-017）。 围绕 D02-new-017 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-new-017）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「选择覆盖边界与反例的最小示例集合并标注期望输出；场景为 SPI 外设驱动（SPI Flash…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D02-new-017）。 对于 D02-new-017，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
5. **验证与证据。** 验收证据必须覆盖 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入…：读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D02-new-017）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D02-new-017）。 本页记录 D02-new-017 要求把「few-shot 示例设计：SPI 外设驱动 R03 实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 最常见失误是把 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D02-new-017）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「选择覆盖边界与反例的最小示例集合并标注期望输出；场景为 SPI 外设驱动（SPI Flash…」补一条回归用例。 本页记录 D02-new-017 要求把「few-shot 示例设计：SPI 外设驱动 R03 实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「few-shot 示例设计：SPI 外设驱动 R03 实战」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D02-new-017）。 围绕 D02-new-017 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-new-017）。
8. **复盘与迁移。** 复盘「选择覆盖边界与反例的最小示例集合并标注期望输出；场景为 SPI 外设驱动（SPI Flash…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 本页结论只适用于已核验的 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D02-new-017）。 围绕 D02-new-017 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-new-017）。

## 任务书五件套模板（D02-new-017）

```markdown
# R03 任务书模板：few-shot 示例设计：SPI 外设驱动 R03 实战（记录 D02-new-017）
## 1. 目标（唯一可验收目标）
- 焦点：选择覆盖边界与反例的最小示例集合并标注期望输出；场景为 SPI 外设驱动（SPI Flash 指令与读写擦除），给出任务书五件套、模板…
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

## 反例对照与上下文预算（D02-new-017）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把 few-shot 示例设计：SPI 外设驱动… 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-new-017 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以… | D02-new-017 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-new-017 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 398 token |
| 任务书 | 五件套 + 验收命令 | 288 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 934 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 526 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

## 检查维度对照表（D02-new-017）

| 检查维度 | 「few-shot 示例设计：SPI 外设驱动 R03 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-new-017） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-new-017） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-new-017） |
| 风险样例 | 是否覆盖 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 | 反例、日志或测试用例 | 记录 D02-new-017 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-new-017 |

## 反模式与修正（D02-new-017）

1. **误区（D02-new-017）：** 在「few-shot 示例设计：SPI 外设驱动 R03 实战」中把「选择覆盖边界与反例的最小示例集合并标注期望输出；场景为 SPI 外设驱动（SPI…」当成口号，没有写成可执行验收标准（D02-new-017）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4…，留档输出与未覆盖边界。
2. **误区（D02-new-017）：** 处理「few-shot 示例设计：SPI 外设驱动 R03 实战」时忽略 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 的触发条件，只按顺利路径测试（D02-new-017）；**纠正：** 为 D02-new-017 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-new-017）：** 撰写「few-shot 示例设计：SPI 外设驱动 R03 实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D02-new-017）；**纠正：** 回到 D02-new-017 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-new-017）：** 推进「few-shot 示例设计：SPI 外设驱动 R03 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-new-017）；**纠正：** 对 D02-new-017 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-new-017）：** 交付「few-shot 示例设计：SPI 外设驱动 R03 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-new-017）；**纠正：** 为 D02-new-017 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单（D02-new-017）

- [ ] 已写明「few-shot 示例设计：SPI 外设驱动 R03 实战」的范围、禁止项与完成定义（D02-new-017）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档 的版本/章节并记录核验日期 2026-12-16（D02-new-017）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D02-new-017）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-new-017）
- [ ] 已为 未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 准备失败注入或反例检查（D02-new-017）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-new-017）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-new-017）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D02-new-017）

## 相关页面与深化（D02-new-017）

- R03 配套深化页：[r03-deepen-017-few-shot-spi-rules.md](r03-deepen-017-few-shot-spi-rules.md)
- 同模块关联：[r03-059-datasheet-cite-can.md](r03-059-datasheet-cite-can.md)
- 跨模块阅读 D05：[r03-001-min-repro.md](../d05-ai-debugging/r03-001-min-repro.md)（记录 D02-new-017）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-new-017）

## 来源核验（D02-new-017）

以下来源用于「few-shot 示例设计：SPI 外设驱动 R03 实战」口径核对（记录 D02-new-017），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-017）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-017）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-017）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-017）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-017）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-017）
