---
title: "深化：UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包——双模型复核与差异记录"
description: "双模型复核与差异记录：围绕「UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r03-023-uart-rs485-prd-adr.md"
manual_ref: "ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI，2026-12-16 核对）"
sources:
  - "ESP-IDF ESP32-S3 UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包——双模型复核与差异记录

「深化：UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包——双模型复核与差异记录」面向需要交付结果的读者：读完应能说清对象 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485…、关键参数与如何证明结果正确。本页锚点：TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切…」为准（核验日期 2026-12-16，记录 D03-deepen-023）。

## 本页事实速查（D03-deepen-023）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485 方向控制与超时） · 记录 D03-deepen-023 |
| 主题焦点 | 双模型复核与差异记录：围绕「UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例 · 记录 D03-deepen-023 |
| 关键参数/锚点 | TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时 3.5 字符时间…；记录… · 记录 D03-deepen-023 |
| 寄存器/事实/环境 | ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART；手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440… · 记录 D03-deepen-023 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-023 |
| 验收指标 | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；证据可追溯到需求编号与官方手册章节（D03-deepen-023） · 记录 D03-deepen-023 |
| 适用版本/核验日期 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-023 |

## 场景拆解与适用边界（D03-deepen-023）

以 uart-rs485-prd-adr-dualreview 为检索标识的这篇页面聚焦「深化：UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包——双模型复核与差异记录」。读者应先看对象 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485… 与验收命令 idf.py set-target esp32s3 && idf.py build，再按双模型复核与差异记录：围绕「UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包：… 组织上下文，把每一步输出与官方文档章节一起归档。

团队复用时，把 uart-rs485-prd-adr-dualreview 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送…、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-023），避免同类问题在 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485… 上重复出现。

场景补充（uart-rs485-prd-adr-dualreview）：对象为 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485…，当前核验的版本与日期是 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-023） 记录，超过上限先缩小任务或压缩上下文（记录 D03-deepen-023）。

## 关键要点与操作口径（D03-deepen-023）

1. **目标与边界。** 处理「深化：UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包——双模型复核与差异记录」时先把「双模型复核与差异记录：围绕「UART 转 RS-485 方向控制与超时 PRD 与 ADR…」的完成定义写清：两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。对象是 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485…，所有结论都要落到 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D03-deepen-023）。本页记录 D03-deepen-023 要求把「深化：UART 转 RS-485 方向控制与超时 PRD 与 ADR…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 UART 文档的版本/章节/访问记录，以及 ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D03-deepen-023）。与本页无关的内容如未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据应裁剪或摘要成带路径的索引；长材料只保留与「双模型复核与差异记录：围绕「UART 转 RS-485 方向控制与超时 PRD 与 ADR…」直接相关的片段。对于 D03-deepen-023，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-deepen-023）。
3. **事实与参数。** 本页涉及的事实字段包括 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE… 与 ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D03-deepen-023）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D03-deepen-023。围绕 D03-deepen-023 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-deepen-023）。
4. **执行与步骤。** 落地「深化：UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包——双模型复核与差异记录」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「UART 转 RS-485 方向控制与超时的规格、任务拆解、实现与验收证据（D03-deepen-023）」的原始目标重新拆分。本页记录 D03-deepen-023 要求把「深化：UART 转 RS-485 方向控制与超时 PRD 与 ADR…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D03-deepen-023）。复验时对照验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D03-deepen-023）。本页记录 D03-deepen-023 要求把「深化：UART 转 RS-485 方向控制与超时 PRD 与 ADR…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 在「深化：UART 转 RS-485 方向控制与超时 PRD 与 ADR 规格包——双模型复核与差异记录」中最容易踩的坑是 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送、总线无偏置导致空闲电平不定；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：把规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-deepen-023）。围绕 D03-deepen-023 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-deepen-023）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「双模型复核与差异记录：围绕「UART 转 RS-485 方向控制与超时 PRD 与 ADR…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D03-deepen-023）。在 D03-deepen-023 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
8. **复盘与迁移。** 复盘「双模型复核与差异记录：围绕「UART 转 RS-485 方向控制与超时 PRD 与 ADR…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D03-deepen-023）。对于 D03-deepen-023，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-deepen-023）。

## 规格模板（D03-deepen-023）

```markdown
# PRD + ADR 规格包（记录 D03-deepen-023）
## 背景与目标
- 目标：UART 转 RS-485 方向控制与超时 在 ESP32-S3 / STM32G4 / RP2040 上可重复验证
- 非目标：不修改与「双模型复核与差异记录：围绕「UART 转 RS-485…」无关的模块
## 需求字段
- 引脚：TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO…
- 寄存器：ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5…
- 手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节…
- 时序：波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时…
## ADR-001：方案选择（D03-deepen-023）
- 状态：双模型复核与差异记录
- 决策：厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯轮询 / 阻塞延时 / 未经验证的第三方库
- 后果：需补上板测试；若 TXE 而非 TC 就释放 DE 截断最后字节、DE… 出现则回滚到基线提交
## 验收与证据
- 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切
- 寄存器地址/位域逐条附手册章节与版本，未核验项标注待上板/待手册核对
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-023）

| 阶段 | 「深化：UART 转 RS-485 方向控制与超时 PRD…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440… | 记录 D03-deepen-023 |
| Plan | 先核对 ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-023 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-023 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-023 |
| Verify | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；人工复核 TXE 而非 TC 就释放 DE 截断最后字节、DE… | 记录 D03-deepen-023 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B 差分线加 120 Ω 终端与偏置电阻（D03-deepen-023） |
| 寄存器/地址/位域 | ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART（D03-deepen-023） |
| 时序约束 | 波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时 3.5 字符时间，总线空闲检测 ≤5 ms（D03-deepen-023） |
| 手册依据与版本 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI，2026-12-16 核对）（D03-deepen-023） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-023） |

## 检查维度对照表（D03-deepen-023）

| 检查维度 | 「深化：UART 转 RS-485 方向控制与超时 PRD 与…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-023） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 UART 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-023） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-023） |
| 风险样例 | 是否覆盖 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… | 反例、日志或测试用例 | 记录 D03-deepen-023 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-023 |

## 反模式与修正（D03-deepen-023）

1. **误区（D03-deepen-023）：** 在「深化：UART 转 RS-485 方向控制与超时 PRD 与 ADR…」中把「双模型复核与差异记录：围绕「UART 转 RS-485 方向控制与超时 PRD…」当成口号，没有写成可执行验收标准（D03-deepen-023）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突…，留档输出与未覆盖边界。
2. **误区（D03-deepen-023）：** 处理「深化：UART 转 RS-485 方向控制与超时 PRD 与 ADR…」时忽略 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 的触发条件，只按顺利路径测试（D03-deepen-023）；**纠正：** 为 D03-deepen-023 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-023）：** 撰写「深化：UART 转 RS-485 方向控制与超时 PRD 与 ADR…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 UART 文档（D03-deepen-023）；**纠正：** 回到 D03-deepen-023 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-deepen-023）：** 推进「深化：UART 转 RS-485 方向控制与超时 PRD 与 ADR…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-023）；**纠正：** 对 D03-deepen-023 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-023）：** 交付「深化：UART 转 RS-485 方向控制与超时 PRD 与 ADR…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-023）；**纠正：** 为 D03-deepen-023 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单（D03-deepen-023）

- [ ] 已写明「深化：UART 转 RS-485 方向控制与超时 PRD 与 ADR…」的范围、禁止项与完成定义（D03-deepen-023）
- [ ] 已核对 ESP-IDF ESP32-S3 UART 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-023）
- [ ] 已确认关键参数 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制… 与 ESP32-S3 / STM32G4 / RP2040（UART 转… 实际版本一致（D03-deepen-023）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-023）
- [ ] 已为 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 准备失败注入或反例检查（D03-deepen-023）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-023）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-023）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-023）

## 相关页面与深化（D03-deepen-023）

- 基础页：[r03-023-uart-rs485-prd-adr.md](r03-023-uart-rs485-prd-adr.md)
- 同模块关联：[r03-deepen-020-uart-dma-ring-prd-adr-errorcontract.md](r03-deepen-020-uart-dma-ring-prd-adr-errorcontract.md)（记录 D03-deepen-023）
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-deepen-023）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-deepen-023）

## 来源核验（D03-deepen-023）

以下来源用于「深化：UART 转 RS-485 方向控制与超时 PRD 与…」口径核对（记录 D03-deepen-023），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-023）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-023）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-023）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-023）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-023）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-023）

---

**上一篇**：[UART 转 RS-485 方向控制与超时接口契约规格——规格评审清单与反例](./r03-deepen-022-uart-rs485-contract-review.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r03-deepen-024-uart-rs485-acceptance-rollback](./r03-deepen-024-uart-rs485-acceptance-rollback.md)
