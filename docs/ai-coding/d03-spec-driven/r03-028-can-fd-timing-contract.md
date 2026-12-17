---
title: "CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03 总线驱动规格与验收"
description: "为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN）编写 接口契约规格：接口契约、寄存器/引脚映射、错误码与超时契约、schema；（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r03", "规格驱动开发", "新写"]
category: AI 辅助开发
round: R03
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

# CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03 总线驱动规格与验收

围绕「CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03 总线驱动规格与验收」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接…」。 本页锚点：CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复…」为准（核验日期 2026-12-16，记录 D03-new-028）。

## 事实锚点（D03-new-028）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN（CAN FD… · 记录 D03-new-028 |
| 主题焦点 | 为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN）编写 接口契约规格：接口契约、寄存器/引脚映射… · 记录 D03-new-028 |
| 关键参数/锚点 | CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s，采样点 75–87.5%，与对端位时序参数逐项对齐…；记录 D03-new-028 · 记录 D03-new-028 |
| 寄存器/事实/环境 | STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD CiCON…；手册依据：STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3… · 记录 D03-new-028 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-028 |
| 验收指标 | 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；证据可追溯到需求编号与官方手册章节（D03-new-028） · 记录 D03-new-028 |
| 适用版本/核验日期 | STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）；ISO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-028 |

## 场景拆解与适用边界（D03-new-028）

页面 can-fd-timing-contract（D03-new-028）讨论的主题是「CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03 总线驱动规格与验收」。实际落地时，把 为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN… 写成任务卡与检查项，并让所有结论都能回到 STM32G4 参考手册 RM0440 的当前版本与日期。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D03-new-028）。对 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux… 而言，特别要检查 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80% 规则配置 TDC… 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D03-new-028）。

对 can-fd-timing-contract 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80% 规则配置 TDC… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D03-new-028）。

## 实践要点速览（D03-new-028）

1. **目标与边界。** 处理「CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03 总线驱动规格与验收」时先把「为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3…」的完成定义写清：两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。 本页的适用对象为 STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux…，先对照 STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）… 确认前提，再决定采用哪条命令、模板或规格（记录 D03-new-028）。 在 D03-new-028 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-028）。
2. **输入与上下文。** 上下文从 STM32G4 参考手册 RM0440 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D03-new-028）。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03 总线驱动规格与验收」的每次判断都能回溯到原始证据。 围绕 D03-new-028 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-028）。
3. **事实与参数。** 关键事实以 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…；仲裁段 500 kbit/s、数据段 2 Mbit/s… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D03-new-028）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D03-new-028。 围绕 D03-new-028 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-028）。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时（记录 D03-new-028）。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「CAN FD 位时序与仲裁段/数据段切换 的规格、任务拆解、实现与验收证据（D03-new-028）」的原始目标重新拆分。 在 D03-new-028 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-028）。
5. **验证与证据。** 验收证据必须覆盖 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；证据可追溯到需求编号与官方手册章节…：两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D03-new-028）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03 总线驱动规格与验收」的遗留清单中跟踪到关闭；证据存放位置统一。 在 D03-new-028 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-028）。
6. **风险与反例。** 风险侧重点检查 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80% 规则配置 TDC/SSP 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D03-new-028）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3…」补一条回归用例（记录 D03-new-028）。 围绕 D03-new-028 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-028）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03 总线驱动规格与验收」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D03-new-028）。 对于 D03-new-028，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-028）。
8. **复盘与迁移。** 交付后在记录中写清「CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03 总线驱动规格与验收」的适用边界、为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 跨工具或跨版本迁移前，把「为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径（记录 D03-new-028）。 对于 D03-new-028，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-028）。

## 规格模板（D03-new-028）

```yaml
# R03 接口契约（记录 D03-new-028）：CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03 总线驱动规格与验收
spec_id: R03-D03-028
interface:
  chip: "STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN"
  pins: "CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD…"
  registers: "STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux…"
  manual_ref: "STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器…"
  timing: "仲裁段 500 kbit/s、数据段 2 Mbit/s，采样点 75–87.5%，与对端位时序参数逐项对齐，总线长度受…"
  error_contract:
    codes: [E_TIMEOUT, E_INVALID_ARG, E_BUSY, E_NACK, E_HW_FAULT]
    timeout_ms: 10
    retry: 3
acceptance:
  - id: AC-357
    given: "目标板、SDK 与手册版本已记录在 D03-new-028"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复"
  - id: AC-358
    given: "注入 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按…"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM…"]
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-028）

| 阶段 | 「CAN FD 位时序与仲裁段/数据段切换 接口契约规格…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN / ESP32-S3 外接 CAN FD 控制器 / Linux SocketCAN），手册：STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM… | 记录 D03-new-028 |
| Plan | 先核对 STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-028 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-028 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-028 |
| Verify | 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配/终端缺失验证错误状态可观测与恢复；人工复核 数据段速率超过收发器/布线能力、采样点不一致导致间歇… | 记录 D03-new-028 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如 MCP2562FD/TCAN1042），SPI 外接控制器需注意时钟（D03-new-028） |
| 寄存器/地址/位域 | STM32G4 FDCAN_NBTP/NBTP/DBTP/CCCR/TEST（RM0440 FDCAN 章节）；Linux SocketCAN can_bittiming 结构；MCP2517FD CiCON/DBTCFG（D03-new-028） |
| 时序约束 | 仲裁段 500 kbit/s、数据段 2 Mbit/s，采样点 75–87.5%，与对端位时序参数逐项对齐，总线长度受 2 Mbit/s 限制（D03-new-028） |
| 手册依据与版本 | STM32G4 RM0440 FDCAN 章节（ST 官网当前版，2026-12-16 核对）；ESP32-S3 TRM TWAI 章节（仅经典 CAN，CAN FD 需外接控制器）；ISO 11898-1 与 Linux SocketCAN 文档（D03-new-028） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-028） |

## 核验对照表（D03-new-028）

| 检查维度 | 「CAN FD 位时序与仲裁段/数据段切换 接口契约规格…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-028） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-028） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-028） |
| 风险样例 | 是否覆盖 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按 80%… | 反例、日志或测试用例 | 记录 D03-new-028 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-028 |

## 典型失败与纠正（D03-new-028）

1. **误区（D03-new-028）：** 在「CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03…」中把「为 CAN FD 位时序与仲裁段/数据段切换（STM32G4 FDCAN /…」当成口号，没有写成可执行验收标准（D03-new-028）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两台节点互换预设位时序并记录错误帧计数，注入采样点不匹配…，留档输出与未覆盖边界。
2. **误区（D03-new-028）：** 处理「CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03…」时忽略 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按… 的触发条件，只按顺利路径测试（D03-new-028）；**纠正：** 为 D03-new-028 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-028）：** 撰写「CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-new-028）；**纠正：** 回到 D03-new-028 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-028）：** 推进「CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-028）；**纠正：** 对 D03-new-028 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-028）：** 交付「CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-028）；**纠正：** 为 D03-new-028 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前检查清单（D03-new-028）

- [ ] 已写明「CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03…」的范围、禁止项与完成定义（D03-new-028）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-new-028）
- [ ] 已确认关键参数 CANH/CANL 终端 120 Ω，收发器需支持 CAN FD 速率（如… 与 STM32G4 FDCAN / ESP32-S3 外接 CAN FD… 实际版本一致（D03-new-028）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-028）
- [ ] 已为 数据段速率超过收发器/布线能力、采样点不一致导致间歇错误帧、未按… 准备失败注入或反例检查（D03-new-028）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-028）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-028）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D03-new-028）

## 延伸与互链（D03-new-028）

- R03 原位补强原页：[r02-deepen-003-gpio-debounce-acceptance-evidence.md](r02-deepen-003-gpio-debounce-acceptance-evidence.md)
- 同模块关联：[r03-019-uart-dma-ring-contract.md](r03-019-uart-dma-ring-contract.md)（记录 D03-new-028）
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-028）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-028）

## 参考来源（D03-new-028）

以下来源用于「CAN FD 位时序与仲裁段/数据段切换 接口契约规格：R03…」口径核对（记录 D03-new-028），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-028）
- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-028）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-028）
- Linux Kernel 文档：[https://docs.kernel.org/](https://docs.kernel.org/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-028）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-028）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-028）
