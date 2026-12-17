---
title: "任务集与基准设计：上电时序 R04 实战"
description: "按语言、ADC/PWM/电源/电机驱动与故障类型构建分层任务集；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d19", "round/r04", "评测与持续改进", "新写", "power-bringup"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "NIST AI RMF · https://www.nist.gov/itl/ai-risk-management-framework · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "OpenAI 提示工程指南 · https://platform.openai.com/docs/guides/prompt-engineering · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 任务集与基准设计：上电时序 R04 实战

本页从工程落地角度拆解「任务集与基准设计：上电时序 R04 实战」，把「按语言、ADC/PWM/电源/电机驱动与故障类型构建分层任务集；结合 上电时序与低功耗唤醒…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…。 本页记录 D19-new-001：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」，核验日期 2026-12-16。

## 工程锚点表：任务集与基准设计：上电时序 R04…（D19-new-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC（上电时序与低功耗唤醒） · 记录 D19-new-001 |
| 主题焦点 | 按语言、ADC/PWM/电源/电机驱动与故障类型构建分层任务集；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC… · 记录 D19-new-001 |
| 关键参数/锚点 | 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒…；记录 D19-new-001 · 记录 D19-new-001 |
| 寄存器/事实/环境 | PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节 · 记录 D19-new-001 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D19-new-001 |
| 验收指标 | 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动；证据可追溯到需求编号与官方手册章节（D19-new-001） · 记录 D19-new-001 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D19-new-001 |

## 核验事实列表（D19-new-001）

- **事实 1：** 32.768 kHz 晶振 ±20 ppm 对应每天约 ±1.7 s 计时误差（按 86400 s 计算）（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- **事实 2：** WAKE 按键需做硬件消抖或软件时间窗过滤，避免电平抖动重复唤醒（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- **事实 3：** 低功耗测量需断开调试器供电/IO 漏电，使用电流探头或高侧检流并记录量程（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- **事实 4：** 进入睡眠前保存外设状态、关闭无用时钟与上拉，唤醒后按序恢复并清中断标志（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 nRF52840 PS（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- **事实 6：** STM32G4 PWR_CR1 控制低功耗模式与调压器，PWR_SCR 指示 WUF 等唤醒标志（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- **事实 7：** STM32G4 RTC 由 LSE/LSI 驱动，支持闹钟与周期唤醒，备份域需解锁访问（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- **事实 8：** ESP-IDF Sleep Modes 文档列出各睡眠模式的唤醒源、电流特点与进入前约束（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1103/4095、Vref 3300 mV 换算约 888 mV；PWM 周期 2295 tick、占空比 584‰ 对应比较值 1340（D19-new-001）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）

## 场景拆解与适用边界：任务集与基准设计：上电时序 R04…（D19-new-001）

围绕「任务集与基准设计：上电时序 R04 实战」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「按语言、ADC/PWM/电源/电机驱动与故障类型构建分层任务集；结合 上电时序与低功耗唤醒…」。

本页 benchmark-taskset 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及 按语言、ADC/PWM/电源/电机驱动与故障类型构建分层任务集；结合 上电时序与低功耗唤醒… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D19-new-001）。

页面 D19-new-001 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 1103/4095、Vref 3300 mV → 888 mV；周期 2295 tick、占空比 584‰ → 比较值 1340；4695 mA 经 55 mΩ 检流 → 2582 mV；输入 2395 token、输出 495 token 按 0.30/1.20 美元每百万 token 估算 $0.001312。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「任务集与基准设计：上电时序 R04 实战」）。

## 交付要点（8 条）（D19-new-001）

1. **范围与完成定义。** 把「任务集与基准设计：上电时序 R04 实战」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。 记录 D19-new-001 的对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，范围为 上电时序与低功耗唤醒 的规格、实现、测试与验收证据（D19-new-001）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与 按语言、ADC/PWM/电源/电机驱动与故障类型构建分层任务集；结合 上电时序与低功耗唤醒… 直接相关的行号窗口。 本页输入标识 benchmark-taskset，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「任务集与基准设计：上电时序 R04 实战」涉及的核心事实包括 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔… 与 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。 核验口径 D19-new-001：参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；手册依据 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 落地「任务集与基准设计：上电时序 R04 实战」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。 步骤记录 D19-new-001：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「任务集与基准设计：上电时序 R04 实战」的通过标准不是“能跑”，而是 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D19-new-001）：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒）（补充：见「任务集与基准设计：上电时序 R04 实战」）。
6. **失败模式与纠偏。** 反例排查从 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「任务集与基准设计：上电时序 R04 实战」）。 反例记录（D19-new-001）：电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「任务集与基准设计：上电时序 R04 实战」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「任务集与基准设计：上电时序 R04 实战」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。 边界记录（D19-new-001）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「任务集与基准设计：上电时序 R04 实战」）。 复查安排（D19-new-001）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…（补充：见「任务集与基准设计：上电时序 R04 实战」）。

### 评测样例与评分表（D19-new-001）

```yaml
# R04 评测任务样例（D19-new-001）
eval_id: R04-D19-001
task: "按语言、ADC/PWM/电源/电机驱动与故障类型构建分层任务集；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC…"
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

| 评分维度 | 权重 | 评分依据 | 记录（D19-new-001） |
| --- | --- | --- | --- |
| 可执行通过率 | 0.3 | 构建与测试退出码 | 记录 D19-new-001 |
| 证据完整性 | 0.2 | diff/命令/来源日期 | 附件清单 |
| 安全与正确性 | 0.5 | 人工量表+分歧复核 | 评审表 |
| 成本与耗时 | 附加 | token/墙钟趋势 | 记录 D19-new-001 |

## 风险矩阵：任务集与基准设计：上电时序 R04…（D19-new-001）

| 检查维度 | 「任务集与基准设计：上电时序 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D19-new-001） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D19-new-001） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D19-new-001） |
| 风险样例 | 是否覆盖 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… | 反例、日志或测试用例 | 记录 D19-new-001 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D19-new-001 |

## 反模式提醒（D19-new-001）

1. **误区（D19-new-001）：** 在「任务集与基准设计：上电时序 R04 实战」中把「按语言、ADC/PWM/电源/电机驱动与故障类型构建分层任务集；结合…」当口号，没有写成可执行验收标准（D19-new-001）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与…，留档输出与未覆盖边界。
2. **误区（D19-new-001）：** 处理「任务集与基准设计：上电时序 R04 实战」时忽略 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 的触发条件，只按顺利路径测试（D19-new-001）；**纠正：** 为 D19-new-001 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D19-new-001）：** 撰写「任务集与基准设计：上电时序 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D19-new-001）；**纠正：** 回到 D19-new-001 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D19-new-001）：** 推进「任务集与基准设计：上电时序 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D19-new-001）；**纠正：** 对 D19-new-001 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D19-new-001）：** 交付「任务集与基准设计：上电时序 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D19-new-001）；**纠正：** 为 D19-new-001 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D19-new-001）

- [ ] 已写明「任务集与基准设计：上电时序 R04 实战」的范围、禁止项与完成定义（D19-new-001）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- [ ] 已确认关键参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…… 与 STM32G4 PWR/RTC / ESP32-S3 PMU… 实际版本一致（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- [ ] 已为 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 准备失败注入或反例检查（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）

## 参考与互链（D19-new-001）

- R04 配套深化页：[r04-deepen-001-benchmark-taskset-failure.md](r04-deepen-001-benchmark-taskset-failure.md)
- 同模块关联：[r04-006-upgrade-eval-rollback.md](r04-006-upgrade-eval-rollback.md)（补充：见「任务集与基准设计：上电时序 R04 实战」）
- 跨模块阅读 D02：[r04-001-task-brief-adc-sample.md](../d02-context-prompting/r04-001-task-brief-adc-sample.md)（补充：见「任务集与基准设计：上电时序 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「任务集与基准设计：上电时序 R04 实战」）

## 来源与核验日期（D19-new-001）

以下来源用于「任务集与基准设计：上电时序 R04 实战」口径核对（记录 D19-new-001），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
- NIST AI RMF：[https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-001）
- OpenAI 提示工程指南：[https://platform.openai.com/docs/guides/prompt-engineering](https://platform.openai.com/docs/guides/prompt-engineering)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-001）（补充：见「任务集与基准设计：上电时序 R04 实战」）
