---
title: "电池充电项目 测试计划与红绿记录 字段与判定表"
description: "为 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）编写 测试计划与红绿记录：测试层级、故障注入、夹具与回归门禁；寄存器/引脚/时序逐条附官方手册章节与版本（第2层 R04，核验日期 2026-12-16）。"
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

# 电池充电项目 测试计划与红绿记录 字段与判定表

这是一页可以照着执行的「电池充电项目 测试计划与红绿记录 字段与判定表」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。 本页记录 D03-new-020：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 本页事实锚点：电池充电项目 测试计划与红绿记录…（D03-new-020）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D03-new-020 |
| 主题焦点 | 为 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）编写 测试计划与红绿记录：测试层级、故障注入、夹具与回归门禁；寄存器/引脚… · 记录 D03-new-020 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D03-new-020 · 记录 D03-new-020 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D03-new-020 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-020 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D03-new-020） · 记录 D03-new-020 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-020 |

## 可核验事实清单（D03-new-020）

- **事实 1：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- **事实 2：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- **事实 3：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- **事实 4：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- **事实 5：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- **事实 6：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- **事实 7：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- **事实 8：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 871/4095、Vref 3300 mV 换算约 701 mV；PWM 周期 1967 tick、占空比 261‰ 对应比较值 513（D03-new-020）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）

## 场景拆解与适用边界：电池充电项目 测试计划与红绿记录…（D03-new-020）

本页从工程落地角度拆解「电池充电项目 测试计划与红绿记录 字段与判定表」，把「为 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC /…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 ADC/I2C / ESP32-S3 ADC /…。

交付证据应包括命令、版本、diff、失败日志与复核日期（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）。对 STM32G4 ADC/I2C / ESP32-S3 ADC /… 而言，特别要检查 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限 与 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 是否已有对应检查项；无法自动验证的部分写明人工步骤与责任人（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）。

若本页 battery-charge-testplan 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D03-new-020 中写明旧结论、新结论与复查日期。

## 核心操作要点（D03-new-020）

1. **范围与完成定义。** 把「电池充电项目 测试计划与红绿记录 字段与判定表」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。 记录 D03-new-020 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为 锂电池充电与保护 的规格、实现、测试与验收证据（D03-new-020）。
2. **输入证据与上下文。** 为「电池充电项目 测试计划与红绿记录 字段与判定表」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 battery-charge-testplan，来源锚点 STM32G4 参考手册 RM0440，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 把「电池充电项目 测试计划与红绿记录 字段与判定表」的易变事实（价格、版本、寄存器、API、库行为）全部标注核验日期 2026-12-16 与适用版本，禁止把某一时点信息写成永久结论。 核验口径 D03-new-020：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 为 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC /… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D03-new-020：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 以 `idf.py set-target esp32s3 && idf.py build` 为主验证命令，记录 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /…，并把未覆盖边界、人工复核项与原始日志一并归档（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）。 通过标准（D03-new-020）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限 做一次故障注入，确认失败可复现且修复真实生效（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）。 反例记录（D03-new-020）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）。 边界记录（D03-new-020）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）。
8. **归档复查与迁移。** 交付后写清「电池充电项目 测试计划与红绿记录 字段与判定表」的适用边界、为 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC /… 的遗留项与下次复查日期，把有效做法回写团队模板与检查清单。 复查安排（D03-new-020）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）。

### 规格模板：测试计划与红绿记录（D03-new-020）

```yaml
# R04 测试计划与红绿记录（D03-new-020）
test_plan_id: R04-TP-020
target: "锂电池充电与保护 / STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC"
levels:
  - name: unit_host_model
    cmd: "python3 -m pytest -q"
    red: "首版断言失败，保存 rc=1 与失败尾行"
    green: "最小修复后全部通过，保存 rc=0"
  - name: integration
    cmd: "idf.py set-target esp32s3 && idf.py build"
    evidence: "完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作"
fault_injection:
  - scenario: "充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限"
    expected: "返回约定错误码，不静默继续运行"
regression_gate:
  required: [exit_code_0, evidence_archived, no_secret_in_log]
  source_check: "STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（2026-12-16）"
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-020）

| 阶段 | 「电池充电项目 测试计划与红绿记录 字段与判定表」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC），手册：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF… | 记录 D03-new-020 |
| Plan | 先核对 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-020 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-020 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-020 |
| Verify | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…；人工复核 充电截止电压超规格、NTC 未接或阻值范围错… | 记录 D03-new-020 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚、保护板与电池连接器（D03-new-020） |
| 寄存器/地址/位域 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置（D03-new-020） |
| 时序约束 | 单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45 °C，终止电流 0.05C（D03-new-020） |
| 手册依据与版本 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO 文档（D03-new-020） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-020） |

## 判定矩阵与证据：电池充电项目 测试计划与红绿记录…（D03-new-020）

| 检查维度 | 「电池充电项目 测试计划与红绿记录 字段与判定表」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-020） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-020） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-020） |
| 风险样例 | 是否覆盖 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D03-new-020 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-020 |

## 反模式提醒（D03-new-020）

1. **误区（D03-new-020）：** 在「电池充电项目 测试计划与红绿记录 字段与判定表」中把「为 锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3…」当口号，没有写成可执行验收标准（D03-new-020）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D03-new-020）：** 处理「电池充电项目 测试计划与红绿记录 字段与判定表」时忽略 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D03-new-020）；**纠正：** 为 D03-new-020 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-020）：** 撰写「电池充电项目 测试计划与红绿记录 字段与判定表」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-new-020）；**纠正：** 回到 D03-new-020 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-new-020）：** 推进「电池充电项目 测试计划与红绿记录 字段与判定表」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-020）；**纠正：** 对 D03-new-020 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-020）：** 交付「电池充电项目 测试计划与红绿记录 字段与判定表」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-020）；**纠正：** 为 D03-new-020 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D03-new-020）

- [ ] 已写明「电池充电项目 测试计划与红绿记录 字段与判定表」的范围、禁止项与完成定义（D03-new-020）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已为 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）

## 关联页面（D03-new-020）

- 同模块关联：[r04-011-buck-power-contract.md](r04-011-buck-power-contract.md)（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）

## 来源与核验日期（D03-new-020）

以下来源用于「电池充电项目 测试计划与红绿记录 字段与判定表」口径核对（记录 D03-new-020），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-020）（补充：见「电池充电项目 测试计划与红绿记录 字段与判定表」）
