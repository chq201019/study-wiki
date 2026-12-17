---
title: "深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘"
description: "失败案例与反例复盘：围绕「任务集与基准设计：上电时序 R04 实战」补充 上电时序与低功耗唤醒 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r04", "评测与持续改进", "深化", "power-bringup"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d19-evaluation-improvement/r04-001-benchmark-taskset.md"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘

把「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」当作一个可复跑的小工程来读：先固定版本和来源，再执行示例并用清单验收。 本页记录 D19-deepen-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」，核验日期 2026-12-16。

## 本页信息卡：深化：任务集与基准设计：上电时序…（D19-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC（上电时序与低功耗唤醒） · 记录 D19-deepen-001 |
| 主题焦点 | 失败案例与反例复盘：围绕「任务集与基准设计：上电时序 R04 实战」补充 上电时序与低功耗唤醒 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-001 |
| 关键参数/锚点 | 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒…；记录 D19-deepen-001 · 记录 D19-deepen-001 |
| 寄存器/事实/环境 | PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节 · 记录 D19-deepen-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-deepen-001 |
| 验收指标 | 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动；证据可追溯到需求编号与官方手册章节（D19-deepen-001） · 记录 D19-deepen-001 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D19-deepen-001 |

## 可核验事实清单（10 项）（D19-deepen-001）

- **事实 1：** 进入睡眠前保存外设状态、关闭无用时钟与上拉，唤醒后按序恢复并清中断标志（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- **事实 2：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 nRF52840 PS（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- **事实 3：** STM32G4 PWR_CR1 控制低功耗模式与调压器，PWR_SCR 指示 WUF 等唤醒标志（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- **事实 4：** STM32G4 RTC 由 LSE/LSI 驱动，支持闹钟与周期唤醒，备份域需解锁访问（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- **事实 5：** ESP-IDF Sleep Modes 文档列出各睡眠模式的唤醒源、电流特点与进入前约束（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- **事实 6：** nRF52840 产品规格书给出 System ON/System OFF 模式与 RAM 保持、唤醒源说明（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- **事实 7：** 上电时序示例：VIN→3V3→1V2 间隔 ≤5 ms，RESET 释放前保持 ≥10 ms（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- **事实 8：** 32.768 kHz 晶振 ±20 ppm 对应每天约 ±1.7 s 计时误差（按 86400 s 计算）（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1116/4095、Vref 3300 mV 换算约 899 mV；PWM 周期 2308 tick、占空比 597‰ 对应比较值 1378（D19-deepen-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）

## 场景拆解与适用边界：深化：任务集与基准设计：上电时序…（D19-deepen-001）

用「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

从风险控制看，电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 必须前置检查；同时要防止 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）。

若本页 benchmark-taskset-failure 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D19-deepen-001 中写明旧结论、新结论与复查日期。

## 关键结论与口径（D19-deepen-001）

1. **范围与完成定义。** 面向「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」，先签任务卡再动手：完成条件为 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…，禁止修改与 上电时序与低功耗唤醒 的规格、实现、测试与验收证据（D19-deepen-001） 无关的文件、配置与依赖。 记录 D19-deepen-001 的对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，范围为 上电时序与低功耗唤醒 的规格、实现、测试与验收证据（D19-deepen-001）。
2. **输入证据与上下文。** 为「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 benchmark-taskset-failure，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…），再引用 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4… 与 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）。 核验口径 D19-deepen-001：参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；手册依据 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 失败案例与反例复盘：围绕「任务集与基准设计：上电时序 R04 实战」补充… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D19-deepen-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RTC / ESP32-S3 PMU…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）。 通过标准（D19-deepen-001）：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 做一次故障注入，确认失败可复现且修复真实生效（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）。 反例记录（D19-deepen-001）：电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D19-deepen-001） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）。 边界记录（D19-deepen-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）。
8. **归档复查与迁移。** 交付后写清「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」的适用边界、失败案例与反例复盘：围绕「任务集与基准设计：上电时序 R04 实战」补充… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D19-deepen-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）。

### 评测样例与评分表（D19-deepen-001）

```yaml
# R04 评测任务样例（D19-deepen-001）
eval_id: R04-D19-001
task: "失败案例与反例复盘：围绕「任务集与基准设计：上电时序 R04 实战」补充 上电时序与低功耗唤醒 场景的失败证据、对比维度…"
dataset_split: "private_holdout_v1"
scoring:
  auto_assertions:
    - name: build_passes
      command: "idf.py set-target esp32s3 && idf.py build"
      weight: 0.3
    - name: evidence_complete
      check: "diff + command_output + sources verified_at"
      weight: 0.2
  human_rubric:
    - "电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 无回归"
      weight: 0.5
regression_gate:
  min_pass_rate: 0.9
  max_cost_increase_pct: 15
  on_fail: rollback_model_or_prompt_version
```

| 评分维度 | 权重 | 评分依据 | 记录（D19-deepen-001） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-deepen-001 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-deepen-001 |

## 检查维度对照：深化：任务集与基准设计：上电时序…（D19-deepen-001）

| 检查维度 | 「深化：任务集与基准设计：上电时序 R04…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-deepen-001） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-deepen-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-deepen-001） |
| 风险样例 | 是否覆盖 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… | 反例、日志或测试用例 | 记录 D19-deepen-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-deepen-001 |

## 常见误区（D19-deepen-001）

1. **误区（D19-deepen-001）：** 在「深化：任务集与基准设计：上电时序 R04…」中把「失败案例与反例复盘：围绕「任务集与基准设计：上电时序 R04 实战」补充…」当口号，没有写成可执行验收标准（D19-deepen-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与…，留档输出与未覆盖边界。
2. **误区（D19-deepen-001）：** 处理「深化：任务集与基准设计：上电时序 R04…」时忽略 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 的触发条件，只按顺利路径测试（D19-deepen-001）；**纠正：** 为 D19-deepen-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-deepen-001）：** 撰写「深化：任务集与基准设计：上电时序 R04…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D19-deepen-001）；**纠正：** 回到 D19-deepen-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D19-deepen-001）：** 推进「深化：任务集与基准设计：上电时序 R04…」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-deepen-001）；**纠正：** 对 D19-deepen-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-deepen-001）：** 交付「深化：任务集与基准设计：上电时序 R04…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-deepen-001）；**纠正：** 为 D19-deepen-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D19-deepen-001）

- [ ] 已写明「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」的范围、禁止项与完成定义（D19-deepen-001）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- [ ] 已确认关键参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…… 与 STM32G4 PWR/RTC / ESP32-S3 PMU… 实际版本一致（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- [ ] 已为 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 准备失败注入或反例检查（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）

## 深化与延伸（D19-deepen-001）

- R04 基础页：[r04-001-benchmark-taskset.md](r04-001-benchmark-taskset.md)
- 同模块关联：[r04-deepen-010-repro-archive-handoff.md](r04-deepen-010-repro-archive-handoff.md)
- 跨模块阅读 D02：[r04-001-task-brief-adc-sample.md](../d02-context-prompting/r04-001-task-brief-adc-sample.md)（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）

## 来源与核验日期（D19-deepen-001）

以下来源用于「深化：任务集与基准设计：上电时序 R04…」口径核对（记录 D19-deepen-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-001）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-001）（补充：见「深化：任务集与基准设计：上电时序 R04 实战——失败案例与反例复盘」）
