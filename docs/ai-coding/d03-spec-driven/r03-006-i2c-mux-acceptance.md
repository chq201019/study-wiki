---
title: "I2C 多路复用器通道切换 验收标准与任务拆解：R03 总线驱动规格与验收"
description: "为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）编写 验收标准与任务拆解：Given-When-Then 用例、追踪矩阵、证据清单与回归门禁；寄存器/引脚/时序逐条附官方手册章节与版本，走通 Sp（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r03", "规格驱动开发", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）；STM32G4 RM0440 I2C 章节"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# I2C 多路复用器通道切换 验收标准与任务拆解：R03 总线驱动规格与验收

围绕「I2C 多路复用器通道切换 验收标准与任务拆解：R03 总线驱动规格与验收」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）编写…」。 本页锚点：主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数…」为准（核验日期 2026-12-16，记录 D03-new-006）。

## 本页事实速查（D03-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） · 记录 D03-new-006 |
| 主题焦点 | 为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）编写 验收标准与任务拆解：Given-When-Then 用例、追踪矩阵、证据清单与回归门禁；寄存器/引脚… · 记录 D03-new-006 |
| 关键参数/锚点 | 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输，切换失败恢复主通道，同一时刻仅选通一个子通道；记录 D03-new-006 · 记录 D03-new-006 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据：ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas… · 记录 D03-new-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-006 |
| 验收指标 | 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节（D03-new-006） · 记录 D03-new-006 |
| 适用版本/核验日期 | ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-006 |

## 场景拆解与适用边界（D03-new-006）

以 i2c-mux-acceptance 为检索标识的这篇 R03 页面聚焦「I2C 多路复用器通道切换 验收标准与任务拆解：R03 总线驱动规格与验收」。读者应先看对象 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） 与验收命令 idf.py set-target esp32s3 && idf.py build，再按 为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）编写… 组织上下文，把每一步输出与官方文档章节一起归档。

本页 i2c-mux-acceptance 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及 为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）编写… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 I2C 文档 核对并标注验证方式（记录 D03-new-006）。

场景补充（i2c-mux-acceptance）：对象为 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换），当前核验的版本与日期是 ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D03-new-006） 记录，超过上限先缩小任务或压缩上下文（记录 D03-new-006）。

## 关键要点与操作口径（D03-new-006）

1. **目标与边界。** 处理「I2C 多路复用器通道切换 验收标准与任务拆解：R03 总线驱动规格与验收」时先把「为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）编写…」的完成定义写清：依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。 本页的适用对象为 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换），先对照 ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对… 确认前提，再决定采用哪条命令、模板或规格（记录 D03-new-006）。 本页记录 D03-new-006 要求把「I2C 多路复用器通道切换 验收标准与任务拆解：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 I2C 文档 的版本/章节/访问记录，以及 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D03-new-006）。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）编写…」直接相关的片段。 在 D03-new-006 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-006）。
3. **事实与参数。** 本页涉及的事实字段包括 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输… 与 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D03-new-006）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D03-new-006。 在 D03-new-006 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-new-006）。
4. **执行与步骤。** 落地「I2C 多路复用器通道切换 验收标准与任务拆解：R03 总线驱动规格与验收」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「I2C 多路复用器通道切换 验收标准与任务拆解：R03 总线驱动规格与验收」的结果。 对于 D03-new-006，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-006）。
5. **验证与证据。** 验收证据必须覆盖 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节…：依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D03-new-006）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / nRF52840 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D03-new-006）。 对于 D03-new-006，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-006）。
6. **风险与反例。** 风险侧重点检查 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D03-new-006）。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 I2C 文档 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D03-new-006）。 本页记录 D03-new-006 要求把「I2C 多路复用器通道切换 验收标准与任务拆解：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「I2C 多路复用器通道切换 验收标准与任务拆解：R03 总线驱动规格与验收」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D03-new-006）。 本页记录 D03-new-006 要求把「I2C 多路复用器通道切换 验收标准与任务拆解：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 交付后在记录中写清「I2C 多路复用器通道切换 验收标准与任务拆解：R03 总线驱动规格与验收」的适用边界、为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）编写… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / nRF52840 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D03-new-006）。 本页记录 D03-new-006 要求把「I2C 多路复用器通道切换 验收标准与任务拆解：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 规格模板（D03-new-006）

```gherkin
Feature: I2C 多路复用器通道切换 验收标准与任务拆解：R03 总线驱动规格与验收（记录 D03-new-006）
  Scenario: 正常路径（AC-01）
    Given ESP32-S3 / STM32G4 / nRF52840 已按 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 I2C 多路复用器通道切换 场景
    Then 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数
    And 保存命令输出、退出码与证据文件到记录 D03-new-006 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID 与测试 ID 在追踪矩阵中双向可查
# 追踪矩阵：REQ-006→AC-006→TEST-006→提交哈希→证据文件（D03-new-006）
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-006）

| 阶段 | 「I2C 多路复用器通道切换 验收标准与任务拆解：R03…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840），手册：ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册… | 记录 D03-new-006 |
| Plan | 先核对 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-006 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-006 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-006 |
| Verify | 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；人工复核 通道位图写错导致多个子通道同时选通… | 记录 D03-new-006 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地/上拉（D03-new-006） |
| 寄存器/地址/位域 | ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器（D03-new-006） |
| 时序约束 | 通道切换后等待 ≥100 µs 再发起传输，切换失败恢复主通道，同一时刻仅选通一个子通道（D03-new-006） |
| 手册依据与版本 | ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）；STM32G4 RM0440 I2C 章节（D03-new-006） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-006） |

## 检查维度对照表（D03-new-006）

| 检查维度 | 「I2C 多路复用器通道切换 验收标准与任务拆解：R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-006） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-006） |
| 风险样例 | 是否覆盖 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时 | 反例、日志或测试用例 | 记录 D03-new-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-006 |

## 反模式与修正（D03-new-006）

1. **误区（D03-new-006）：** 在「I2C 多路复用器通道切换 验收标准与任务拆解：R03…」中把「为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 /…」当成口号，没有写成可执行验收标准（D03-new-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时…，留档输出与未覆盖边界。
2. **误区（D03-new-006）：** 处理「I2C 多路复用器通道切换 验收标准与任务拆解：R03…」时忽略 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 的触发条件，只按顺利路径测试（D03-new-006）；**纠正：** 为 D03-new-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-006）：** 撰写「I2C 多路复用器通道切换 验收标准与任务拆解：R03…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D03-new-006）；**纠正：** 回到 D03-new-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-006）：** 推进「I2C 多路复用器通道切换 验收标准与任务拆解：R03…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-006）；**纠正：** 对 D03-new-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-006）：** 交付「I2C 多路复用器通道切换 验收标准与任务拆解：R03…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-006）；**纠正：** 为 D03-new-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对清单（D03-new-006）

- [ ] 已写明「I2C 多路复用器通道切换 验收标准与任务拆解：R03 总线驱动规格与验收」的范围、禁止项与完成定义（D03-new-006）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D03-new-006）
- [ ] 已确认关键参数 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置… 与 ESP32-S3 / STM32G4 / nRF52840（I2C… 实际版本一致（D03-new-006）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-006）
- [ ] 已为 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 准备失败注入或反例检查（D03-new-006）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-006）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-006）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D03-new-006）

## 相关页面与深化（D03-new-006）

- R03 配套深化页：[r03-deepen-006-i2c-mux-acceptance-review.md](r03-deepen-006-i2c-mux-acceptance-review.md)
- 同模块关联：[r03-012-spi-flash-cmd-acceptance.md](r03-012-spi-flash-cmd-acceptance.md)（记录 D03-new-006）
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-006）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-006）

## 来源核验（D03-new-006）

以下来源用于「I2C 多路复用器通道切换 验收标准与任务拆解：R03…」口径核对（记录 D03-new-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-006）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-006）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-006）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-006）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-006）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-006）
