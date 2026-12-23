---
title: "深化：多轮上下文压缩：UART 串口协议实战——few-shot 示例库整理"
description: "few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍；围绕「多轮上下文压缩：UART 串口协议实战」给出对比表、模板与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "UART 串口协议"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r03-048-multiturn-compact-uart.md"
sources:
  - "ESP-IDF ESP32-S3 UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 多轮上下文压缩：UART 串口协议实战——few-shot 示例库整理

围绕「深化：多轮上下文压缩：UART 串口协议实战——few-shot 示例库整理」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍；围绕「多轮上下文压缩…」。本页锚点：TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零…」为准（核验日期 2026-12-16，记录 D02-deepen-048）。

## 本页锚点与事实参数（D02-deepen-048）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） · 记录 D02-deepen-048 |
| 主题焦点 | few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍；围绕「多轮上下文压缩：UART 串口协议实战」给出对比表、模板与验收证据 · 记录 D02-deepen-048 |
| 关键参数/锚点 | TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测 1 字符时间，DMA 缓冲 ≥256 B，环形缓冲容量…；记录… · 记录 D02-deepen-048 |
| 寄存器/事实/环境 | ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR/RDR/DMAR…；手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4… · 记录 D02-deepen-048 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-048 |
| 验收指标 | 环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零；证据可追溯到需求编号与官方手册章节（D02-deepen-048） · 记录 D02-deepen-048 |
| 适用版本/核验日期 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART 章节；核验日期 2026-12-16（D02-deepen-048…；核验日期：2026-12-16 · 记录 D02-deepen-048 |

## 场景拆解与适用边界（D02-deepen-048）

本页标识 multiturn-compact-uart-fewshot（记录 D02-deepen-048）对应的工程场景是：深化：多轮上下文压缩：UART 串口协议实战——few-shot 示例库整理。它的价值不在于堆叠术语，而在于把 few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍；围绕「多轮上下文压缩… 拆成可执行的输入、动作、证据与回滚，并明确 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） 上的适用版本与边界。

若要把本页 multiturn-compact-uart-fewshot 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死… 与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（记录 D02-deepen-048）。

场景补充（multiturn-compact-uart-fewshot）：对象为 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收），当前核验的版本与日期是 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D02-deepen-048） 记录，超过上限先缩小任务或压缩上下文（记录 D02-deepen-048）。

## 核心要点（D02-deepen-048）

1. **目标与边界。** 围绕「深化：多轮上下文压缩：UART 串口协议实战——few-shot 示例库整理」，本页把「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 UART DMA 与环形缓冲接收的规格、任务拆解、实现与验收证据（D02-deepen-048），不顺手改写无关模块。对象是 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收），所有结论都要落到 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D02-deepen-048）。围绕 D02-deepen-048 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-048）。
2. **输入与上下文。** 为「深化：多轮上下文压缩：UART 串口协议实战——few-shot 示例库整理」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 UART 文档为主来源，ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR… 作为核对字段与反例来源。与本页无关的内容如未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据应裁剪或摘要成带路径的索引；长材料只保留与「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍…」直接相关的片段（记录 D02-deepen-048）。对于 D02-deepen-048，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-deepen-048）。
3. **事实与参数。** 本页涉及的事实字段包括 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测… 与 ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D02-deepen-048）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D02-deepen-048。对于 D02-deepen-048，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-deepen-048）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态（记录 D02-deepen-048）。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「UART DMA 与环形缓冲接收的规格、任务拆解、实现与验收证据（D02-deepen-048）」的原始目标重新拆分。围绕 D02-deepen-048 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-048）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D02-deepen-048）。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D02-deepen-048）。围绕 D02-deepen-048 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-048）。
6. **风险与反例。** 最常见失误是把 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死、环形缓冲满覆盖未读数据当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D02-deepen-048）。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 UART 文档对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D02-deepen-048）。围绕 D02-deepen-048 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-048）。
7. **权限、合规与成本。** 执行「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行（记录 D02-deepen-048）。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D02-deepen-048）。在 D02-deepen-048 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
8. **复盘与迁移。** 将本页的规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（UART DMA 与环形缓冲接收） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D02-deepen-048）。跨工具或跨版本迁移前，把「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径（记录 D02-deepen-048）。对于 D02-deepen-048，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-deepen-048）。

## 任务书五件套模板（D02-deepen-048）

```markdown
#  任务书模板：深化：多轮上下文压缩：UART 串口协议  实战——few-shot 示例库整理（记录 D02-deepen-048）
## 1. 目标（唯一可验收目标）
- 焦点：few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍；围绕「多轮上下文压缩：UART 串口协议 …
- 对象：ESP32-S3 / STM32G4 / RP2040 / UART DMA 与环形缓冲接收；只允许修改驱动与测试目录
## 2. 环境与事实源
- 引脚与复用：TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS/CTS
- 寄存器/外设：ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA…
- 官方来源：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART…（2026-12-16 核对）
## 3. 约束与边界
- 时序：115200 8N1 每字节约 87 µs，空闲检测 1 字符时间，DMA 缓冲 ≥256 B，环形缓冲容量 ≥2×最大帧
- 禁止编造寄存器/API；禁止在 ISR 阻塞；禁止跳过测试；禁止输出密钥
## 4. 验收标准
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码
- 证据：环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

## 反例对照与上下文预算（D02-deepen-048）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把深化：多轮上下文压缩：UART 串口协议 … 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-deepen-048 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：ESP32-S3 UART0 控制器（基址… | D02-deepen-048 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-deepen-048 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 339 token |
| 任务书 | 五件套 + 验收命令 | 339 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 827 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 593 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

## 对照表与判定矩阵（D02-deepen-048）

| 检查维度 | 「深化：多轮上下文压缩：UART 串口协议 …」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-deepen-048） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 UART 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-deepen-048） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-deepen-048） |
| 风险样例 | 是否覆盖 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE… | 反例、日志或测试用例 | 记录 D02-deepen-048 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-deepen-048 |

## 常见误区与纠正（D02-deepen-048）

1. **误区（D02-deepen-048）：** 在「深化：多轮上下文压缩：UART 串口协议 …」中把「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取…」当成口号，没有写成可执行验收标准（D02-deepen-048）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配…，留档输出与未覆盖边界。
2. **误区（D02-deepen-048）：** 处理「深化：多轮上下文压缩：UART 串口协议 …」时忽略 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE… 的触发条件，只按顺利路径测试（D02-deepen-048）；**纠正：** 为 D02-deepen-048 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-deepen-048）：** 撰写「深化：多轮上下文压缩：UART 串口协议 …」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 UART 文档（D02-deepen-048）；**纠正：** 回到 D02-deepen-048 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-deepen-048）：** 推进「深化：多轮上下文压缩：UART 串口协议 …」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-deepen-048）；**纠正：** 对 D02-deepen-048 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-deepen-048）：** 交付「深化：多轮上下文压缩：UART 串口协议 …」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-deepen-048）；**纠正：** 为 D02-deepen-048 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D02-deepen-048）

- [ ] 已写明「深化：多轮上下文压缩：UART 串口协议实战——few-shot…」的范围、禁止项与完成定义（D02-deepen-048）
- [ ] 已核对 ESP-IDF ESP32-S3 UART 文档的版本/章节并记录核验日期 2026-12-16（D02-deepen-048）
- [ ] 已确认关键参数 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1… 与 ESP32-S3 / STM32G4 / RP2040（UART… 实际版本一致（D02-deepen-048）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-deepen-048）
- [ ] 已为 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE… 准备失败注入或反例检查（D02-deepen-048）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-deepen-048）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-deepen-048）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D02-deepen-048）

## 延伸阅读（D02-deepen-048）

- 基础页：[r03-048-multiturn-compact-uart.md](r03-048-multiturn-compact-uart.md)
- 同模块关联：[r03-deepen-061-template-ab-i2c-fewshot.md](r03-deepen-061-template-ab-i2c-fewshot.md)（记录 D02-deepen-048）
- 跨模块阅读 D05：[r03-001-min-repro.md](../d05-ai-debugging/r03-001-min-repro.md)（记录 D02-deepen-048）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-deepen-048）

## 资料来源与核验（D02-deepen-048）

以下来源用于「深化：多轮上下文压缩：UART 串口协议 …」口径核对（记录 D02-deepen-048），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-048）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-048）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-048）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-048）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-048）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-048）

---

**上一篇**：[多轮上下文压缩：SPI 外设驱动实战——数据手册引用链核对](./r03-deepen-047-multiturn-compact-spi-citation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[多轮上下文压缩：CAN 总线通信实战——输出 schema 校验复盘](./r03-deepen-049-multiturn-compact-can-schema.md)
