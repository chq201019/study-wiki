---
title: "深化：UART 转 RS-485 方向控制与超时验收标准与任务拆解——失败回退与规格修订"
description: "失败回退与规格修订：围绕「UART 转 RS-485 方向控制与超时验收标准与任务拆解：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r03-024-uart-rs485-acceptance.md"
manual_ref: "ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI，2026-12-16 核对）"
sources:
  - "ESP-IDF ESP32-S3 UART 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# UART 转 RS-485 方向控制与超时验收标准与任务拆解——失败回退与规格修订

面对「深化：UART 转 RS-485 方向控制与超时验收标准与任务拆解——失败回退与规格修订」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「失败回退与规格修订：围绕「UART 转 RS-485 方向控制与超时验收标准与任务拆解：…」展开。本页锚点：TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切…」为准（核验日期 2026-12-16，记录 D03-deepen-024）。

## 场景锚点与输入事实（D03-deepen-024）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485 方向控制与超时） · 记录 D03-deepen-024 |
| 主题焦点 | 失败回退与规格修订：围绕「UART 转 RS-485 方向控制与超时验收标准与任务拆解：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例 · 记录 D03-deepen-024 |
| 关键参数/锚点 | TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时 3.5 字符时间…；记录… · 记录 D03-deepen-024 |
| 寄存器/事实/环境 | ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART；手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440… · 记录 D03-deepen-024 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-024 |
| 验收指标 | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；证据可追溯到需求编号与官方手册章节（D03-deepen-024） · 记录 D03-deepen-024 |
| 适用版本/核验日期 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-024 |

## 场景拆解与适用边界（D03-deepen-024）

在标识 uart-rs485-acceptance-rollback 的记录中，我们围绕「深化：UART 转 RS-485 方向控制与超时验收标准与任务拆解——失败回退与规格修订」给出一条可复跑路径：先固定 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485… 的版本，再把失败回退与规格修订：围绕「UART 转 RS-485 方向控制与超时验收标准与任务拆解：… 拆成最小步骤，最后用证据表判断通过还是驳回。

本页 uart-rs485-acceptance-rollback 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及失败回退与规格修订：围绕「UART 转 RS-485 方向控制与超时验收标准与任务拆解：… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 UART 文档核对并标注验证方式（记录 D03-deepen-024）。

记录 D03-deepen-024 的复核提示：把 ESP-IDF ESP32-S3 UART 文档的章节号、本地命令输出与失败样本放在同一证据目录；涉及失败回退与规格修订：围绕「UART 转 RS-485 方向控制与超时验收标准与任务拆解：… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 uart-rs485-acceptance-rollback。

## 关键结论（8 条）（D03-deepen-024）

1. **目标与边界。** 「深化：UART 转 RS-485 方向控制与超时验收标准与任务拆解——失败回退与规格修订」的目标不是堆叠术语，而是把「失败回退与规格修订：围绕「UART 转 RS-485 方向控制与超时验收标准与任务拆解：…」变成可复跑的动作、参数与证据，默认只改允许目录。本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485…，先对照 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…… 确认前提，再决定采用哪条命令、模板或规格（记录 D03-deepen-024）。本页记录 D03-deepen-024 要求把「深化：UART 转 RS-485 方向控制与超时验收标准与任务拆解——失败回退与规格修…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 UART 文档的版本/章节/访问记录，以及 ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D03-deepen-024）。把未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据排除在主上下文之外，用文件路径和行号按需引用，保证「深化：UART 转 RS-485 方向控制与超时验收标准与任务拆解——失败回退与规格修订」的每次判断都能回溯到原始证据。围绕 D03-deepen-024 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-deepen-024）。
3. **事实与参数。** 本页涉及的事实字段包括 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE… 与 ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D03-deepen-024）。在本页场景下，先确认 ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…… 与硬件/仓库实际版本一致，再引用 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D03-deepen-024）。本页记录 D03-deepen-024 要求把「深化：UART 转 RS-485 方向控制与超时验收标准与任务拆解——失败回退与规格修…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「失败回退与规格修订：围绕「UART 转 RS-485 方向控制与超时验收标准与任务拆解：…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：UART 转 RS-485 方向控制与超时验收标准与任务拆解——失败回退与规格修订」的结果。在 D03-deepen-024 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-024）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D03-deepen-024）。验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D03-deepen-024）。在 D03-deepen-024 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-024）。
6. **风险与反例。** 风险侧重点检查 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送、总线无偏置导致空闲电平不定与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D03-deepen-024）。反例：把规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-deepen-024）。围绕 D03-deepen-024 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-deepen-024）。
7. **权限、合规与成本。** 执行「失败回退与规格修订：围绕「UART 转 RS-485 方向控制与超时验收标准与任务拆解：…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D03-deepen-024）。对于 D03-deepen-024，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
8. **复盘与迁移。** 将本页的规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（UART 转 RS-485 方向控制与超时） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D03-deepen-024）。换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D03-deepen-024）。本页记录 D03-deepen-024 要求把「深化：UART 转 RS-485 方向控制与超时验收标准与任务拆解——失败回退与规格修…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 规格模板（D03-deepen-024）

```gherkin
Feature: 深化：UART 转 RS-485 方向控制与超时 验收标准与任务拆解——失败回退与规格修订（记录 D03-deepen-024）
  Scenario: 正常路径（AC-01）
    Given ESP32-S3 / STM32G4 / RP2040 已按 TX/RX 接 MAX485/SP3485 的 DI/RO，DE… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 UART 转 RS-485 方向控制与超时 场景
    Then 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切
    And 保存命令输出、退出码与证据文件到记录 D03-deepen-024 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送…
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID 与测试 ID 在追踪矩阵中双向可查
# 追踪矩阵：REQ-024→AC-024→TEST-024→提交哈希→证据文件（D03-deepen-024）
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-024）

| 阶段 | 「深化：UART 转 RS-485 方向控制与超时…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440… | 记录 D03-deepen-024 |
| Plan | 先核对 ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-024 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-024 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-024 |
| Verify | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；人工复核 TXE 而非 TC 就释放 DE 截断最后字节、DE… | 记录 D03-deepen-024 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B 差分线加 120 Ω 终端与偏置电阻（D03-deepen-024） |
| 寄存器/地址/位域 | ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART（D03-deepen-024） |
| 时序约束 | 波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时 3.5 字符时间，总线空闲检测 ≤5 ms（D03-deepen-024） |
| 手册依据与版本 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI，2026-12-16 核对）（D03-deepen-024） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-024） |

## 判定矩阵（D03-deepen-024）

| 检查维度 | 「深化：UART 转 RS-485 方向控制与超时…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-024） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 UART 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-024） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-024） |
| 风险样例 | 是否覆盖 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… | 反例、日志或测试用例 | 记录 D03-deepen-024 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-024 |

## 反例与纠偏（D03-deepen-024）

1. **误区（D03-deepen-024）：** 在「深化：UART 转 RS-485 方向控制与超时…」中把「失败回退与规格修订：围绕「UART 转 RS-485 方向控制与超时…」当成口号，没有写成可执行验收标准（D03-deepen-024）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突…，留档输出与未覆盖边界。
2. **误区（D03-deepen-024）：** 处理「深化：UART 转 RS-485 方向控制与超时…」时忽略 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 的触发条件，只按顺利路径测试（D03-deepen-024）；**纠正：** 为 D03-deepen-024 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-024）：** 撰写「深化：UART 转 RS-485 方向控制与超时…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 UART 文档（D03-deepen-024）；**纠正：** 回到 D03-deepen-024 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-deepen-024）：** 推进「深化：UART 转 RS-485 方向控制与超时…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-024）；**纠正：** 对 D03-deepen-024 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-024）：** 交付「深化：UART 转 RS-485 方向控制与超时…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-024）；**纠正：** 为 D03-deepen-024 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D03-deepen-024）

- [ ] 已写明「深化：UART 转 RS-485 方向控制与超时验收标准与任务拆解——失败回退…」的范围、禁止项与完成定义（D03-deepen-024）
- [ ] 已核对 ESP-IDF ESP32-S3 UART 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-024）
- [ ] 已确认关键参数 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制… 与 ESP32-S3 / STM32G4 / RP2040（UART 转… 实际版本一致（D03-deepen-024）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-024）
- [ ] 已为 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 准备失败注入或反例检查（D03-deepen-024）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-024）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-024）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-024）

## 相关页面（D03-deepen-024）

- 基础页：[r03-024-uart-rs485-acceptance.md](r03-024-uart-rs485-acceptance.md)
- 同模块关联：[r03-deepen-023-uart-rs485-prd-adr-dualreview.md](r03-deepen-023-uart-rs485-prd-adr-dualreview.md)（记录 D03-deepen-024）
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-deepen-024）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-deepen-024）

## 来源与核验日期（D03-deepen-024）

以下来源用于「深化：UART 转 RS-485 方向控制与超时…」口径核对（记录 D03-deepen-024），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-024）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-024）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-024）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-024）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-024）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-024）

---

**上一篇**：[r03-deepen-023-uart-rs485-prd-adr-dualreview](./r03-deepen-023-uart-rs485-prd-adr-dualreview.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ADC 采样与校准接口契约规格：规格与验收](./r04-001-adc-sample-contract.md)
