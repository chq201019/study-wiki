---
title: "深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性"
description: "版本升级与兼容性：围绕「R04 专题：RTOS 任务、中断与优先级（上电时序）」补充 上电时序与低功耗唤醒 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d15", "round/r04", "嵌入式与硬件开发场景", "深化", "power-bringup"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d15-embedded-hardware/r04-009-rtos-interrupt.md"
manual_ref: "STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性

围绕「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「版本升级与兼容性：围绕「R04 专题：RTOS 任务、中断与优先级（上电时序）」补充…」。 本页记录 D15-deepen-009：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」，核验日期 2026-12-16。

## 场景锚点与输入事实：深化：R04 专题：RTOS 任务…（D15-deepen-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC（上电时序与低功耗唤醒） · 记录 D15-deepen-009 |
| 主题焦点 | 版本升级与兼容性：围绕「R04 专题：RTOS 任务、中断与优先级（上电时序）」补充 上电时序与低功耗唤醒 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D15-deepen-009 |
| 关键参数/锚点 | 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒…；记录 D15-deepen-009 · 记录 D15-deepen-009 |
| 寄存器/事实/环境 | PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节 · 记录 D15-deepen-009 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D15-deepen-009 |
| 验收指标 | 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动；证据可追溯到需求编号与官方手册章节（D15-deepen-009） · 记录 D15-deepen-009 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D15-deepen-009 |

## 具体事实（10 项）（D15-deepen-009）

- **事实 1：** 进入睡眠前保存外设状态、关闭无用时钟与上拉，唤醒后按序恢复并清中断标志（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- **事实 2：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 nRF52840 PS（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- **事实 3：** STM32G4 PWR_CR1 控制低功耗模式与调压器，PWR_SCR 指示 WUF 等唤醒标志（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- **事实 4：** STM32G4 RTC 由 LSE/LSI 驱动，支持闹钟与周期唤醒，备份域需解锁访问（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- **事实 5：** ESP-IDF Sleep Modes 文档列出各睡眠模式的唤醒源、电流特点与进入前约束（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- **事实 6：** nRF52840 产品规格书给出 System ON/System OFF 模式与 RAM 保持、唤醒源说明（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- **事实 7：** 上电时序示例：VIN→3V3→1V2 间隔 ≤5 ms，RESET 释放前保持 ≥10 ms（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- **事实 8：** 32.768 kHz 晶振 ±20 ppm 对应每天约 ±1.7 s 计时误差（按 86400 s 计算）（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1952/4095、Vref 3300 mV 换算约 1573 mV；PWM 周期 3048 tick、占空比 541‰ 对应比较值 1649（D15-deepen-009）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）

## 场景拆解与适用边界：深化：R04 专题：RTOS 任务…（D15-deepen-009）

用「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

团队复用时，把 rtos-interrupt-version 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-009），避免同类问题在 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /… 上重复出现。

场景补充（rtos-interrupt-version）：对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，当前核验版本与日期是 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按 评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-009） 记录（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）。

## 关键要点（8 条）（D15-deepen-009）

1. **范围与完成定义。** 处理「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」时先把完成定义落成可执行条件：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…；改动范围限定在 上电时序与低功耗唤醒 的规格、实现、测试与验收证据（D15-deepen-009），不顺手重构无关模块。 记录 D15-deepen-009 的对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，范围为 上电时序与低功耗唤醒 的规格、实现、测试与验收证据（D15-deepen-009）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /… 的版本过滤；与 版本升级与兼容性：围绕「R04 专题：RTOS 任务、中断与优先级（上电时序）」补充… 无关的长日志先裁剪成带路径的索引。 本页输入标识 rtos-interrupt-version，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。 核验口径 D15-deepen-009：参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；手册依据 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 版本升级与兼容性：围绕「R04 专题：RTOS 任务、中断与优先级（上电时序）」补充… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D15-deepen-009：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」的验收把 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动 转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒）。 通过标准（D15-deepen-009）：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）。
6. **失败模式与纠偏。** 重点检查 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）。 反例记录（D15-deepen-009）：电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）。 边界记录（D15-deepen-009）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）。
8. **归档复查与迁移。** 交付后写清「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」的适用边界、版本升级与兼容性：围绕「R04 专题：RTOS 任务、中断与优先级（上电时序）」补充… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D15-deepen-009）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）。

### 数据手册协作任务书与硬件核对（D15-deepen-009）

```markdown
# R04 嵌入式任务书（D15-deepen-009）
- 芯片/封装/版本：STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC（实际型号、封装与板卡 revision 在任务卡中填写具体值）
- 一手来源：STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节
- 引脚与复用：多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振、检流电阻与电流探头
- 寄存器/地址/位域：PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较
- 时序/电气约束：VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒 <5 ms，RTC 误差按晶振…
- 任务：版本升级与兼容性：围绕「R04 专题：RTOS 任务、中断与优先级（上电时序）」补充 上电时序与低功耗唤醒…
- 验收证据：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动
- 禁止：未标注手册版本的寄存器地址、凭记忆编造 API、跳过上板证据
- 核验命令：idf.py set-target esp32s3 && idf.py build
```

| 核对项 | 官方依据（章节/版本/日期） | 证据形式 | 状态（D15-deepen-009） |
| --- | --- | --- | --- |
| 引脚/复用 | STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档… | 原理图+寄存器读回 | 记录 D15-deepen-009 |
| 寄存器/位域 | PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER… | 手册章节+头文件对照 | 待上板核对 |
| 时序/电气 | VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒 <5… | 示波器/逻辑分析仪 | 主机模型与上板分开标注 |
| 风险与边界 | 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 | 反例与故障注入 | 记录 D15-deepen-009 |

## 核对矩阵：深化：R04 专题：RTOS 任务…（D15-deepen-009）

| 检查维度 | 「深化：R04 专题：RTOS 任务、中断与优先级…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D15-deepen-009） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D15-deepen-009） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D15-deepen-009） |
| 风险样例 | 是否覆盖 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… | 反例、日志或测试用例 | 记录 D15-deepen-009 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D15-deepen-009 |

## 反模式提醒（D15-deepen-009）

1. **误区（D15-deepen-009）：** 在「深化：R04 专题：RTOS 任务、中断与优先级（上电时序…」中把「版本升级与兼容性：围绕「R04 专题：RTOS 任务、中断与优先级（上电时序…」当口号，没有写成可执行验收标准（D15-deepen-009）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与…，留档输出与未覆盖边界。
2. **误区（D15-deepen-009）：** 处理「深化：R04 专题：RTOS 任务、中断与优先级（上电时序…」时忽略 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 的触发条件，只按顺利路径测试（D15-deepen-009）；**纠正：** 为 D15-deepen-009 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D15-deepen-009）：** 撰写「深化：R04 专题：RTOS 任务、中断与优先级（上电时序…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D15-deepen-009）；**纠正：** 回到 D15-deepen-009 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D15-deepen-009）：** 推进「深化：R04 专题：RTOS 任务、中断与优先级（上电时序…」时放任范围扩张、密钥进入上下文或无关文件被改写（D15-deepen-009）；**纠正：** 对 D15-deepen-009 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D15-deepen-009）：** 交付「深化：R04 专题：RTOS 任务、中断与优先级（上电时序…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D15-deepen-009）；**纠正：** 为 D15-deepen-009 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D15-deepen-009）

- [ ] 已写明「深化：R04 专题：RTOS 任务、中断与优先级（上电时序…」的范围、禁止项与完成定义（D15-deepen-009）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- [ ] 已确认关键参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…… 与 STM32G4 PWR/RTC / ESP32-S3 PMU… 实际版本一致（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- [ ] 已为 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 准备失败注入或反例检查（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）

## 延伸阅读（D15-deepen-009）

- R04 基础页：[r04-009-rtos-interrupt.md](r04-009-rtos-interrupt.md)
- 同模块关联：[r04-deepen-006-power-rail-design-checklist.md](r04-deepen-006-power-rail-design-checklist.md)（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- 跨模块阅读 D18：[r04-001-task-brief-tpl.md](../d18-checklists-templates/r04-001-task-brief-tpl.md)（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）

## 来源与核验日期（D15-deepen-009）

以下来源用于「深化：R04 专题：RTOS 任务、中断与优先级（上电时序…」口径核对（记录 D15-deepen-009），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-009）（补充：见「深化：R04 专题：RTOS 任务、中断与优先级（上电时序）——版本升级与兼容性」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-009）
