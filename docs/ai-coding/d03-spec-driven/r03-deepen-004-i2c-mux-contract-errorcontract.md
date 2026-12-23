---
title: "深化：I2C 多路复用器通道切换接口契约规格——错误码与超时契约细化"
description: "错误码与超时契约细化：围绕「I2C 多路复用器通道切换接口契约规格：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r03-004-i2c-mux-contract.md"
manual_ref: "ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）；STM32G4 RM0440 I2C 章节"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# I2C 多路复用器通道切换接口契约规格——错误码与超时契约细化

本页解决「深化：I2C 多路复用器通道切换接口契约规格——错误码与超时契约细化」中的具体环节——「错误码与超时契约细化：围绕「I2C 多路复用器通道切换接口契约规格：…」，所有建议都落到命令、表格、代码块或检查项上。本页锚点：主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数…」为准（核验日期 2026-12-16，记录 D03-deepen-004）。

## 本页锚点与事实参数（D03-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） · 记录 D03-deepen-004 |
| 主题焦点 | 错误码与超时契约细化：围绕「I2C 多路复用器通道切换接口契约规格：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例 · 记录 D03-deepen-004 |
| 关键参数/锚点 | 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输，切换失败恢复主通道，同一时刻仅选通一个子通道；记录 D03-deepen-004 · 记录 D03-deepen-004 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据：ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas… · 记录 D03-deepen-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-004 |
| 验收指标 | 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节（D03-deepen-004） · 记录 D03-deepen-004 |
| 适用版本/核验日期 | ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-004 |

## 场景拆解与适用边界（D03-deepen-004）

在标识 i2c-mux-contract-errorcontract 的记录中，我们围绕「深化：I2C 多路复用器通道切换接口契约规格——错误码与超时契约细化」给出一条可复跑路径：先固定 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） 的版本，再把错误码与超时契约细化：围绕「I2C 多路复用器通道切换接口契约规格：总线驱动规格与验收」补规格变更… 拆成最小步骤，最后用证据表判断通过还是驳回。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D03-deepen-004）。对 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） 而言，特别要检查通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D03-deepen-004）。

记录 D03-deepen-004 的复核提示：把 ESP-IDF ESP32-S3 I2C 文档的章节号、本地命令输出与失败样本放在同一证据目录；涉及错误码与超时契约细化：围绕「I2C 多路复用器通道切换接口契约规格：总线驱动规格与验收」补规格变更… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 i2c-mux-contract-errorcontract。

## 核心要点（D03-deepen-004）

1. **目标与边界。** 处理「深化：I2C 多路复用器通道切换接口契约规格——错误码与超时契约细化」时先把「错误码与超时契约细化：围绕「I2C 多路复用器通道切换接口契约规格：…」的完成定义写清：依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。对象是 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换），所有结论都要落到主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D03-deepen-004）。本页记录 D03-deepen-004 要求把「深化：I2C 多路复用器通道切换接口契约规格——错误码与超时契约细化」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 I2C 文档的版本/章节/访问记录，以及 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D03-deepen-004）。与本页无关的内容如未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据应裁剪或摘要成带路径的索引；长材料只保留与「错误码与超时契约细化：围绕「I2C 多路复用器通道切换接口契约规格：…」直接相关的片段。对于 D03-deepen-004，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-deepen-004）。
3. **事实与参数。** 参数侧先记录主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输…；涉及寄存器或配置字段时按 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D03-deepen-004）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D03-deepen-004。对于 D03-deepen-004，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-deepen-004）。
4. **执行与步骤。** 执行按小步推进：先用 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 建立基线，再完成「错误码与超时契约细化：围绕「I2C 多路复用器通道切换接口契约规格：…」的最小改动，每一步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「I2C 多路复用器通道切换的规格、任务拆解、实现与验收证据（D03-deepen-004）」的原始目标重新拆分。在 D03-deepen-004 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
5. **验证与证据。** 验收证据必须覆盖依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节…：依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D03-deepen-004）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：I2C 多路复用器通道切换接口契约规格——错误码与超时契约细化」的遗留清单中跟踪到关闭；证据存放位置统一。围绕 D03-deepen-004 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
6. **风险与反例。** 风险侧重点检查通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D03-deepen-004）。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 I2C 文档对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D03-deepen-004）。对于 D03-deepen-004，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-deepen-004）。
7. **权限、合规与成本。** 执行「错误码与超时契约细化：围绕「I2C 多路复用器通道切换接口契约规格：…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-004）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。本页记录 D03-deepen-004 要求把「深化：I2C 多路复用器通道切换接口契约规格——错误码与超时契约细化」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 交付后在记录中写清「深化：I2C 多路复用器通道切换接口契约规格——错误码与超时契约细化」的适用边界、错误码与超时契约细化：围绕「I2C 多路复用器通道切换接口契约规格：… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。跨工具或跨版本迁移前，把「错误码与超时契约细化：围绕「I2C 多路复用器通道切换接口契约规格：…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。本页记录 D03-deepen-004 要求把「深化：I2C 多路复用器通道切换接口契约规格——错误码与超时契约细化」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 规格模板（D03-deepen-004）

```yaml
#  接口契约（记录 D03-deepen-004）：深化：I2C 多路复用器通道切换 接口契约规格——错误码与超时契约细化
spec_id: 
interface:
  chip: "ESP32-S3 / STM32G4 / nRF52840"
  pins: "主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…"
  registers: "ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2…"
  manual_ref: "ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16…"
  timing: "通道切换后等待 ≥100 µs 再发起传输，切换失败恢复主通道，同一时刻仅选通一个子通道"
  error_contract:
    codes: [E_TIMEOUT, E_INVALID_ARG, E_BUSY, E_NACK, E_HW_FAULT]
    timeout_ms: 10
    retry: 3
acceptance:
  - id: AC-363
    given: "目标板、SDK 与手册版本已记录在 D03-deepen-004"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数"
  - id: AC-364
    given: "注入 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常…"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册…"]
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-004）

| 阶段 | 「深化：I2C 多路复用器通道切换接口契约规格——错误码…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840），手册：ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册… | 记录 D03-deepen-004 |
| Plan | 先核对 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-004 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-004 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-004 |
| Verify | 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；人工复核通道位图写错导致多个子通道同时选通… | 记录 D03-deepen-004 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地/上拉（D03-deepen-004） |
| 寄存器/地址/位域 | ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器（D03-deepen-004） |
| 时序约束 | 通道切换后等待 ≥100 µs 再发起传输，切换失败恢复主通道，同一时刻仅选通一个子通道（D03-deepen-004） |
| 手册依据与版本 | ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）；STM32G4 RM0440 I2C 章节（D03-deepen-004） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-004） |

## 对照表与判定矩阵（D03-deepen-004）

| 检查维度 | 「深化：I2C 多路复用器通道切换接口契约规格——错误码与超…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-004） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-004） |
| 风险样例 | 是否覆盖通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时 | 反例、日志或测试用例 | 记录 D03-deepen-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-004 |

## 常见误区与纠正（D03-deepen-004）

1. **误区（D03-deepen-004）：** 在「深化：I2C 多路复用器通道切换接口契约规格——错误码与超时契约细…」中把「错误码与超时契约细化：围绕「I2C 多路复用器通道切换接口契约规格：…」当成口号，没有写成可执行验收标准（D03-deepen-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时…，留档输出与未覆盖边界。
2. **误区（D03-deepen-004）：** 处理「深化：I2C 多路复用器通道切换接口契约规格——错误码与超时契约细…」时忽略通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 的触发条件，只按顺利路径测试（D03-deepen-004）；**纠正：** 为 D03-deepen-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-004）：** 撰写「深化：I2C 多路复用器通道切换接口契约规格——错误码与超时契约细…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D03-deepen-004）；**纠正：** 回到 D03-deepen-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-deepen-004）：** 推进「深化：I2C 多路复用器通道切换接口契约规格——错误码与超时契约细…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-004）；**纠正：** 对 D03-deepen-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-004）：** 交付「深化：I2C 多路复用器通道切换接口契约规格——错误码与超时契约细…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-004）；**纠正：** 为 D03-deepen-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D03-deepen-004）

- [ ] 已写明「深化：I2C 多路复用器通道切换接口契约规格——错误码与超时契约细化」的范围、禁止项与完成定义（D03-deepen-004）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-004）
- [ ] 已确认关键参数主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置… 与 ESP32-S3 / STM32G4 / nRF52840（I2C… 实际版本一致（D03-deepen-004）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-004）
- [ ] 已为通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 准备失败注入或反例检查（D03-deepen-004）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-004）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-004）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-004）

## 延伸阅读（D03-deepen-004）

- 基础页：[r03-004-i2c-mux-contract.md](r03-004-i2c-mux-contract.md)
- 同模块关联：[r03-deepen-010-spi-flash-cmd-contract-evidence.md](r03-deepen-010-spi-flash-cmd-contract-evidence.md)（记录 D03-deepen-004）
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-deepen-004）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-deepen-004）

## 资料来源与核验（D03-deepen-004）

以下来源用于「深化：I2C 多路复用器通道切换接口契约规格——错误码与超时契…」口径核对（记录 D03-deepen-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-004）

---

**上一篇**：[I2C 传感器读写驱动验收标准与任务拆解——测试先行与红绿记录](./r03-deepen-003-i2c-sensor-acceptance-testfirst.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[I2C 多路复用器通道切换 PRD 与 ADR 规格包——时序预算与边界核对](./r03-deepen-005-i2c-mux-prd-adr-timingbudget.md)
