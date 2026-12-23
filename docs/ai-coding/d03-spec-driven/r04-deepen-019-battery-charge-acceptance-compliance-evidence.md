---
title: "深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档"
description: "合规证据归档：围绕「从需求到证据：电池充电验收标准与追踪矩阵」补规格变更、证据链、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r04-019-battery-charge-acceptance.md"
manual_ref: "STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO 文档"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档

本页从工程落地角度拆解「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」，把「合规证据归档：围绕「从需求到证据：电池充电验收标准与追踪矩阵」补规格变更、证据链、追踪矩阵与反例」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…。本页记录 D03-deepen-019：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 输入与约束锚点：深化：从需求到证据：电池充电…（D03-deepen-019）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D03-deepen-019 |
| 主题焦点 | 合规证据归档：围绕「从需求到证据：电池充电验收标准与追踪矩阵」补规格变更、证据链、追踪矩阵与反例 · 记录 D03-deepen-019 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D03-deepen-019 · 记录 D03-deepen-019 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D03-deepen-019 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-019 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D03-deepen-019） · 记录 D03-deepen-019 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-019 |

## 事实与参数记录（D03-deepen-019）

- **事实 1：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- **事实 2：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- **事实 3：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- **事实 4：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- **事实 5：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- **事实 6：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- **事实 7：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- **事实 8：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 787/4095、Vref 3300 mV 换算约 634 mV；PWM 周期 1883 tick、占空比 177‰ 对应比较值 333（D03-deepen-019）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）

## 场景拆解与适用边界：深化：从需求到证据：电池充电…（D03-deepen-019）

面对「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」，可靠做法是先固定对象、版本与证据，再讨论工具或模型选择；以下围绕「合规证据归档：围绕「从需求到证据：电池充电验收标准与追踪矩阵」补规格变更、证据链…」展开。

实施时先记录基线：运行 idf.py set-target esp32s3 && idf.py build 保存退出码、输出摘要与时间；再按单变量原则处理合规证据归档：围绕「从需求到证据：电池充电验收标准与追踪矩阵」补规格变更、证据链…。若出现充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限，停止叠加补丁，回到最小复现并对照官方来源修正（battery-charge-acceptance-compliance-evidence）。

场景补充（battery-charge-acceptance-compliance-evidence）：对象为 STM32G4 ADC/I2C / ESP32-S3 ADC /…，当前核验版本与日期是 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-019） 记录（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）。

## 操作要点（8 条）（D03-deepen-019）

1. **范围与完成定义。** 「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」的第一项约束是写清目标与禁止项：只围绕合规证据归档：围绕「从需求到证据：电池充电验收标准与追踪矩阵」补规格变更、证据链… 交付可复查改动，任何范围外优化另开任务并留存基线。记录 D03-deepen-019 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D03-deepen-019）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840… 的版本过滤；与合规证据归档：围绕「从需求到证据：电池充电验收标准与追踪矩阵」补规格变更、证据链… 无关的长日志先裁剪成带路径的索引。本页输入标识 battery-charge-acceptance-compliance-evidence，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」涉及的核心事实包括 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 与 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据…；引用官方手册时保留版本、章节、URL 与核验日期 2026-12-16，无法核验的标为待上板/待手册核对。核验口径 D03-deepen-019：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与合规证据归档：围绕「从需求到证据：电池充电验收标准与追踪矩阵」补规格变更、证据链… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。步骤记录 D03-deepen-019：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）。通过标准（D03-deepen-019）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）。
6. **失败模式与纠偏。** 重点检查充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）。反例记录（D03-deepen-019）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）。
7. **权限数据与成本边界。** 执行前确认工具权限档位、沙箱范围与可写目录；不确定的命令先只读或干跑，再决定是否放行，并保存审批记录（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）。边界记录（D03-deepen-019）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）。复查安排（D03-deepen-019）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）。

### 规格模板：验收标准与追踪矩阵（D03-deepen-019）

```gherkin
Feature: 深化：从需求到证据：电池充电 验收标准与追踪矩阵——合规证据归档（D03-deepen-019）
  Scenario: 正常路径（AC-01）
    Given STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC 已按 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 锂电池充电与保护 场景
    Then 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作
    And 保存命令输出、退出码与证据文件到记录 D03-deepen-019 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护…
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID REQ-019 与测试 ID 在追踪矩阵中双向可查
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-019）

| 阶段 | 「深化：从需求到证据：电池充电验收标准与追踪矩阵——…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC），手册：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF… | 记录 D03-deepen-019 |
| Plan | 先核对 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-019 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-019 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-019 |
| Verify | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…；人工复核充电截止电压超规格、NTC 未接或阻值范围错… | 记录 D03-deepen-019 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚、保护板与电池连接器（D03-deepen-019） |
| 寄存器/地址/位域 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置（D03-deepen-019） |
| 时序约束 | 单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45 °C，终止电流 0.05C（D03-deepen-019） |
| 手册依据与版本 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO 文档（D03-deepen-019） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-019） |

## 记录与判定表：深化：从需求到证据：电池充电…（D03-deepen-019）

| 检查维度 | 「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-019） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-019） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-019） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D03-deepen-019 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-019 |

## 反模式提醒（D03-deepen-019）

1. **误区（D03-deepen-019）：** 在「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」中把「合规证据归档：围绕「从需求到证据：电池充电验收标准与追踪矩阵」补规格变更…」当口号，没有写成可执行验收标准（D03-deepen-019）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D03-deepen-019）：** 处理「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D03-deepen-019）；**纠正：** 为 D03-deepen-019 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-019）：** 撰写「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-deepen-019）；**纠正：** 回到 D03-deepen-019 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-deepen-019）：** 推进「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-019）；**纠正：** 对 D03-deepen-019 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-019）：** 交付「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-019）；**纠正：** 为 D03-deepen-019 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 放行检查（D03-deepen-019）

- [ ] 已写明「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」的范围、禁止项与完成定义（D03-deepen-019）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）

## 相关条目（D03-deepen-019）

- 基础页：[r04-019-battery-charge-acceptance.md](r04-019-battery-charge-acceptance.md)
- 同模块关联：[r04-deepen-005-adc-sample-testplan-timing-budget.md](r04-deepen-005-adc-sample-testplan-timing-budget.md)（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）

## 来源与核验日期（D03-deepen-019）

以下来源用于「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据…」口径核对（记录 D03-deepen-019），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-019）（补充：见「深化：从需求到证据：电池充电验收标准与追踪矩阵——合规证据归档」）

---

**上一篇**：[锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用](./r04-deepen-018-battery-charge-adr-template-trim.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Wi-Fi STA/AP 配网与断连产品需求文档 PRD：规格与验收](./r05-001-wifi-provision-prd.md)
