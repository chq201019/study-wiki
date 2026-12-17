---
title: "双模型复核与差异分析：上电时序 R04 实战"
description: "让两个模型独立作答并逐条比对差异与证据；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d14", "round/r04", "幻觉与事实核验", "新写", "power-bringup"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 Sleep Modes 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 双模型复核与差异分析：上电时序 R04 实战

本页处理「双模型复核与差异分析：上电时序 R04 实战」中的具体环节——「让两个模型独立作答并逐条比对差异与证据；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC /…」，所有建议都落到命令、表格、代码块或检查项上。 本页记录 D14-new-006：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」，核验日期 2026-12-16。

## 本页事实锚点：双模型复核与差异分析：上电时序…（D14-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC（上电时序与低功耗唤醒） · 记录 D14-new-006 |
| 主题焦点 | 让两个模型独立作答并逐条比对差异与证据；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC / ESP32-S3 PMU/RTC / nRF52840 POWER/RTC）给出可执行步骤、模板… · 记录 D14-new-006 |
| 关键参数/锚点 | 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔 ≤5 ms，复位保持 ≥10 ms，深睡唤醒…；记录 D14-new-006 · 记录 D14-new-006 |
| 寄存器/事实/环境 | PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节 · 记录 D14-new-006 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D14-new-006 |
| 验收指标 | 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动；证据可追溯到需求编号与官方手册章节（D14-new-006） · 记录 D14-new-006 |
| 适用版本/核验日期 | STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书 POWER/RTC 章节；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D14-new-006 |

## 可核验事实清单（D14-new-006）

- **事实 1：** 32.768 kHz 晶振 ±20 ppm 对应每天约 ±1.7 s 计时误差（按 86400 s 计算）（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- **事实 2：** WAKE 按键需做硬件消抖或软件时间窗过滤，避免电平抖动重复唤醒（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- **事实 3：** 低功耗测量需断开调试器供电/IO 漏电，使用电流探头或高侧检流并记录量程（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- **事实 4：** 进入睡眠前保存外设状态、关闭无用时钟与上拉，唤醒后按序恢复并清中断标志（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- **事实 5：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、ESP-IDF v5.x 与 nRF52840 PS（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- **事实 6：** STM32G4 PWR_CR1 控制低功耗模式与调压器，PWR_SCR 指示 WUF 等唤醒标志（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- **事实 7：** STM32G4 RTC 由 LSE/LSI 驱动，支持闹钟与周期唤醒，备份域需解锁访问（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- **事实 8：** ESP-IDF Sleep Modes 文档列出各睡眠模式的唤醒源、电流特点与进入前约束（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 639/4095、Vref 3300 mV 换算约 514 mV；PWM 周期 1735 tick、占空比 830‰ 对应比较值 1440（D14-new-006）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）

## 场景拆解与适用边界：双模型复核与差异分析：上电时序…（D14-new-006）

面对「双模型复核与差异分析：上电时序 R04 实战」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「让两个模型独立作答并逐条比对差异与证据；结合 上电时序与低功耗唤醒（STM32G4 PWR…」展开。

从风险控制看，电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 必须前置检查；同时要防止 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「双模型复核与差异分析：上电时序 R04 实战」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）。

对 dual-model-review 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D14-new-006）。

## 核心操作要点（D14-new-006）

1. **范围与完成定义。** 在「双模型复核与差异分析：上电时序 R04 实战」开始前固定范围：对象是 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，验收以「逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…」为唯一完成定义，超出部分记录到后续清单。 记录 D14-new-006 的对象为 STM32G4 PWR/RTC / ESP32-S3 PMU/RTC /…，范围为 上电时序与低功耗唤醒 的规格、实现、测试与验收证据（D14-new-006）。
2. **输入证据与上下文。** 整理「双模型复核与差异分析：上电时序 R04 实战」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4…，按需层只给与 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据 全部排除。 本页输入标识 dual-model-review，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；寄存器/配置项按 PWR_CR1/SCR 与 RTC 闹钟；ESP-IDF 电源管理与 RTC 定时器；nRF52840 POWER 与 RTC 计数比较；手册依据：STM32G4… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「双模型复核与差异分析：上电时序 R04 实战」）。 核验口径 D14-new-006：参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…；VIN→3V3→1V2→RESET 释放间隔…；手册依据 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 让两个模型独立作答并逐条比对差异与证据；结合 上电时序与低功耗唤醒（STM32G4 PWR… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D14-new-006：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 PWR/RTC / ESP32-S3 PMU…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「双模型复核与差异分析：上电时序 R04 实战」）。 通过标准（D14-new-006）：逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE 抖动…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（上电时序与低功耗唤醒）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒 做一次故障注入，确认失败可复现且修复真实生效（补充：见「双模型复核与差异分析：上电时序 R04 实战」）。 反例记录（D14-new-006）：电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE 未清标志立即再唤醒；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「双模型复核与差异分析：上电时序 R04 实战」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「双模型复核与差异分析：上电时序 R04 实战」）。 边界记录（D14-new-006）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「双模型复核与差异分析：上电时序 R04 实战」）。 复查安排（D14-new-006）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840 产品规格书…（补充：见「双模型复核与差异分析：上电时序 R04 实战」）。

### 事实核验记录与验证阶梯（D14-new-006）

```yaml
# R04 事实核验记录（D14-new-006）
claim: "让两个模型独立作答并逐条比对差异与证据；结合 上电时序与低功耗唤醒（STM32G4 PWR/RTC /…"
sources:
  - name: "STM32G4 参考手册 RM0440"
    verified_at: "2026-12-16"
    version_section: "STM32G4 RM0440 PWR/RTC 章节；ESP-IDF ESP32-S3 Sleep Modes 文档；nRF52840…"
checks:
  - level: L1_compile
    action: "本地编译/静态检查"
    evidence: "退出码与告警摘要"
  - level: L2_test
    command: "idf.py set-target esp32s3 && idf.py build"
    expected: "逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与 WAKE…"
  - level: L3_host_model
    action: "主机模型/协议模拟验证"
    note: "未上板不得写成上板通过"
  - level: L4_board
    action: "目标板波形/寄存器读回"
    note: "高风险寄存器与电气项必须人工签字"
human_review: "待上板/待手册核对项单独列出"
```

| 核验阶梯 | 适用事实 | 证据 | 结论（D14-new-006） |
| --- | --- | --- | --- |
| L1 编译 | API/类型/签名 | 编译器退出码 | 记录 D14-new-006 |
| L2 测试 | 行为与边界 | 测试计数与日志 | 通过/驳回 |
| L3 主机模型 | 协议/状态机 | 可复现实验记录 | 不等于上板 |
| L4 上板 | 时序/电气/寄存器 | 波形与读回 | 需人工签字 |

## 判定矩阵与证据：双模型复核与差异分析：上电时序…（D14-new-006）

| 检查维度 | 「双模型复核与差异分析：上电时序 R04 实战」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D14-new-006） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D14-new-006） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D14-new-006） |
| 风险样例 | 是否覆盖 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… | 反例、日志或测试用例 | 记录 D14-new-006 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D14-new-006 |

## 常见误区（D14-new-006）

1. **误区（D14-new-006）：** 在「双模型复核与差异分析：上电时序 R04 实战」中把「让两个模型独立作答并逐条比对差异与证据；结合 上电时序与低功耗唤醒…」当口号，没有写成可执行验收标准（D14-new-006）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 逻辑分析仪抓上电时序与复位释放，测各睡眠模式电流与唤醒恢复时间，注入电源跌落与…，留档输出与未覆盖边界。
2. **误区（D14-new-006）：** 处理「双模型复核与差异分析：上电时序 R04 实战」时忽略 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 的触发条件，只按顺利路径测试（D14-new-006）；**纠正：** 为 D14-new-006 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D14-new-006）：** 撰写「双模型复核与差异分析：上电时序 R04 实战」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D14-new-006）；**纠正：** 回到 D14-new-006 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D14-new-006）：** 推进「双模型复核与差异分析：上电时序 R04 实战」时放任范围扩张、密钥进入上下文或无关文件被改写（D14-new-006）；**纠正：** 对 D14-new-006 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D14-new-006）：** 交付「双模型复核与差异分析：上电时序 R04 实战」时只记录成功结果，不保存失败尝试、耗时与成本口径（D14-new-006）；**纠正：** 为 D14-new-006 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D14-new-006）

- [ ] 已写明「双模型复核与差异分析：上电时序 R04 实战」的范围、禁止项与完成定义（D14-new-006）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- [ ] 已确认关键参数 多路电源 EN 引脚、RESET、WAKE 按键、32.768 kHz 晶振…… 与 STM32G4 PWR/RTC / ESP32-S3 PMU… 实际版本一致（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- [ ] 已为 电源反灌、复位释放早于时钟稳定、GPIO 漏电、WAKE… 准备失败注入或反例检查（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）

## 关联页面（D14-new-006）

- R04 配套深化页：[r04-deepen-006-dual-model-review-checklist.md](r04-deepen-006-dual-model-review-checklist.md)
- 同模块关联：[r04-004-doc-cross-check.md](r04-004-doc-cross-check.md)（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- 跨模块阅读 D17：[r04-001-adc-scale.md](../d17-case-studies/r04-001-adc-scale.md)（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「双模型复核与差异分析：上电时序 R04 实战」）

## 来源与核验日期（D14-new-006）

以下来源用于「双模型复核与差异分析：上电时序 R04 实战」口径核对（记录 D14-new-006），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- ESP-IDF ESP32-S3 Sleep Modes 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/system/sleep_modes.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-006）（补充：见「双模型复核与差异分析：上电时序 R04 实战」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D14-new-006）
