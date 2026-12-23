---
title: "深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界"
description: "安全与权限边界：围绕「ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收」补充上电时序与低功耗唤醒场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d18", "清单与模板库", "power-bringup"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d18-checklists-templates/r04-008-analog-power-motor-accept.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Anthropic 上下文工程 · https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界

面对「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「安全与权限边界：围绕「ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收」补充…」展开。本页记录 D18-deepen-008：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：深化：ADC/PWM/电源…（D18-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC（上电时序与低功耗唤醒） · 记录 D18-deepen-008 |
| 主题焦点 | 安全与权限边界：围绕「ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收」补充上电时序与低功耗唤醒场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D18-deepen-008 |
| 关键参数/锚点 | 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒…；记录 D18-deepen-008 · 记录 D18-deepen-008 |
| 寄存器/事实/环境 | PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节 · 记录 D18-deepen-008 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D18-deepen-008 |
| 验收指标 | 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动；证据可追溯到需求编号与官方手册章节（D18-deepen-008） · 记录 D18-deepen-008 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D18-deepen-008 |

## 数据与来源事实（D18-deepen-008）

- **事实 1：** 进入睡眠前保存外设状态、关闭无用时钟与上拉，唤醒后按序恢复并清中断标志（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- **事实 2：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 nRF52840 PS（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- **事实 3：** STM32G4 PWR_CR1 控制低功耗模式与调压器，PWR_SCR 指示 WUF 等唤醒标志（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- **事实 4：** STM32G4 RTC 由 LSE/LSI 驱动，支持闹钟与周期唤醒，备份域需解锁访问（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- **事实 5：** ESP-IDF Sleep Modes 文档列出各睡眠模式的唤醒源、电流特点与进入前约束（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- **事实 6：** nRF52840 产品规格书给出 System ON/System OFF 模式与 RAM 保持、唤醒源说明（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- **事实 7：** 上电时序示例：VIN→3V3→1V2 间隔 ≤5 ms，RESET 释放前保持 ≥10 ms（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- **事实 8：** 32.768 kHz 晶振 ±20 ppm 对应每天约 ±1.7 s 计时误差（按 86400 s 计算）（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 786/4095、Vref 3300 mV 换算约 633 mV；PWM 周期 1978 tick、占空比 267‰ 对应比较值 528（D18-deepen-008）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）

## 场景拆解与适用边界：深化：ADC/PWM/电源…（D18-deepen-008）

「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」的讨论对象是 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理安全与权限边界：围绕「ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收」补充…。若出现电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒，停止叠加补丁，回到最小复现并对照官方来源修正（analog-power-motor-accept-security）。

对 analog-power-motor-accept-security 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D18-deepen-008）。

## 方法要点（8 条）（D18-deepen-008）

1. **范围与完成定义。** 面向「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」，先签任务卡再动手：完成条件为逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…，禁止修改与上电时序与低功耗唤醒的规格、实现、测试与验收证据（D18-deepen-008） 无关的文件、配置与依赖。记录 D18-deepen-008 的对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，范围为上电时序与低功耗唤醒的规格、实现、测试与验收证据（D18-deepen-008）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /… 的版本过滤；与安全与权限边界：围绕「ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收」补充… 无关的长日志先裁剪成带路径的索引。本页输入标识 analog-power-motor-accept-security，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…），再引用 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4… 与多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）。核验口径 D18-deepen-008：参数多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；手册依据 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 执行「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」时先把安全与权限边界：围绕「ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收」补充… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D18-deepen-008：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RTC / ESP32-S3 PMU…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）。通过标准（D18-deepen-008）：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）。反例记录（D18-deepen-008）：电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D18-deepen-008）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RTC / ESP32-S3 PMU… 未退化后再切换并保留回滚路径（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）。复查安排（D18-deepen-008）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）。

### 模板与检查清单（D18-deepen-008）

```markdown
#  清单模板（D18-deepen-008）
- [ ] 范围与禁止项已写清：安全与权限边界：围绕「ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收」补充 上电时序与低功耗唤醒…
- [ ] 对象版本已记录：STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840…
- [ ] 引脚/寄存器/时序已对照来源：多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔 ≤5 ms…
- [ ] 主验证命令可运行：`idf.py set-target esp32s3 && idf.py build`
- [ ] 失败注入覆盖：电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒
- [ ] 证据归档：命令输出 + diff + 日志/波形 + 来源日期
- [ ] 权限最小化与数据脱敏已确认
- [ ] 验收结论：通过 / 需复核 / 驳回（附负责人与日期）
```

| 模板字段 | 必填/可选 | 填写口径 | 证据位置（D18-deepen-008） |
| --- | --- | --- | --- |
| 目标与边界 | 必填 | 单一目标+禁止项 | 任务卡（D18-deepen-008） |
| 环境与版本 | 必填 | OS/工具/芯片/手册版本 | 页内事实表 |
| 验收命令 | 必填 | 可复跑且附退出码 | 命令日志 |
| 风险与回滚 | 必填 | 失败注入+回滚提交 | 记录 D18-deepen-008 |

## 风险与证据矩阵：深化：ADC/PWM/电源…（D18-deepen-008）

| 检查维度 | 「深化：ADC/PWM/电源/电机验收清单——面向上电时序…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D18-deepen-008） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D18-deepen-008） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D18-deepen-008） |
| 风险样例 | 是否覆盖电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… | 反例、日志或测试用例 | 记录 D18-deepen-008 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D18-deepen-008 |

## 易错点对照（D18-deepen-008）

1. **误区（D18-deepen-008）：** 在「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与…」中把「安全与权限边界：围绕「ADC/PWM/电源/电机验收清单——面向上电时序的操…」当口号，没有写成可执行验收标准（D18-deepen-008）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与…，留档输出与未覆盖边界。
2. **误区（D18-deepen-008）：** 处理「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与…」时忽略电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 的触发条件，只按顺利路径测试（D18-deepen-008）；**纠正：** 为 D18-deepen-008 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D18-deepen-008）：** 撰写「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D18-deepen-008）；**纠正：** 回到 D18-deepen-008 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D18-deepen-008）：** 推进「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与…」时放任范围扩张、密钥进入上下文或无关文件被改写（D18-deepen-008）；**纠正：** 对 D18-deepen-008 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D18-deepen-008）：** 交付「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D18-deepen-008）；**纠正：** 为 D18-deepen-008 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D18-deepen-008）

- [ ] 已写明「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全…」的范围、禁止项与完成定义（D18-deepen-008）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- [ ] 已确认关键参数多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…… 与 STM32G4 PWR/RTC / ESP32-S3 PMU… 实际版本一致（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- [ ] 已为电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 准备失败注入或反例检查（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）

## 关联阅读（D18-deepen-008）

- 基础页：[r04-008-analog-power-motor-accept.md](r04-008-analog-power-motor-accept.md)
- 同模块关联：[r04-deepen-012-bom-datasheet-tpl-evidence.md](r04-deepen-012-bom-datasheet-tpl-evidence.md)（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- 跨模块阅读 D01：[r04-001-tool-01-capability.md](../d01-overview-tools/r04-001-tool-01-capability.md)（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）

## 来源与核验日期（D18-deepen-008）

以下来源用于「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操…」口径核对（记录 D18-deepen-008），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）
- Anthropic 上下文工程：[https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)（2026-12-16 访问；核验日期：2026-12-16；记录 D18-deepen-008）（补充：见「深化：ADC/PWM/电源/电机验收清单——面向上电时序的操作与验收——安全与权限边界」）

---

**上一篇**：[运放/电桥模拟前端场景下的安全、隐私与许可证清单——成本与配额复盘](./r04-deepen-007-security-license-tpl-cost.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：规则文件与 hooks 模板（Buck 电源树）——版本升级与兼容性](./r04-deepen-009-rules-hooks-tpl-version.md)
