---
title: "深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘"
description: "成本与配额复盘：围绕「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」补充锂电池充电与保护场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d15", "嵌入式与硬件开发场景", "battery-charge"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d15-embedded-hardware/r04-007-motor-driver-foc.md"
manual_ref: "STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO 文档"
sources:
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel IIO 子系统文档 · https://docs.kernel.org/iio/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘

围绕「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」，下面给出可直接复制的示例、参数表、反例与验收口径，核心焦点是「成本与配额复盘：围绕「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」补充…」。本页记录 D15-deepen-007：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…」，核验日期 2026-12-16。

## 对象、参数与验收锚点：深化：锂电池充电与保护场景下的电机驱…（D15-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（锂电池充电与保护） · 记录 D15-deepen-007 |
| 主题焦点 | 成本与配额复盘：围绕「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」补充锂电池充电与保护场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D15-deepen-007 |
| 关键参数/锚点 | VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45…；记录 D15-deepen-007 · 记录 D15-deepen-007 |
| 寄存器/事实/环境 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档… · 记录 D15-deepen-007 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D15-deepen-007 |
| 验收指标 | 完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作；证据可追溯到需求编号与官方手册章节（D15-deepen-007） · 记录 D15-deepen-007 |
| 适用版本/核验日期 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D15-deepen-007 |

## 数据与来源事实（D15-deepen-007）

- **事实 1：** Linux IIO 子系统通过 sysfs/字符设备暴露 ADC 通道，适合 Linux 板监控电池电压（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- **事实 2：** 单节锂离子电池恒压 4.2 V，充电电流按容量 0.5C 设定并记录容量与温度（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- **事实 3：** NTC 温度窗口 0–45 °C 为常见充电允许范围，需按所选电池数据手册确认（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- **事实 4：** 终止电流 0.05C 与 CC→CV 切换点以充电 IC 数据手册和电池规格书为准（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- **事实 5：** 反接与 NTC 开路注入必须触发 FAULT 并在日志中记录故障码（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- **事实 6：** 文档核验日期 2026-12-16，适用 STM32G4 RM0440、nRF52840 PS、ESP-IDF v5.x 与 Linux 6.x IIO 文档（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- **事实 7：** STM32G4 ADC 可按通道序列采样 VBAT 分压与 NTC 电压，必要时配合 DMA 搬运（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- **事实 8：** STM32G4 I2C 外设可读写充电 IC 的配置与状态寄存器，需注明 7 位地址（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1758/4095、Vref 3300 mV 换算约 1416 mV；PWM 周期 2854 tick、占空比 347‰ 对应比较值 990（D15-deepen-007）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 STM32G4 参考手册 RM0440（https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf），核验日期 2026-12-16（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）

## 场景拆解与适用边界：深化：锂电池充电与保护场景下的电机驱…（D15-deepen-007）

本页处理「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」中的具体环节——「成本与配额复盘：围绕「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」补充…」，所有建议都落到命令、表格、代码块或检查项上。

团队复用时，把 motor-driver-foc-cost 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件与成本口径评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-007），避免同类问题在 STM32G4 ADC/I2C / ESP32-S3 ADC /… 上重复出现。

记录 D15-deepen-007 的复核提示：把 STM32G4 参考手册 RM0440 的章节号、本地命令输出与失败样本放进同一证据目录；涉及成本与配额复盘：围绕「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」补充… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 motor-driver-foc-cost。

## 方法要点（8 条）（D15-deepen-007）

1. **范围与完成定义。** 把「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」当作一次可回滚的小工程：目标、禁止项与回滚点先写入任务卡，再启动任何命令或补丁。记录 D15-deepen-007 的对象为 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840…，范围为锂电池充电与保护的规格、实现、测试与验收证据（D15-deepen-007）。
2. **输入证据与上下文。** 上下文从 STM32G4 参考手册 RM0440 和当前工作区状态构建：先贴版本输出与文件清单，再按需引用与成本与配额复盘：围绕「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」补充… 直接相关的行号窗口。本页输入标识 motor-driver-foc-cost，来源锚点 STM32G4 参考手册 RM0440，禁止噪声未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 参数与事实以 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压… 为准，写明单位、位宽与量纲（ms/µs、kHz/MHz、‰/%、十六进制位域）；涉及寄存器时按 ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置；手册依据… 核对复位值与写后读回（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）。核验口径 D15-deepen-007：参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚…；单节 4.2 V 恒压…；手册依据 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 执行「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」时先把成本与配额复盘：围绕「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」补充… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。步骤记录 D15-deepen-007：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」的通过标准不是“能跑”，而是完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。通过标准（D15-deepen-007）：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作…；证据形态规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（锂电池充电与保护）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）。
6. **失败模式与纠偏。** 最常见失误是把充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限当成小问题跳过，结果在 STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）。反例记录（D15-deepen-007）：充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限；次级风险规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）。
7. **权限数据与成本边界。** 权限按最小授权处理：只开放完成「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」所需的目录、工具与网络端点，写操作与命令执行保留审批，敏感路径与密钥不进入上下文。边界记录（D15-deepen-007）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）。
8. **归档复查与迁移。** 本页结论只适用于已核验的 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…；升级后先做小样本回归，再更新页面事实、来源日期与相关模板（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）。复查安排（D15-deepen-007）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）。

### 数据手册协作任务书与硬件核对（D15-deepen-007）

```markdown
#  嵌入式任务书（D15-deepen-007）
- 芯片/封装/版本：STM32G4 ADC/I2C / ESP32-S3 ADC / nRF52840 SAADC（实际型号、封装与板卡 revision 在任务卡中填写具体值）
- 一手来源：STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux IIO 文档
- 引脚与复用：VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT 状态脚、保护板与电池连接器
- 寄存器/地址/位域：ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO；nRF52840 SAADC 通道与增益配置
- 时序/电气约束：单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45 °C，终止电流 0.05C
- 任务：成本与配额复盘：围绕「锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试」补充 锂电池充电与保护…
- 验收证据：完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压/过流保护阈值动作
- 禁止：未标注手册版本的寄存器地址、凭记忆编造 API、跳过上板证据
- 核验命令：idf.py set-target esp32s3 && idf.py build
```

| 核对项 | 官方依据（章节/版本/日期） | 证据形式 | 状态（D15-deepen-007） |
| --- | --- | --- | --- |
| 引脚/复用 | STM32G4 RM0440 ADC/I2C 章节；nRF52840 产品规格书 SAADC 章节；ESP-IDF… | 原理图+寄存器读回 | 记录 D15-deepen-007 |
| 寄存器/位域 | ADC 采样与阈值比较、I2C/SMBus 充电 IC 配置寄存器、CHG/FAULT 状态 GPIO… | 手册章节+头文件对照 | 待上板核对 |
| 时序/电气 | 单节 4.2 V 恒压，充电电流 0.5C，CC→CV 切换，NTC 温度窗口 0–45 °C… | 示波器/逻辑分析仪 | 主机模型与上板分开标注 |
| 风险与边界 | 充电截止电压超规格、NTC 未接或阻值范围错、反接无保护、散热不足导致温升超限 | 反例与故障注入 | 记录 D15-deepen-007 |

## 风险与证据矩阵：深化：锂电池充电与保护场景下的电机驱…（D15-deepen-007）

| 检查维度 | 「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D15-deepen-007） |
| 事实来源 | 是否标注 STM32G4 参考手册 RM0440 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D15-deepen-007） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D15-deepen-007） |
| 风险样例 | 是否覆盖充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… | 反例、日志或测试用例 | 记录 D15-deepen-007 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D15-deepen-007 |

## 误区与纠正（D15-deepen-007）

1. **误区（D15-deepen-007）：** 在「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID…」中把「成本与配额复盘：围绕「锂电池充电与保护场景下的电机驱动、编码器与 FOC…」当口号，没有写成可执行验收标准（D15-deepen-007）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过完整充放电循环记录电压/电流/温度曲线，注入 NTC 开路/短路与电池反接，核对过压…，留档输出与未覆盖边界。
2. **误区（D15-deepen-007）：** 处理「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID…」时忽略充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 的触发条件，只按顺利路径测试（D15-deepen-007）；**纠正：** 为 D15-deepen-007 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D15-deepen-007）：** 撰写「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID…」时引用未标版本的二手资料或模型自造参数，替代 STM32G4 参考手册 RM0440（D15-deepen-007）；**纠正：** 回到 D15-deepen-007 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D15-deepen-007）：** 推进「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID…」时放任范围扩张、密钥进入上下文或无关文件被改写（D15-deepen-007）；**纠正：** 对 D15-deepen-007 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D15-deepen-007）：** 交付「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D15-deepen-007）；**纠正：** 为 D15-deepen-007 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 自查清单（D15-deepen-007）

- [ ] 已写明「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID…」的范围、禁止项与完成定义（D15-deepen-007）
- [ ] 已核对 STM32G4 参考手册 RM0440 的版本/章节并记录核验日期 2026-12-16（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- [ ] 已确认关键参数 VBUS、VBAT、NTC 热敏电阻分压、充电检流电阻、CHG_STAT/FAULT… 与 STM32G4 ADC/I2C / ESP32-S3 ADC… 实际版本一致（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- [ ] 已为充电截止电压超规格、NTC 未接或阻值范围错、反接无保护… 准备失败注入或反例检查（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- [ ] 已将本页与相关页面互链并在团队模板/记录中归档（D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）

## 关联阅读（D15-deepen-007）

- 基础页：[r04-007-motor-driver-foc.md](r04-007-motor-driver-foc.md)
- 同模块关联：[r04-deepen-012-production-test-evidence.md](r04-deepen-012-production-test-evidence.md)
- 跨模块阅读 D18：[r04-001-task-brief-tpl.md](../d18-checklists-templates/r04-001-task-brief-tpl.md)（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）

## 来源与核验日期（D15-deepen-007）

以下来源用于「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC…」口径核对（记录 D15-deepen-007），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- Linux Kernel IIO 子系统文档：[https://docs.kernel.org/iio/index.html](https://docs.kernel.org/iio/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-007）（补充：见「深化：锂电池充电与保护场景下的电机驱动、编码器与 FOC/PID 调试——成本与配额复盘」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-007）

---

**上一篇**：[Buck/LDO 电源树与上电时序核对：ADC 采样校准实战——检查清单与验收门](./r04-deepen-006-power-rail-design-checklist.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[充电 IC、电量计与 BMS 均衡——面向模拟前端的操作与验收——安全与权限边界](./r04-deepen-008-battery-bms-security.md)
