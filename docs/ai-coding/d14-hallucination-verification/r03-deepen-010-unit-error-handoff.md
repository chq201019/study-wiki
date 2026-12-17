---
title: "深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库归档"
description: "交接与知识库归档：围绕「单位、量纲与数值错误检查：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r03", "幻觉与事实核验", "深化"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R03
base_page: "d14-hallucination-verification/r03-010-unit-error.md"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 reg_base.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/reg_base.h · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库归档

围绕「深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库归档」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「交接与知识库归档：围绕「单位、量纲与数值错误检查：R03 总线场景实战」补充失败证据、对比维度…」。 本页锚点：主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数…」为准（核验日期 2026-12-16，记录 D14-deepen-010）。

## 事实锚点（D14-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） · 记录 D14-deepen-010 |
| 主题焦点 | 交接与知识库归档：围绕「单位、量纲与数值错误检查：R03 总线场景实战」补充失败证据、对比维度、团队清单与可复现记录 · 记录 D14-deepen-010 |
| 关键参数/锚点 | 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输，切换失败恢复主通道，同一时刻仅选通一个子通道；记录 D14-deepen-010 · 记录 D14-deepen-010 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据：ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas… · 记录 D14-deepen-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D14-deepen-010 |
| 验收指标 | 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节（D14-deepen-010） · 记录 D14-deepen-010 |
| 适用版本/核验日期 | ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D14-deepen-010 |

## 场景拆解与适用边界（D14-deepen-010）

本页标识 unit-error-handoff（记录 D14-deepen-010）对应的工程场景是：深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库归档。它的价值不在于堆叠术语，而在于把 交接与知识库归档：围绕「单位、量纲与数值错误检查：R03 总线场景实战」补充失败证据、对比维度… 拆成可执行的输入、动作、证据与回滚，并明确 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） 上的适用版本与边界。

团队复用时，把 unit-error-handoff 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D14-deepen-010），避免同类问题在 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） 上重复出现。

场景补充（unit-error-handoff）：对象为 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换），当前核验的版本与日期是 ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D14-deepen-010） 记录，超过上限先缩小任务或压缩上下文（记录 D14-deepen-010）。

## 实践要点速览（D14-deepen-010）

1. **目标与边界。** 围绕「深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库归档」，本页把「交接与知识库归档：围绕「单位、量纲与数值错误检查：R03 总线场景实战」补充失败证据、对比维度…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 I2C 多路复用器通道切换 的规格、任务拆解、实现与验收证据（D14-deepen-010），不顺手改写无关模块。 本页的适用对象为 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换），先对照 ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对… 确认前提，再决定采用哪条命令、模板或规格（记录 D14-deepen-010）。 在 D14-deepen-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D14-deepen-010）。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 I2C 文档 的版本/章节/访问记录，以及 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D14-deepen-010）。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「交接与知识库归档：围绕「单位、量纲与数值错误检查：R03 总线场景实战」补充失败证据、对比维度…」直接相关的片段。 围绕 D14-deepen-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D14-deepen-010）。
3. **事实与参数。** 本页涉及的事实字段包括 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输… 与 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D14-deepen-010）。 涉及 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） 的运行环境与版本前提（ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D14-deepen-010）。 本页记录 D14-deepen-010 要求把「深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库归档」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 落地「深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库归档」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库归档」的结果。 对于 D14-deepen-010，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D14-deepen-010）。
5. **验证与证据。** 验收证据必须覆盖 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节…：依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D14-deepen-010）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / nRF52840 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D14-deepen-010）。 本页记录 D14-deepen-010 要求把「深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库归档」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 在「深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库归档」中最容易踩的坑是 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：未经核验就采信模型生成的命令、寄存器或参数；纠正方式是回到 ESP-IDF ESP32-S3 I2C 文档 对照版本，再运行 `idf.py set-target esp32s3 && idf.py build` 或人工复核（记录 D14-deepen-010）。 对于 D14-deepen-010，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D14-deepen-010）。
7. **权限、合规与成本。** 执行「交接与知识库归档：围绕「单位、量纲与数值错误检查：R03 总线场景实战」补充失败证据、对比维度…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D14-deepen-010）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 在 D14-deepen-010 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D14-deepen-010）。
8. **复盘与迁移。** 交付后在记录中写清「深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库归档」的适用边界、交接与知识库归档：围绕「单位、量纲与数值错误检查：R03 总线场景实战」补充失败证据、对比维度… 的遗留项与下次复查日期，并把有效做法回写到团队模板与检查清单。 跨工具或跨版本迁移前，把「交接与知识库归档：围绕「单位、量纲与数值错误检查：R03 总线场景实战」补充失败证据、对比维度…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 围绕 D14-deepen-010 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D14-deepen-010）。

## 事实核验记录与验证阶梯（D14-deepen-010）

```yaml
# R03 事实核验记录（记录 D14-deepen-010）
claim: "交接与知识库归档：围绕「单位、量纲与数值错误检查：R03 总线场景实战」补充失败证据、对比维度…"
sources:
  - name: "ESP-IDF ESP32-S3 I2C 文档"
    verified_at: "2026-12-16"
    version_section: "ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas…"
checks:
  - level: L1_compile
    action: "本地编译/静态检查"
    evidence: "退出码与告警摘要"
  - level: L2_test
    command: "idf.py set-target esp32s3 && idf.py build"
    expected: "依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数…"
  - level: L3_host_model
    action: "主机模型/协议模拟验证"
    note: "未上板不得写成上板通过"
  - level: L4_board
    action: "目标板波形/寄存器读回"
    note: "高风险寄存器与电气项必须人工签字"
human_review: "待上板/待手册核对项单独列出"
```

| 核验阶梯 | 适用事实 | 证据 | 结论（D14-deepen-010） |
| --- | --- | --- | --- |
| L1 编译 | API/类型/签名 | 编译器退出码 | 记录 D14-deepen-010 |
| L2 测试 | 行为与边界 | 测试计数与日志 | 通过/驳回 |
| L3 主机模型 | 协议/状态机 | 可复现实验记录 | 不等于上板 |
| L4 上板 | 时序/电气/寄存器 | 波形与读回 | 需人工签字 |

## 核验对照表（D14-deepen-010）

| 检查维度 | 「深化：单位、量纲与数值错误检查：R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D14-deepen-010） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D14-deepen-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D14-deepen-010） |
| 风险样例 | 是否覆盖 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时 | 反例、日志或测试用例 | 记录 D14-deepen-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D14-deepen-010 |

## 典型失败与纠正（D14-deepen-010）

1. **误区（D14-deepen-010）：** 在「深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库…」中把「交接与知识库归档：围绕「单位、量纲与数值错误检查：R03…」当成口号，没有写成可执行验收标准（D14-deepen-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时…，留档输出与未覆盖边界。
2. **误区（D14-deepen-010）：** 处理「深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库…」时忽略 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 的触发条件，只按顺利路径测试（D14-deepen-010）；**纠正：** 为 D14-deepen-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D14-deepen-010）：** 撰写「深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D14-deepen-010）；**纠正：** 回到 D14-deepen-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D14-deepen-010）：** 推进「深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库…」时放任范围扩张、密钥进入上下文或无关文件被改写（D14-deepen-010）；**纠正：** 对 D14-deepen-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D14-deepen-010）：** 交付「深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D14-deepen-010）；**纠正：** 为 D14-deepen-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前检查清单（D14-deepen-010）

- [ ] 已写明「深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知识库归档」的范围、禁止项与完成定义（D14-deepen-010）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D14-deepen-010）
- [ ] 已确认关键参数 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置… 与 ESP32-S3 / STM32G4 / nRF52840（I2C… 实际版本一致（D14-deepen-010）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D14-deepen-010）
- [ ] 已为 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 准备失败注入或反例检查（D14-deepen-010）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D14-deepen-010）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D14-deepen-010）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D14-deepen-010）

## 延伸与互链（D14-deepen-010）

- R03 基础页：[r03-010-unit-error.md](r03-010-unit-error.md)
- 同模块关联：[r03-deepen-008-datasheet-fact-security.md](r03-deepen-008-datasheet-fact-security.md)
- 跨模块阅读 D17：[r03-001-i2c-address-rw.md](../d17-case-studies/r03-001-i2c-address-rw.md)（记录 D14-deepen-010）
- 专栏入口：[index.mdx](../index.mdx)（记录 D14-deepen-010）

## 参考来源（D14-deepen-010）

以下来源用于「深化：单位、量纲与数值错误检查：R03 总线场景实战——交接与知…」口径核对（记录 D14-deepen-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-010）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-010）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-010）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-010）
- ESP-IDF v5.5 ESP32-S3 reg_base.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/reg_base.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/reg_base.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-deepen-010）
