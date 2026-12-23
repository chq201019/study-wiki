---
title: "CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包：总线驱动规格与验收"
description: "为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN）编写 PRD 与 ADR 规格包：背景目标、非目标、方案决策、替代方案、风险与验（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）；ISO 11898-1 与 Linux SocketCAN 文档"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 TWAI(CAN) 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "CAN 规范（ISO 11898） · https://www.iso.org/standard/63648.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel 文档 · https://docs.kernel.org/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包：总线驱动规格与验收

把「CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包：总线驱动规格与验收」当作一个可复跑的小工程来读：先明确范围和事实来源，再按示例执行并用清单验收。本页锚点：CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复…」为准（核验日期 2026-12-16，记录 D03-new-029）。

## 输入与约束锚点（D03-new-029）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN（CAN FD… · 记录 D03-new-029 |
| 主题焦点 | 为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN）编写 PRD 与 ADR 规格包：背景目标、非目标、方案决策… · 记录 D03-new-029 |
| 关键参数/锚点 | CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s，采样点 75–87.5%，与对端位时序参数逐项对齐…；记录 D03-new-029 · 记录 D03-new-029 |
| 寄存器/事实/环境 | STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD CiCON…；手册依据：STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3… · 记录 D03-new-029 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-029 |
| 验收指标 | 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；证据可追溯到需求编号与官方手册章节（D03-new-029） · 记录 D03-new-029 |
| 适用版本/核验日期 | STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）；ISO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-029 |

## 场景拆解与适用边界（D03-new-029）

can-fd-timing-prd-adr 页面（D03-new-029）回答的核心问题是：如何把「CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包：总线驱动规格与验收」变成可验收的工程动作。答案包括固定对象 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux…、准备 STM32G4 参考手册 RM0440 章节、记录命令与 diff，以及把为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN… 纳入清单（记录 D03-new-029）。

若要把本页 can-fd-timing-prd-adr 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80% 规则配置 TDC… 与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（记录 D03-new-029）。

场景补充（can-fd-timing-prd-adr）：对象为 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux…，当前核验的版本与日期是 STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-new-029） 记录，超过上限先缩小任务或压缩上下文（记录 D03-new-029）。

## 核心结论（D03-new-029）

1. **目标与边界。** 处理「CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包：总线驱动规格与验收」时先把「为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3…」的完成定义写清：两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。对象是 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux…，所有结论都要落到 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D03-new-029）。本页记录 D03-new-029 要求把「CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包：…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 输入先准备 STM32G4 参考手册 RM0440 的版本/章节/访问记录，以及 STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D03-new-029）。把未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据排除在主上下文之外，用文件路径和行号按需引用，保证「CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包：总线驱动规格与验收」的每次判断都能回溯到原始证据。在 D03-new-029 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-029）。
3. **事实与参数。** 本页涉及的事实字段包括 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s… 与 STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D03-new-029）。涉及 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux… 的运行环境与版本前提（STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D03-new-029）。对于 D03-new-029，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-029）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包：总线驱动规格与验收」的结果。对于 D03-new-029，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-029）。
5. **验证与证据。** 验收证据必须覆盖两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；证据可追溯到需求编号与官方手册章节…：两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D03-new-029）。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D03-new-029）。本页记录 D03-new-029 要求把「CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包：…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 风险侧重点检查数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80% 规则配置 TDC/SSP 与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D03-new-029）。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 STM32G4 参考手册 RM0440 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D03-new-029）。在 D03-new-029 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-029）。
7. **权限、合规与成本。** 执行「为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D03-new-029）。对于 D03-new-029，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-029）。
8. **复盘与迁移。** 将本页的规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（CAN FD 位时序与仲裁段/数据段切换） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D03-new-029）。换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux… 是否退化，再决定是否迁移并更新来源日期（记录 D03-new-029）。本页记录 D03-new-029 要求把「CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包：…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 规格模板（D03-new-029）

```markdown
# PRD + ADR 规格包（记录 D03-new-029）
## 背景与目标
- 目标：CAN FD 位时序与仲裁段/数据段切换 在 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN 上可重复验证
- 非目标：不修改与「为 CAN FD 位时序与仲裁段/数据段切换（STM32G4…」无关的模块
## 需求字段
- 引脚：CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如…
- 寄存器：STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440…
- 手册依据：STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节…
- 时序：仲裁段 500 kbit/s、数据段 2 Mbit/s，采样点 75–87.5%…
## ADR-001：方案选择（D03-new-029）
- 状态：提议/已接受（按评审记录）
- 决策：厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯轮询 / 阻塞延时 / 未经验证的第三方库
- 后果：需补上板测试；若 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误… 出现则回滚到基线提交
## 验收与证据
- 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复
- 寄存器地址/位域逐条附手册章节与版本，未核验项标注待上板/待手册核对
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-029）

| 阶段 | 「CAN FD 位时序与仲裁段/数据段切换 PRD 与…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN），手册：STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM… | 记录 D03-new-029 |
| Plan | 先核对 STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-029 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-029 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-029 |
| Verify | 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；人工复核数据段速率超过收发器/布线能力、采样点不一致导致间歇… | 记录 D03-new-029 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD/TCAN1042），SPI 外接控制器需注意时钟（D03-new-029） |
| 寄存器/地址/位域 | STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD CiCON/DBTCFG（D03-new-029） |
| 时序约束 | 仲裁段 500 kbit/s、数据段 2 Mbit/s，采样点 75–87.5%，与对端位时序参数逐项对齐，总线长度受 2 Mbit/s 限制（D03-new-029） |
| 手册依据与版本 | STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）；ISO 11898-1 与 Linux SocketCAN 文档（D03-new-029） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-029） |

## 记录与判定表（D03-new-029）

| 检查维度 | 「CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-029） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-029） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-029） |
| 风险样例 | 是否覆盖数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80%… | 反例、日志或测试用例 | 记录 D03-new-029 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-029 |

## 误区对照（D03-new-029）

1. **误区（D03-new-029）：** 在「CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包…」中把「为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN /…」当成口号，没有写成可执行验收标准（D03-new-029）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配…，留档输出与未覆盖边界。
2. **误区（D03-new-029）：** 处理「CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包…」时忽略数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按… 的触发条件，只按顺利路径测试（D03-new-029）；**纠正：** 为 D03-new-029 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-029）：** 撰写「CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-new-029）；**纠正：** 回到 D03-new-029 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-029）：** 推进「CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-029）；**纠正：** 对 D03-new-029 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-029）：** 交付「CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-029）；**纠正：** 为 D03-new-029 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D03-new-029）

- [ ] 已写明「CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包：…」的范围、禁止项与完成定义（D03-new-029）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-new-029）
- [ ] 已确认关键参数 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如… 与 STM32G4 FDCAN / ESP32-S3 外接 CAN FD… 实际版本一致（D03-new-029）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-029）
- [ ] 已为数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按… 准备失败注入或反例检查（D03-new-029）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-029）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-029）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-new-029）

## 延伸阅读（D03-new-029）

- 同模块关联：[r03-022-uart-rs485-contract.md](r03-022-uart-rs485-contract.md)（记录 D03-new-029）
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-029）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-029）

## 来源（D03-new-029）

以下来源用于「CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR…」口径核对（记录 D03-new-029），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-029）
- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-029）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-029）
- Linux Kernel 文档：[https://docs.kernel.org/](https://docs.kernel.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-029）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-029）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-029）

---

**上一篇**：[CAN FD 位时序与仲裁段/数据段切换接口契约规格：总线驱动规格与验收](./r03-028-can-fd-timing-contract.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：总线驱动规格与验收](./r03-030-can-fd-timing-acceptance.md)
