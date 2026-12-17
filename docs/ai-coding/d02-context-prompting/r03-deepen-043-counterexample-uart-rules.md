---
title: "深化：反例对照改写：UART 串口协议 R03 实战——跨工具规则迁移"
description: "跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突；围绕「反例对照改写：UART 串口协议 R03 实战」给出对比表、模板与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r03", "上下文与提示工程", "深化", "UART 串口协议"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R03
base_page: "d02-context-prompting/r03-043-counterexample-uart.md"
sources:
  - "ESP-IDF ESP32-S3 UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：反例对照改写：UART 串口协议 R03 实战——跨工具规则迁移

本页解决「深化：反例对照改写：UART 串口协议 R03 实战——跨工具规则迁移」中的具体环节——「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」，所有建议都落到命令、表格、代码块或检查项上。 本页锚点：TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零…」为准（核验日期 2026-12-16，记录 D02-deepen-043）。

## 场景锚点与输入事实（D02-deepen-043）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） · 记录 D02-deepen-043 |
| 主题焦点 | 跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突；围绕「反例对照改写：UART 串口协议 R03 实战」给出对比表、模板与验收证据 · 记录 D02-deepen-043 |
| 关键参数/锚点 | TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测 1 字符时间，DMA 缓冲 ≥256 B，环形缓冲容量…；记录… · 记录 D02-deepen-043 |
| 寄存器/事实/环境 | ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR/RDR/DMAR…；手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4… · 记录 D02-deepen-043 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-043 |
| 验收指标 | 环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零；证据可追溯到需求编号与官方手册章节（D02-deepen-043） · 记录 D02-deepen-043 |
| 适用版本/核验日期 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART 章节；核验日期 2026-12-16（D02-deepen-043…；核验日期：2026-12-16 · 记录 D02-deepen-043 |

## 场景拆解与适用边界（D02-deepen-043）

counterexample-uart-rules 页面（D02-deepen-043）回答的核心问题是：如何把「深化：反例对照改写：UART 串口协议 R03 实战——跨工具规则迁移」变成可验收的工程动作。答案包括固定对象 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收）、准备 ESP-IDF ESP32-S3 UART 文档 章节、记录命令与 diff，以及把 跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突… 纳入清单。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D02-deepen-043）。对 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） 而言，特别要检查 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死… 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D02-deepen-043）。

对 counterexample-uart-rules 的后续维护：关注 ESP-IDF ESP32-S3 UART 文档 的版本更新与条款变化，定期检查 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D02-deepen-043）。

## 关键结论（8 条）（D02-deepen-043）

1. **目标与边界。** 围绕「深化：反例对照改写：UART 串口协议 R03 实战——跨工具规则迁移」，本页把「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 UART DMA 与环形缓冲接收 的规格、任务拆解、实现与验收证据（D02-deepen-043），不顺手改写无关模块。 对象是 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收），所有结论都要落到 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D02-deepen-043）。 围绕 D02-deepen-043 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-043）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 UART 文档 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D02-deepen-043）。 长材料只保留与「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词。 在 D02-deepen-043 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-043）。
3. **事实与参数。** 关键事实以 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D02-deepen-043）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D02-deepen-043。 对于 D02-deepen-043，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时（记录 D02-deepen-043）。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：反例对照改写：UART 串口协议 R03 实战——跨工具规则迁移」的结果。 本页记录 D02-deepen-043 要求把「深化：反例对照改写：UART 串口协议 R03 实战——跨工具规则迁移」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D02-deepen-043）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：反例对照改写：UART 串口协议 R03 实战——跨工具规则迁移」的遗留清单中跟踪到关闭；证据存放位置统一。 围绕 D02-deepen-043 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-043）。
6. **风险与反例。** 风险侧重点检查 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死、环形缓冲满覆盖未读数据 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D02-deepen-043）。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D02-deepen-043）。 本页记录 D02-deepen-043 要求把「深化：反例对照改写：UART 串口协议 R03 实战——跨工具规则迁移」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录（记录 D02-deepen-043）。 数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D02-deepen-043）。 在 D02-deepen-043 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-043）。
8. **复盘与迁移。** 交付后在记录中写清「深化：反例对照改写：UART 串口协议 R03 实战——跨工具规则迁移」的适用边界、跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D02-deepen-043）。 围绕 D02-deepen-043 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-043）。

## 任务书五件套模板（D02-deepen-043）

```markdown
# R03 任务书模板：深化：反例对照改写：UART 串口协议 R03 实战——跨工具规则迁移（记录 D02-deepen-043）
## 1. 目标（唯一可验收目标）
- 焦点：跨工具规则迁移：把同一约束在 AGENTS.md、Rules、系统提示与任务书之间映射并处理冲突；围绕「反例对照改写：UART 串口协议…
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

## 反例对照与上下文预算（D02-deepen-043）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把 深化：反例对照改写：UART 串口协议 R03… 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-deepen-043 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：ESP32-S3 UART0 控制器（基址… | D02-deepen-043 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-deepen-043 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 334 token |
| 任务书 | 五件套 + 验收命令 | 334 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 762 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 558 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

## 判定矩阵（D02-deepen-043）

| 检查维度 | 「深化：反例对照改写：UART 串口协议 R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-deepen-043） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 UART 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-deepen-043） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-deepen-043） |
| 风险样例 | 是否覆盖 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE… | 反例、日志或测试用例 | 记录 D02-deepen-043 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-deepen-043 |

## 反例与纠偏（D02-deepen-043）

1. **误区（D02-deepen-043）：** 在「深化：反例对照改写：UART 串口协议 R03…」中把「跨工具规则迁移：把同一约束在 AGENTS.md、Rules…」当成口号，没有写成可执行验收标准（D02-deepen-043）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配…，留档输出与未覆盖边界。
2. **误区（D02-deepen-043）：** 处理「深化：反例对照改写：UART 串口协议 R03…」时忽略 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE… 的触发条件，只按顺利路径测试（D02-deepen-043）；**纠正：** 为 D02-deepen-043 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-deepen-043）：** 撰写「深化：反例对照改写：UART 串口协议 R03…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 UART 文档（D02-deepen-043）；**纠正：** 回到 D02-deepen-043 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-deepen-043）：** 推进「深化：反例对照改写：UART 串口协议 R03…」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-deepen-043）；**纠正：** 对 D02-deepen-043 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-deepen-043）：** 交付「深化：反例对照改写：UART 串口协议 R03…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-deepen-043）；**纠正：** 为 D02-deepen-043 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D02-deepen-043）

- [ ] 已写明「深化：反例对照改写：UART 串口协议 R03 实战——跨工具规则迁移」的范围、禁止项与完成定义（D02-deepen-043）
- [ ] 已核对 ESP-IDF ESP32-S3 UART 文档 的版本/章节并记录核验日期 2026-12-16（D02-deepen-043）
- [ ] 已确认关键参数 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1… 与 ESP32-S3 / STM32G4 / RP2040（UART… 实际版本一致（D02-deepen-043）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-deepen-043）
- [ ] 已为 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE… 准备失败注入或反例检查（D02-deepen-043）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-deepen-043）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-deepen-043）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D02-deepen-043）

## 相关页面（D02-deepen-043）

- R03 基础页：[r03-043-counterexample-uart.md](r03-043-counterexample-uart.md)
- 同模块关联：[r03-deepen-046-multiturn-compact-i2c-budget.md](r03-deepen-046-multiturn-compact-i2c-budget.md)（记录 D02-deepen-043）
- 跨模块阅读 D05：[r03-001-min-repro.md](../d05-ai-debugging/r03-001-min-repro.md)（记录 D02-deepen-043）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-deepen-043）

## 来源与核验日期（D02-deepen-043）

以下来源用于「深化：反例对照改写：UART 串口协议 R03…」口径核对（记录 D02-deepen-043），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-043）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-043）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-043）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-043）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-043）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-043）
