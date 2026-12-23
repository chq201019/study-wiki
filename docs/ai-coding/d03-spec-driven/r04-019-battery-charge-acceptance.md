---
title: "从需求到证据：电池充电验收标准与追踪矩阵"
description: "为锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）编写验收标准与追踪矩阵：Given-When-Then、需求编号与证据映射；寄存器/引脚/时序逐条附官方手册章节与版本（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "battery-charge"]
category: AI 辅助开发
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

# 从需求到证据：电池充电验收标准与追踪矩阵

「从需求到证据：电池充电验收标准与追踪矩阵」的讨论对象是 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D03-new-019：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 场景锚点与输入事实：从需求到证据：电池充电验收标准与追…（D03-new-019）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D03-new-019 |
| 主题焦点 | 为锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）编写验收标准与追踪矩阵：Given-When-Then、需求编号与证据映射；寄存器/引脚… · 记录 D03-new-019 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D03-new-019 · 记录 D03-new-019 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D03-new-019 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-019 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D03-new-019） · 记录 D03-new-019 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-019 |

## 具体事实（10 项）（D03-new-019）

- **事实 1：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- **事实 2：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- **事实 3：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- **事实 4：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- **事实 5：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- **事实 6：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- **事实 7：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- **事实 8：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 774/4095、Vref 3300 mV 换算约 623 mV；PWM 周期 1870 tick、占空比 164‰ 对应比较值 307（D03-new-019）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）

## 场景拆解与适用边界：从需求到证据：电池充电验收标准与追…（D03-new-019）

这是一页可以照着执行的「从需求到证据：电池充电验收标准与追踪矩阵」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）。对 STM32G4 ADC/I2C / ESP32-S3 ADC /… 而言，特别要检查充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）。

场景补充（battery-charge-acceptance）：对象为 STM32G4 ADC/I2C / ESP32-S3 ADC /…，当前核验版本与日期是 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。执行时只开放必要目录与工具，敏感数据先脱敏，预算按评审工时、回归测试时间与代理上下文 token 预算（D03-new-019） 记录（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）。

## 关键要点（8 条）（D03-new-019）

1. **范围与完成定义。** 处理「从需求到证据：电池充电验收标准与追踪矩阵」时先把完成定义落成可执行条件：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；改动范围限定在锂电池充电与保护的规格、实现、测试与验收证据（D03-new-019），不顺手重构无关模块。记录 D03-new-019 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D03-new-019）。
2. **输入证据与上下文。** 整理「从需求到证据：电池充电验收标准与追踪矩阵」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据…，按需层只给与 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据全部排除。本页输入标识 battery-charge-acceptance，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 事实层先锁定版本前提（STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…），再引用 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 与 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；旧文章与当前官方文档冲突时以当前官方文档和可复现实验为准（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）。核验口径 D03-new-019：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 落地「从需求到证据：电池充电验收标准与追踪矩阵」的步骤是预检 → 最小改动 → `idf.py set-target esp32s3 && idf.py build` 验证 → 归档证据；`git diff --stat && git diff --check && idf.py…` 用来确认工作区干净与基线可复现，单步只改一个变量。步骤记录 D03-new-019：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 对「从需求到证据：电池充电验收标准与追踪矩阵」的验收把完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作转成可执行断言或观测步骤，预期值、实测值、差异与三态结论（通过/需复核/驳回）写入规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）。通过标准（D03-new-019）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限做一次故障注入，确认失败可复现且修复真实生效（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）。反例记录（D03-new-019）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）。边界记录（D03-new-019）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /… 未退化后再切换并保留回滚路径（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）。复查安排（D03-new-019）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）。

### 规格模板：验收标准与追踪矩阵（D03-new-019）

```gherkin
Feature: 从需求到证据：电池充电 验收标准与追踪矩阵（D03-new-019）
  Scenario: 正常路径（AC-01）
    Given STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC 已按 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻… 接线并记录 SDK/手册版本
    When 运行 idf.py set-target esp32s3 && idf.py build 并触发 锂电池充电与保护 场景
    Then 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作
    And 保存命令输出、退出码与证据文件到记录 D03-new-019 对应目录
  Scenario: 边界与故障（AC-02）
    Given 注入 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护…
    When 重复执行 50 次并记录时间戳
    Then 失败可复现且修复后回归通过
    And 需求 ID REQ-019 与测试 ID 在追踪矩阵中双向可查
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-019）

| 阶段 | 「从需求到证据：电池充电验收标准与追踪矩阵」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC），手册：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF… | 记录 D03-new-019 |
| Plan | 先核对 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-019 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-019 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-019 |
| Verify | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…；人工复核充电截止电压超规格、NTC 未接或阻值范围错… | 记录 D03-new-019 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚、保护板与电池连接器（D03-new-019） |
| 寄存器/地址/位域 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置（D03-new-019） |
| 时序约束 | 单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45 °C，终止电流 0.05C（D03-new-019） |
| 手册依据与版本 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO 文档（D03-new-019） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-019） |

## 核对矩阵：从需求到证据：电池充电验收标准与追…（D03-new-019）

| 检查维度 | 「从需求到证据：电池充电验收标准与追踪矩阵」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-019） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-019） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-019） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D03-new-019 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-019 |

## 失败样例（D03-new-019）

1. **误区（D03-new-019）：** 在「从需求到证据：电池充电验收标准与追踪矩阵」中把「为锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3…」当口号，没有写成可执行验收标准（D03-new-019）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D03-new-019）：** 处理「从需求到证据：电池充电验收标准与追踪矩阵」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D03-new-019）；**纠正：** 为 D03-new-019 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-019）：** 撰写「从需求到证据：电池充电验收标准与追踪矩阵」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-new-019）；**纠正：** 回到 D03-new-019 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-new-019）：** 推进「从需求到证据：电池充电验收标准与追踪矩阵」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-019）；**纠正：** 对 D03-new-019 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-019）：** 交付「从需求到证据：电池充电验收标准与追踪矩阵」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-019）；**纠正：** 为 D03-new-019 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D03-new-019）

- [ ] 已写明「从需求到证据：电池充电验收标准与追踪矩阵」的范围、禁止项与完成定义（D03-new-019）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）

## 延伸阅读（D03-new-019）

- 配套深化页：[r04-deepen-019-battery-charge-acceptance-compliance-evidence.md](r04-deepen-019-battery-charge-acceptance-compliance-evidence.md)
- 同模块关联：[r04-008-pwm-deadtime-adr.md](r04-008-pwm-deadtime-adr.md)（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）

## 来源与核验日期（D03-new-019）

以下来源用于「从需求到证据：电池充电验收标准与追踪矩阵」口径核对（记录 D03-new-019），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-019）（补充：见「从需求到证据：电池充电验收标准与追踪矩阵」）

---

**上一篇**：[锂电池充电与保护 ADR 架构决策记录撰写指南](./r04-018-battery-charge-adr.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[电池充电项目测试计划与红绿记录字段与判定表](./r04-020-battery-charge-testplan.md)
