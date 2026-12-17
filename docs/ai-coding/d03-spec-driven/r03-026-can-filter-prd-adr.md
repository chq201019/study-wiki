---
title: "CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03 总线驱动规格与验收"
description: "为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器）编写 PRD 与 ADR 规格包：背景目标、非目标、方案决策、替代方案、风险与验收；寄存器/引脚/时序逐条附官方手册（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r03", "规格驱动开发", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO 11898-1"
sources:
  - "ESP-IDF ESP32-S3 TWAI(CAN) 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CAN 规范（ISO 11898） · https://www.iso.org/standard/63648.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03 总线驱动规格与验收

本页从工程落地角度处理「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03 总线驱动规格与验收」，重点是把「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /…」变成可验证的动作、参数与证据，覆盖 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器…。 本页锚点：CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断…」为准（核验日期 2026-12-16，记录 D03-new-026）。

## 对象、参数与验收锚点（D03-new-026）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN 验收过滤器与接收队列） · 记录 D03-new-026 |
| 主题焦点 | 为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器）编写 PRD 与 ADR 规格包：背景目标、非目标、方案决策、替代方案、风险与验收；寄存器/引脚… · 记录 D03-new-026 |
| 关键参数/锚点 | CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%，接收队列深度 ≥16，溢出计数可读，过滤器配置后仅收目标…；记录 D03-new-026 · 记录 D03-new-026 |
| 寄存器/事实/环境 | STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）；MCP2515…；手册依据：ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4… · 记录 D03-new-026 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-026 |
| 验收指标 | 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧；证据可追溯到需求编号与官方手册章节（D03-new-026） · 记录 D03-new-026 |
| 适用版本/核验日期 | ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO 11898-1；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-026 |

## 场景拆解与适用边界（D03-new-026）

页面 can-filter-prd-adr（D03-new-026）讨论的主题是「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03 总线驱动规格与验收」。实际落地时，把 为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /… 写成任务卡与检查项，并让所有结论都能回到 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的当前版本与日期。

团队复用时，把 can-filter-prd-adr 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-new-026），避免同类问题在 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器… 上重复出现。

场景补充（can-filter-prd-adr）：对象为 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器…，当前核验的版本与日期是 ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D03-new-026） 记录，超过上限先缩小任务或压缩上下文（记录 D03-new-026）。

## 方法要点（8 条）（D03-new-026）

1. **目标与边界。** 处理「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03 总线驱动规格与验收」时先把「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /…」的完成定义写清：两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。 对象是 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN…，所有结论都要落到 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D03-new-026）。 对于 D03-new-026，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-026）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的版本/章节/访问记录，以及 STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D03-new-026）。 长材料只保留与「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词（记录 D03-new-026）。 在 D03-new-026 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-026）。
3. **事实与参数。** 参数侧先记录 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%…；涉及寄存器或配置字段时按 STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D03-new-026）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D03-new-026。 对于 D03-new-026，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-026）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「CAN 验收过滤器与接收队列 的规格、任务拆解、实现与验收证据（D03-new-026）」的原始目标重新拆分。 本页记录 D03-new-026 要求把「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D03-new-026）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D03-new-026）。 围绕 D03-new-026 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
6. **风险与反例。** 最常见失误是把 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复 当成小问题跳过，结果在 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN… 上表现为间歇性故障、重复返工或无法复现的回归（记录 D03-new-026）。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-new-026）。 本页记录 D03-new-026 要求把「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03 总线驱动规格与验收」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D03-new-026）。 本页记录 D03-new-026 要求把「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 交付后在记录中写清「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03 总线驱动规格与验收」的适用边界、为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器… 是否退化，再决定是否迁移并更新来源日期（记录 D03-new-026）。 在 D03-new-026 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-026）。

## 规格模板（D03-new-026）

```markdown
# PRD + ADR 规格包（记录 D03-new-026）
## 背景与目标
- 目标：CAN 验收过滤器与接收队列 在 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器 上可重复验证
- 非目标：不修改与「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN…」无关的模块
## 需求字段
- 引脚：CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接…
- 寄存器：STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3…
- 手册依据：ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节…
- 时序：500 kbit/s，采样点 75–87.5%，接收队列深度 ≥16，溢出计数可读…
## ADR-001：方案选择（D03-new-026）
- 状态：提议/已接受（按评审记录）
- 决策：厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯轮询 / 阻塞延时 / 未经验证的第三方库
- 后果：需补上板测试；若 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失… 出现则回滚到基线提交
## 验收与证据
- 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧
- 寄存器地址/位域逐条附手册章节与版本，未核验项标注待上板/待手册核对
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-026）

| 阶段 | 「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器），手册：ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440… | 记录 D03-new-026 |
| Plan | 先核对 STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-026 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-026 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-026 |
| Verify | 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断…；人工复核 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失… | 记录 D03-new-026 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU TX/RX，共地（D03-new-026） |
| 寄存器/地址/位域 | STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）；MCP2515 RXFnSIDH…（D03-new-026） |
| 时序约束 | 500 kbit/s，采样点 75–87.5%，接收队列深度 ≥16，溢出计数可读，过滤器配置后仅收目标 ID（D03-new-026） |
| 手册依据与版本 | ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO 11898-1（D03-new-026） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-026） |

## 风险与证据矩阵（D03-new-026）

| 检查维度 | 「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-026） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 TWAI(CAN) 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-026） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-026） |
| 风险样例 | 是否覆盖 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… | 反例、日志或测试用例 | 记录 D03-new-026 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-026 |

## 常见误区（D03-new-026）

1. **误区（D03-new-026）：** 在「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03…」中把「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN /…」当成口号，没有写成可执行验收标准（D03-new-026）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO…，留档输出与未覆盖边界。
2. **误区（D03-new-026）：** 处理「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03…」时忽略 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… 的触发条件，只按顺利路径测试（D03-new-026）；**纠正：** 为 D03-new-026 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-026）：** 撰写「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 TWAI(CAN) 文档（D03-new-026）；**纠正：** 回到 D03-new-026 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-026）：** 推进「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-026）；**纠正：** 对 D03-new-026 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-026）：** 交付「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-026）；**纠正：** 为 D03-new-026 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D03-new-026）

- [ ] 已写明「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03…」的范围、禁止项与完成定义（D03-new-026）
- [ ] 已核对 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的版本/章节并记录核验日期 2026-12-16（D03-new-026）
- [ ] 已确认关键参数 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230… 与 STM32G4 FDCAN / ESP32-S3 TWAI /… 实际版本一致（D03-new-026）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-026）
- [ ] 已为 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… 准备失败注入或反例检查（D03-new-026）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-026）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-026）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D03-new-026）

## 关联阅读（D03-new-026）

- R03 原位补强原页：[r02-deepen-001-gpio-debounce-contract-review.md](r02-deepen-001-gpio-debounce-contract-review.md)
- 同模块关联：[r03-013-spi-display-contract.md](r03-013-spi-display-contract.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-026）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-026）

## 资料来源（D03-new-026）

以下来源用于「CAN 验收过滤器与接收队列 PRD 与 ADR 规格包：R03…」口径核对（记录 D03-new-026），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-026）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-026）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-026）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-026）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-026）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-026）
