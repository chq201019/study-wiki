---
title: "深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单与反例"
description: "规格评审清单与反例：围绕「I2C 多路复用器通道切换验收标准与任务拆解：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r03-006-i2c-mux-acceptance.md"
manual_ref: "ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）；STM32G4 RM0440 I2C 章节"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单与反例

本页解决「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单与反例」中的具体环节——「规格评审清单与反例：围绕「I2C 多路复用器通道切换验收标准与任务拆解：…」，所有建议都落到命令、表格、代码块或检查项上。本页锚点：主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数…」为准（核验日期 2026-12-16，记录 D03-deepen-006）。

## 输入与约束锚点（D03-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） · 记录 D03-deepen-006 |
| 主题焦点 | 规格评审清单与反例：围绕「I2C 多路复用器通道切换验收标准与任务拆解：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例 · 记录 D03-deepen-006 |
| 关键参数/锚点 | 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输，切换失败恢复主通道，同一时刻仅选通一个子通道；记录 D03-deepen-006 · 记录 D03-deepen-006 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据：ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas… · 记录 D03-deepen-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-006 |
| 验收指标 | 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节（D03-deepen-006） · 记录 D03-deepen-006 |
| 适用版本/核验日期 | ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-006 |

## 场景拆解与适用边界（D03-deepen-006）

在标识 i2c-mux-acceptance-review 的记录中，我们围绕「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单与反例」给出一条可复跑路径：先固定 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） 的版本，再把规格评审清单与反例：围绕「I2C 多路复用器通道切换验收标准与任务拆解：… 拆成最小步骤，最后用证据表判断通过还是驳回。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则执行规格评审清单与反例：围绕「I2C 多路复用器通道切换验收标准与任务拆解：…。若出现通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时，停止叠加补丁，回到最小复现并对照官方来源修正（编号 i2c-mux-acceptance-review）。

记录 D03-deepen-006 的复核提示：把 ESP-IDF ESP32-S3 I2C 文档的章节号、本地命令输出与失败样本放在同一证据目录；涉及规格评审清单与反例：围绕「I2C 多路复用器通道切换验收标准与任务拆解：… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 i2c-mux-acceptance-review。

## 核心结论（D03-deepen-006）

1. **目标与边界。** 围绕「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单与反例」，本页把「规格评审清单与反例：围绕「I2C 多路复用器通道切换验收标准与任务拆解：…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 I2C 多路复用器通道切换的规格、任务拆解、实现与验收证据（D03-deepen-006），不顺手改写无关模块。对象是 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换），所有结论都要落到主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D03-deepen-006）。围绕 D03-deepen-006 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-deepen-006）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 I2C 文档的版本/章节/访问记录，以及 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D03-deepen-006）。长材料只保留与「规格评审清单与反例：围绕「I2C 多路复用器通道切换验收标准与任务拆解：…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据不进入主提示词。对于 D03-deepen-006，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核。
3. **事实与参数。** 本页涉及的事实字段包括主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输… 与 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D03-deepen-006）。所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D03-deepen-006。本页记录 D03-deepen-006 要求把「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单与反例」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 落地「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单与反例」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「I2C 多路复用器通道切换的规格、任务拆解、实现与验收证据（D03-deepen-006）」的原始目标重新拆分。在 D03-deepen-006 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-006）。
5. **验证与证据。** 验收证据必须覆盖依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节…：依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D03-deepen-006）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单与反例」的遗留清单中跟踪到关闭；证据存放位置统一。在 D03-deepen-006 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-006）。
6. **风险与反例。** 最常见失误是把通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时当成小问题跳过，结果在 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D03-deepen-006）。反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 I2C 文档对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D03-deepen-006）。本页记录 D03-deepen-006 要求把「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单与反例」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单与反例」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D03-deepen-006）。本页记录 D03-deepen-006 要求把「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单与反例」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 将本页的规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 多路复用器通道切换） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D03-deepen-006）。换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / nRF52840 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D03-deepen-006）。围绕 D03-deepen-006 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-deepen-006）。

## 规格模板（D03-deepen-006）

```gherkin
Feature: 深化：I2C 多路复用器通道切换 验收标准与任务拆解——规格评审清单与反例（记录 D03-deepen-006）
  Scenario: 正常路径（AC-01）
    Given ESP32-S3 / STM32G4 / nRF52840 已按 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 I2C 多路复用器通道切换 场景
    Then 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数
    And 保存命令输出、退出码与证据文件到记录 D03-deepen-006 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID 与测试 ID 在追踪矩阵中双向可查
# 追踪矩阵：REQ-006→AC-006→TEST-006→提交哈希→证据文件（D03-deepen-006）
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-006）

| 阶段 | 「深化：I2C 多路复用器通道切换验收标准与任务拆解——…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840），手册：ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册… | 记录 D03-deepen-006 |
| Plan | 先核对 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-006 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-006 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-006 |
| Verify | 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；人工复核通道位图写错导致多个子通道同时选通… | 记录 D03-deepen-006 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地/上拉（D03-deepen-006） |
| 寄存器/地址/位域 | ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器（D03-deepen-006） |
| 时序约束 | 通道切换后等待 ≥100 µs 再发起传输，切换失败恢复主通道，同一时刻仅选通一个子通道（D03-deepen-006） |
| 手册依据与版本 | ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）；STM32G4 RM0440 I2C 章节（D03-deepen-006） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-006） |

## 记录与判定表（D03-deepen-006）

| 检查维度 | 「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-006） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-006） |
| 风险样例 | 是否覆盖通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时 | 反例、日志或测试用例 | 记录 D03-deepen-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-006 |

## 误区对照（D03-deepen-006）

1. **误区（D03-deepen-006）：** 在「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单…」中把「规格评审清单与反例：围绕「I2C 多路复用器通道切换验收标准与任务拆解：…」当成口号，没有写成可执行验收标准（D03-deepen-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时…，留档输出与未覆盖边界。
2. **误区（D03-deepen-006）：** 处理「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单…」时忽略通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 的触发条件，只按顺利路径测试（D03-deepen-006）；**纠正：** 为 D03-deepen-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-006）：** 撰写「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D03-deepen-006）；**纠正：** 回到 D03-deepen-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-deepen-006）：** 推进「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-006）；**纠正：** 对 D03-deepen-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-006）：** 交付「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-006）；**纠正：** 为 D03-deepen-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 清单（D03-deepen-006）

- [ ] 已写明「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单与反例」的范围、禁止项与完成定义（D03-deepen-006）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-006）
- [ ] 已确认关键参数主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置… 与 ESP32-S3 / STM32G4 / nRF52840（I2C… 实际版本一致（D03-deepen-006）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-006）
- [ ] 已为通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 准备失败注入或反例检查（D03-deepen-006）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-006）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-006）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-006）

## 延伸阅读（D03-deepen-006）

- 基础页：[r03-006-i2c-mux-acceptance.md](r03-006-i2c-mux-acceptance.md)
- 同模块关联：[r03-deepen-016-spi-dma-contract-rollback.md](r03-deepen-016-spi-dma-contract-rollback.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-deepen-006）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-deepen-006）

## 来源（D03-deepen-006）

以下来源用于「深化：I2C 多路复用器通道切换验收标准与任务拆解——规格评审…」口径核对（记录 D03-deepen-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-006）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-006）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-006）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-006）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-006）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-006）

---

**上一篇**：[I2C 多路复用器通道切换 PRD 与 ADR 规格包——时序预算与边界核对](./r03-deepen-005-i2c-mux-prd-adr-timingbudget.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[I2C 总线卡死检测与 9 脉冲恢复接口契约规格——双模型复核与差异记录](./r03-deepen-007-i2c-recovery-contract-dualreview.md)
