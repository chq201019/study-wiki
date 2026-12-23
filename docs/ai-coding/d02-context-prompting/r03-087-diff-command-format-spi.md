---
title: "输出 diff 与命令规范：SPI 外设驱动实战"
description: "要求统一 diff、命令输出与失败日志作为交付格式；场景为 SPI 外设驱动（SPI Flash 指令与读写擦除），给出任务书五件套、模板、反例与验收口径（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "SPI 外设驱动"]
category: AI 辅助开发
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

# 输出 diff 与命令规范：SPI 外设驱动实战

把「输出 diff 与命令规范：SPI 外设驱动实战」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格）…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电…」为准（核验日期 2026-12-16，记录 D02-new-087）。

## 事实锚点（D02-new-087）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除） · 记录 D02-new-087 |
| 主题焦点 | 要求统一 diff、命令输出与失败日志作为交付格式；场景为 SPI 外设驱动（SPI Flash 指令与读写擦除），给出任务书五件套、模板、反例与验收口径 · 记录 D02-new-087 |
| 关键参数/锚点 | CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程 ≤256 B，4 KB 扇区擦除典型数十 ms，超时…；记录 D02-new-087 · 记录 D02-new-087 |
| 寄存器/事实/环境 | ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI 寄存器与 SSI；手册依据：ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h… · 记录 D02-new-087 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-087 |
| 验收指标 | 读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入；证据可追溯到需求编号与官方手册章节（D02-new-087） · 记录 D02-new-087 |
| 适用版本/核验日期 | ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040 数据手册 QSPI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-new-087 |

## 场景拆解与适用边界（D02-new-087）

页面 diff-command-format-spi（D02-new-087）讨论的主题是「输出 diff 与命令规范：SPI 外设驱动实战」。实际落地时，把要求统一 diff、命令输出与失败日志作为交付格式；场景为 SPI 外设驱动（SPI Flash… 写成任务卡与检查项，并让所有结论都能回到 ESP-IDF ESP32-S3 SPI Flash 文档的当前版本与日期。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则执行要求统一 diff、命令输出与失败日志作为交付格式；场景为 SPI 外设驱动（SPI Flash…。若出现未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空，停止叠加补丁，回到最小复现并对照官方来源修正（编号 diff-command-format-spi）。

场景补充（diff-command-format-spi）：对象为 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除），当前核验的版本与日期是 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D02-new-087） 记录，超过上限先缩小任务或压缩上下文（记录 D02-new-087）。

## 实践要点速览（D02-new-087）

1. **目标与边界。** 围绕「输出 diff 与命令规范：SPI 外设驱动实战」，本页把「要求统一 diff、命令输出与失败日志作为交付格式；场景为 SPI 外设驱动（SPI Flash…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 SPI Flash 指令与读写擦除的规格、任务拆解、实现与验收证据（D02-new-087），不顺手改写无关模块。对象是 ESP32-S3 / STM32G4 / RP2040（SPI Flash 指令与读写擦除），所有结论都要落到 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D02-new-087）。在 D02-new-087 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-new-087）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 SPI Flash 文档的版本/章节/访问记录，以及 ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以 ESP-IDF v5.5 spi_mem_reg.h 为准）；STM32G4 QUADSPI_CR/AR/DLR；RP2040 QSPI… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D02-new-087）。长材料只保留与「要求统一 diff、命令输出与失败日志作为交付格式；场景为 SPI 外设驱动（SPI Flash…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据不进入主提示词。对于 D02-new-087，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-new-087）。
3. **事实与参数。** 关键事实以 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D02-new-087）。在本页场景下，先确认 ESP32-S3 TRM SPI/SPI_MEM 章节与 ESP-IDF v5.5 spi_mem_reg.h；STM32G4 RM0440 QUADSPI 章节；RP2040… 与硬件/仓库实际版本一致，再引用 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10 kΩ…；SPI 时钟 ≤40 MHz（按器件规格），页编程… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D02-new-087）。在 D02-new-087 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-new-087）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「要求统一 diff、命令输出与失败日志作为交付格式；场景为 SPI 外设驱动（SPI Flash…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D02-new-087）。在 D02-new-087 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-new-087）。
5. **验证与证据。** 对「输出 diff 与命令规范：SPI 外设驱动实战」的验收要把读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4 KB 图案，掉电/写保护注入转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（SPI Flash 指令与读写擦除）。复验时对照验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D02-new-087）。对于 D02-new-087，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-new-087）。
6. **风险与反例。** 风险侧重点检查未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D02-new-087）。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「要求统一 diff、命令输出与失败日志作为交付格式；场景为 SPI 外设驱动（SPI Flash…」补一条回归用例。在 D02-new-087 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-new-087）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「要求统一 diff、命令输出与失败日志作为交付格式；场景为 SPI 外设驱动（SPI Flash…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D02-new-087）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。围绕 D02-new-087 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-new-087）。
8. **复盘与迁移。** 交付后在记录中写清「输出 diff 与命令规范：SPI 外设驱动实战」的适用边界、要求统一 diff、命令输出与失败日志作为交付格式；场景为 SPI 外设驱动（SPI Flash… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。跨工具或跨版本迁移前，把「要求统一 diff、命令输出与失败日志作为交付格式；场景为 SPI 外设驱动（SPI Flash…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。围绕 D02-new-087 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-new-087）。

## 任务书五件套模板（D02-new-087）

```markdown
#  任务书模板：输出 diff 与命令规范：SPI 外设驱动  实战（记录 D02-new-087）
## 1. 目标（唯一可验收目标）
- 焦点：要求统一 diff、命令输出与失败日志作为交付格式；场景为 SPI 外设驱动（SPI Flash 指令与读写擦除），给出任务书五件套、模板…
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

## 反例对照与上下文预算（D02-new-087）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把输出 diff 与命令规范：SPI 外设驱动… 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-new-087 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：ESP32-S3 SPI_MEM 控制器与缓存映射（寄存器以… | D02-new-087 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-new-087 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 378 token |
| 任务书 | 五件套 + 验收命令 | 288 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 1004 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 756 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

## 核验对照表（D02-new-087）

| 检查维度 | 「输出 diff 与命令规范：SPI 外设驱动实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-new-087） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 SPI Flash 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-new-087） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-new-087） |
| 风险样例 | 是否覆盖未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空 | 反例、日志或测试用例 | 记录 D02-new-087 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-new-087 |

## 典型失败与纠正（D02-new-087）

1. **误区（D02-new-087）：** 在「输出 diff 与命令规范：SPI 外设驱动实战」中把「要求统一 diff、命令输出与失败日志作为交付格式；场景为 SPI 外设驱动…」当成口号，没有写成可执行验收标准（D02-new-087）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过读 JEDEC ID（0x9F）返回 3 字节厂商/型号/容量，擦除-写入-回读 4…，留档输出与未覆盖边界。
2. **误区（D02-new-087）：** 处理「输出 diff 与命令规范：SPI 外设驱动实战」时忽略未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空的触发条件，只按顺利路径测试（D02-new-087）；**纠正：** 为 D02-new-087 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-new-087）：** 撰写「输出 diff 与命令规范：SPI 外设驱动实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 SPI Flash 文档（D02-new-087）；**纠正：** 回到 D02-new-087 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-new-087）：** 推进「输出 diff 与命令规范：SPI 外设驱动实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-new-087）；**纠正：** 对 D02-new-087 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-new-087）：** 交付「输出 diff 与命令规范：SPI 外设驱动实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-new-087）；**纠正：** 为 D02-new-087 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前检查清单（D02-new-087）

- [ ] 已写明「输出 diff 与命令规范：SPI 外设驱动实战」的范围、禁止项与完成定义（D02-new-087）
- [ ] 已核对 ESP-IDF ESP32-S3 SPI Flash 文档的版本/章节并记录核验日期 2026-12-16（D02-new-087）
- [ ] 已确认关键参数 CS/CLK/MOSI/MISO 或 IO0–IO3，3.3 V 供电，CS 上拉 10… 与 ESP32-S3 / STM32G4 / RP2040（SPI… 实际版本一致（D02-new-087）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-new-087）
- [ ] 已为未先擦后写、4 字节地址模式未切换导致高地址回卷、写保护引脚悬空准备失败注入或反例检查（D02-new-087）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-new-087）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-new-087）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-new-087）

## 延伸与互链（D02-new-087）

- 同模块关联：[r03-001-task-brief-five-i2c.md](r03-001-task-brief-five-i2c.md)
- 跨模块阅读 D05：[r03-001-min-repro.md](../d05-ai-debugging/r03-001-min-repro.md)（记录 D02-new-087）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-new-087）

## 参考来源（D02-new-087）

以下来源用于「输出 diff 与命令规范：SPI 外设驱动实战」口径核对（记录 D02-new-087），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 SPI Flash 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/storage/spi_flash.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-087）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-087）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-087）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-087）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-087）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-087）

---

**上一篇**：[输出 diff 与命令规范：I2C 总线驱动实战](./r03-086-diff-command-format-i2c.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[输出 diff 与命令规范：UART 串口协议实战](./r03-088-diff-command-format-uart.md)
