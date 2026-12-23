---
title: "I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：总线驱动规格与验收"
description: "为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040）编写验收标准与任务拆解：Given-When-Then 用例、追踪矩阵、证据清单与回归门禁；寄存器/引脚/时序逐条附官方手册章节与版本，走通（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移 0x3C，GPIO_ENABLE_REG 偏移 0x20）与 i2c_reg.h；STM32G4 RM0440 GPIO/I2C 章节"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NXP UM10204 I2C-bus specification · https://www.nxp.com/docs/en/user-guide/UM10204.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：总线驱动规格与验收

本页解决「I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：总线驱动规格与验收」中的具体环节——「为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040）编写…」，所有建议都落到命令、表格、代码块或检查项上。本页锚点：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…」为准（核验日期 2026-12-16，记录 D03-new-009）。

## 场景锚点与输入事实（D03-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） · 记录 D03-new-009 |
| 主题焦点 | 为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040）编写验收标准与任务拆解：Given-When-Then 用例、追踪矩阵、证据清单与回归门禁；寄存器/引脚… · 记录 D03-new-009 |
| 关键参数/锚点 | SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL 脉冲后发…；记录 D03-new-009 · 记录 D03-new-009 |
| 寄存器/事实/环境 | ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与 I2C_CR1…；手册依据：ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节… · 记录 D03-new-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-009 |
| 验收指标 | 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；证据可追溯到需求编号与官方手册章节（D03-new-009） · 记录 D03-new-009 |
| 适用版本/核验日期 | ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移 0x3C…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-009 |

## 场景拆解与适用边界（D03-new-009）

i2c-recovery-acceptance 页面（D03-new-009）回答的核心问题是：如何把「I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：总线驱动规格与验收」变成可验收的工程动作。答案包括固定对象 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复…、准备 ESP-IDF ESP32-S3 I2C 文档章节、记录命令与 diff，以及把为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040）编写… 纳入清单（记录 D03-new-009）。

若要把本页 i2c-recovery-acceptance 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（记录 D03-new-009）。

场景补充（i2c-recovery-acceptance）：对象为 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复…，当前核验的版本与日期是 ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-new-009） 记录，超过上限先缩小任务或压缩上下文（记录 D03-new-009）。

## 关键结论（8 条）（D03-new-009）

1. **目标与边界。** 处理「I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：总线驱动规格与验收」时先把「为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040…」的完成定义写清：模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。在 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） 上执行前先固定版本与基线：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D03-new-009）。本页记录 D03-new-009 要求把「I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 I2C 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D03-new-009）。与本页无关的内容如未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据应裁剪或摘要成带路径的索引；长材料只保留与「为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040…」直接相关的片段。在 D03-new-009 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-009）。
3. **事实与参数。** 关键事实以 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D03-new-009）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D03-new-009。在 D03-new-009 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-009）。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时（记录 D03-new-009）。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「I2C 总线卡死检测与 9 脉冲恢复的规格、任务拆解、实现与验收证据（D03-new-009）」的原始目标重新拆分。在 D03-new-009 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-009）。
5. **验证与证据。** 验收证据必须覆盖模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；证据可追溯到需求编号与官方手册章节…：模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D03-new-009）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：总线驱动规格与验收」的遗留清单中跟踪到关闭；证据存放位置统一。在 D03-new-009 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-009）。
6. **风险与反例。** 最常见失误是把推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D03-new-009）。反例：把规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-new-009）。本页记录 D03-new-009 要求把「I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：总线驱动规格与验收」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D03-new-009）。在 D03-new-009 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-009）。
8. **复盘与迁移。** 将本页的规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 总线卡死检测与 9 脉冲恢复） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D03-new-009）。跨工具或跨版本迁移前，把「为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。围绕 D03-new-009 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。

## 规格模板（D03-new-009）

```gherkin
Feature: I2C 总线卡死检测与 9 脉冲恢复 验收标准与任务拆解： 总线驱动规格与验收（记录 D03-new-009）
  Scenario: 正常路径（AC-01）
    Given ESP32-S3 / STM32G4 / RP2040 已按 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 I2C 总线卡死检测与 9 脉冲恢复 场景
    Then 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…
    And 保存命令输出、退出码与证据文件到记录 D03-new-009 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA…
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID 与测试 ID 在追踪矩阵中双向可查
# 追踪矩阵：REQ-009→AC-009→TEST-009→提交哈希→证据文件（D03-new-009）
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-009）

| 阶段 | 「I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF… | 记录 D03-new-009 |
| Plan | 先核对 ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-009 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-009 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-009 |
| Verify | 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…；人工复核推挽输出强拉总线导致短路、恢复后未重新初始化控制器… | 记录 D03-new-009 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求（D03-new-009） |
| 寄存器/地址/位域 | ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与 I2C_CR1；RP2040 IO_BANK0…（D03-new-009） |
| 时序约束 | 检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL 脉冲后发 STOP，恢复超时 50 ms（D03-new-009） |
| 手册依据与版本 | ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移 0x3C，GPIO_ENABLE_REG 偏移 0x20）与 i2c_reg.h；STM32G4 RM0440…（D03-new-009） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-009） |

## 判定矩阵（D03-new-009）

| 检查维度 | 「I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-009） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-009） |
| 风险样例 | 是否覆盖推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… | 反例、日志或测试用例 | 记录 D03-new-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-009 |

## 反例与纠偏（D03-new-009）

1. **误区（D03-new-009）：** 在「I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：…」中把「为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4…」当成口号，没有写成可执行验收标准（D03-new-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…，留档输出与未覆盖边界。
2. **误区（D03-new-009）：** 处理「I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：…」时忽略推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 的触发条件，只按顺利路径测试（D03-new-009）；**纠正：** 为 D03-new-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-009）：** 撰写「I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D03-new-009）；**纠正：** 回到 D03-new-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-009）：** 推进「I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-009）；**纠正：** 对 D03-new-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-009）：** 交付「I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-009）；**纠正：** 为 D03-new-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D03-new-009）

- [ ] 已写明「I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：…」的范围、禁止项与完成定义（D03-new-009）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档的版本/章节并记录核验日期 2026-12-16（D03-new-009）
- [ ] 已确认关键参数 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D03-new-009）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-009）
- [ ] 已为推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 准备失败注入或反例检查（D03-new-009）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-009）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-009）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-new-009）

## 相关页面（D03-new-009）

- 配套深化页：[r03-deepen-009-i2c-recovery-acceptance-change.md](r03-deepen-009-i2c-recovery-acceptance-change.md)
- 同模块关联：[r03-021-uart-dma-ring-acceptance.md](r03-021-uart-dma-ring-acceptance.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-009）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-009）

## 来源与核验日期（D03-new-009）

以下来源用于「I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：…」口径核对（记录 D03-new-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-009）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-009）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-009）
- NXP UM10204 I2C-bus specification：[https://www.nxp.com/docs/en/user-guide/UM10204.pdf](https://www.nxp.com/docs/en/user-guide/UM10204.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-009）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-009）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-009）

---

**上一篇**：[I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包：总线驱动规格与验收](./r03-008-i2c-recovery-prd-adr.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[SPI Flash 指令与读写擦除接口契约规格：总线驱动规格与验收](./r03-010-spi-flash-cmd-contract.md)
