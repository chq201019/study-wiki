---
title: "结构化输出 schema：UART 串口协议 R03 实战"
description: "用 JSON Schema/YAML 模板约束字段、枚举与必填项；场景为 UART 串口协议（UART DMA 与环形缓冲接收），给出任务书五件套、模板、反例与验收口径（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r03", "上下文与提示工程", "新写", "UART 串口协议"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 结构化输出 schema：UART 串口协议 R03 实战

本页解决「结构化输出 schema：UART 串口协议 R03 实战」中的具体环节——「用 JSON Schema/YAML 模板约束字段、枚举与必填项；场景为 UART 串口协议（UART…」，所有建议都落到命令、表格、代码块或检查项上。 本页锚点：TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零…」为准（核验日期 2026-12-16，记录 D02-new-023）。

## 本页锚点与事实参数（D02-new-023）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） · 记录 D02-new-023 |
| 主题焦点 | 用 JSON Schema/YAML 模板约束字段、枚举与必填项；场景为 UART 串口协议（UART DMA 与环形缓冲接收），给出任务书五件套、模板、反例与验收口径 · 记录 D02-new-023 |
| 关键参数/锚点 | TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测 1 字符时间，DMA 缓冲 ≥256 B，环形缓冲容量…；记录… · 记录 D02-new-023 |
| 寄存器/事实/环境 | ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR/RDR/DMAR…；手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4… · 记录 D02-new-023 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-new-023 |
| 验收指标 | 环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零；证据可追溯到需求编号与官方手册章节（D02-new-023） · 记录 D02-new-023 |
| 适用版本/核验日期 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART 章节；核验日期 2026-12-16（D02-new-023）；核验日期：2026-12-16 · 记录 D02-new-023 |

## 场景拆解与适用边界（D02-new-023）

这条 R03 页面的唯一标识是 structured-output-uart，主题为「结构化输出 schema：UART 串口协议 R03 实战」。它强调先写清范围与禁止项，再用 用 JSON Schema/YAML 模板约束字段、枚举与必填项；场景为 UART 串口协议（UART… 驱动实现，避免把 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） 的未验证假设写成既成事实。

团队复用时，把 structured-output-uart 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死…、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D02-new-023），避免同类问题在 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收） 上重复出现。

对 structured-output-uart 的后续维护：关注 ESP-IDF ESP32-S3 UART 文档 的版本更新与条款变化，定期检查 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D02-new-023）。

## 核心要点（D02-new-023）

1. **目标与边界。** 围绕「结构化输出 schema：UART 串口协议 R03 实战」，本页把「用 JSON Schema/YAML 模板约束字段、枚举与必填项；场景为 UART 串口协议…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 UART DMA 与环形缓冲接收 的规格、任务拆解、实现与验收证据（D02-new-023），不顺手改写无关模块。 本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（UART DMA 与环形缓冲接收），先对照 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART 章节… 确认前提，再决定采用哪条命令、模板或规格（记录 D02-new-023）。 围绕 D02-new-023 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
2. **输入与上下文。** 为「结构化输出 schema：UART 串口协议 R03 实战」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 UART 文档 为主来源，ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR… 作为核对字段与反例来源。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「结构化输出 schema：UART 串口协议 R03 实战」的每次判断都能回溯到原始证据。 对于 D02-new-023，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-new-023）。
3. **事实与参数。** 本页涉及的事实字段包括 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测… 与 ESP32-S3 UART0 控制器（基址 0x60000000，寄存器以 ESP-IDF v5.5 uart_reg.h 为准）与 GDMA；STM32G4 USART_CR1/CR3/ISR…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D02-new-023）。 在本页场景下，先确认 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART 章节… 与硬件/仓库实际版本一致，再引用 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1 与是否使用 RTS…；115200 8N1 每字节约 87 µs，空闲检测… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D02-new-023）。 在 D02-new-023 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-new-023）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「用 JSON Schema/YAML 模板约束字段、枚举与必填项；场景为 UART 串口协议…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「结构化输出 schema：UART 串口协议 R03 实战」的结果。 对于 D02-new-023，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-new-023）。
5. **验证与证据。** 验收证据必须覆盖 环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零；证据可追溯到需求编号与官方手册章节…：环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配，检查错误标志清零；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D02-new-023）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D02-new-023）。 在 D02-new-023 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-new-023）。
6. **风险与反例。** 在「结构化输出 schema：UART 串口协议 R03 实战」中最容易踩的坑是 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE 错误标志导致卡死、环形缓冲满覆盖未读数据；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D02-new-023）。 对于 D02-new-023，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-new-023）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「用 JSON Schema/YAML 模板约束字段、枚举与必填项；场景为 UART 串口协议…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D02-new-023）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 在 D02-new-023 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-new-023）。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（UART DMA 与环形缓冲接收） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D02-new-023）。 本页结论只适用于已核验的 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；RP2040 数据手册 UART 章节…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D02-new-023）。 在 D02-new-023 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-new-023）。

## 任务书五件套模板（D02-new-023）

```markdown
# R03 任务书模板：结构化输出 schema：UART 串口协议 R03 实战（记录 D02-new-023）
## 1. 目标（唯一可验收目标）
- 焦点：用 JSON Schema/YAML 模板约束字段、枚举与必填项；场景为 UART 串口协议（UART DMA 与环形缓冲接收）…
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

## 反例对照与上下文预算（D02-new-023）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把 结构化输出 schema：UART 串口协议… 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-new-023 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：ESP32-S3 UART0 控制器（基址… | D02-new-023 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-new-023 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 404 token |
| 任务书 | 五件套 + 验收命令 | 294 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 1012 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 568 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

## 对照表与判定矩阵（D02-new-023）

| 检查维度 | 「结构化输出 schema：UART 串口协议 R03 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-new-023） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 UART 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-new-023） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-new-023） |
| 风险样例 | 是否覆盖 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE/FE… | 反例、日志或测试用例 | 记录 D02-new-023 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-new-023 |

## 常见误区与纠正（D02-new-023）

1. **误区（D02-new-023）：** 在「结构化输出 schema：UART 串口协议 R03 实战」中把「用 JSON Schema/YAML 模板约束字段、枚举与必填项；场景为…」当成口号，没有写成可执行验收标准（D02-new-023）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 环回发送 4 KB 随机帧校验长度/CRC/丢包=0，注入超长帧、溢出与波特率不匹配…，留档输出与未覆盖边界。
2. **误区（D02-new-023）：** 处理「结构化输出 schema：UART 串口协议 R03 实战」时忽略 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE… 的触发条件，只按顺利路径测试（D02-new-023）；**纠正：** 为 D02-new-023 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-new-023）：** 撰写「结构化输出 schema：UART 串口协议 R03 实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 UART 文档（D02-new-023）；**纠正：** 回到 D02-new-023 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-new-023）：** 推进「结构化输出 schema：UART 串口协议 R03 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-new-023）；**纠正：** 对 D02-new-023 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-new-023）：** 交付「结构化输出 schema：UART 串口协议 R03 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-new-023）；**纠正：** 为 D02-new-023 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D02-new-023）

- [ ] 已写明「结构化输出 schema：UART 串口协议 R03 实战」的范围、禁止项与完成定义（D02-new-023）
- [ ] 已核对 ESP-IDF ESP32-S3 UART 文档 的版本/章节并记录核验日期 2026-12-16（D02-new-023）
- [ ] 已确认关键参数 TX/RX 交叉接线并共地，3.3 V 电平，注明波特率 115200 8N1… 与 ESP32-S3 / STM32G4 / RP2040（UART… 实际版本一致（D02-new-023）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-new-023）
- [ ] 已为 RX 中断逐字节阻塞、DMA 缓冲生命周期短于传输、未清 ORE… 准备失败注入或反例检查（D02-new-023）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-new-023）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-new-023）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D02-new-023）

## 延伸阅读（D02-new-023）

- R03 配套深化页：[r03-deepen-023-structured-output-uart-schema.md](r03-deepen-023-structured-output-uart-schema.md)
- 同模块关联：[r03-077-clarify-spi.md](r03-077-clarify-spi.md)
- 跨模块阅读 D05：[r03-001-min-repro.md](../d05-ai-debugging/r03-001-min-repro.md)（记录 D02-new-023）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-new-023）

## 资料来源与核验（D02-new-023）

以下来源用于「结构化输出 schema：UART 串口协议 R03 实战」口径核对（记录 D02-new-023），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-023）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-023）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-023）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-023）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-023）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-new-023）
