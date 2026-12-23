---
title: "锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试"
description: "核对 H 桥 PWM、电流采样、编码器计数、PID 限幅与堵转保护；结合锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）给出可执行步骤、模板、反例与验收证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d15", "嵌入式与硬件开发场景", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO 文档"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试

本页从工程落地角度拆解「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」，把「核对 H 桥 PWM、电流采样、编码器计数、PID 限幅与堵转保护；结合锂电池充电与保护…」转成可执行的输入、动作、产物与证据，覆盖 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…。本页记录 D15-new-007：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 本页信息卡：锂电池充电与保护场景下的电机驱动…（D15-new-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D15-new-007 |
| 主题焦点 | 核对 H 桥 PWM、电流采样、编码器计数、PID 限幅与堵转保护；结合锂电池充电与保护（STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC）给出可执行步骤、模板… · 记录 D15-new-007 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D15-new-007 · 记录 D15-new-007 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D15-new-007 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D15-new-007 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D15-new-007） · 记录 D15-new-007 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D15-new-007 |

## 可核验事实清单（10 项）（D15-new-007）

- **事实 1：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- **事实 2：** nRF52840 SAADC 支持多通道扫描、可编程增益与参考选择，用于电池/温度采样（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- **事实 3：** ESP-IDF ESP32-S3 ADC oneshot 文档可用于 VBAT 分压与 NTC 电压的周期采样（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- **事实 4：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- **事实 5：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- **事实 6：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- **事实 7：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- **事实 8：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1745/4095、Vref 3300 mV 换算约 1406 mV；PWM 周期 2841 tick、占空比 334‰ 对应比较值 949（D15-new-007）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）

## 场景拆解与适用边界：锂电池充电与保护场景下的电机驱动…（D15-new-007）

这是一页可以照着执行的「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」记录：先看事实锚点与边界，再运行示例，最后用检查清单逐项签字。

本页 motor-driver-foc 强调证据层级：编译通过不等于测试通过，主机模型通过也不等于上板通过；涉及核对 H 桥 PWM、电流采样、编码器计数、PID 限幅与堵转保护；结合锂电池充电与保护… 的寄存器、时序或电气参数必须回到 STM32G4 参考手册 RM0440 核对并标注验证方式（D15-new-007）。

若本页 motor-driver-foc 的检查结果与预期不一致，按三步处理：保存失败现场 → 对照 STM32G4 参考手册 RM0440 核对版本/章节 → 用 idf.py set-target esp32s3 && idf.py build 构造最小回归断言。修复后在记录 D15-new-007 中写明旧结论、新结论与复查日期。

## 关键结论与口径（D15-new-007）

1. **范围与完成定义。** 把「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D15-new-007 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D15-new-007）。
2. **输入证据与上下文。** 为「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」准备证据索引时，先列 STM32G4 参考手册 RM0440 的版本/章节/日期与本地仓库路径，再把 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 作为必带事实，避免整本手册倾倒进上下文。本页输入标识 motor-driver-foc，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；寄存器/配置项按 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）。核验口径 D15-new-007：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 执行「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」时先把核对 H 桥 PWM、电流采样、编码器计数、PID 限幅与堵转保护；结合锂电池充电与保护… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D15-new-007：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）。通过标准（D15-new-007）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）。
6. **失败模式与纠偏。** 反例排查从规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件开始：若只保留成功日志、删测试或关闭警告换取“变绿”，立即恢复现场并回到 STM32G4 参考手册 RM0440 核对版本（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）。反例记录（D15-new-007）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）。边界记录（D15-new-007）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）。
8. **归档复查与迁移。** 跨芯片、SDK、模型或工具版本迁移前，重跑 `idf.py set-target esp32s3 && idf.py build` 与关键边界样例，确认验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 STM32G4 ADC/I2C / ESP32-S3 ADC /… 未退化后再切换并保留回滚路径（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）。复查安排（D15-new-007）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）。

### 数据手册协作任务书与硬件核对（D15-new-007）

```markdown
#  嵌入式任务书（D15-new-007）
- 芯片/封装/版本：STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（实际型号、封装与板卡 revision 在任务卡中填写具体值）
- 一手来源：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO 文档
- 引脚与复用：VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚、保护板与电池连接器
- 寄存器/地址/位域：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置
- 时序/电气约束：单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45 °C，终止电流 0.05C
- 任务：核对 H 桥 PWM、电流采样、编码器计数、PID 限幅与堵转保护；结合 锂电池充电与保护（STM32G4 ADC…
- 验收证据：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作
- 禁止：未标注手册版本的寄存器地址、凭记忆编造 API、跳过上板证据
- 核验命令：idf.py set-target esp32s3 && idf.py build
```

| 核对项 | 官方依据（章节/版本/日期） | 证据形式 | 状态（D15-new-007） |
| --- | --- | --- | --- |
| 引脚/复用 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF… | 原理图+寄存器读回 | 记录 D15-new-007 |
| 寄存器/位域 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO… | 手册章节+头文件对照 | 待上板核对 |
| 时序/电气 | 单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45 °C… | 示波器/逻辑分析仪 | 主机模型与上板分开标注 |
| 风险与边界 | 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限 | 反例与故障注入 | 记录 D15-new-007 |

## 检查维度对照：锂电池充电与保护场景下的电机驱动…（D15-new-007）

| 检查维度 | 「锂电池充电与保护场景下的电机驱动、编码器与 FOC…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D15-new-007） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D15-new-007） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D15-new-007） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D15-new-007 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D15-new-007 |

## 误区与纠正（D15-new-007）

1. **误区（D15-new-007）：** 在「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」中把「核对 H 桥 PWM、电流采样、编码器计数、PID 限幅与堵转保护；结合…」当口号，没有写成可执行验收标准（D15-new-007）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D15-new-007）：** 处理「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D15-new-007）；**纠正：** 为 D15-new-007 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D15-new-007）：** 撰写「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D15-new-007）；**纠正：** 回到 D15-new-007 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D15-new-007）：** 推进「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」时放任范围扩张、密钥进入上下文或无关文件被改写（D15-new-007）；**纠正：** 对 D15-new-007 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D15-new-007）：** 交付「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」时只记录成功结果，不保存失败尝试、耗时与成本口径（D15-new-007）；**纠正：** 为 D15-new-007 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 验收检查清单（D15-new-007）

- [ ] 已写明「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」的范围、禁止项与完成定义（D15-new-007）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）

## 深化与延伸（D15-new-007）

- 配套深化页：[r04-deepen-007-motor-driver-foc-cost.md](r04-deepen-007-motor-driver-foc-cost.md)
- 同模块关联：[r04-002-datasheet-reading.md](r04-002-datasheet-reading.md)（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- 跨模块阅读 D18：[r04-001-task-brief-tpl.md](../d18-checklists-templates/r04-001-task-brief-tpl.md)（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）

## 来源与核验日期（D15-new-007）

以下来源用于「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID…」口径核对（记录 D15-new-007），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-007）（补充：见「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-007）

---

**上一篇**：[Buck/LDO 电源树与上电时序核对：ADC 采样校准实战](./r04-006-power-rail-design.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收](./r04-008-battery-bms.md)
