---
title: "CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：总线驱动规格与验收"
description: "为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN）编写验收标准与任务拆解：Given-When-Then 用例、追踪矩阵、证据清（核验日期 2026-12-16）。"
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

# CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：总线驱动规格与验收

「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：总线驱动规格与验收」面向需要交付结果的读者：读完应能说清对象 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 /…、关键参数与如何证明结果正确。本页锚点：CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复…」为准（核验日期 2026-12-16，记录 D03-new-030）。

## 事实锚点（D03-new-030）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN（CAN FD… · 记录 D03-new-030 |
| 主题焦点 | 为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN）编写验收标准与任务拆解：Given-When-Then… · 记录 D03-new-030 |
| 关键参数/锚点 | CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s，采样点 75–87.5%，与对端位时序参数逐项对齐…；记录 D03-new-030 · 记录 D03-new-030 |
| 寄存器/事实/环境 | STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD CiCON…；手册依据：STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3… · 记录 D03-new-030 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-030 |
| 验收指标 | 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；证据可追溯到需求编号与官方手册章节（D03-new-030） · 记录 D03-new-030 |
| 适用版本/核验日期 | STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）；ISO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-030 |

## 场景拆解与适用边界（D03-new-030）

can-fd-timing-acceptance 页面（D03-new-030）回答的核心问题是：如何把「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：总线驱动规格与验收」变成可验收的工程动作。答案包括固定对象 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux…、准备 STM32G4 参考手册 RM0440 章节、记录命令与 diff，以及把为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN… 纳入清单（记录 D03-new-030）。

从风险控制看，数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80% 规则配置 TDC… 是必须前置检查的项；同时要防止规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（记录 D03-new-030）。建议把这两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（记录 D03-new-030）。

场景补充（can-fd-timing-acceptance）：对象为 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux…，当前核验的版本与日期是 STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-new-030） 记录，超过上限先缩小任务或压缩上下文（记录 D03-new-030）。

## 实践要点速览（D03-new-030）

1. **目标与边界。** 「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：总线驱动规格与验收」的目标不是堆叠术语，而是把「为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3…」变成可复跑的动作、参数与证据，默认只改允许目录。在 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux… 上执行前先固定版本与基线：CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D03-new-030）。围绕 D03-new-030 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-030）。
2. **输入与上下文。** 为「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：总线驱动规格与验收」收集证据时优先给路径、章节号与版本：STM32G4 参考手册 RM0440 为主来源，STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD… 作为核对字段与反例来源。把未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据排除在主上下文之外，用文件路径和行号按需引用，保证「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：总线驱动规格与验收」的每次判断都能回溯到原始证据。在 D03-new-030 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
3. **事实与参数。** 关键事实以 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D03-new-030）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D03-new-030。本页记录 D03-new-030 要求把「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时（记录 D03-new-030）。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「CAN FD 位时序与仲裁段/数据段切换的规格、任务拆解、实现与验收证据（D03-new-030）」的原始目标重新拆分。本页记录 D03-new-030 要求把「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验收证据必须覆盖两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；证据可追溯到需求编号与官方手册章节…：两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D03-new-030）。复验时对照验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D03-new-030）。对于 D03-new-030，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
6. **风险与反例。** 最常见失误是把数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80% 规则配置 TDC/SSP 当成小问题跳过，结果在 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux… 上表现为间歇性故障、重复返工或无法复现的回归（记录 D03-new-030）。反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3…」补一条回归用例（记录 D03-new-030）。本页记录 D03-new-030 要求把「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：总线驱动规格与验收」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D03-new-030）。本页记录 D03-new-030 要求把「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 复盘「为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux… 是否退化，再决定是否迁移并更新来源日期（记录 D03-new-030）。围绕 D03-new-030 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-030）。

## 规格模板（D03-new-030）

```gherkin
Feature: CAN FD 位时序与仲裁段/数据段切换 验收标准与任务拆解： 总线驱动规格与验收（记录 D03-new-030）
  Scenario: 正常路径（AC-01）
    Given STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN 已按 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 CAN FD 位时序与仲裁段/数据段切换 场景
    Then 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复
    And 保存命令输出、退出码与证据文件到记录 D03-new-030 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80%…
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID 与测试 ID 在追踪矩阵中双向可查
# 追踪矩阵：REQ-030→AC-030→TEST-030→提交哈希→证据文件（D03-new-030）
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-030）

| 阶段 | 「CAN FD 位时序与仲裁段/数据段切换…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN），手册：STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM… | 记录 D03-new-030 |
| Plan | 先核对 STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-030 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-030 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-030 |
| Verify | 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；人工复核数据段速率超过收发器/布线能力、采样点不一致导致间歇… | 记录 D03-new-030 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD/TCAN1042），SPI 外接控制器需注意时钟（D03-new-030） |
| 寄存器/地址/位域 | STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD CiCON/DBTCFG（D03-new-030） |
| 时序约束 | 仲裁段 500 kbit/s、数据段 2 Mbit/s，采样点 75–87.5%，与对端位时序参数逐项对齐，总线长度受 2 Mbit/s 限制（D03-new-030） |
| 手册依据与版本 | STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）；ISO 11898-1 与 Linux SocketCAN 文档（D03-new-030） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-030） |

## 核验对照表（D03-new-030）

| 检查维度 | 「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-030） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-030） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-030） |
| 风险样例 | 是否覆盖数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80%… | 反例、日志或测试用例 | 记录 D03-new-030 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-030 |

## 典型失败与纠正（D03-new-030）

1. **误区（D03-new-030）：** 在「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：…」中把「为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN /…」当成口号，没有写成可执行验收标准（D03-new-030）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配…，留档输出与未覆盖边界。
2. **误区（D03-new-030）：** 处理「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：…」时忽略数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按… 的触发条件，只按顺利路径测试（D03-new-030）；**纠正：** 为 D03-new-030 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-030）：** 撰写「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-new-030）；**纠正：** 回到 D03-new-030 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-030）：** 推进「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-030）；**纠正：** 对 D03-new-030 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-030）：** 交付「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-030）；**纠正：** 为 D03-new-030 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前检查清单（D03-new-030）

- [ ] 已写明「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解：…」的范围、禁止项与完成定义（D03-new-030）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-new-030）
- [ ] 已确认关键参数 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如… 与 STM32G4 FDCAN / ESP32-S3 外接 CAN FD… 实际版本一致（D03-new-030）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-030）
- [ ] 已为数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按… 准备失败注入或反例检查（D03-new-030）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-030）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-030）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-new-030）

## 延伸与互链（D03-new-030）

- 同模块关联：[r03-025-can-filter-contract.md](r03-025-can-filter-contract.md)（记录 D03-new-030）
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-030）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-030）

## 参考来源（D03-new-030）

以下来源用于「CAN FD 位时序与仲裁段/数据段切换验收标准与任务拆解…」口径核对（记录 D03-new-030），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-030）
- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-030）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-030）
- Linux Kernel 文档：[https://docs.kernel.org/](https://docs.kernel.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-030）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-030）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-030）

---

**上一篇**：[CAN FD 位时序与仲裁段/数据段切换 PRD 与 ADR 规格包：总线驱动规格与验收](./r03-029-can-fd-timing-prd-adr.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[I2C 传感器读写驱动接口契约规格——规格变更与影响分析](./r03-deepen-001-i2c-sensor-contract-change.md)
