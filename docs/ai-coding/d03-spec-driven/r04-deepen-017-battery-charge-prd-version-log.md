---
title: "深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志"
description: "版本化变更日志：围绕「PRD 规格包模板：电池充电驱动规格包」补规格变更、证据链、追踪矩阵与反例（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r04-017-battery-charge-prd.md"
manual_ref: "STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO 文档"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ADR 官方索引 · https://adr.github.io/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Gherkin 参考 · https://cucumber.io/docs/gherkin/ · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# PRD 规格包模板：电池充电驱动规格包——版本化变更日志

「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」的讨论对象是 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。本页记录 D03-deepen-017：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 本页信息卡：深化：PRD 规格包模板…（D03-deepen-017）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D03-deepen-017 |
| 主题焦点 | 版本化变更日志：围绕「PRD 规格包模板：电池充电驱动规格包」补规格变更、证据链、追踪矩阵与反例 · 记录 D03-deepen-017 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D03-deepen-017 · 记录 D03-deepen-017 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D03-deepen-017 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D03-deepen-017 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D03-deepen-017） · 记录 D03-deepen-017 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D03-deepen-017 |

## 可核验事实清单（10 项）（D03-deepen-017）

- **事实 1：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- **事实 2：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- **事实 3：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- **事实 4：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- **事实 5：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- **事实 6：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- **事实 7：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- **事实 8：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 593/4095、Vref 3300 mV 换算约 477 mV；PWM 周期 1689 tick、占空比 784‰ 对应比较值 1324（D03-deepen-017）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）

## 场景拆解与适用边界：深化：PRD 规格包模板…（D03-deepen-017）

用「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」完成一次闭环交付，需要同时照顾参数正确、证据可追溯与权限可控；下面按这三点组织内容。

从风险控制看，充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限必须前置检查；同时要防止规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）。

页面 D03-deepen-017 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 593/4095、Vref 3300 mV → 477 mV；周期 1689 tick、占空比 784‰ → 比较值 1324；4889 mA 经 49 mΩ 检流 → 2395 mV；输入 2989 token、输出 389 token 按 0.30/1.20 美元每百万 token 估算 \$0.001363。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）。

## 关键结论与口径（D03-deepen-017）

1. **范围与完成定义。** 在「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」开始前固定范围：对象是 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，验收以「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」为唯一完成定义，超出部分记录到后续清单。记录 D03-deepen-017 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D03-deepen-017）。
2. **输入证据与上下文。** 把 STM32G4 参考手册 RM0440 的官方章节与本地命令输出放在同一证据目录，按 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840… 的版本过滤；与版本化变更日志：围绕「PRD 规格包模板：电池充电驱动规格包」补规格变更、证据链… 无关的长日志先裁剪成带路径的索引。本页输入标识 battery-charge-prd-version-log，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；寄存器/配置项按 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）。核验口径 D03-deepen-017：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 把复现命令写成脚本并固定顺序：`git diff --stat && git diff --check && idf.py…` 采集基线，修改后执行 `idf.py set-target esp32s3 && idf.py build` 比较修复前后输出，失败则回退到上一可复现点（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）。步骤记录 D03-deepen-017：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）。通过标准（D03-deepen-017）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）。反例记录（D03-deepen-017）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）。
7. **权限数据与成本边界。** 把权限、脱敏与预算检查写入任务书与 hooks 门禁；不可逆操作（eFuse、量产烧录、写保护、签名密钥使用）必须人工确认并留痕（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）。边界记录（D03-deepen-017）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /… 未退化后再切换并保留回滚路径（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）。复查安排（D03-deepen-017）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）。

### 规格模板：PRD 规格包（D03-deepen-017）

```markdown
# PRD 规格包（D03-deepen-017）：深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志
## 背景与目标
- 目标：锂电池充电与保护 在 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC 上可重复验证
- 非目标：不修改与「版本化变更日志：围绕「PRD 规格包模板…」无关的模块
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

### Spec→Plan→Tasks→Implement→Verify 与手册核对（D03-deepen-017）

| 阶段 | 「深化：PRD 规格包模板：电池充电驱动规格包——版本…」产物 | 记录 |
| --- | --- | --- |
| Spec | 规格对象：锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC），手册：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF… | 记录 D03-deepen-017 |
| Plan | 先核对 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840… 与官方章节/版本，无法核验标待上板/待手册核对 | 记录 D03-deepen-017 |
| Tasks | 拆成接线/寄存器/时序/测试 4 类小任务，验收命令 `idf.py set-target esp32s3 && idf.py build` | 记录 D03-deepen-017 |
| Implement | 仅改允许目录，保留 diff、失败日志与版本说明 | 记录 D03-deepen-017 |
| Verify | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…；人工复核充电截止电压超规格、NTC 未接或阻值范围错… | 记录 D03-deepen-017 |

| 寄存器/引脚/时序项 | 官方手册章节与版本（2026-12-16 核对） |
| --- | --- |
| 引脚与复用 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚、保护板与电池连接器（D03-deepen-017） |
| 寄存器/地址/位域 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置（D03-deepen-017） |
| 时序约束 | 单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45 °C，终止电流 0.05C（D03-deepen-017） |
| 手册依据与版本 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO 文档（D03-deepen-017） |
| 上板验证状态 | 主机模型/静态核对不等于上板；波形、寄存器读回与电气参数需在目标板复核并归档（D03-deepen-017） |

## 检查维度对照：深化：PRD 规格包模板…（D03-deepen-017）

| 检查维度 | 「深化：PRD 规格包模板：电池充电驱动规格包——版本化变…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D03-deepen-017） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D03-deepen-017） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D03-deepen-017） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D03-deepen-017 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D03-deepen-017 |

## 失败样例（D03-deepen-017）

1. **误区（D03-deepen-017）：** 在「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」中把「版本化变更日志：围绕「PRD 规格包模板：电池充电驱动规格包」补规格变更…」当口号，没有写成可执行验收标准（D03-deepen-017）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D03-deepen-017）：** 处理「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D03-deepen-017）；**纠正：** 为 D03-deepen-017 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D03-deepen-017）：** 撰写「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D03-deepen-017）；**纠正：** 回到 D03-deepen-017 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D03-deepen-017）：** 推进「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」时放任范围扩张、密钥进入上下文或无关文件被改写（D03-deepen-017）；**纠正：** 对 D03-deepen-017 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D03-deepen-017）：** 交付「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」时只记录成功结果，不保存失败尝试、耗时与成本口径（D03-deepen-017）；**纠正：** 为 D03-deepen-017 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 签字清单（D03-deepen-017）

- [ ] 已写明「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」的范围、禁止项与完成定义（D03-deepen-017）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）

## 深化与延伸（D03-deepen-017）

- 基础页：[r04-017-battery-charge-prd.md](r04-017-battery-charge-prd.md)
- 同模块关联：[r04-deepen-018-battery-charge-adr-template-trim.md](r04-deepen-018-battery-charge-adr-template-trim.md)（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- 跨模块阅读 D06：[r04-001-adc-unit-tests.md](../d06-ai-testing/r04-001-adc-unit-tests.md)（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）

## 来源与核验日期（D03-deepen-017）

以下来源用于「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日…」口径核对（记录 D03-deepen-017），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- ADR 官方索引：[https://adr.github.io/](https://adr.github.io/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）
- Gherkin 参考：[https://cucumber.io/docs/gherkin/](https://cucumber.io/docs/gherkin/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-017）（补充：见「深化：PRD 规格包模板：电池充电驱动规格包——版本化变更日志」）

---

**上一篇**：[锂电池充电与保护接口契约规格：规格与验收——跨团队规格交接](./r04-deepen-016-battery-charge-contract-handoff-spec.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[锂电池充电与保护 ADR 架构决策记录撰写指南——模板裁剪与复用](./r04-deepen-018-battery-charge-adr-template-trim.md)
