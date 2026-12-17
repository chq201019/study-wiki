---
title: "深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token 预算测算复盘"
description: "token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正；围绕「多轮上下文压缩：I2C 总线驱动 R03 实战」给出对比表、模板与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r03", "上下文与提示工程", "深化", "I2C 总线驱动"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R03
base_page: "d02-context-prompting/r03-046-multiturn-compact-i2c.md"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token 预算测算复盘

本页解决「深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token 预算测算复盘」中的具体环节——「token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正；围绕「多轮上下文压缩…」，所有建议都落到命令、表格、代码块或检查项上。 本页锚点：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…」为准（核验日期 2026-12-16，记录 D02-deepen-046）。

## 对象、参数与验收锚点（D02-deepen-046）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） · 记录 D02-deepen-046 |
| 主题焦点 | token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正；围绕「多轮上下文压缩：I2C 总线驱动 R03 实战」给出对比表、模板与验收证据 · 记录 D02-deepen-046 |
| 关键参数/锚点 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL…；记录… · 记录 D02-deepen-046 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR…；手册依据：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5… · 记录 D02-deepen-046 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-046 |
| 验收指标 | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度…；证据可追溯到需求编号与官方手册章节（D02-deepen-046） · 记录 D02-deepen-046 |
| 适用版本/核验日期 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-deepen-046 |

## 场景拆解与适用边界（D02-deepen-046）

multiturn-compact-i2c-budget 页面（D02-deepen-046）回答的核心问题是：如何把「深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token 预算测算复盘」变成可验收的工程动作。答案包括固定对象 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动）、准备 ESP-IDF ESP32-S3 I2C 文档 章节、记录命令与 diff，以及把 token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正；围绕「多轮上下文压缩… 纳入清单。

本页 multiturn-compact-i2c-budget 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及 token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正；围绕「多轮上下文压缩… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 I2C 文档 核对并标注验证方式（记录 D02-deepen-046）。

记录 D02-deepen-046 的复核提示：把 ESP-IDF ESP32-S3 I2C 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正；围绕「多轮上下文压缩… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 multiturn-compact-i2c-budget。

## 方法要点（8 条）（D02-deepen-046）

1. **目标与边界。** 处理「深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token 预算测算复盘」时先把「token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正…」的完成定义写清：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度……；范围之外的优化另开任务并保留基线。 对象是 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动），所有结论都要落到 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D02-deepen-046）。 本页记录 D02-deepen-046 要求把「深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token 预算测算复盘」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
2. **输入与上下文。** 输入先准备 ESP-IDF ESP32-S3 I2C 文档 的版本/章节/访问记录，以及 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2… 的最小事实集；资料缺失时先补来源，不让模型凭记忆填空（记录 D02-deepen-046）。 长材料只保留与「token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正…」直接相关的窗口，其他内容做成可检索索引；未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 不进入主提示词（记录 D02-deepen-046）。 围绕 D02-deepen-046 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-046）。
3. **事实与参数。** 关键事实以 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 为准，核对时同时写明单位与位宽（ms/µs、kHz/MHz、µA/mA、十六进制位域），避免数值正确但量纲错误（记录 D02-deepen-046）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D02-deepen-046。 围绕 D02-deepen-046 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-046）。
4. **执行与步骤。** 落地「深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token 预算测算复盘」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「I2C 传感器读写驱动 的规格、任务拆解、实现与验收证据（D02-deepen-046）」的原始目标重新拆分。 围绕 D02-deepen-046 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移（记录 D02-deepen-046）。
5. **验证与证据。** 验收证据必须覆盖 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度……：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度/丢包=0；口头“应该可以”不算通过，命令输出、测试计数、寄存器读回或波形才是证据（记录 D02-deepen-046）。 若无法自动验证，写明人工检查步骤、检查人、日期与结论，并将该项保留在「深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token 预算测算复盘」的遗留清单中跟踪到关闭；证据存放位置统一。 本页记录 D02-deepen-046 要求把「深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token 预算测算复盘」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 风险侧重点检查 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D02-deepen-046）。 反例：把 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 留到交付后再说；纠正方式是在任务卡与检查清单中前置该项，并指定证据位置与负责人（记录 D02-deepen-046）。 在 D02-deepen-046 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-046）。
7. **权限、合规与成本。** 执行「token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行（记录 D02-deepen-046）。 成本口径同步记录：评审工时、回归测试时间与代理上下文 token 预算（D02-deepen-046）；若调用量或工时超出预算，先压缩上下文、换更小模型或缩小任务，而不是无上限重试。 本页记录 D02-deepen-046 要求把「深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token 预算测算复盘」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
8. **复盘与迁移。** 复盘「token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进（记录 D02-deepen-046）。 换芯片、模型或工具版本时，先重跑 `idf.py set-target esp32s3 && idf.py build` 与关键样例，对比 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期… 是否退化，再决定是否迁移并更新来源日期（记录 D02-deepen-046）。 在 D02-deepen-046 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-046）。

## 任务书五件套模板（D02-deepen-046）

```markdown
# R03 任务书模板：深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token 预算测算复盘（记录 D02-deepen-046）
## 1. 目标（唯一可验收目标）
- 焦点：token 预算测算复盘：记录每轮输入输出 token、工具返回占比与预算超限纠正；围绕「多轮上下文压缩：I2C 总线驱动 R03…
- 对象：ESP32-S3 / STM32G4 / RP2040 / I2C 传感器读写驱动；只允许修改驱动与测试目录
## 2. 环境与事实源
- 引脚与复用：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO 编号
- 寄存器/外设：ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准…
- 官方来源：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000…（2026-12-16 核对）
## 3. 约束与边界
- 时序：100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL 脉冲
- 禁止编造寄存器/API；禁止在 ISR 阻塞；禁止跳过测试；禁止输出密钥
## 4. 验收标准
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码
- 证据：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度/丢包=0
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

## 反例对照与上下文预算（D02-deepen-046）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把 深化：多轮上下文压缩：I2C 总线驱动 R03… 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-deepen-046 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：ESP32-S3 I2C 控制器（基址 0x60013000… | D02-deepen-046 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：抓包 START/ADDR/REG/DATA/STOP 完整帧，注入… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-deepen-046 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 337 token |
| 任务书 | 五件套 + 验收命令 | 337 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 801 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 579 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

## 风险与证据矩阵（D02-deepen-046）

| 检查维度 | 「深化：多轮上下文压缩：I2C 总线驱动 R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-deepen-046） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-deepen-046） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-deepen-046） |
| 风险样例 | 是否覆盖 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 | 反例、日志或测试用例 | 记录 D02-deepen-046 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-deepen-046 |

## 常见误区（D02-deepen-046）

1. **误区（D02-deepen-046）：** 在「深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token…」中把「token 预算测算复盘：记录每轮输入输出 token…」当成口号，没有写成可执行验收标准（D02-deepen-046）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK…，留档输出与未覆盖边界。
2. **误区（D02-deepen-046）：** 处理「深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token…」时忽略 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 的触发条件，只按顺利路径测试（D02-deepen-046）；**纠正：** 为 D02-deepen-046 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-deepen-046）：** 撰写「深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D02-deepen-046）；**纠正：** 回到 D02-deepen-046 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-deepen-046）：** 推进「深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token…」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-deepen-046）；**纠正：** 对 D02-deepen-046 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-deepen-046）：** 交付「深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-deepen-046）；**纠正：** 为 D02-deepen-046 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D02-deepen-046）

- [ ] 已写明「深化：多轮上下文压缩：I2C 总线驱动 R03 实战——token 预算测算复盘」的范围、禁止项与完成定义（D02-deepen-046）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D02-deepen-046）
- [ ] 已确认关键参数 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D02-deepen-046）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-deepen-046）
- [ ] 已为 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 准备失败注入或反例检查（D02-deepen-046）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-deepen-046）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-deepen-046）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D02-deepen-046）

## 关联阅读（D02-deepen-046）

- R03 基础页：[r03-046-multiturn-compact-i2c.md](r03-046-multiturn-compact-i2c.md)
- 同模块关联：[r03-deepen-055-long-doc-ref-generic-ab.md](r03-deepen-055-long-doc-ref-generic-ab.md)（记录 D02-deepen-046）
- 跨模块阅读 D05：[r03-001-min-repro.md](../d05-ai-debugging/r03-001-min-repro.md)（记录 D02-deepen-046）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-deepen-046）

## 资料来源（D02-deepen-046）

以下来源用于「深化：多轮上下文压缩：I2C 总线驱动 R03…」口径核对（记录 D02-deepen-046），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-046）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-046）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-046）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-046）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-046）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-046）
