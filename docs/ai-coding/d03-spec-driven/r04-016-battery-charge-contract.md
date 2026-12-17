---
title: "锂电池充电与保护 接口契约规格：R04 规格与验收"
description: "为 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）编写 接口契约规格：引脚、寄存器、时序、错误码与 schema 契约；寄存器/引脚/时序逐条附官方手册章节与版本（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r04", "规格驱动开发", "新写", "battery-charge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO 文档"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 锂电池充电与保护 接口契约规格：R04 规格与验收

这是一页可以照着执行的「锂电池充电与保护 接口契约规格：R04 规格与验收」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。 本页记录 D03-new-016：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 本页信息卡：锂电池充电与保护 接口契约规格…（D03-new-016）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D03-new-016 |
| 主题焦点 | 为 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）编写 接口契约规格：引脚、寄存器、时序、错误码与 schema 契约；寄存器/引脚… · 记录 D03-new-016 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D03-new-016 · 记录 D03-new-016 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D03-new-016 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-016 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D03-new-016） · 记录 D03-new-016 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-016 |

## 可核验事实清单（10 项）（D03-new-016）

- **事实 1：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- **事实 2：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- **事实 3：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- **事实 4：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- **事实 5：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- **事实 6：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- **事实 7：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- **事实 8：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 483/4095、Vref 3300 mV 换算约 389 mV；PWM 周期 1579 tick、占空比 674‰ 对应比较值 1064（D03-new-016）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）

## 场景拆解与适用边界：锂电池充电与保护 接口契约规格…（D03-new-016）

「锂电池充电与保护 接口契约规格：R04 规格与验收」不假设读者已记住手册细节，因此把对象 STM32G4 ADC/I2C / ESP32-S3 ADC /… 的关键寄存器/命令、来源版本与失败样例都写在本页。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）。对 STM32G4 ADC/I2C / ESP32-S3 ADC /… 而言，特别要检查 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）。

记录 D03-new-016 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 为 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC /… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 battery-charge-contract。

## 关键结论与口径（D03-new-016）

1. **范围与完成定义。** 「锂电池充电与保护 接口契约规格：R04 规格与验收」的第一项约束是写清目标与禁止项：只围绕 为 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC /… 交付可复查改动，任何范围外优化另开任务并留存基线。 记录 D03-new-016 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为 锂电池充电与保护 的规格、实现、测试与验收证据（D03-new-016）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840… 的版本过滤；与 为 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC /… 无关的长日志先裁剪成带路径的索引。 本页输入标识 battery-charge-contract，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；寄存器/配置项按 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）。 核验口径 D03-new-016：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 执行「锂电池充电与保护 接口契约规格：R04 规格与验收」时先把 为 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC /… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。 步骤记录 D03-new-016：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）。 通过标准（D03-new-016）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）。
6. **失败模式与纠偏。** 「锂电池充电与保护 接口契约规格：R04 规格与验收」的风险清单至少包含 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；纠正方式是在最小复现中复现该风险、修复后补回归断言并保留失败日志。 反例记录（D03-new-016）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）。
7. **权限数据与成本边界。** 成本口径按 评审工时、回归测试时间与代理上下文 token 预算（D03-new-016） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）。 边界记录（D03-new-016）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）。 复查安排（D03-new-016）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）。

### 规格模板：接口契约规格（D03-new-016）

```yaml
# R04 接口契约（D03-new-016）：锂电池充电与保护 接口契约规格：R04 规格与验收
spec_id: R04-D03-016
interface:
  chip: "STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC"
  pins: "VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…"
  registers: "ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC…"
  manual_ref: "STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux…"
  timing: "单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45 °C，终止电流 0.05C"
  error_contract:
    codes: [E_TIMEOUT, E_INVALID_ARG, E_BUSY, E_RANGE, E_HW_FAULT]
    retry: 3
acceptance:
  - id: AC-235
    given: "目标板与 SDK/手册版本已记录在 D03-new-016"
    when: "运行 idf.py set-target esp32s3 && idf.py build"
    then: "完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作"
  - id: AC-236
    given: "注入 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护…"
    when: "重复执行 50 次并保存日志/波形"
    then: "失败可复现、返回约定错误码且修复后回归通过"
verify_plan: ["idf.py set-target esp32s3 && idf.py build", "对照 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF…"]
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-016）

| 阶段 | 「锂电池充电与保护 接口契约规格：R04 规格与验收」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC），手册：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF… | 记录 D03-new-016 |
| Plan | 先核对 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-016 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-016 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-016 |
| Verify | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…；人工复核 充电截止电压超规格、NTC 未接或阻值范围错… | 记录 D03-new-016 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚、保护板与电池连接器（D03-new-016） |
| 寄存器/地址/位域 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置（D03-new-016） |
| 时序约束 | 单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45 °C，终止电流 0.05C（D03-new-016） |
| 手册依据与版本 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO 文档（D03-new-016） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-016） |

## 检查维度对照：锂电池充电与保护 接口契约规格…（D03-new-016）

| 检查维度 | 「锂电池充电与保护 接口契约规格：R04 规格与验收」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-016） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-016） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-016） |
| 风险样例 | 是否覆盖 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D03-new-016 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-016 |

## 反例与修正（D03-new-016）

1. **误区（D03-new-016）：** 在「锂电池充电与保护 接口契约规格：R04 规格与验收」中把「为 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3…」当口号，没有写成可执行验收标准（D03-new-016）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D03-new-016）：** 处理「锂电池充电与保护 接口契约规格：R04 规格与验收」时忽略 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D03-new-016）；**纠正：** 为 D03-new-016 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-016）：** 撰写「锂电池充电与保护 接口契约规格：R04 规格与验收」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-new-016）；**纠正：** 回到 D03-new-016 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-new-016）：** 推进「锂电池充电与保护 接口契约规格：R04 规格与验收」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-016）；**纠正：** 对 D03-new-016 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-016）：** 交付「锂电池充电与保护 接口契约规格：R04 规格与验收」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-016）；**纠正：** 为 D03-new-016 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D03-new-016）

- [ ] 已写明「锂电池充电与保护 接口契约规格：R04 规格与验收」的范围、禁止项与完成定义（D03-new-016）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- [ ] 已为 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）

## 深化与延伸（D03-new-016）

- R04 配套深化页：[r04-deepen-016-battery-charge-contract-handoff-spec.md](r04-deepen-016-battery-charge-contract-handoff-spec.md)
- 同模块关联：[r04-024-motor-encoder-acceptance.md](r04-024-motor-encoder-acceptance.md)（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）

## 来源与核验日期（D03-new-016）

以下来源用于「锂电池充电与保护 接口契约规格：R04 规格与验收」口径核对（记录 D03-new-016），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-016）（补充：见「锂电池充电与保护 接口契约规格：R04 规格与验收」）
