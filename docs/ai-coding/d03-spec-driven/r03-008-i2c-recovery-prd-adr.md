---
title: "I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包：总线驱动规格与验收"
description: "为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040）编写 PRD 与 ADR 规格包：背景目标、非目标、方案决策、替代方案、风险与验收；寄存器/引脚/时序逐条附官方手册章节与版本，走通 Spec（核验日期 2026-12-16）。"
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

# I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包：总线驱动规格与验收

围绕「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包：总线驱动规格与验收」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040）编写…」。本页锚点：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…」为准（核验日期 2026-12-16，记录 D03-new-008）。

## 本页事实速查（D03-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） · 记录 D03-new-008 |
| 主题焦点 | 为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040）编写 PRD 与 ADR 规格包：背景目标、非目标、方案决策、替代方案、风险与验收；寄存器/引脚… · 记录 D03-new-008 |
| 关键参数/锚点 | SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL 脉冲后发…；记录 D03-new-008 · 记录 D03-new-008 |
| 寄存器/事实/环境 | ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与 I2C_CR1…；手册依据：ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节… · 记录 D03-new-008 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-008 |
| 验收指标 | 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；证据可追溯到需求编号与官方手册章节（D03-new-008） · 记录 D03-new-008 |
| 适用版本/核验日期 | ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移 0x3C…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-008 |

## 场景拆解与适用边界（D03-new-008）

以 i2c-recovery-prd-adr 为检索标识的这篇页面聚焦「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包：总线驱动规格与验收」。读者应先看对象 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复… 与验收命令 idf.py set-target esp32s3 && idf.py build，再按为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040）编写… 组织上下文，把每一步输出与官方文档章节一起归档。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则执行为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040）编写…（记录 D03-new-008）。若出现推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放，停止叠加补丁，回到最小复现并对照官方来源修正（编号 i2c-recovery-prd-adr）。

场景补充（i2c-recovery-prd-adr）：对象为 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复…，当前核验的版本与日期是 ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-new-008） 记录，超过上限先缩小任务或压缩上下文（记录 D03-new-008）。

## 关键要点与操作口径（D03-new-008）

1. **目标与边界。** 「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包：总线驱动规格与验收」的目标不是堆叠术语，而是把「为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040…」变成可复跑的动作、参数与证据，默认只改允许目录。对象是 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复），所有结论都要落到 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D03-new-008）。对于 D03-new-008，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-008）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 I2C 文档的版本/章节/访问记录，以及 ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D03-new-008）。长材料只保留与「为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据不进入主提示词（记录 D03-new-008）。在 D03-new-008 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
3. **事实与参数。** 关键事实以 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D03-new-008）。在本页场景下，先确认 ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移… 与硬件/仓库实际版本一致，再引用 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D03-new-008）。对于 D03-new-008，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-008）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包：总线驱动规格与验收」的结果。本页记录 D03-new-008 要求把「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包：…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 对「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包：总线驱动规格与验收」的验收要把模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 总线卡死检测与 9 脉冲恢复）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包：总线驱动规格与验收」的遗留清单中跟踪到关闭；证据存放位置统一。本页记录 D03-new-008 要求把「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包：…」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 在「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包：总线驱动规格与验收」中最容易踩的坑是推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放；把它写成页内反例与检查项，比事后追加口头提醒更有效。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 I2C 文档对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D03-new-008）。对于 D03-new-008，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-008）。
7. **权限、合规与成本。** 执行「为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D03-new-008）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。围绕 D03-new-008 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-008）。
8. **复盘与迁移。** 复盘「为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D03-new-008）。围绕 D03-new-008 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-008）。

## 规格模板（D03-new-008）

```markdown
# PRD + ADR 规格包（记录 D03-new-008）
## 背景与目标
- 目标：I2C 总线卡死检测与 9 脉冲恢复 在 ESP32-S3 / STM32G4 / RP2040 上可重复验证
- 非目标：不修改与「为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3…」无关的模块
## 需求字段
- 引脚：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求
- 寄存器：ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C…
- 手册依据：ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5…
- 时序：检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL…
## ADR-001：方案选择（D03-new-008）
- 状态：提议/已接受（按评审记录）
- 决策：厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯轮询 / 阻塞延时 / 未经验证的第三方库
- 后果：需补上板测试；若 推挽输出强拉总线导致短路、恢复后未重新初始化控制器… 出现则回滚到基线提交
## 验收与证据
- 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环
- 寄存器地址/位域逐条附手册章节与版本，未核验项标注待上板/待手册核对
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-008）

| 阶段 | 「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040），手册：ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF… | 记录 D03-new-008 |
| Plan | 先核对 ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-008 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-008 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-008 |
| Verify | 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…；人工复核推挽输出强拉总线导致短路、恢复后未重新初始化控制器… | 记录 D03-new-008 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求（D03-new-008） |
| 寄存器/地址/位域 | ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与 I2C_CR1；RP2040 IO_BANK0…（D03-new-008） |
| 时序约束 | 检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL 脉冲后发 STOP，恢复超时 50 ms（D03-new-008） |
| 手册依据与版本 | ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移 0x3C，GPIO_ENABLE_REG 偏移 0x20）与 i2c_reg.h；STM32G4 RM0440…（D03-new-008） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-008） |

## 检查维度对照表（D03-new-008）

| 检查维度 | 「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-008） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-008） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-008） |
| 风险样例 | 是否覆盖推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… | 反例、日志或测试用例 | 记录 D03-new-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-008 |

## 反模式与修正（D03-new-008）

1. **误区（D03-new-008）：** 在「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包…」中把「为 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4…」当成口号，没有写成可执行验收标准（D03-new-008）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…，留档输出与未覆盖边界。
2. **误区（D03-new-008）：** 处理「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包…」时忽略推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 的触发条件，只按顺利路径测试（D03-new-008）；**纠正：** 为 D03-new-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-008）：** 撰写「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D03-new-008）；**纠正：** 回到 D03-new-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-008）：** 推进「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-008）；**纠正：** 对 D03-new-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-008）：** 交付「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-008）；**纠正：** 为 D03-new-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单（D03-new-008）

- [ ] 已写明「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包：…」的范围、禁止项与完成定义（D03-new-008）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档的版本/章节并记录核验日期 2026-12-16（D03-new-008）
- [ ] 已确认关键参数 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D03-new-008）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-008）
- [ ] 已为推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 准备失败注入或反例检查（D03-new-008）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-008）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-008）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-new-008）

## 相关页面与深化（D03-new-008）

- 配套深化页：[r03-deepen-008-i2c-recovery-prd-adr-rollback.md](r03-deepen-008-i2c-recovery-prd-adr-rollback.md)
- 同模块关联：[r03-018-spi-dma-acceptance.md](r03-018-spi-dma-acceptance.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-008）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-008）

## 来源核验（D03-new-008）

以下来源用于「I2C 总线卡死检测与 9 脉冲恢复 PRD 与 ADR 规格包…」口径核对（记录 D03-new-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-008）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-008）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-008）
- NXP UM10204 I2C-bus specification：[https://www.nxp.com/docs/en/user-guide/UM10204.pdf](https://www.nxp.com/docs/en/user-guide/UM10204.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-008）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-008）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-008）

---

**上一篇**：[I2C 总线卡死检测与 9 脉冲恢复接口契约规格：总线驱动规格与验收](./r03-007-i2c-recovery-contract.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[I2C 总线卡死检测与 9 脉冲恢复验收标准与任务拆解：总线驱动规格与验收](./r03-009-i2c-recovery-acceptance.md)
