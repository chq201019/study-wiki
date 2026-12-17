---
title: "I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收"
description: "为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）编写 接口契约规格：接口契约、寄存器/引脚映射、错误码与超时契约、schema；寄存器/引脚/时序逐条附官方手册章节与版本，走通 Spec→Plan（第2层 R03，核验日期 2026-12-16）。"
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

# I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收

本页解决「I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收」中的具体环节——「为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）编写…」，所有建议都落到命令、表格、代码块或检查项上。 本页锚点：主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数…」为准（核验日期 2026-12-16，记录 D03-new-004）。

## 对象、参数与验收锚点（D03-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） · 记录 D03-new-004 |
| 主题焦点 | 为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）编写 接口契约规格：接口契约、寄存器/引脚映射、错误码与超时契约、schema；寄存器/引脚/时序逐条附官方手册章节与版本，走通… · 记录 D03-new-004 |
| 关键参数/锚点 | 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输，切换失败恢复主通道，同一时刻仅选通一个子通道；记录 D03-new-004 · 记录 D03-new-004 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据：ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas… · 记录 D03-new-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-004 |
| 验收指标 | 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节（D03-new-004） · 记录 D03-new-004 |
| 适用版本/核验日期 | ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-004 |

## 场景拆解与适用边界（D03-new-004）

页面 i2c-mux-contract（D03-new-004）讨论的主题是「I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收」。实际落地时，把 为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）编写… 写成任务卡与检查项，并让所有结论都能回到 ESP-IDF ESP32-S3 I2C 文档 的当前版本与日期。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则执行 为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）编写…。若出现 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时，停止叠加补丁，回到最小复现并对照官方来源修正（编号 i2c-mux-contract）。

记录 D03-new-004 的复核提示：把 ESP-IDF ESP32-S3 I2C 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）编写… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 i2c-mux-contract。

## 方法要点（8 条）（D03-new-004）

1. **目标与边界。** 围绕「I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收」，本页把「为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）编写…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 I2C 多路复用器通道切换 的规格、任务拆解、实现与验收证据（D03-new-004），不顺手改写无关模块。 本页的适用对象为 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换），先对照 ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对… 确认前提，再决定采用哪条命令、模板或规格（记录 D03-new-004）。 围绕 D03-new-004 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-004）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 I2C 文档 的版本/章节/访问记录，以及 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D03-new-004）。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收」的每次判断都能回溯到原始证据。 围绕 D03-new-004 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D03-new-004）。
3. **事实与参数。** 本页涉及的事实字段包括 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输… 与 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D03-new-004）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D03-new-004。 在 D03-new-004 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840）编写…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「I2C 多路复用器通道切换 的规格、任务拆解、实现与验收证据（D03-new-004）」的原始目标重新拆分。 本页记录 D03-new-004 要求把「I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 对「I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收」的验收要把 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 多路复用器通道切换）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D03-new-004）。 本页记录 D03-new-004 要求把「I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 在「I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收」中最容易踩的坑是 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 I2C 文档 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D03-new-004）。 对于 D03-new-004，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-004）。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D03-new-004）。 本页记录 D03-new-004 要求把「I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 多路复用器通道切换） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D03-new-004）。 本页结论只适用于已核验的 ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D03-new-004）。 对于 D03-new-004，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-new-004）。

## 规格模板（D03-new-004）

```yaml
# R03 接口契约（记录 D03-new-004）：I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收
spec_id: R03-D03-004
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
  - id: AC-333
    given: "目标板、SDK 与手册版本已记录在 D03-new-004"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数"
  - id: AC-334
    given: "注入 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常…"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册…"]
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-004）

| 阶段 | 「I2C 多路复用器通道切换 接口契约规格：R03…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840），手册：ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册… | 记录 D03-new-004 |
| Plan | 先核对 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-004 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-004 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-004 |
| Verify | 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；人工复核 通道位图写错导致多个子通道同时选通… | 记录 D03-new-004 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地/上拉（D03-new-004） |
| 寄存器/地址/位域 | ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器（D03-new-004） |
| 时序约束 | 通道切换后等待 ≥100 µs 再发起传输，切换失败恢复主通道，同一时刻仅选通一个子通道（D03-new-004） |
| 手册依据与版本 | ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）；STM32G4 RM0440 I2C 章节（D03-new-004） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-004） |

## 风险与证据矩阵（D03-new-004）

| 检查维度 | 「I2C 多路复用器通道切换 接口契约规格：R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-004） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-004） |
| 风险样例 | 是否覆盖 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时 | 反例、日志或测试用例 | 记录 D03-new-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-004 |

## 常见误区（D03-new-004）

1. **误区（D03-new-004）：** 在「I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收」中把「为 I2C 多路复用器通道切换（ESP32-S3 / STM32G4 /…」当成口号，没有写成可执行验收标准（D03-new-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时…，留档输出与未覆盖边界。
2. **误区（D03-new-004）：** 处理「I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收」时忽略 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 的触发条件，只按顺利路径测试（D03-new-004）；**纠正：** 为 D03-new-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-004）：** 撰写「I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D03-new-004）；**纠正：** 回到 D03-new-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-new-004）：** 推进「I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-004）；**纠正：** 对 D03-new-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-004）：** 交付「I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-004）；**纠正：** 为 D03-new-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D03-new-004）

- [ ] 已写明「I2C 多路复用器通道切换 接口契约规格：R03 总线驱动规格与验收」的范围、禁止项与完成定义（D03-new-004）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D03-new-004）
- [ ] 已确认关键参数 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置… 与 ESP32-S3 / STM32G4 / nRF52840（I2C… 实际版本一致（D03-new-004）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-004）
- [ ] 已为 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 准备失败注入或反例检查（D03-new-004）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-004）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-004）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D03-new-004）

## 关联阅读（D03-new-004）

- R03 配套深化页：[r03-deepen-004-i2c-mux-contract-errorcontract.md](r03-deepen-004-i2c-mux-contract-errorcontract.md)
- 同模块关联：[r03-006-i2c-mux-acceptance.md](r03-006-i2c-mux-acceptance.md)（记录 D03-new-004）
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-new-004）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-new-004）

## 资料来源（D03-new-004）

以下来源用于「I2C 多路复用器通道切换 接口契约规格：R03…」口径核对（记录 D03-new-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-004）
