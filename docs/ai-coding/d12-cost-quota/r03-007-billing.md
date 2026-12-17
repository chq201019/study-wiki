---
title: "账单监控与费用归因：R03 总线场景实战"
description: "按项目/任务/模型记录 token 与费用并每日对账；围绕 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据（第2层 R03，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d12", "round/r03", "成本与配额管理", "新写"]
category: AI 辅助开发
round: R03
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF ESP32-S3 I2C 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RP2040 数据手册 · https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 账单监控与费用归因：R03 总线场景实战

围绕「账单监控与费用归因：R03 总线场景实战」，下面给出可直接复用的输入、示例、核对表与验收口径，核心焦点是「按项目/任务/模型记录 token 与费用并每日对账；围绕 I2C 传感器读写驱动（ESP32-S3 /…」。 本页锚点：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz…；验收以 `idf.py set-target esp32s3 && idf.py build` 与「抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查…」为准（核验日期 2026-12-16，记录 D12-new-007）。

## 场景锚点与输入事实（D12-new-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） · 记录 D12-new-007 |
| 主题焦点 | 按项目/任务/模型记录 token 与费用并每日对账；围绕 I2C 传感器读写驱动（ESP32-S3 / STM32G4 / RP2040）给出步骤、模板、反例与验收证据 · 记录 D12-new-007 |
| 关键参数/锚点 | SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms，NACK 重试 ≤3 次，总线恢复 9 个 SCL…；记录 D12-new-007 · 记录 D12-new-007 |
| 寄存器/事实/环境 | ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2/ISR/RXDR…；手册依据：ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5… · 记录 D12-new-007 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D12-new-007 |
| 验收指标 | 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK/超时验证重试与恢复，检查 CRC/长度…；证据可追溯到需求编号与官方手册章节（D12-new-007） · 记录 D12-new-007 |
| 适用版本/核验日期 | ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000；STM32G4…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D12-new-007 |

## 场景拆解与适用边界（D12-new-007）

以 billing 为检索标识的这篇 R03 页面聚焦「账单监控与费用归因：R03 总线场景实战」。读者应先看对象 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 与验收命令 idf.py set-target esp32s3 && idf.py build，再按 按项目/任务/模型记录 token 与费用并每日对账；围绕 I2C 传感器读写驱动（ESP32-S3 /… 组织上下文，把每一步输出与官方文档章节一起归档。

本页 billing 强调证据层级：编译通过不等于测试通过，主机模型通过更不等于上板通过；涉及 按项目/任务/模型记录 token 与费用并每日对账；围绕 I2C 传感器读写驱动（ESP32-S3 /… 的寄存器、时序或电气参数必须回到 ESP-IDF ESP32-S3 I2C 文档 核对并标注验证方式（记录 D12-new-007）。

记录 D12-new-007 的复核提示：把 ESP-IDF ESP32-S3 I2C 文档 的章节号、本地命令输出与失败样本放在同一证据目录；涉及 按项目/任务/模型记录 token 与费用并每日对账；围绕 I2C 传感器读写驱动（ESP32-S3 /… 的判断要写清输入、预期、实测和差异，便于另一位工程师在干净环境复现 billing。

## 关键结论（8 条）（D12-new-007）

1. **目标与边界。** 「账单监控与费用归因：R03 总线场景实战」的目标不是堆叠术语，而是把「按项目/任务/模型记录 token 与费用并每日对账；围绕 I2C 传感器读写驱动…」变成可复跑的动作、参数与证据，默认只改允许目录。 在 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 上执行前先固定版本与基线：SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms…，并在任务卡写明退出条件、责任人、证据位置与回滚方式（记录 D12-new-007）。 对于 D12-new-007，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D12-new-007）。
2. **输入与上下文。** 为「账单监控与费用归因：R03 总线场景实战」收集证据时优先给路径、章节号与版本：ESP-IDF ESP32-S3 I2C 文档 为主来源，ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2… 作为核对字段与反例来源。 与本页无关的内容如 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户数据 应裁剪或摘要成带路径的索引；长材料只保留与「按项目/任务/模型记录 token 与费用并每日对账；围绕 I2C 传感器读写驱动…」直接相关的片段。 围绕 D12-new-007 的交付物需同时包含范围、命令、输出、风险与回滚五类字段，便于后续跨页复用与迁移。
3. **事实与参数。** 参数侧先记录 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms…；涉及寄存器或配置字段时按 ESP32-S3 I2C 控制器（基址 0x60013000 与 0x60027000，寄存器偏移以 ESP-IDF v5.5 i2c_reg.h 为准）；STM32G4 I2C_CR1/CR2… 逐项核对复位值、写值、只读/写 1 清除属性与副作用（记录 D12-new-007）。 在本页场景下，先确认 ESP32-S3 TRM（最新版，2026-12-16 核对）I2C 控制器章节；ESP-IDF v5.5 i2c_reg.h 基址 0x60013000/0x60027000… 与硬件/仓库实际版本一致，再引用 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与 GPIO…；100 kHz/400 kHz，单次读超时 10 ms… 的数字、章节或条款；无法核验的项标注待上板/待手册核对（记录 D12-new-007）。 对于 D12-new-007，请把对象、参数、证据与遗留项写在同一张记录表里，并在交付前由未参与实现的人对照清单复核（记录 D12-new-007）。
4. **执行与步骤。** 把操作拆成可独立验证的步骤：预检 → 执行「按项目/任务/模型记录 token 与费用并每日对账；围绕 I2C 传感器读写驱动…」→ 运行 `idf.py set-target esp32s3 && idf.py build` → 归档证据；`git diff --stat && idf.py set-target esp32s3 && idf.py build` 用于确认工作区与基线状态。 执行记录必须包含提交哈希、命令、退出码、失败日志与修复 diff；任何脚本输出或网页文本都按不可信数据处理，不得改变任务目标、权限或验收标准（记录 D12-new-007）。 本页记录 D12-new-007 要求把「账单监控与费用归因：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
5. **验证与证据。** 验证侧以 `idf.py set-target esp32s3 && idf.py build` 为主命令，记录 验收标准逐条可执行、证据映射覆盖 100%，关键寄存器与时序按 ESP32-S3 / STM32G4 / RP2040 官方手册核对并记录核验日期…，并注明未覆盖边界与需人工复核项；失败时保留原始失败日志与现场（记录 D12-new-007）。 验证结论按“通过/需复核/驳回”三态记录，附原始命令与日期；任何一步失败都不得用删除测试或关闭警告的方式变绿（记录 D12-new-007）。 本页记录 D12-new-007 要求把「账单监控与费用归因：R03 总线场景实战」的每项结论都对应到可执行命令或来源日期，而不是停留在口头判断。
6. **风险与反例。** 最常见失误是把 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 当成小问题跳过，结果在 ESP32-S3 / STM32G4 / RP2040（I2C 传感器读写驱动） 上表现为间歇性故障、重复返工或无法复现的回归（记录 D12-new-007）。 反例：只改代码不补验证，或为了让结果变绿而删测试/削弱断言；纠正方式是恢复失败现场，并针对「按项目/任务/模型记录 token 与费用并每日对账；围绕 I2C 传感器读写驱动…」补一条回归用例。 在 D12-new-007 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D12-new-007）。
7. **权限、合规与成本。** 安全边界要先于效率设置：本页任务只允许访问完成「按项目/任务/模型记录 token 与费用并每日对账；围绕 I2C 传感器读写驱动…」所需的文件与端点，其他网络与外发默认拒绝，并留下审批记录。 数据侧注意：规格、日志与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中都不应出现密钥、令牌或未脱敏的客户数据（记录 D12-new-007）。 在 D12-new-007 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D12-new-007）。
8. **复盘与迁移。** 将本页的 规格 YAML/Markdown、命令输出、测试计数、上板日志或波形（I2C 传感器读写驱动） 归档到约定位置，字段包含命令、版本、日期、结论与遗留项，供下次任务开始前先读（记录 D12-new-007）。 跨工具或跨版本迁移前，把「按项目/任务/模型记录 token 与费用并每日对账；围绕 I2C 传感器读写驱动…」的规则、命令与验收项映射到新环境，逐项确认等价后再切换，保留旧方案回滚路径。 在 D12-new-007 的评审中，先看证据是否来自当前版本与当前硬件，再看措辞是否准确，避免把推测写成既成事实（记录 D12-new-007）。

## 预算计算与门禁（D12-new-007）

```python
# R03 Token/成本预算（记录 D12-new-007）
INPUT_PRICE_PER_M = 0.30   # 示例单价（美元/百万输入 token），按实际模型价目替换
OUTPUT_PRICE_PER_M = 1.20  # 示例单价（美元/百万输出 token）
input_tokens = 1387
output_tokens = 511
cache_hit_ratio = 0.35
cost = input_tokens / 1e6 * INPUT_PRICE_PER_M * (1 - cache_hit_ratio * 0.9) + output_tokens / 1e6 * OUTPUT_PRICE_PER_M
print('est_cost_usd=', round(cost, 6))
# 门禁：预算上限按任务审批，超过先压缩上下文或换小模型；验证命令 idf.py set-target esp32s3 && idf.py build
```

| 成本项 | 估算公式 | 本页参考值 | 超限动作（D12-new-007） |
| --- | --- | --- | --- |
| 输入 token | 系统规则 + 任务书 + 证据片段 | 1387 token | 裁剪证据窗口 |
| 输出 token | diff + 测试摘要 | 511 token | 要求结构化短输出 |
| 缓存收益 | 命中率×折扣 | 35%（示例） | 稳定前缀放前面（D12-new-007） |
| 人工工时 | 评审与返工 | 按任务记录 | 超限停止重试并复盘 |

## 判定矩阵（D12-new-007）

| 检查维度 | 「账单监控与费用归因：R03 总线场景实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D12-new-007） |
| 事实来源 | 是否标注 ESP-IDF ESP32-S3 I2C 文档 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D12-new-007） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D12-new-007） |
| 风险样例 | 是否覆盖 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 | 反例、日志或测试用例 | 记录 D12-new-007 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D12-new-007 |

## 反例与纠偏（D12-new-007）

1. **误区（D12-new-007）：** 在「账单监控与费用归因：R03 总线场景实战」中把「按项目/任务/模型记录 token 与费用并每日对账；围绕 I2C…」当成口号，没有写成可执行验收标准（D12-new-007）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 抓包 START/ADDR/REG/DATA/STOP 完整帧，注入 NACK…，留档输出与未覆盖边界。
2. **误区（D12-new-007）：** 处理「账单监控与费用归因：R03 总线场景实战」时忽略 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 的触发条件，只按顺利路径测试（D12-new-007）；**纠正：** 为 D12-new-007 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D12-new-007）：** 撰写「账单监控与费用归因：R03 总线场景实战」时引用未标版本的二手资料或模型自造参数，替代 ESP-IDF ESP32-S3 I2C 文档（D12-new-007）；**纠正：** 回到 D12-new-007 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对，不写成既成事实。
4. **误区（D12-new-007）：** 推进「账单监控与费用归因：R03 总线场景实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D12-new-007）；**纠正：** 对 D12-new-007 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D12-new-007）：** 交付「账单监控与费用归因：R03 总线场景实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D12-new-007）；**纠正：** 为 D12-new-007 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收清单（D12-new-007）

- [ ] 已写明「账单监控与费用归因：R03 总线场景实战」的范围、禁止项与完成定义（D12-new-007）
- [ ] 已核对 ESP-IDF ESP32-S3 I2C 文档 的版本/章节并记录核验日期 2026-12-16（D12-new-007）
- [ ] 已确认关键参数 SCL/SDA 各 4.7 kΩ 上拉至 3.3 V，注明 7 位地址（如 0x76）与… 与 ESP32-S3 / STM32G4 / RP2040（I2C… 实际版本一致（D12-new-007）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D12-new-007）
- [ ] 已为 地址左移右移混淆、无上拉或电平不匹配、从机卡死未做总线恢复 准备失败注入或反例检查（D12-new-007）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D12-new-007）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D12-new-007）
- [ ] 已将本页与相关 R03 页面互链并在团队模板/记录中归档（D12-new-007）

## 相关页面（D12-new-007）

- R03 配套深化页：[r03-deepen-007-billing-cost.md](r03-deepen-007-billing-cost.md)
- 同模块关联：[r03-009-anomaly.md](r03-009-anomaly.md)（记录 D12-new-007）
- 跨模块阅读 D15：[r03-001-firmware.md](../d15-embedded-hardware/r03-001-firmware.md)（记录 D12-new-007）
- 专栏入口：[index.mdx](../index.mdx)（记录 D12-new-007）

## 来源与核验日期（D12-new-007）

以下来源用于「账单监控与费用归因：R03 总线场景实战」口径核对（记录 D12-new-007），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF ESP32-S3 I2C 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/i2c.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-007）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-007）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-007）
- RP2040 数据手册：[https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-007）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-007）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-007）
