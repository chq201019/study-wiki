---
title: "团队配额与审批——面向电池充电的操作与验收"
description: "设置席位/项目配额、超额审批与月度复盘；结合锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d12", "成本与配额管理", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 团队配额与审批——面向电池充电的操作与验收

本页从工程落地角度拆解「团队配额与审批——面向电池充电的操作与验收」，把「设置席位/项目配额、超额审批与月度复盘；结合锂电池充电与保护（STM32G4 ADC/I2C /…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…。本页记录 D12-new-008：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 本页事实锚点：团队配额与审批——面向电池充电的操作…（D12-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D12-new-008 |
| 主题焦点 | 设置席位/项目配额、超额审批与月度复盘；结合锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）给出可执行步骤、模板、反例与验收证据 · 记录 D12-new-008 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D12-new-008 · 记录 D12-new-008 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D12-new-008 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D12-new-008 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D12-new-008） · 记录 D12-new-008 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D12-new-008 |

## 可核验事实清单（D12-new-008）

- **事实 1：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- **事实 2：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- **事实 3：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- **事实 4：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- **事实 5：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- **事实 6：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- **事实 7：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- **事实 8：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 2911/4095、Vref 3300 mV 换算约 2345 mV；PWM 周期 3911 tick、占空比 608‰ 对应比较值 2378（D12-new-008）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）

## 场景拆解与适用边界：团队配额与审批——面向电池充电的操作…（D12-new-008）

这是一页可以照着执行的「团队配额与审批——面向电池充电的操作与验收」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

若要把本页 team-quota-approval 迁移到新芯片、新 SDK 或新工具版本，先重跑 idf.py set-target esp32s3 && idf.py build 与关键边界样例，确认充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件的检查仍然有效，再更新来源日期与适用版本（D12-new-008）。

记录 D12-new-008 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及设置席位/项目配额、超额审批与月度复盘；结合锂电池充电与保护（STM32G4 ADC… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 team-quota-approval。

## 核心操作要点（D12-new-008）

1. **范围与完成定义。** 在「团队配额与审批——面向电池充电的操作与验收」开始前固定范围：对象是 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，验收以「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」为唯一完成定义，超出部分记录到后续清单。记录 D12-new-008 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D12-new-008）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840… 的版本过滤；与设置席位/项目配额、超额审批与月度复盘；结合锂电池充电与保护（STM32G4 ADC… 无关的长日志先裁剪成带路径的索引。本页输入标识 team-quota-approval，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 核对复位值与写后读回（补充：见「团队配额与审批——面向电池充电的操作与验收」）。核验口径 D12-new-008：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与设置席位/项目配额、超额审批与月度复盘；结合锂电池充电与保护（STM32G4 ADC… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D12-new-008：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「团队配额与审批——面向电池充电的操作与验收」）。通过标准（D12-new-008）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「团队配额与审批——面向电池充电的操作与验收」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「团队配额与审批——面向电池充电的操作与验收」）。反例记录（D12-new-008）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「团队配额与审批——面向电池充电的操作与验收」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「团队配额与审批——面向电池充电的操作与验收」）。边界记录（D12-new-008）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）。
8. **归档复查与迁移。** 交付后写清「团队配额与审批——面向电池充电的操作与验收」的适用边界、设置席位/项目配额、超额审批与月度复盘；结合锂电池充电与保护（STM32G4 ADC… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。复查安排（D12-new-008）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「团队配额与审批——面向电池充电的操作与验收」）。

### 预算计算与门禁（D12-new-008）

```python
#  Token/成本预算（D12-new-008）
INPUT_PRICE_PER_M = 0.30   # 示例单价（美元/百万输入 token），按实际模型价目替换
OUTPUT_PRICE_PER_M = 1.20  # 示例单价（美元/百万输出 token）
input_tokens = 1211
output_tokens = 411
cache_hit_ratio = 0.35
cost = input_tokens / 1e6 * INPUT_PRICE_PER_M * (1 - cache_hit_ratio * 0.9) + output_tokens / 1e6 * OUTPUT_PRICE_PER_M
print("est_cost_usd=", round(cost, 6))
# 门禁：超过任务审批预算先压缩上下文或换小模型；验证命令 idf.py set-target esp32s3 && idf.py build
```

| 成本项 | 估算公式 | 本页参考值（D12-new-008） | 超限动作 |
| --- | --- | --- | --- |
| 输入 token | 系统规则 + 任务书 + 证据片段 | 1211 token | 裁剪证据窗口 |
| 输出 token | diff + 测试摘要 | 411 token | 要求结构化短输出 |
| 缓存收益 | 命中率×折扣 | 35%（示例） | 稳定前缀放前面 |
| 人工工时 | 评审与返工 | 按任务记录 | 超限停止重试并复盘 |

## 判定矩阵与证据：团队配额与审批——面向电池充电的操作…（D12-new-008）

| 检查维度 | 「团队配额与审批——面向电池充电的操作与验收」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D12-new-008） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D12-new-008） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D12-new-008） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D12-new-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D12-new-008 |

## 误区与纠正（D12-new-008）

1. **误区（D12-new-008）：** 在「团队配额与审批——面向电池充电的操作与验收」中把「设置席位/项目配额、超额审批与月度复盘；结合锂电池充电与保护…」当口号，没有写成可执行验收标准（D12-new-008）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D12-new-008）：** 处理「团队配额与审批——面向电池充电的操作与验收」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D12-new-008）；**纠正：** 为 D12-new-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D12-new-008）：** 撰写「团队配额与审批——面向电池充电的操作与验收」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D12-new-008）；**纠正：** 回到 D12-new-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D12-new-008）：** 推进「团队配额与审批——面向电池充电的操作与验收」时放任范围扩张、密钥进入上下文或无关文件被改写（D12-new-008）；**纠正：** 对 D12-new-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D12-new-008）：** 交付「团队配额与审批——面向电池充电的操作与验收」时只记录成功结果，不保存失败尝试、耗时与成本口径（D12-new-008）；**纠正：** 为 D12-new-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D12-new-008）

- [ ] 已写明「团队配额与审批——面向电池充电的操作与验收」的范围、禁止项与完成定义（D12-new-008）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）

## 关联页面（D12-new-008）

- 配套深化页：[r04-deepen-008-team-quota-approval-security.md](r04-deepen-008-team-quota-approval-security.md)
- 同模块关联：[r04-010-cost-gate-ci.md](r04-010-cost-gate-ci.md)（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- 跨模块阅读 D15：[r04-001-firmware-brief.md](../d15-embedded-hardware/r04-001-firmware-brief.md)（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「团队配额与审批——面向电池充电的操作与验收」）

## 来源与核验日期（D12-new-008）

以下来源用于「团队配额与审批——面向电池充电的操作与验收」口径核对（记录 D12-new-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-008）（补充：见「团队配额与审批——面向电池充电的操作与验收」）

---

**上一篇**：[ADC 采样与校准场景下的账单监控与费用归因](./r04-007-billing-attribution.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：成本异常检测与告警（模拟前端）](./r04-009-anomaly-alert.md)
