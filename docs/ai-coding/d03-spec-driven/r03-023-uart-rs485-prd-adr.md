---
title: "UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包：R03 总线驱动规格与验收"
description: "为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）编写 PRD 与 ADR 规格包：背景目标、非目标、方案决策、替代方案、风险与验收；寄存器/引脚/时序逐条附官方手册章节与版本，走通 S（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r03", "规格驱动开发", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI，2026-12-16 核对）"
sources:
  - "ESP-IDF ESP32-S3 UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包：R03 总线驱动规格与验收

面对「UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包：R03 总线驱动规格与验收」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040…」展开。 本页锚点：TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切…」为准（核验日期 2026-12-16，记录 D03-new-023）。

## 输入与约束锚点（D03-new-023）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485 方向控制与超时） · 记录 D03-new-023 |
| 主题焦点 | 为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）编写 PRD 与 ADR 规格包：背景目标、非目标、方案决策、替代方案、风险与验收；寄存器/引脚… · 记录 D03-new-023 |
| 关键参数/锚点 | TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时 3.5 字符时间…；记录 D03-new-023 · 记录 D03-new-023 |
| 寄存器/事实/环境 | ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART；手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440… · 记录 D03-new-023 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-023 |
| 验收指标 | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；证据可追溯到需求编号与官方手册章节（D03-new-023） · 记录 D03-new-023 |
| 适用版本/核验日期 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…；核验日期 2026-12-16（D03-new-023…；核验日期：2026-12-16 · 记录 D03-new-023 |

## 场景拆解与适用边界（D03-new-023）

在标识 uart-rs485-prd-adr 的 R03 记录中，我们围绕「UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包：R03 总线驱动规格与验收」给出一条可复跑路径：先固定 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485… 的版本，再把 为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）编写… 拆成最小步骤，最后用证据表判断通过还是驳回。

从风险控制看，TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 是必须前置检查的项；同时要防止 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（记录 D03-new-023）。建议把这两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（记录 D03-new-023）。

记录 D03-new-023 的复核提示：把 ESP-IDF ESP32-S3 UART 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）编写… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 uart-rs485-prd-adr。

## 核心结论（D03-new-023）

1. **目标与边界。** 围绕「UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包：R03 总线驱动规格与验收」，本页把「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 UART 转 RS-485 方向控制与超时 的规格、任务拆解、实现与验收证据（D03-new-023），不顺手改写无关模块。 在 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485… 上执行前先固定版本与基线：TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D03-new-023）。 对于 D03-new-023，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
2. **输入与上下文。** 为「UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包：R03 总线驱动规格与验收」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 UART 文档 为主来源，ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART… 作为核对字段与反例来源。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」直接相关的片段（记录 D03-new-023）。 在 D03-new-023 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-023）。
3. **事实与参数。** 关键事实以 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D03-new-023）。 在本页场景下，先确认 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…… 与硬件/仓库实际版本一致，再引用 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D03-new-023）。 围绕 D03-new-023 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-023）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态（记录 D03-new-023）。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包：R03 总线驱动规格与验收」的结果。 本页记录 D03-new-023 要求把「UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包：R03…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验收证据必须覆盖 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；证据可追溯到需求编号与官方手册章节…：两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D03-new-023）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包：R03 总线驱动规格与验收」的遗留清单中跟踪到关闭；证据存放位置统一。 在 D03-new-023 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-023）。
6. **风险与反例。** 最常见失误是把 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送、总线无偏置导致空闲电平不定 当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485… 上表现为间歇性故障、重复返工或无法复现的回归（记录 D03-new-023）。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 UART 文档 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D03-new-023）。 在 D03-new-023 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-023）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D03-new-023）。 围绕 D03-new-023 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-023）。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（UART 转 RS-485 方向控制与超时） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D03-new-023）。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D03-new-023）。 本页记录 D03-new-023 要求把「UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包：R03…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 规格模板（D03-new-023）

```markdown
# PRD + ADR 规格包（记录 D03-new-023）
## 背景与目标
- 目标：UART 转 RS-485 方向控制与超时 在 ESP32-S3 / STM32G4 / RP2040 上可重复验证
- 非目标：不修改与「为 UART 转 RS-485 方向控制与超时…」无关的模块
## 需求字段
- 引脚：TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO…
- 寄存器：ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5…
- 手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节…
- 时序：波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时…
## ADR-001：方案选择（D03-new-023）
- 状态：提议/已接受（按评审记录）
- 决策：厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯轮询 / 阻塞延时 / 未经验证的第三方库
- 后果：需补上板测试；若 TXE 而非 TC 就释放 DE 截断最后字节、DE… 出现则回滚到基线提交
## 验收与证据
- 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切
- 寄存器地址/位域逐条附手册章节与版本，未核验项标注待上板/待手册核对
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-023）

| 阶段 | 「UART 转 RS-485 方向控制与超时 PRD 与…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440… | 记录 D03-new-023 |
| Plan | 先核对 ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-023 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-023 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-023 |
| Verify | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；人工复核 TXE 而非 TC 就释放 DE 截断最后字节、DE… | 记录 D03-new-023 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B 差分线加 120 Ω 终端与偏置电阻（D03-new-023） |
| 寄存器/地址/位域 | ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART（D03-new-023） |
| 时序约束 | 波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时 3.5 字符时间，总线空闲检测 ≤5 ms（D03-new-023） |
| 手册依据与版本 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI，2026-12-16 核对）（D03-new-023） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-023） |

## 记录与判定表（D03-new-023）

| 检查维度 | 「UART 转 RS-485 方向控制与超时 PRD 与…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-023） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 UART 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-023） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-023） |
| 风险样例 | 是否覆盖 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… | 反例、日志或测试用例 | 记录 D03-new-023 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-023 |

## 误区对照（D03-new-023）

1. **误区（D03-new-023）：** 在「UART 转 RS-485 方向控制与超时 PRD 与 ADR…」中把「为 UART 转 RS-485 方向控制与超时（ESP32-S3 /…」当成口号，没有写成可执行验收标准（D03-new-023）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突…，留档输出与未覆盖边界。
2. **误区（D03-new-023）：** 处理「UART 转 RS-485 方向控制与超时 PRD 与 ADR…」时忽略 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 的触发条件，只按顺利路径测试（D03-new-023）；**纠正：** 为 D03-new-023 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-023）：** 撰写「UART 转 RS-485 方向控制与超时 PRD 与 ADR…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 UART 文档（D03-new-023）；**纠正：** 回到 D03-new-023 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-023）：** 推进「UART 转 RS-485 方向控制与超时 PRD 与 ADR…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-023）；**纠正：** 对 D03-new-023 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-023）：** 交付「UART 转 RS-485 方向控制与超时 PRD 与 ADR…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-023）；**纠正：** 为 D03-new-023 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D03-new-023）

- [ ] 已写明「UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包：R03…」的范围、禁止项与完成定义（D03-new-023）
- [ ] 已核对 ESP-IDF ESP32-S3 UART 文档 的版本/章节并记录核验日期 2026-12-16（D03-new-023）
- [ ] 已确认关键参数 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制… 与 ESP32-S3 / STM32G4 / RP2040（UART 转… 实际版本一致（D03-new-023）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-023）
- [ ] 已为 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 准备失败注入或反例检查（D03-new-023）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-023）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-023）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D03-new-023）

## 延伸阅读（D03-new-023）

- R03 配套深化页：[r03-deepen-023-uart-rs485-prd-adr-dualreview.md](r03-deepen-023-uart-rs485-prd-adr-dualreview.md)
- R03 原位补强原页：[r02-001-gpio-debounce-contract.md](r02-001-gpio-debounce-contract.md)
- 同模块关联：[r03-004-i2c-mux-contract.md](r03-004-i2c-mux-contract.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-023）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-023）

## 来源（D03-new-023）

以下来源用于「UART 转 RS-485 方向控制与超时 PRD 与 ADR…」口径核对（记录 D03-new-023），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-023）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-023）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-023）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-023）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-023）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-023）
