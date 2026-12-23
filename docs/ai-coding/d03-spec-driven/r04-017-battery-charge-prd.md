---
title: "PRD 规格包模板：电池充电驱动规格包"
description: "为锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）编写 PRD 规格包：背景目标、非目标、范围、约束与风险；寄存器/引脚/时序逐条附官方手册章节与版本（核验日期 2026-12-16）。"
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

# PRD 规格包模板：电池充电驱动规格包

围绕「PRD 规格包模板：电池充电驱动规格包」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「为锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…」。本页记录 D03-new-017：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 场景锚点与输入事实：PRD 规格包模板：电池充电驱动规格…（D03-new-017）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D03-new-017 |
| 主题焦点 | 为锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）编写 PRD 规格包：背景目标、非目标、范围、约束与风险；寄存器/引脚… · 记录 D03-new-017 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D03-new-017 · 记录 D03-new-017 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D03-new-017 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-new-017 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D03-new-017） · 记录 D03-new-017 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-new-017 |

## 具体事实（10 项）（D03-new-017）

- **事实 1：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- **事实 2：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- **事实 3：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- **事实 4：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- **事实 5：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- **事实 6：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- **事实 7：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- **事实 8：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 580/4095、Vref 3300 mV 换算约 467 mV；PWM 周期 1676 tick、占空比 771‰ 对应比较值 1292（D03-new-017）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）

## 场景拆解与适用边界：PRD 规格包模板：电池充电驱动规格…（D03-new-017）

用「PRD 规格包模板：电池充电驱动规格包」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

本页 battery-charge-prd 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及为锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC /… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D03-new-017）。

对 battery-charge-prd 的后续维护：关注 STM32G4 参考手册 RM0440 的版本更新与条款变化，定期检查充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限相关反例是否仍能复现；若工具、模型或芯片变更，先更新本页事实表与来源日期，再同步模板（D03-new-017）。

## 关键要点（8 条）（D03-new-017）

1. **范围与完成定义。** 在「PRD 规格包模板：电池充电驱动规格包」开始前固定范围：对象是 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，验收以「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」为唯一完成定义，超出部分记录到后续清单。记录 D03-new-017 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D03-new-017）。
2. **输入证据与上下文。** 为「PRD 规格包模板：电池充电驱动规格包」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 battery-charge-prd，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；寄存器/配置项按 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「PRD 规格包模板：电池充电驱动规格包」）。核验口径 D03-new-017：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 执行「PRD 规格包模板：电池充电驱动规格包」时先把为锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC /… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D03-new-017：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「PRD 规格包模板：电池充电驱动规格包」）。通过标准（D03-new-017）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「PRD 规格包模板：电池充电驱动规格包」）。
6. **失败模式与纠偏。** 重点检查充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限与规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件：前者影响功能正确性，后者影响可追溯性与验收有效性，两者都应有对应检查项或测试用例（补充：见「PRD 规格包模板：电池充电驱动规格包」）。反例记录（D03-new-017）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「PRD 规格包模板：电池充电驱动规格包」）。
7. **权限数据与成本边界。** 成本口径按评审工时、回归测试时间与代理上下文 token 预算（D03-new-017） 记录；调用量或工时超限时先压缩上下文、缩小任务或切换更小模型，而不是无上限重试（补充：见「PRD 规格包模板：电池充电驱动规格包」）。边界记录（D03-new-017）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /… 未退化后再切换并保留回滚路径（补充：见「PRD 规格包模板：电池充电驱动规格包」）。复查安排（D03-new-017）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「PRD 规格包模板：电池充电驱动规格包」）。

### 规格模板：PRD 规格包（D03-new-017）

```markdown
# PRD 规格包（D03-new-017）：PRD 规格包模板：电池充电驱动规格包
## 背景与目标
- 目标：锂电池充电与保护 在 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC 上可重复验证
- 非目标：不修改与「为 锂电池充电与保护（STM32G4 ADC/I2C /…」无关的模块
## 需求与事实
- 引脚/电气：VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…
- 寄存器/外设：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO…
- 手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…
- 时序：单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45 °C…
## 约束、风险与范围
- 只改允许目录；风险清单：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限
- 数据与权限：不外发固件与密钥，不可逆操作人工确认
## 验收与交付
- 主验证命令 `idf.py set-target esp32s3 && idf.py build`；证据：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…
```

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-new-017）

| 阶段 | 「PRD 规格包模板：电池充电驱动规格包」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC），手册：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF… | 记录 D03-new-017 |
| Plan | 先核对 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-new-017 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-new-017 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-new-017 |
| Verify | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…；人工复核充电截止电压超规格、NTC 未接或阻值范围错… | 记录 D03-new-017 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚、保护板与电池连接器（D03-new-017） |
| 寄存器/地址/位域 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置（D03-new-017） |
| 时序约束 | 单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45 °C，终止电流 0.05C（D03-new-017） |
| 手册依据与版本 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO 文档（D03-new-017） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-new-017） |

## 核对矩阵：PRD 规格包模板：电池充电驱动规格…（D03-new-017）

| 检查维度 | 「PRD 规格包模板：电池充电驱动规格包」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-new-017） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-new-017） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-new-017） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D03-new-017 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-new-017 |

## 失败样例（D03-new-017）

1. **误区（D03-new-017）：** 在「PRD 规格包模板：电池充电驱动规格包」中把「为锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3…」当口号，没有写成可执行验收标准（D03-new-017）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D03-new-017）：** 处理「PRD 规格包模板：电池充电驱动规格包」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D03-new-017）；**纠正：** 为 D03-new-017 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-new-017）：** 撰写「PRD 规格包模板：电池充电驱动规格包」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-new-017）；**纠正：** 回到 D03-new-017 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-new-017）：** 推进「PRD 规格包模板：电池充电驱动规格包」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-new-017）；**纠正：** 对 D03-new-017 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-new-017）：** 交付「PRD 规格包模板：电池充电驱动规格包」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-new-017）；**纠正：** 为 D03-new-017 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D03-new-017）

- [ ] 已写明「PRD 规格包模板：电池充电驱动规格包」的范围、禁止项与完成定义（D03-new-017）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）

## 延伸阅读（D03-new-017）

- 配套深化页：[r04-deepen-017-battery-charge-prd-version-log.md](r04-deepen-017-battery-charge-prd-version-log.md)
- 同模块关联：[r04-002-adc-sample-prd.md](r04-002-adc-sample-prd.md)（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「PRD 规格包模板：电池充电驱动规格包」）

## 来源与核验日期（D03-new-017）

以下来源用于「PRD 规格包模板：电池充电驱动规格包」口径核对（记录 D03-new-017），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-017）（补充：见「PRD 规格包模板：电池充电驱动规格包」）

---

**上一篇**：[锂电池充电与保护接口契约规格：规格与验收](./r04-016-battery-charge-contract.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[锂电池充电与保护 ADR 架构决策记录撰写指南](./r04-018-battery-charge-adr.md)
