---
title: "上电时序项目成本门禁与发布检查指南"
description: "在 CI 或发布前检查预算、模型版本与费用上限；结合上电时序与低功耗唤醒（STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d12", "成本与配额管理", "power-bringup"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 上电时序项目成本门禁与发布检查指南

面对「上电时序项目成本门禁与发布检查指南」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「在 CI 或发布前检查预算、模型版本与费用上限；结合上电时序与低功耗唤醒（STM32G4 PWR…」展开。本页记录 D12-new-010：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」，核验日期 2026-12-16。

## 场景事实卡：上电时序项目成本门禁与发布检查指南（D12-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC（上电时序与低功耗唤醒） · 记录 D12-new-010 |
| 主题焦点 | 在 CI 或发布前检查预算、模型版本与费用上限；结合上电时序与低功耗唤醒（STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC）给出可执行步骤、模板… · 记录 D12-new-010 |
| 关键参数/锚点 | 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒…；记录 D12-new-010 · 记录 D12-new-010 |
| 寄存器/事实/环境 | PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节 · 记录 D12-new-010 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D12-new-010 |
| 验收指标 | 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动；证据可追溯到需求编号与官方手册章节（D12-new-010） · 记录 D12-new-010 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D12-new-010 |

## 10 条具体事实（D12-new-010）

- **事实 1：** 32.768 kHz 晶振 ±20 ppm 对应每天约 ±1.7 s 计时误差（按 86400 s 计算）（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- **事实 2：** WAKE 按键需做硬件消抖或软件时间窗过滤，避免电平抖动重复唤醒（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- **事实 3：** 低功耗测量需断开调试器供电/IO 漏电，使用电流探头或高侧检流并记录量程（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- **事实 4：** 进入睡眠前保存外设状态、关闭无用时钟与上拉，唤醒后按序恢复并清中断标志（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 nRF52840 PS（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- **事实 6：** STM32G4 PWR_CR1 控制低功耗模式与调压器，PWR_SCR 指示 WUF 等唤醒标志（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- **事实 7：** STM32G4 RTC 由 LSE/LSI 驱动，支持闹钟与周期唤醒，备份域需解锁访问（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- **事实 8：** ESP-IDF Sleep Modes 文档列出各睡眠模式的唤醒源、电流特点与进入前约束（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 3105/4095、Vref 3300 mV 换算约 2502 mV；PWM 周期 4105 tick、占空比 802‰ 对应比较值 3292（D12-new-010）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）

## 场景拆解与适用边界：上电时序项目成本门禁与发布检查指南（D12-new-010）

用「上电时序项目成本门禁与发布检查指南」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

本页 cost-gate-ci 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及在 CI 或发布前检查预算、模型版本与费用上限；结合上电时序与低功耗唤醒（STM32G4… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D12-new-010）。

场景补充（cost-gate-ci）：对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，当前核验版本与日期是 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D12-new-010） 记录（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）。

## 落地步骤要点（D12-new-010）

1. **范围与完成定义。** 面向「上电时序项目成本门禁与发布检查指南」，先签任务卡再动手：完成条件为逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…，禁止修改与上电时序与低功耗唤醒的规格、实现、测试与验收证据（D12-new-010） 无关的文件、配置与依赖。记录 D12-new-010 的对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，范围为上电时序与低功耗唤醒的规格、实现、测试与验收证据（D12-new-010）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与在 CI 或发布前检查预算、模型版本与费用上限；结合上电时序与低功耗唤醒（STM32G4… 直接相关的行号窗口。本页输入标识 cost-gate-ci，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；寄存器/配置项按 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「上电时序项目成本门禁与发布检查指南」）。核验口径 D12-new-010：参数多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；手册依据 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 执行「上电时序项目成本门禁与发布检查指南」时先把在 CI 或发布前检查预算、模型版本与费用上限；结合上电时序与低功耗唤醒（STM32G4… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D12-new-010：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验证证据必须覆盖逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…：保留规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒），口头“应该可以”不算通过；命令输出、测试计数、寄存器读回或波形才是验收依据（补充：见「上电时序项目成本门禁与发布检查指南」）。通过标准（D12-new-010）：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒）（补充：见「上电时序项目成本门禁与发布检查指南」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒做一次故障注入，确认失败可复现且修复真实生效（补充：见「上电时序项目成本门禁与发布检查指南」）。反例记录（D12-new-010）：电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「上电时序项目成本门禁与发布检查指南」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「上电时序项目成本门禁与发布检查指南」）。边界记录（D12-new-010）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RTC / ESP32-S3 PMU… 未退化后再切换并保留回滚路径（补充：见「上电时序项目成本门禁与发布检查指南」）。复查安排（D12-new-010）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…（补充：见「上电时序项目成本门禁与发布检查指南」）。

### 预算计算与门禁（D12-new-010）

```python
#  Token/成本预算（D12-new-010）
INPUT_PRICE_PER_M = 0.30   # 示例单价（美元/百万输入 token），按实际模型价目替换
OUTPUT_PRICE_PER_M = 1.20  # 示例单价（美元/百万输出 token）
input_tokens = 1405
output_tokens = 605
cache_hit_ratio = 0.35
cost = input_tokens / 1e6 * INPUT_PRICE_PER_M * (1 - cache_hit_ratio * 0.9) + output_tokens / 1e6 * OUTPUT_PRICE_PER_M
print("est_cost_usd=", round(cost, 6))
# 门禁：超过任务审批预算先压缩上下文或换小模型；验证命令 idf.py set-target esp32s3 && idf.py build
```

| 成本项 | 估算公式 | 本页参考值（D12-new-010） | 超限动作 |
| --- | --- | --- | --- |
| 输入 token | 系统规则 + 任务书 + 证据片段 | 1405 token | 裁剪证据窗口 |
| 输出 token | diff + 测试摘要 | 605 token | 要求结构化短输出 |
| 缓存收益 | 命中率×折扣 | 35%（示例） | 稳定前缀放前面 |
| 人工工时 | 评审与返工 | 按任务记录 | 超限停止重试并复盘 |

## 验收判定表：上电时序项目成本门禁与发布检查指南（D12-new-010）

| 检查维度 | 「上电时序项目成本门禁与发布检查指南」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D12-new-010） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D12-new-010） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D12-new-010） |
| 风险样例 | 是否覆盖电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… | 反例、日志或测试用例 | 记录 D12-new-010 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D12-new-010 |

## 失败样例（D12-new-010）

1. **误区（D12-new-010）：** 在「上电时序项目成本门禁与发布检查指南」中把「在 CI 或发布前检查预算、模型版本与费用上限；结合上电时序与低功耗唤醒…」当口号，没有写成可执行验收标准（D12-new-010）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与…，留档输出与未覆盖边界。
2. **误区（D12-new-010）：** 处理「上电时序项目成本门禁与发布检查指南」时忽略电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 的触发条件，只按顺利路径测试（D12-new-010）；**纠正：** 为 D12-new-010 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D12-new-010）：** 撰写「上电时序项目成本门禁与发布检查指南」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D12-new-010）；**纠正：** 回到 D12-new-010 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D12-new-010）：** 推进「上电时序项目成本门禁与发布检查指南」时放任范围扩张、密钥进入上下文或无关文件被改写（D12-new-010）；**纠正：** 对 D12-new-010 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D12-new-010）：** 交付「上电时序项目成本门禁与发布检查指南」时只记录成功结果，不保存失败尝试、耗时与成本口径（D12-new-010）；**纠正：** 为 D12-new-010 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收核对表（D12-new-010）

- [ ] 已写明「上电时序项目成本门禁与发布检查指南」的范围、禁止项与完成定义（D12-new-010）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- [ ] 已确认关键参数多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…… 与 STM32G4 PWR/RTC / ESP32-S3 PMU… 实际版本一致（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- [ ] 已为电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 准备失败注入或反例检查（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）

## 延伸页面（D12-new-010）

- 配套深化页：[r04-deepen-010-cost-gate-ci-handoff.md](r04-deepen-010-cost-gate-ci-handoff.md)
- 同模块关联：[r04-004-batch-offline.md](r04-004-batch-offline.md)
- 跨模块阅读 D15：[r04-001-firmware-brief.md](../d15-embedded-hardware/r04-001-firmware-brief.md)（补充：见「上电时序项目成本门禁与发布检查指南」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「上电时序项目成本门禁与发布检查指南」）

## 来源与核验日期（D12-new-010）

以下来源用于「上电时序项目成本门禁与发布检查指南」口径核对（记录 D12-new-010），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D12-new-010）（补充：见「上电时序项目成本门禁与发布检查指南」）

---

**上一篇**：[专题：成本异常检测与告警（模拟前端）](./r04-009-anomaly-alert.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[台架与长任务成本核算：Buck 电源树实战](./r04-011-bench-loop-cost.md)
