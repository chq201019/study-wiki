---
title: "深化：I2C 多路复用器通道切换 PRD 与 ADR 规格包——时序预算与边界核对"
description: "时序预算与边界核对：围绕「I2C 多路复用器通道切换 PRD 与 ADR 规格包：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r03-005-i2c-mux-prd-adr.md"
manual_ref: "ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）；STM32G4 RM0440 I2C 章节"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# I2C 多路复用器通道切换 PRD 与 ADR 规格包——时序预算与边界核对

本页解决「深化：I2C 多路复用器通道切换 PRD 与 ADR 规格包——时序预算与边界核对」中的具体环节——「时序预算与边界核对：围绕「I2C 多路复用器通道切换 PRD 与 ADR 规格包：…」，所有建议都落到命令、表格、代码块或检查项上。本页锚点：主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数…」为准（核验日期 2026-12-16，记录 D03-deepen-005）。

## 本页锚点与事实参数（D03-deepen-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） · 记录 D03-deepen-005 |
| 主题焦点 | 时序预算与边界核对：围绕「I2C 多路复用器通道切换 PRD 与 ADR 规格包：总线驱动规格与验收」补规格变更、验收证据、追踪矩阵与反例 · 记录 D03-deepen-005 |
| 关键参数/锚点 | 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输，切换失败恢复主通道，同一时刻仅选通一个子通道；记录 D03-deepen-005 · 记录 D03-deepen-005 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据：ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas… · 记录 D03-deepen-005 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-005 |
| 验收指标 | 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；证据可追溯到需求编号与官方手册章节（D03-deepen-005） · 记录 D03-deepen-005 |
| 适用版本/核验日期 | ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-005 |

## 场景拆解与适用边界（D03-deepen-005）

i2c-mux-prd-adr-timingbudget 页面（D03-deepen-005）回答的核心问题是：如何把「深化：I2C 多路复用器通道切换 PRD 与 ADR 规格包——时序预算与边界核对」变成可验收的工程动作。答案包括固定对象 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换）、准备 ESP-IDF ESP32-S3 I2C 文档章节、记录命令与 diff，以及把时序预算与边界核对：围绕「I2C 多路复用器通道切换 PRD 与 ADR 规格包：… 纳入清单。

团队复用时，把 i2c-mux-prd-adr-timingbudget 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时、规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-005），避免同类问题在 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） 上重复出现。

场景补充（i2c-mux-prd-adr-timingbudget）：对象为 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换），当前核验的版本与日期是 ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-005） 记录，超过上限先缩小任务或压缩上下文（记录 D03-deepen-005）。

## 核心要点（D03-deepen-005）

1. **目标与边界。** 「深化：I2C 多路复用器通道切换 PRD 与 ADR 规格包——时序预算与边界核对」的目标不是堆叠术语，而是把「时序预算与边界核对：围绕「I2C 多路复用器通道切换 PRD 与 ADR 规格包：…」变成可复跑的动作、参数与证据，默认只改允许目录。在 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） 上执行前先固定版本与基线：主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D03-deepen-005）。在 D03-deepen-005 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-005）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 I2C 文档与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D03-deepen-005）。长材料只保留与「时序预算与边界核对：围绕「I2C 多路复用器通道切换 PRD 与 ADR 规格包：…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据不进入主提示词。本页记录 D03-deepen-005 要求把「深化：I2C 多路复用器通道切换 PRD 与 ADR 规格包——时序预算与边界核对」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
3. **事实与参数。** 参数侧先记录主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地…；通道切换后等待 ≥100 µs 再发起传输…；涉及寄存器或配置字段时按 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器；手册依据… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D03-deepen-005）。涉及 ESP32-S3 / STM32G4 / nRF52840（I2C 多路复用器通道切换） 的运行环境与版本前提（ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对…）要在页内显式写出；与旧文章冲突时以当前官方文档和实测结果为准（记录 D03-deepen-005）。对于 D03-deepen-005，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-deepen-005）。
4. **执行与步骤。** 落地「深化：I2C 多路复用器通道切换 PRD 与 ADR 规格包——时序预算与边界核对」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。改动范围与禁止项在任务开始前写明；配置、命令、diff 与输出摘要一起留档，保证另一位工程师在干净环境可复现「深化：I2C 多路复用器通道切换 PRD 与 ADR 规格包——时序预算与边界核对」的结果。在 D03-deepen-005 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-005）。
5. **验证与证据。** 对「深化：I2C 多路复用器通道切换 PRD 与 ADR 规格包——时序预算与边界核对」的验收要把依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 多路复用器通道切换）。若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：I2C 多路复用器通道切换 PRD 与 ADR 规格包——时序预算与边界核对」的遗留清单中跟踪到关闭；证据存放位置统一。对于 D03-deepen-005，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D03-deepen-005）。
6. **风险与反例。** 风险侧重点检查通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时与规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D03-deepen-005）。反例：把规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D03-deepen-005）。在 D03-deepen-005 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-005）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「时序预算与边界核对：围绕「I2C 多路复用器通道切换 PRD 与 ADR 规格包：…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D03-deepen-005）。在 D03-deepen-005 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-005）。
8. **复盘与迁移。** 复盘「时序预算与边界核对：围绕「I2C 多路复用器通道切换 PRD 与 ADR 规格包：…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。本页结论只适用于已核验的 ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D03-deepen-005）。在 D03-deepen-005 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D03-deepen-005）。

## 规格模板（D03-deepen-005）

```markdown
# PRD + ADR 规格包（记录 D03-deepen-005）
## 背景与目标
- 目标：I2C 多路复用器通道切换 在 ESP32-S3 / STM32G4 / nRF52840 上可重复验证
- 非目标：不修改与「时序预算与边界核对：围绕「I2C 多路复用器通道切换 PRD…」无关的模块
## 需求字段
- 引脚：主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2…
- 寄存器：ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图…
- 手册依据：ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas…
- 时序：通道切换后等待 ≥100 µs 再发起传输，切换失败恢复主通道，同一时刻仅选通一个子通道
## ADR-001：方案选择（D03-deepen-005）
- 状态：时序预算与边界核对
- 决策：厂商 SDK + 最小寄存器核对，主验收命令 `idf.py set-target esp32s3 && idf.py build`
- 替代方案：纯轮询 / 阻塞延时 / 未经验证的第三方库
- 后果：需补上板测试；若 通道位图写错导致多个子通道同时选通、上拉不足导致高电平异… 出现则回滚到基线提交
## 验收与证据
- 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数
- 寄存器地址/位域逐条附手册章节与版本，未核验项标注待上板/待手册核对
```

## Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-005）

| 阶段 | 「深化：I2C 多路复用器通道切换 PRD 与 ADR…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：I2C 多路复用器通道切换（ESP32-S3 / STM32G4 / nRF52840），手册：ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册… | 记录 D03-deepen-005 |
| Plan | 先核对 ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-005 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-005 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-005 |
| Verify | 依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时，记录切换次数与失败恢复次数；人工复核通道位图写错导致多个子通道同时选通… | 记录 D03-deepen-005 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | 主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置 A0–A2 接地/上拉（D03-deepen-005） |
| 寄存器/地址/位域 | ESP32-S3 I2C 控制器 + 外部 TCA9548A 控制寄存器（写 0x70 选择通道位图）；STM32G4 I2C_CR2 从机地址位域；nRF52840 TWIM 地址寄存器（D03-deepen-005） |
| 时序约束 | 通道切换后等待 ≥100 µs 再发起传输，切换失败恢复主通道，同一时刻仅选通一个子通道（D03-deepen-005） |
| 手册依据与版本 | ESP32-S3 TRM I2C 控制器章节与 ESP-IDF v5.5 i2c_reg.h；TCA9548A 数据手册（Texas Instruments，2026-12-16 核对）；STM32G4 RM0440 I2C 章节（D03-deepen-005） |
| 上板验证状态 | 主机模型/静态核对不等于上板；上板波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-005） |

## 对照表与判定矩阵（D03-deepen-005）

| 检查维度 | 「深化：I2C 多路复用器通道切换 PRD 与 ADR…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-005） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-005） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-005） |
| 风险样例 | 是否覆盖通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常、切换后未延时 | 反例、日志或测试用例 | 记录 D03-deepen-005 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-005 |

## 常见误区与纠正（D03-deepen-005）

1. **误区（D03-deepen-005）：** 在「深化：I2C 多路复用器通道切换 PRD 与 ADR…」中把「时序预算与边界核对：围绕「I2C 多路复用器通道切换 PRD 与 ADR 规格包…」当成口号，没有写成可执行验收标准（D03-deepen-005）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过依次切换 8 个通道读写唯一 ID，验证通道互斥、错误通道回退与超时…，留档输出与未覆盖边界。
2. **误区（D03-deepen-005）：** 处理「深化：I2C 多路复用器通道切换 PRD 与 ADR…」时忽略通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 的触发条件，只按顺利路径测试（D03-deepen-005）；**纠正：** 为 D03-deepen-005 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-005）：** 撰写「深化：I2C 多路复用器通道切换 PRD 与 ADR…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D03-deepen-005）；**纠正：** 回到 D03-deepen-005 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D03-deepen-005）：** 推进「深化：I2C 多路复用器通道切换 PRD 与 ADR…」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-005）；**纠正：** 对 D03-deepen-005 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-005）：** 交付「深化：I2C 多路复用器通道切换 PRD 与 ADR…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-005）；**纠正：** 为 D03-deepen-005 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D03-deepen-005）

- [ ] 已写明「深化：I2C 多路复用器通道切换 PRD 与 ADR…」的范围、禁止项与完成定义（D03-deepen-005）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档的版本/章节并记录核验日期 2026-12-16（D03-deepen-005）
- [ ] 已确认关键参数主总线 SCL/SDA 上拉 4.7 kΩ，TCA9548A 复位引脚与地址配置… 与 ESP32-S3 / STM32G4 / nRF52840（I2C… 实际版本一致（D03-deepen-005）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-005）
- [ ] 已为通道位图写错导致多个子通道同时选通、上拉不足导致高电平异常… 准备失败注入或反例检查（D03-deepen-005）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-005）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-005）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-005）

## 延伸阅读（D03-deepen-005）

- 基础页：[r03-005-i2c-mux-prd-adr.md](r03-005-i2c-mux-prd-adr.md)
- 同模块关联：[r03-deepen-013-spi-display-contract-timingbudget.md](r03-deepen-013-spi-display-contract-timingbudget.md)
- 跨模块阅读 D06：[r03-001-unit-gen.md](../d06-ai-testing/r03-001-unit-gen.md)（记录 D03-deepen-005）
- 专栏入口：[index.mdx](../index.mdx)（记录 D03-deepen-005）

## 资料来源与核验（D03-deepen-005）

以下来源用于「深化：I2C 多路复用器通道切换 PRD 与 ADR…」口径核对（记录 D03-deepen-005），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-005）

---

**上一篇**：[I2C 多路复用器通道切换接口契约规格——错误码与超时契约细化](./r03-deepen-004-i2c-mux-contract-errorcontract.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[I2C 多路复用器通道切换验收标准与任务拆解——规格评审清单与反例](./r03-deepen-006-i2c-mux-acceptance-review.md)
