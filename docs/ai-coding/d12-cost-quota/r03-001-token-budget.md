---
title: "任务 token 预算与上限：R03 总线场景实战"
description: "按任务类型设定输入/输出/工具 token 上限与告警；围绕 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d12", "round/r03", "成本与配额管理", "新写"]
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

# 任务 token 预算与上限：R03 总线场景实战

面对「任务 token 预算与上限：R03 总线场景实战」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「按任务类型设定输入/输出/工具 token 上限与告警；围绕 I2C 总线卡死检测与 9 脉冲恢复…」展开。 本页锚点：SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…」为准（核验日期 2026-12-16，记录 D12-new-001）。

## 本页锚点与事实参数（D12-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复） · 记录 D12-new-001 |
| 主题焦点 | 按任务类型设定输入/输出/工具 token 上限与告警；围绕 I2C 总线卡死检测与 9 脉冲恢复（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据 · 记录 D12-new-001 |
| 关键参数/锚点 | SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100 kHz 的 SCL 脉冲后发…；记录 D12-new-001 · 记录 D12-new-001 |
| 寄存器/事实/环境 | ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与 I2C_CR1…；手册依据：ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节… · 记录 D12-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D12-new-001 |
| 验收指标 | 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；证据可追溯到需求编号与官方手册章节（D12-new-001） · 记录 D12-new-001 |
| 适用版本/核验日期 | ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移 0x3C…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D12-new-001 |

## 场景拆解与适用边界（D12-new-001）

页面 token-budget（D12-new-001）讨论的主题是「任务 token 预算与上限：R03 总线场景实战」。实际落地时，把 按任务类型设定输入/输出/工具 token 上限与告警；围绕 I2C 总线卡死检测与 9 脉冲恢复… 写成任务卡与检查项，并让所有结论都能回到 ESP-IDF ESP32-S3 I2C 文档 的当前版本与日期。

交付证据应包括命令、版本、diff、失败日志与复核日期（记录 D12-new-001）。对 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复… 而言，特别要检查 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放 与 规格/寄存器/时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与负责人（记录 D12-new-001）。

对 token-budget 的后续维护：关注 ESP-IDF ESP32-S3 I2C 文档 的版本更新与条款变化，定期检查 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步相关模板（记录 D12-new-001）。

## 核心要点（D12-new-001）

1. **目标与边界。** 处理「任务 token 预算与上限：R03 总线场景实战」时先把「按任务类型设定输入/输出/工具 token 上限与告警；围绕 I2C 总线卡死检测与 9…」的完成定义写清：模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信；注入恢复失败返回错误码而非死循环；证据可追溯到需求编号与官方手册章节…；范围之外的优化另开任务并保留基线。 本页的适用对象为 ESP32-S3 / STM32G4 / RP2040（I2C 总线卡死检测与 9 脉冲恢复），先对照 ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移… 确认前提，再决定采用哪条命令、模板或规格（记录 D12-new-001）。 在 D12-new-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D12-new-001）。
2. **输入与上下文。** 上下文从 ESP-IDF ESP32-S3 I2C 文档 与本地仓库/日志窗口构建，先给出事实索引、文件路径与版本号，避免把整份手册或整段会话倾倒进去（记录 D12-new-001）。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「按任务类型设定输入/输出/工具 token 上限与告警；围绕 I2C 总线卡死检测与 9…」直接相关的片段。 在 D12-new-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D12-new-001）。
3. **事实与参数。** 本页涉及的事实字段包括 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测 SDA 持续低电平 >5 ms 触发恢复，输出 9 个 ≤100… 与 ESP32-S3 GPIO 矩阵与 I2C 控制器（GPIO_IN_REG 0x6000403C，GPIO_ENABLE_REG 0x60004020）；STM32G4 GPIOx_IDR 与…；引用官方文档时保留章节、版本、URL 与核验日期 2026-12-16（记录 D12-new-001）。 所有易变事实（价格、许可、模型、寄存器地址、工具行为）都要标注适用版本与复查日期，不把某一时点信息当永久结论；本页记录 D12-new-001。 对于 D12-new-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D12-new-001）。
4. **执行与步骤。** 落地「任务 token 预算与上限：R03 总线场景实战」时先运行 `git diff --stat && idf.py set-target esp32s3 && idf.py build` 记录当前状态，再按单变量原则修改；每次修改后用 `idf.py set-target esp32s3 && idf.py build` 验证，失败则回到上一个可复现点。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D12-new-001）。 对于 D12-new-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D12-new-001）。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D12-new-001）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D12-new-001）。 在 D12-new-001 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D12-new-001）。
6. **风险与反例。** 在「任务 token 预算与上限：R03 总线场景实战」中最容易踩的坑是 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA 是否真正释放；把它写成页内反例与检查项，比事后追加口头提醒更有效。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「按任务类型设定输入/输出/工具 token 上限与告警；围绕 I2C 总线卡死检测与 9…」补一条回归用例。 围绕 D12-new-001 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
7. **权限、合规与成本。** 权限按最小授权处理：围绕「任务 token 预算与上限：R03 总线场景实战」只开放必要目录与工具，写操作与命令执行保留审批，敏感路径与密钥排除在上下文之外。 数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D12-new-001）。 对于 D12-new-001，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D12-new-001）。
8. **复盘与迁移。** 复盘「按任务类型设定输入/输出/工具 token 上限与告警；围绕 I2C 总线卡死检测与 9…」时保留成功路径与失败尝试，统计人工耗时、返工轮数与证据完整率，用趋势而不是单次印象判断改进。 本页结论只适用于已核验的 ESP32-S3 TRM 第 4 章 IO MUX and GPIO Matrix 与 I2C 控制器章节；ESP-IDF v5.5 gpio_reg.h（GPIO_IN_REG 偏移…；升级后先做小样本回归，再更新页面中的事实、来源与适用版本（记录 D12-new-001）。 本页记录 D12-new-001 要求把「任务 token 预算与上限：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。

## 预算计算与门禁（D12-new-001）

```python
# R03 Token/成本预算（记录 D12-new-001）
INPUT_PRICE_PER_M = 0.30   # 示例单价（美元/百万输入 token），按实际模型价目替换
OUTPUT_PRICE_PER_M = 1.20  # 示例单价（美元/百万输出 token）
input_tokens = 1141
output_tokens = 433
cache_hit_ratio = 0.35
cost = input_tokens / 1e6 * INPUT_PRICE_PER_M * (1 - cache_hit_ratio * 0.9) + output_tokens / 1e6 * OUTPUT_PRICE_PER_M
print('est_cost_usd=', round(cost, 6))
# 门禁：预算上限按任务审批，超过先压缩上下文或换小模型；验证命令 idf.py set-target esp32s3 && idf.py build
```

| 成本项 | 估算公式 | 本页参考值 | 超限动作（D12-new-001） |
| --- | --- | --- | --- |
| 输入 token | 系统规则 + 任务书 + 证据片段 | 1141 token | 裁剪证据窗口 |
| 输出 token | diff + 测试摘要 | 433 token | 要求结构化短输出 |
| 缓存收益 | 命中率×折扣 | 35%（示例） | 稳定前缀放前面（D12-new-001） |
| 人工工时 | 评审与返工 | 按任务记录 | 超限停止重试并复盘 |

## 对照表与判定矩阵（D12-new-001）

| 检查维度 | 「任务 token 预算与上限：R03 总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D12-new-001） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D12-new-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D12-new-001） |
| 风险样例 | 是否覆盖 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… | 反例、日志或测试用例 | 记录 D12-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D12-new-001 |

## 常见误区与纠正（D12-new-001）

1. **误区（D12-new-001）：** 在「任务 token 预算与上限：R03 总线场景实战」中把「按任务类型设定输入/输出/工具 token 上限与告警；围绕 I2C…」当成口号，没有写成可执行验收标准（D12-new-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 模拟从机在 ACK 后拉低 SDA，验证 9 脉冲后总线释放并可重新通信…，留档输出与未覆盖边界。
2. **误区（D12-new-001）：** 处理「任务 token 预算与上限：R03 总线场景实战」时忽略 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 的触发条件，只按顺利路径测试（D12-new-001）；**纠正：** 为 D12-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D12-new-001）：** 撰写「任务 token 预算与上限：R03 总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D12-new-001）；**纠正：** 回到 D12-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D12-new-001）：** 推进「任务 token 预算与上限：R03 总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D12-new-001）；**纠正：** 对 D12-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D12-new-001）：** 交付「任务 token 预算与上限：R03 总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D12-new-001）；**纠正：** 为 D12-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 检查清单（D12-new-001）

- [ ] 已写明「任务 token 预算与上限：R03 总线场景实战」的范围、禁止项与完成定义（D12-new-001）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D12-new-001）
- [ ] 已确认关键参数 SDA/SCL 上拉 4.7 kΩ，注明用于恢复的 GPIO 编号与开漏模式要求；检测… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D12-new-001）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D12-new-001）
- [ ] 已为 推挽输出强拉总线导致短路、恢复后未重新初始化控制器、未检查 SDA… 准备失败注入或反例检查（D12-new-001）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D12-new-001）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D12-new-001）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D12-new-001）

## 延伸阅读（D12-new-001）

- R03 配套深化页：[r03-deepen-001-token-budget-failure.md](r03-deepen-001-token-budget-failure.md)
- 同模块关联：[r03-009-anomaly.md](r03-009-anomaly.md)（记录 D12-new-001）
- 跨模块阅读 D15：[r03-001-firmware.md](../d15-embedded-hardware/r03-001-firmware.md)（记录 D12-new-001）
- 专栏入口：[index.mdx](../index.mdx)（记录 D12-new-001）

## 资料来源与核验（D12-new-001）

以下来源用于「任务 token 预算与上限：R03 总线场景实战」口径核对（记录 D12-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-001）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-001）
- ESP-IDF v5.5 ESP32-S3 gpio_reg.h：[https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h](https://github.com/espressif/esp-idf/blob/v5.5/components/soc/esp32s3/register/soc/gpio_reg.h)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-001）
- NXP UM10204 I2C-bus specification：[https://www.nxp.com/docs/en/user-guide/UM10204.pdf](https://www.nxp.com/docs/en/user-guide/UM10204.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-001）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-001）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-001）
