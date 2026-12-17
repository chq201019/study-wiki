---
title: "CAN 验收过滤器与接收队列 验收标准与任务拆解：R03 总线驱动规格与验收"
description: "为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器）编写 验收标准与任务拆解：Given-When-Then 用例、追踪矩阵、证据清单与回归门禁；寄存器/引脚/时序逐条（第2层 R03，核验日期 2026-12-16）。"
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

# CAN 验收过滤器与接收队列 验收标准与任务拆解：R03 总线驱动规格与验收

面对「CAN 验收过滤器与接收队列 验收标准与任务拆解：R03 总线驱动规格与验收」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /…」展开。 本页锚点：CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断…」为准（核验日期 2026-12-16，记录 D03-new-027）。

## 本页锚点与事实参数（D03-new-027）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN 验收过滤器与接收队列） · 记录 D03-new-027 |
| 主题焦点 | 为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器）编写 验收标准与任务拆解：Given-When-Then 用例、追踪矩阵、证据清单与回归门禁… · 记录 D03-new-027 |
| 关键参数/锚点 | CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%，接收队列深度 ≥16，溢出计数可读，过滤器配置后仅收目标…；记录 D03-new-027 · 记录 D03-new-027 |
| 寄存器/事实/环境 | STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）；MCP2515…；手册依据：ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4… · 记录 D03-new-027 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-027 |
| 验收指标 | 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧；证据可追溯到需求编号与官方手册章节（D03-new-027） · 记录 D03-new-027 |
| 适用版本/核验日期 | ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO 11898-1；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-027 |

## 场景拆解与适用边界（D03-new-027）

在标识 can-filter-acceptance 的 R03 记录中，我们围绕「CAN 验收过滤器与接收队列 验收标准与任务拆解：R03 总线驱动规格与验收」给出一条可复跑路径：先固定 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器… 的版本，再把 为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /… 拆成最小步骤，最后用证据表判断通过还是驳回。

从风险控制看，掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复 是必须前置检查的项；同时要防止 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（记录 D03-new-027）。建议把这两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（记录 D03-new-027）。

对 can-filter-acceptance 的后续维护：关注 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的版本更新与条款变化，定期检查 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D03-new-027）。

## 核心要点（D03-new-027）

1. **目标与边界。** 处理「CAN 验收过滤器与接收队列 验收标准与任务拆解：R03 总线驱动规格与验收」时先把「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /…」的完成定义写清：两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。 对象是 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN…，所有结论都要落到 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D03-new-027）。 在 D03-new-027 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-027）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 TWAI(CAN) 文档 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D03-new-027）。 长材料只保留与「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI /…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词（记录 D03-new-027）。 围绕 D03-new-027 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-027）。
3. **事实与参数。** 参数侧先记录 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU…；500 kbit/s，采样点 75–87.5%…；涉及寄存器或配置字段时按 STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D03-new-027）。 涉及 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器（CAN… 的运行环境与版本前提（ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D03-new-027）。 围绕 D03-new-027 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-027）。
4. **执行与步骤。** 落地「CAN 验收过滤器与接收队列 验收标准与任务拆解：R03 总线驱动规格与验收」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D03-new-027）。 本页记录 D03-new-027 要求把「CAN 验收过滤器与接收队列 验收标准与任务拆解：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验收证据必须覆盖 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧；证据可追溯到需求编号与官方手册章节…：两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断，不丢目标帧；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D03-new-027）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D03-new-027）。 围绕 D03-new-027 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-027）。
6. **风险与反例。** 风险侧重点检查 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计、未处理总线关闭恢复 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D03-new-027）。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-new-027）。 在 D03-new-027 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-027）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「CAN 验收过滤器与接收队列 验收标准与任务拆解：R03 总线驱动规格与验收」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D03-new-027）。 围绕 D03-new-027 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-027）。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（CAN 验收过滤器与接收队列） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D03-new-027）。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器… 是否退化，再决定是否迁移并更新来源日期（记录 D03-new-027）。 在 D03-new-027 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-027）。

## 规格模板（D03-new-027）

```gherkin
Feature: CAN 验收过滤器与接收队列 验收标准与任务拆解：R03 总线驱动规格与验收（记录 D03-new-027）
  Scenario: 正常路径（AC-01）
    Given STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器 已按 CANH/CANL 经 120 Ω 终端与收发器（TJA1050… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 CAN 验收过滤器与接收队列 场景
    Then 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断…
    And 保存命令输出、退出码与证据文件到记录 D03-new-027 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计…
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID 与测试 ID 在追踪矩阵中双向可查
# 追踪矩阵：REQ-027→AC-027→TEST-027→提交哈希→证据文件（D03-new-027）
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-027）

| 阶段 | 「CAN 验收过滤器与接收队列 验收标准与任务拆解：R03…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：CAN 验收过滤器与接收队列（STM32G4 FDCAN / ESP32-S3 TWAI / RP2040+外部控制器），手册：ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440… | 记录 D03-new-027 |
| Plan | 先核对 STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-027 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-027 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-027 |
| Verify | 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO 满溢出与水印中断…；人工复核 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失… | 记录 D03-new-027 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230）接 MCU TX/RX，共地（D03-new-027） |
| 寄存器/地址/位域 | STM32G4 FDCAN_RXGFC/RXESC/XIDAM/EXTIDAM；ESP32-S3 TWAI 基址 0x6002B000（寄存器以 ESP-IDF v5.5 twai_reg.h 为准）；MCP2515 RXFnSIDH…（D03-new-027） |
| 时序约束 | 500 kbit/s，采样点 75–87.5%，接收队列深度 ≥16，溢出计数可读，过滤器配置后仅收目标 ID（D03-new-027） |
| 手册依据与版本 | ESP32-S3 TRM TWAI 章节与 ESP-IDF v5.5 twai_reg.h；STM32G4 RM0440 FDCAN 章节；MCP2515 数据手册与 ISO 11898-1（D03-new-027） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-027） |

## 对照表与判定矩阵（D03-new-027）

| 检查维度 | 「CAN 验收过滤器与接收队列 验收标准与任务拆解：R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-027） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 TWAI(CAN) 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-027） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-027） |
| 风险样例 | 是否覆盖 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… | 反例、日志或测试用例 | 记录 D03-new-027 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-027 |

## 常见误区与纠正（D03-new-027）

1. **误区（D03-new-027）：** 在「CAN 验收过滤器与接收队列 验收标准与任务拆解：R03…」中把「为 CAN 验收过滤器与接收队列（STM32G4 FDCAN /…」当成口号，没有写成可执行验收标准（D03-new-027）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两节点环回与 CAN 分析仪握手，发送多个 ID 验证掩码/列表过滤、FIFO…，留档输出与未覆盖边界。
2. **误区（D03-new-027）：** 处理「CAN 验收过滤器与接收队列 验收标准与任务拆解：R03…」时忽略 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… 的触发条件，只按顺利路径测试（D03-new-027）；**纠正：** 为 D03-new-027 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-027）：** 撰写「CAN 验收过滤器与接收队列 验收标准与任务拆解：R03…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 TWAI(CAN) 文档（D03-new-027）；**纠正：** 回到 D03-new-027 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-027）：** 推进「CAN 验收过滤器与接收队列 验收标准与任务拆解：R03…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-027）；**纠正：** 对 D03-new-027 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-027）：** 交付「CAN 验收过滤器与接收队列 验收标准与任务拆解：R03…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-027）；**纠正：** 为 D03-new-027 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D03-new-027）

- [ ] 已写明「CAN 验收过滤器与接收队列 验收标准与任务拆解：R03 总线驱动规格与验收」的范围、禁止项与完成定义（D03-new-027）
- [ ] 已核对 ESP-IDF ESP32-S3 TWAI(CAN) 文档 的版本/章节并记录核验日期 2026-12-16（D03-new-027）
- [ ] 已确认关键参数 CANH/CANL 经 120 Ω 终端与收发器（TJA1050/SN65HVD230… 与 STM32G4 FDCAN / ESP32-S3 TWAI /… 实际版本一致（D03-new-027）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-027）
- [ ] 已为 掩码写反导致接收全部或全拒、两端终端电阻重复或缺失、队列溢出未统计… 准备失败注入或反例检查（D03-new-027）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-027）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-027）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D03-new-027）

## 延伸阅读（D03-new-027）

- R03 原位补强原页：[r02-deepen-002-gpio-debounce-prd-adr-tasks.md](r02-deepen-002-gpio-debounce-prd-adr-tasks.md)
- 同模块关联：[r03-016-spi-dma-contract.md](r03-016-spi-dma-contract.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-027）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-027）

## 资料来源与核验（D03-new-027）

以下来源用于「CAN 验收过滤器与接收队列 验收标准与任务拆解：R03…」口径核对（记录 D03-new-027），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 TWAI(CAN) 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/twai.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-027）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-027）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-027）
- CAN 规范（ISO 11898）：[https://www.iso.org/standard/63648.html](https://www.iso.org/standard/63648.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-027）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-027）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-027）
