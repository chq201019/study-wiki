---
title: "深化：提示注入隔离：嵌入式固件仓库 R03 实战——few-shot 示例库整理"
description: "few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍；围绕「提示注入隔离：嵌入式固件仓库 R03 实战」给出对比表、模板与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d02", "round/r03", "上下文与提示工程", "深化", "嵌入式固件仓库"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R03
base_page: "d02-context-prompting/r03-035-injection-isolation-generic.md"
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF v5.5 ESP32-S3 gpio_reg.h · https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NXP UM10204 I2C-bus specification · https://www.nxp.com/docs/en/user-guide/UM10204.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：提示注入隔离：嵌入式固件仓库 R03 实战——few-shot 示例库整理

面对「深化：提示注入隔离：嵌入式固件仓库 R03 实战——few-shot 示例库整理」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍；围绕「提示注入隔离…」展开。 本页锚点：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…」为准（核验日期 2026-12-16，记录 D02-deepen-035）。

## 本页锚点与事实参数（D02-deepen-035）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） · 记录 D02-deepen-035 |
| 主题焦点 | few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍；围绕「提示注入隔离：嵌入式固件仓库 R03 实战」给出对比表、模板与验收证据 · 记录 D02-deepen-035 |
| 关键参数/锚点 | SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL 脉冲后发…；记录 D02-deepen-035 · 记录 D02-deepen-035 |
| 寄存器/事实/环境 | ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与 I2C_CR1…；手册依据：ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节… · 记录 D02-deepen-035 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D02-deepen-035 |
| 验收指标 | 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；证据可追溯到需求编号与官方手册章节（D02-deepen-035） · 记录 D02-deepen-035 |
| 适用版本/核验日期 | ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移 0x3C…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D02-deepen-035 |

## 场景拆解与适用边界（D02-deepen-035）

在标识 injection-isolation-generic-fewshot 的 R03 记录中，我们围绕「深化：提示注入隔离：嵌入式固件仓库 R03 实战——few-shot 示例库整理」给出一条可复跑路径：先固定 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复… 的版本，再把 few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍；围绕「提示注入隔离… 拆成最小步骤，最后用证据表判断通过还是驳回。

若要把本页 injection-isolation-generic-fewshot 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 的检查仍然有效，再更新来源日期与适用版本（记录 D02-deepen-035）。

对 injection-isolation-generic-fewshot 的后续维护：关注 ESP-IDF ESP32-S3 I2C 文档 的版本更新与条款变化，定期检查 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D02-deepen-035）。

## 核心要点（D02-deepen-035）

1. **目标与边界。** 围绕「深化：提示注入隔离：嵌入式固件仓库 R03 实战——few-shot 示例库整理」，本页把「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍…」落成可检查的输入、动作、产物与验收四段闭环，范围限定在 I2C 总线卡死检测与 9 脉冲恢复 的规格、任务拆解、实现与验收证据（D02-deepen-035），不顺手改写无关模块。 对象是 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复），所有结论都要落到 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100… 与一条可执行的验收命令上，而不是停留在概念解释（记录 D02-deepen-035）。 对于 D02-deepen-035，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-deepen-035）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 I2C 文档 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D02-deepen-035）。 把 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 排除在主上下文之外，用文件路径和行号按需引用，保证「深化：提示注入隔离：嵌入式固件仓库 R03 实战——few-shot 示例库整理」的每次判断都能回溯到原始证据。 在 D02-deepen-035 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-035）。
3. **事实与参数。** 参数侧先记录 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100…；涉及寄存器或配置字段时按 ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D02-deepen-035）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D02-deepen-035。 在 D02-deepen-035 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-035）。
4. **执行与步骤。** 落地「深化：提示注入隔离：嵌入式固件仓库 R03 实战——few-shot 示例库整理」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 每个小步只改一个变量，提交信息写清目的、范围与验证命令；若连续多轮未收敛，停止叠加补丁，回到最小复现与「I2C 总线卡死检测与 9 脉冲恢复 的规格、任务拆解、实现与验收证据（D02-deepen-035）」的原始目标重新拆分。 在 D02-deepen-035 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-035）。
5. **验证与证据。** 对「深化：提示注入隔离：嵌入式固件仓库 R03 实战——few-shot 示例库整理」的验收要把 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环 转成可执行断言或观测步骤，预期结果、实测值、差异与结论写入 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 总线卡死检测与 9 脉冲恢复）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D02-deepen-035）。 本页记录 D02-deepen-035 要求把「深化：提示注入隔离：嵌入式固件仓库 R03 实战——few-shot 示例库整理」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 风险侧重点检查 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性（记录 D02-deepen-035）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍…」补一条回归用例（记录 D02-deepen-035）。 对于 D02-deepen-035，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D02-deepen-035）。
7. **权限、合规与成本。** 执行「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍…」时先确认工具权限档位、沙箱与可写范围；不确定的命令先只读/干跑，再决定是否放行（记录 D02-deepen-035）。 把权限、脱敏与预算检查写入任务书和 hooks 门禁，任何一项未记录时不得进入自动执行阶段（记录 D02-deepen-035）。 围绕 D02-deepen-035 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 总线卡死检测与 9 脉冲恢复） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D02-deepen-035）。 本页结论只适用于已核验的 ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D02-deepen-035）。 在 D02-deepen-035 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D02-deepen-035）。

## 任务书五件套模板（D02-deepen-035）

```markdown
# R03 任务书模板：深化：提示注入隔离：嵌入式固件仓库 R03 实战——few-shot 示例库整理（记录 D02-deepen-035）
## 1. 目标（唯一可验收目标）
- 焦点：few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取舍；围绕「提示注入隔离：嵌入式固件仓库 R03…
- 对象：ESP32-S3 / STM32G4 / RP2040 / I2C 总线卡死检测与 9 脉冲恢复；只允许修改驱动与测试目录
## 2. 环境与事实源
- 引脚与复用：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求
- 寄存器/外设：ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）…
- 官方来源：ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h…（2026-12-16 核对）
## 3. 约束与边界
- 时序：检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL 脉冲后发 STOP，恢复超时 50 ms
- 禁止编造寄存器/API；禁止在 ISR 阻塞；禁止跳过测试；禁止输出密钥
## 4. 验收标准
- 运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码
- 证据：模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环
## 5. 交付物与格式
- unified diff + 命令输出 + 失败/修复记录 + 未验证项清单
```

## 反例对照与上下文预算（D02-deepen-035）

| 维度 | 坏提示/反例 | 好提示/修复 | 本页落点 |
| --- | --- | --- | --- |
| 目标句 | “帮我把 深化：提示注入隔离：嵌入式固件仓库 R03… 改好” | 写清单一目标、允许目录、禁止项与验收命令 | D02-deepen-035 |
| 上下文 | 粘贴整份日志与无关手册截图 | 给路径+章节+版本：ESP32-S3 GPIO 矩阵与 I2C 控制器… | D02-deepen-035 |
| 输出 | 只给自然语言描述 | 要求 unified diff + 可执行验收输出 | `idf.py set-target esp32s3 &&…` |
| 验收 | “应该没问题” | 断言：模拟从机在 ACK 后拉低 SDA，验证 9… | 失败日志原样保留 |

| 预算项 | 估算方式 | D02-deepen-035 参考值 |
| --- | --- | --- |
| 常驻规则 | 项目规则文件按需加载 | 326 token |
| 任务书 | 五件套 + 验收命令 | 326 token |
| 证据片段 | 只放 20–40 行错误窗口/手册章节 | 1078 token |
| 输出预算 | diff + 测试摘要，不输出整份日志 | 502 token |
| 重试余量 | 预留 20% 防止返工超限 | 20% |

## 对照表与判定矩阵（D02-deepen-035）

| 检查维度 | 「深化：提示注入隔离：嵌入式固件仓库 R03…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D02-deepen-035） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D02-deepen-035） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D02-deepen-035） |
| 风险样例 | 是否覆盖 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… | 反例、日志或测试用例 | 记录 D02-deepen-035 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D02-deepen-035 |

## 常见误区与纠正（D02-deepen-035）

1. **误区（D02-deepen-035）：** 在「深化：提示注入隔离：嵌入式固件仓库 R03 实战——few-shot…」中把「few-shot 示例库整理：整理覆盖正常、边界、错误路径的最小示例集合并记录取…」当成口号，没有写成可执行验收标准（D02-deepen-035）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…，留档输出与未覆盖边界。
2. **误区（D02-deepen-035）：** 处理「深化：提示注入隔离：嵌入式固件仓库 R03 实战——few-shot…」时忽略 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 的触发条件，只按顺利路径测试（D02-deepen-035）；**纠正：** 为 D02-deepen-035 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D02-deepen-035）：** 撰写「深化：提示注入隔离：嵌入式固件仓库 R03 实战——few-shot…」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D02-deepen-035）；**纠正：** 回到 D02-deepen-035 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D02-deepen-035）：** 推进「深化：提示注入隔离：嵌入式固件仓库 R03 实战——few-shot…」时放任范围扩张、密钥进入上下文或无关文件被改写（D02-deepen-035）；**纠正：** 对 D02-deepen-035 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D02-deepen-035）：** 交付「深化：提示注入隔离：嵌入式固件仓库 R03 实战——few-shot…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D02-deepen-035）；**纠正：** 为 D02-deepen-035 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D02-deepen-035）

- [ ] 已写明「深化：提示注入隔离：嵌入式固件仓库 R03 实战——few-shot 示例库整理」的范围、禁止项与完成定义（D02-deepen-035）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D02-deepen-035）
- [ ] 已确认关键参数 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D02-deepen-035）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D02-deepen-035）
- [ ] 已为 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 准备失败注入或反例检查（D02-deepen-035）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D02-deepen-035）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D02-deepen-035）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D02-deepen-035）

## 延伸阅读（D02-deepen-035）

- R03 基础页：[r03-035-injection-isolation-generic.md](r03-035-injection-isolation-generic.md)
- 同模块关联：[r03-deepen-021-structured-output-i2c-citation.md](r03-deepen-021-structured-output-i2c-citation.md)（记录 D02-deepen-035）
- 跨模块阅读 D05：[r03-001-min-repro.md](../d05-ai-debugging/r03-001-min-repro.md)（记录 D02-deepen-035）
- 专栏入口：[index.mdx](../index.mdx)（记录 D02-deepen-035）

## 资料来源与核验（D02-deepen-035）

以下来源用于「深化：提示注入隔离：嵌入式固件仓库 R03…」口径核对（记录 D02-deepen-035），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-035）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-035）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-035）
- NXP UM10204 I2C-bus specification：[https://www.nxp.com/docs/en/user-guide/UM10204.pdf](https://www.nxp.com/docs/en/user-guide/UM10204.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-035）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-035）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-035）
