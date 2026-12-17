---
title: "规则文件与 hooks 模板：R03 总线场景实战"
description: "AGENTS.md、权限规则与 PreToolUse/PostToolUse 模板；围绕 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d18", "round/r03", "清单与模板库", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NXP UM10204 I2C-bus specification · https://www.nxp.com/docs/en/user-guide/UM10204.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 规则文件与 hooks 模板：R03 总线场景实战

围绕「规则文件与 hooks 模板：R03 总线场景实战」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「AGENTS.md、权限规则与 PreToolUse/PostToolUse 模板；围绕 I2C…」。 本页锚点：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…」为准（核验日期 2026-12-16，记录 D18-new-009）。

## 场景锚点与输入事实（D18-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） · 记录 D18-new-009 |
| 主题焦点 | AGENTS.md、权限规则与 PreToolUse/PostToolUse 模板；围绕 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据 · 记录 D18-new-009 |
| 关键参数/锚点 | SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL 脉冲后发…；记录 D18-new-009 · 记录 D18-new-009 |
| 寄存器/事实/环境 | ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与 I2C_CR1…；手册依据：ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节… · 记录 D18-new-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D18-new-009 |
| 验收指标 | 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；证据可追溯到需求编号与官方手册章节（D18-new-009） · 记录 D18-new-009 |
| 适用版本/核验日期 | ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移 0x3C…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D18-new-009 |

## 场景拆解与适用边界（D18-new-009）

以 rules 为检索标识的这篇 R03 页面聚焦「规则文件与 hooks 模板：R03 总线场景实战」。读者应先看对象 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复… 与验收命令 idf.py set-target esp32s3 && idf.py build，再按 AGENTS.md、权限规则与 PreToolUse/PostToolUse 模板；围绕 I2C… 组织上下文，把每一步输出与官方文档章节一起归档。

本页 rules 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及 AGENTS.md、权限规则与 PreToolUse/PostToolUse 模板；围绕 I2C… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 I2C 文档 核对并标注验证方式（记录 D18-new-009）。

记录 D18-new-009 的复核提示：把 ESP-IDF ESP32-S3 I2C 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 AGENTS.md、权限规则与 PreToolUse/PostToolUse 模板；围绕 I2C… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 rules。

## 关键结论（8 条）（D18-new-009）

1. **目标与边界。** 处理「规则文件与 hooks 模板：R03 总线场景实战」时先把「AGENTS.md、权限规则与 PreToolUse/PostToolUse 模板；围绕 I2C…」的完成定义写清：模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。 本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复），先对照 ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移… 确认前提，再决定采用哪条命令、模板或规格（记录 D18-new-009）。 本页记录 D18-new-009 要求把「规则文件与 hooks 模板：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 为「规则文件与 hooks 模板：R03 总线场景实战」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 I2C 文档 为主来源，ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与… 作为核对字段与反例来源。 长材料只保留与「AGENTS.md、权限规则与 PreToolUse/PostToolUse 模板；围绕 I2C…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词。 对于 D18-new-009，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D18-new-009）。
3. **事实与参数。** 本页涉及的事实字段包括 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100… 与 ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D18-new-009）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D18-new-009。 本页记录 D18-new-009 要求把「规则文件与 hooks 模板：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「AGENTS.md、权限规则与 PreToolUse/PostToolUse 模板；围绕 I2C…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D18-new-009）。 本页记录 D18-new-009 要求把「规则文件与 hooks 模板：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 对「规则文件与 hooks 模板：R03 总线场景实战」的验收要把 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 总线卡死检测与 9 脉冲恢复）。 复验时对照 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…；涉及硬件的页面必须补充上板/寄存器读回/示波器证据，或明确写“仅主机模型验证，未上板”，不得混淆验证层级（记录 D18-new-009）。 围绕 D18-new-009 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
6. **风险与反例。** 最常见失误是把 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放 当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D18-new-009）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「AGENTS.md、权限规则与 PreToolUse/PostToolUse 模板；围绕 I2C…」补一条回归用例。 本页记录 D18-new-009 要求把「规则文件与 hooks 模板：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「AGENTS.md、权限规则与 PreToolUse/PostToolUse 模板；围绕 I2C…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。 数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D18-new-009）。 在 D18-new-009 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实。
8. **复盘与迁移。** 复盘「AGENTS.md、权限规则与 PreToolUse/PostToolUse 模板；围绕 I2C…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 本页结论只适用于已核验的 ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D18-new-009）。 对于 D18-new-009，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D18-new-009）。

## 模板与检查清单（D18-new-009）

```markdown
# R03 清单模板（记录 D18-new-009）
- [ ] 范围与禁止项已写清：AGENTS.md、权限规则与 PreToolUse/PostToolUse 模板；围绕 I2C 总线卡死检测与 9…
- [ ] 对象版本已记录：ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复）
- [ ] 引脚/寄存器/时序已对照来源：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个…
- [ ] 主验证命令可运行：`idf.py set-target esp32s3 && idf.py build`
- [ ] 失败注入覆盖：推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放
- [ ] 证据归档：命令输出 + diff + 日志/波形 + 来源日期
- [ ] 权限最小化与数据脱敏已确认
- [ ] 验收结论：通过 / 需复核 / 驳回（附负责人与日期）
```

| 模板字段 | 必填/可选 | 填写口径 | 证据位置（D18-new-009） |
| --- | --- | --- | --- |
| 目标与边界 | 必填 | 单一目标+禁止项 | 任务卡（D18-new-009） |
| 环境与版本 | 必填 | OS/工具/芯片/手册版本 | 页内事实表 |
| 验收命令 | 必填 | 可复跑且附退出码 | 命令日志 |
| 风险与回滚 | 必填 | 失败注入+回滚提交 | 记录 D18-new-009 |

## 判定矩阵（D18-new-009）

| 检查维度 | 「规则文件与 hooks 模板：R03 总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D18-new-009） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D18-new-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D18-new-009） |
| 风险样例 | 是否覆盖 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… | 反例、日志或测试用例 | 记录 D18-new-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D18-new-009 |

## 反例与纠偏（D18-new-009）

1. **误区（D18-new-009）：** 在「规则文件与 hooks 模板：R03 总线场景实战」中把「AGENTS.md、权限规则与 PreToolUse/PostToolUse…」当成口号，没有写成可执行验收标准（D18-new-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…，留档输出与未覆盖边界。
2. **误区（D18-new-009）：** 处理「规则文件与 hooks 模板：R03 总线场景实战」时忽略 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 的触发条件，只按顺利路径测试（D18-new-009）；**纠正：** 为 D18-new-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D18-new-009）：** 撰写「规则文件与 hooks 模板：R03 总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D18-new-009）；**纠正：** 回到 D18-new-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D18-new-009）：** 推进「规则文件与 hooks 模板：R03 总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D18-new-009）；**纠正：** 对 D18-new-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D18-new-009）：** 交付「规则文件与 hooks 模板：R03 总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D18-new-009）；**纠正：** 为 D18-new-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D18-new-009）

- [ ] 已写明「规则文件与 hooks 模板：R03 总线场景实战」的范围、禁止项与完成定义（D18-new-009）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D18-new-009）
- [ ] 已确认关键参数 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D18-new-009）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D18-new-009）
- [ ] 已为 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 准备失败注入或反例检查（D18-new-009）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D18-new-009）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D18-new-009）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D18-new-009）

## 相关页面（D18-new-009）

- R03 配套深化页：[r03-deepen-009-rules-version.md](r03-deepen-009-rules-version.md)
- 同模块关联：[r03-008-bus.md](r03-008-bus.md)
- 跨模块阅读 D01：[r03-001-tool-01-selection.md](../d01-overview-tools/r03-001-tool-01-selection.md)（记录 D18-new-009）
- 专栏入口：[index.mdx](../index.mdx)（记录 D18-new-009）

## 来源与核验日期（D18-new-009）

以下来源用于「规则文件与 hooks 模板：R03 总线场景实战」口径核对（记录 D18-new-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-009）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-009）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-009）
- NXP UM10204 I2C-bus specification：[https://www.nxp.com/docs/en/user-guide/UM10204.pdf](https://www.nxp.com/docs/en/user-guide/UM10204.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-009）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-009）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-new-009）
