---
title: "UART 转 RS-485 方向控制与超时 验收标准与任务拆解：R03 总线驱动规格与验收"
description: "为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）编写 验收标准与任务拆解：Given-When-Then 用例、追踪矩阵、证据清单与回归门禁；寄存器/引脚/时序逐条附官方手册章节与版本（第2层 R03，核验日期 2026-12-16）。"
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

# UART 转 RS-485 方向控制与超时 验收标准与任务拆解：R03 总线驱动规格与验收

面对「UART 转 RS-485 方向控制与超时 验收标准与任务拆解：R03 总线驱动规格与验收」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040…」展开。 本页锚点：TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切…」为准（核验日期 2026-12-16，记录 D03-new-024）。

## 场景锚点与输入事实（D03-new-024）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485 方向控制与超时） · 记录 D03-new-024 |
| 主题焦点 | 为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）编写 验收标准与任务拆解：Given-When-Then 用例、追踪矩阵、证据清单与回归门禁；寄存器/引脚… · 记录 D03-new-024 |
| 关键参数/锚点 | TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时 3.5 字符时间…；记录 D03-new-024 · 记录 D03-new-024 |
| 寄存器/事实/环境 | ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART；手册依据：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440… · 记录 D03-new-024 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-024 |
| 验收指标 | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；证据可追溯到需求编号与官方手册章节（D03-new-024） · 记录 D03-new-024 |
| 适用版本/核验日期 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI…；核验日期 2026-12-16（D03-new-024…；核验日期：2026-12-16 · 记录 D03-new-024 |

## 场景拆解与适用边界（D03-new-024）

以 uart-rs485-acceptance 为检索标识的这篇 R03 页面聚焦「UART 转 RS-485 方向控制与超时 验收标准与任务拆解：R03 总线驱动规格与验收」。读者应先看对象 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485… 与验收命令 idf.py set-target esp32s3 && idf.py build，再按 为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）编写… 组织上下文，把每一步输出与官方文档章节一起归档（记录 D03-new-024）。

本页 uart-rs485-acceptance 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及 为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040）编写… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 UART 文档 核对并标注验证方式（记录 D03-new-024）。

对 uart-rs485-acceptance 的后续维护：关注 ESP-IDF ESP32-S3 UART 文档 的版本更新与条款变化，定期检查 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D03-new-024）。

## 关键结论（8 条）（D03-new-024）

1. **目标与边界。** 「UART 转 RS-485 方向控制与超时 验收标准与任务拆解：R03 总线驱动规格与验收」的目标不是堆叠术语，而是把「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」变成可复跑的动作、参数与证据，默认只改允许目录。 对象是 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485…，所有结论都要落到 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D03-new-024）。 本页记录 D03-new-024 要求把「UART 转 RS-485 方向控制与超时 验收标准与任务拆解：R03…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 为「UART 转 RS-485 方向控制与超时 验收标准与任务拆解：R03 总线驱动规格与验收」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 UART 文档 为主来源，ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART… 作为核对字段与反例来源。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」直接相关的片段（记录 D03-new-024）。 对于 D03-new-024，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-024）。
3. **事实与参数。** 关键事实以 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B…；波特率 115200，发送完成到释放 DE… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D03-new-024）。 涉及 ESP32-S3 / STM32G4 / RP2040（UART 转 RS-485… 的运行环境与版本前提（ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI……）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D03-new-024）。 本页记录 D03-new-024 要求把「UART 转 RS-485 方向控制与超时 验收标准与任务拆解：R03…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 落地「UART 转 RS-485 方向控制与超时 验收标准与任务拆解：R03 总线驱动规格与验收」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「UART 转 RS-485 方向控制与超时 的规格、任务拆解、实现与验收证据（D03-new-024）」的原始目标重新拆分。 在 D03-new-024 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
5. **验证与证据。** 对「UART 转 RS-485 方向控制与超时 验收标准与任务拆解：R03 总线驱动规格与验收」的验收要把 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（UART 转 RS-485 方向控制与超时）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D03-new-024）。 围绕 D03-new-024 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-024）。
6. **风险与反例。** 在「UART 转 RS-485 方向控制与超时 验收标准与任务拆解：R03 总线驱动规格与验收」中最容易踩的坑是 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送、总线无偏置导致空闲电平不定；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」补一条回归用例（记录 D03-new-024）。 对于 D03-new-024，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-024）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「UART 转 RS-485 方向控制与超时 验收标准与任务拆解：R03 总线驱动规格与验收」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D03-new-024）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 围绕 D03-new-024 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-024）。
8. **复盘与迁移。** 复盘「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进（记录 D03-new-024）。 跨工具或跨版本迁移前，把「为 UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 /…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径（记录 D03-new-024）。 对于 D03-new-024，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-024）。

## 规格模板（D03-new-024）

```gherkin
Feature: UART 转 RS-485 方向控制与超时 验收标准与任务拆解：R03 总线驱动规格与验收（记录 D03-new-024）
  Scenario: 正常路径（AC-01）
    Given ESP32-S3 / STM32G4 / RP2040 已按 TX/RX 接 MAX485/SP3485 的 DI/RO，DE… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 UART 转 RS-485 方向控制与超时 场景
    Then 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切
    And 保存命令输出、退出码与证据文件到记录 D03-new-024 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送…
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID 与测试 ID 在追踪矩阵中双向可查
# 追踪矩阵：REQ-024→AC-024→TEST-024→提交哈希→证据文件（D03-new-024）
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-024）

| 阶段 | 「UART 转 RS-485 方向控制与超时…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：UART 转 RS-485 方向控制与超时（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440… | 记录 D03-new-024 |
| Plan | 先核对 ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-024 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-024 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-024 |
| Verify | 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突/超时验证重试与方向回切；人工复核 TXE 而非 TC 就释放 DE 截断最后字节、DE… | 记录 D03-new-024 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制 GPIO，A/B 差分线加 120 Ω 终端与偏置电阻（D03-new-024） |
| 寄存器/地址/位域 | ESP32-S3 UART 控制器（RS-485 半双工模式配置以 ESP-IDF v5.5 uart_reg.h 为准）；STM32G4 USART_CR1/CR3/RTOR；RP2040 UART（D03-new-024） |
| 时序约束 | 波特率 115200，发送完成到释放 DE 至少等待最后字节移出（TC 标志），帧间超时 3.5 字符时间，总线空闲检测 ≤5 ms（D03-new-024） |
| 手册依据与版本 | ESP32-S3 TRM UART 章节与 ESP-IDF v5.5 uart_reg.h；STM32G4 RM0440 USART 章节；MAX485 数据手册（Maxim/ADI，2026-12-16 核对）（D03-new-024） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-024） |

## 判定矩阵（D03-new-024）

| 检查维度 | 「UART 转 RS-485 方向控制与超时…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-024） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 UART 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-024） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-024） |
| 风险样例 | 是否覆盖 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… | 反例、日志或测试用例 | 记录 D03-new-024 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-024 |

## 反例与纠偏（D03-new-024）

1. **误区（D03-new-024）：** 在「UART 转 RS-485 方向控制与超时 验收标准与任务拆解…」中把「为 UART 转 RS-485 方向控制与超时（ESP32-S3 /…」当成口号，没有写成可执行验收标准（D03-new-024）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 两个节点主从轮询，抓包验证 DE 在 STOP 位后释放且无截断，注入冲突…，留档输出与未覆盖边界。
2. **误区（D03-new-024）：** 处理「UART 转 RS-485 方向控制与超时 验收标准与任务拆解…」时忽略 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 的触发条件，只按顺利路径测试（D03-new-024）；**纠正：** 为 D03-new-024 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-024）：** 撰写「UART 转 RS-485 方向控制与超时 验收标准与任务拆解…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 UART 文档（D03-new-024）；**纠正：** 回到 D03-new-024 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-024）：** 推进「UART 转 RS-485 方向控制与超时 验收标准与任务拆解…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-024）；**纠正：** 对 D03-new-024 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-024）：** 交付「UART 转 RS-485 方向控制与超时 验收标准与任务拆解…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-024）；**纠正：** 为 D03-new-024 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D03-new-024）

- [ ] 已写明「UART 转 RS-485 方向控制与超时 验收标准与任务拆解：R03…」的范围、禁止项与完成定义（D03-new-024）
- [ ] 已核对 ESP-IDF ESP32-S3 UART 文档 的版本/章节并记录核验日期 2026-12-16（D03-new-024）
- [ ] 已确认关键参数 TX/RX 接 MAX485/SP3485 的 DI/RO，DE/RE 合并控制… 与 ESP32-S3 / STM32G4 / RP2040（UART 转… 实际版本一致（D03-new-024）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-024）
- [ ] 已为 TXE 而非 TC 就释放 DE 截断最后字节、DE 上电默认发送… 准备失败注入或反例检查（D03-new-024）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-024）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-024）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D03-new-024）

## 相关页面（D03-new-024）

- R03 配套深化页：[r03-deepen-024-uart-rs485-acceptance-rollback.md](r03-deepen-024-uart-rs485-acceptance-rollback.md)
- R03 原位补强原页：[r02-002-gpio-debounce-prd-adr.md](r02-002-gpio-debounce-prd-adr.md)
- 同模块关联：[r03-007-i2c-recovery-contract.md](r03-007-i2c-recovery-contract.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-024）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-024）

## 来源与核验日期（D03-new-024）

以下来源用于「UART 转 RS-485 方向控制与超时 验收标准与任务拆解…」口径核对（记录 D03-new-024），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 UART 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/uart.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-024）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-024）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-024）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-024）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-024）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-024）
