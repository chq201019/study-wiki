---
title: "CAN 验收过滤器与接收队列 接口契约规格：R03 总线驱动规格与验收"
description: "为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器）编写 接口契约规格：接口契约、寄存器/引脚映射、错误码与超时契约、schema；寄存器/引脚/时序逐条附官方手册章节（第2层 R03，核验日期 2026-12-16）。"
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

# CAN 验收过滤器与接收队列 接口契约规格：R03 总线驱动规格与验收

本页解决「CAN 验收过滤器与接收队列 接口契约规格：R03 总线驱动规格与验收」中的具体环节——「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /…」，所有建议都落到命令、表格、代码块或检查项上。 本页锚点：CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断…」为准（核验日期 2026-12-16，记录 D03-new-025）。

## 输入与约束锚点（D03-new-025）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN 验收过滤器与接收队列） · 记录 D03-new-025 |
| 主题焦点 | 为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器）编写 接口契约规格：接口契约、寄存器/引脚映射、错误码与超时契约、schema；寄存器/引脚… · 记录 D03-new-025 |
| 关键参数/锚点 | CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%，接收队列深度 ≥16，溢出计数可读，过滤器配置后仅收目标…；记录 D03-new-025 · 记录 D03-new-025 |
| 寄存器/事实/环境 | STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）；MCP2515…；手册依据：ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4… · 记录 D03-new-025 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-025 |
| 验收指标 | 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧；证据可追溯到需求编号与官方手册章节（D03-new-025） · 记录 D03-new-025 |
| 适用版本/核验日期 | ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO 11898-1；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-025 |

## 场景拆解与适用边界（D03-new-025）

以 can-filter-contract 为检索标识的这篇 R03 页面聚焦「CAN 验收过滤器与接收队列 接口契约规格：R03 总线驱动规格与验收」。读者应先看对象 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器… 与验收命令 idf.py set-target esp32s3 && idf.py build，再按 为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /… 组织上下文，把每一步输出与官方文档章节一起归档（记录 D03-new-025）。

团队复用时，把 can-filter-contract 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-new-025），避免同类问题在 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器… 上重复出现。

对 can-filter-contract 的后续维护：关注 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的版本更新与条款变化，定期检查 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D03-new-025）。

## 核心结论（D03-new-025）

1. **目标与边界。** 「CAN 验收过滤器与接收队列 接口契约规格：R03 总线驱动规格与验收」的目标不是堆叠术语，而是把「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /…」变成可复跑的动作、参数与证据，默认只改允许目录。 在 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN… 上执行前先固定版本与基线：CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D03-new-025）。 在 D03-new-025 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-025）。
2. **输入与上下文。** 为「CAN 验收过滤器与接收队列 接口契约规格：R03 总线驱动规格与验收」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 TWAI(CAN) 文档 为主来源，STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）… 作为核对字段与反例来源。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「CAN 验收过滤器与接收队列 接口契约规格：R03 总线驱动规格与验收」的每次判断都能回溯到原始证据。 本页记录 D03-new-025 要求把「CAN 验收过滤器与接收队列 接口契约规格：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 本页涉及的事实字段包括 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%… 与 STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D03-new-025）。 在本页场景下，先确认 ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO… 与硬件/仓库实际版本一致，再引用 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D03-new-025）。 在 D03-new-025 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-025）。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时（记录 D03-new-025）。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「CAN 验收过滤器与接收队列 的规格、任务拆解、实现与验收证据（D03-new-025）」的原始目标重新拆分。 对于 D03-new-025，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-025）。
5. **验证与证据。** 对「CAN 验收过滤器与接收队列 接口契约规格：R03 总线驱动规格与验收」的验收要把 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（CAN 验收过滤器与接收队列）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「CAN 验收过滤器与接收队列 接口契约规格：R03 总线驱动规格与验收」的遗留清单中跟踪到关闭；证据存放位置统一。 围绕 D03-new-025 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-025）。
6. **风险与反例。** 在「CAN 验收过滤器与接收队列 接口契约规格：R03 总线驱动规格与验收」中最容易踩的坑是 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-new-025）。 对于 D03-new-025，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-025）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「CAN 验收过滤器与接收队列 接口契约规格：R03 总线驱动规格与验收」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D03-new-025）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 本页记录 D03-new-025 要求把「CAN 验收过滤器与接收队列 接口契约规格：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 交付后在记录中写清「CAN 验收过滤器与接收队列 接口契约规格：R03 总线驱动规格与验收」的适用边界、为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 本页结论只适用于已核验的 ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D03-new-025）。 围绕 D03-new-025 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-025）。

## 规格模板（D03-new-025）

```yaml
# R03 接口契约（记录 D03-new-025）：CAN 验收过滤器与接收队列 接口契约规格：R03 总线驱动规格与验收
spec_id: R03-D03-025
interface:
  chip: "STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器"
  pins: "CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…"
  registers: "STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000…"
  manual_ref: "ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO…"
  timing: "500 kbit/s，采样点 75–87.5%，接收队列深度 ≥16，溢出计数可读，过滤器配置后仅收目标 ID"
  error_contract:
    codes: [E_TIMEOUT, E_INVALID_ARG, E_BUSY, E_NACK, E_HW_FAULT]
    timeout_ms: 10
    retry: 3
acceptance:
  - id: AC-354
    given: "目标板、SDK 与手册版本已记录在 D03-new-025"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧"
  - id: AC-355
    given: "注入 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计…"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440…"]
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-025）

| 阶段 | 「CAN 验收过滤器与接收队列 接口契约规格：R03…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器），手册：ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440… | 记录 D03-new-025 |
| Plan | 先核对 STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-025 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-025 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-025 |
| Verify | 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断…；人工复核 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失… | 记录 D03-new-025 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU TX/RX，共地（D03-new-025） |
| 寄存器/地址/位域 | STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）；MCP2515 RXFnSIDH…（D03-new-025） |
| 时序约束 | 500 kbit/s，采样点 75–87.5%，接收队列深度 ≥16，溢出计数可读，过滤器配置后仅收目标 ID（D03-new-025） |
| 手册依据与版本 | ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO 11898-1（D03-new-025） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-025） |

## 记录与判定表（D03-new-025）

| 检查维度 | 「CAN 验收过滤器与接收队列 接口契约规格：R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-025） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 TWAI(CAN) 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-025） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-025） |
| 风险样例 | 是否覆盖 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… | 反例、日志或测试用例 | 记录 D03-new-025 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-025 |

## 误区对照（D03-new-025）

1. **误区（D03-new-025）：** 在「CAN 验收过滤器与接收队列 接口契约规格：R03…」中把「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN /…」当成口号，没有写成可执行验收标准（D03-new-025）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO…，留档输出与未覆盖边界。
2. **误区（D03-new-025）：** 处理「CAN 验收过滤器与接收队列 接口契约规格：R03…」时忽略 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… 的触发条件，只按顺利路径测试（D03-new-025）；**纠正：** 为 D03-new-025 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-025）：** 撰写「CAN 验收过滤器与接收队列 接口契约规格：R03…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 TWAI(CAN) 文档（D03-new-025）；**纠正：** 回到 D03-new-025 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-025）：** 推进「CAN 验收过滤器与接收队列 接口契约规格：R03…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-025）；**纠正：** 对 D03-new-025 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-025）：** 交付「CAN 验收过滤器与接收队列 接口契约规格：R03…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-025）；**纠正：** 为 D03-new-025 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D03-new-025）

- [ ] 已写明「CAN 验收过滤器与接收队列 接口契约规格：R03 总线驱动规格与验收」的范围、禁止项与完成定义（D03-new-025）
- [ ] 已核对 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的版本/章节并记录核验日期 2026-12-16（D03-new-025）
- [ ] 已确认关键参数 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230… 与 STM32G4 FDCAN / ESP32-S3 TWAI /… 实际版本一致（D03-new-025）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-025）
- [ ] 已为 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… 准备失败注入或反例检查（D03-new-025）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-025）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-025）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D03-new-025）

## 延伸阅读（D03-new-025）

- R03 原位补强原页：[r02-003-gpio-debounce-acceptance.md](r02-003-gpio-debounce-acceptance.md)
- 同模块关联：[r03-010-spi-flash-cmd-contract.md](r03-010-spi-flash-cmd-contract.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-025）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-025）

## 来源（D03-new-025）

以下来源用于「CAN 验收过滤器与接收队列 接口契约规格：R03…」口径核对（记录 D03-new-025），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-025）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-025）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-025）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-025）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-025）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-025）
