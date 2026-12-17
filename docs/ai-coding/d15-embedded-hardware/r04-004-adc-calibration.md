---
title: "R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）"
description: "核对参考电压、衰减、采样时间、标定系数与 DMA 缓冲；结合 电量计与电池均衡（nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC）给出可执行步骤、模板、反例与验收证据（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d15", "round/r04", "嵌入式与硬件开发场景", "新写", "bms-gauge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux hwmon 文档"
sources:
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel hwmon 子系统文档 · https://docs.kernel.org/hwmon/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）

「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」不假设读者已记住手册细节，因此把对象 nRF52840 SAADC / STM32G4 ADC+OPAMP /… 的关键寄存器/命令、来源版本与失败样例都写在本页。 本页记录 D15-new-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…」，核验日期 2026-12-16。

## 本页事实锚点：R04 专题：ADC 采样…（D15-new-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC（电量计与电池均衡） · 记录 D15-new-004 |
| 主题焦点 | 核对参考电压、衰减、采样时间、标定系数与 DMA 缓冲；结合 电量计与电池均衡（nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC）给出可执行步骤、模板… · 记录 D15-new-004 |
| 关键参数/锚点 | 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min 后查表，库仑积分周期 1 s，均衡阈值 50 mV、迟滞 20…；记录 D15-new-004 · 记录 D15-new-004 |
| 寄存器/事实/环境 | SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux hwmon 文档 · 记录 D15-new-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D15-new-004 |
| 验收指标 | 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数；证据可追溯到需求编号与官方手册章节（D15-new-004） · 记录 D15-new-004 |
| 适用版本/核验日期 | nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D15-new-004 |

## 可核验事实清单（D15-new-004）

- **事实 1：** nRF52840 SAADC 支持差分输入，适合跨接在检流电阻两端测充放电电流（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- **事实 2：** STM32G4 OPAMP 可组成差分/跟随放大，ADC 负责采集检流与电芯分压（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- **事实 3：** ESP32-S3 ADC1 可周期采样电芯分压与 NTC 电压，需注意输入衰减与校准（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- **事实 4：** Linux hwmon 子系统可暴露电流、电压、功率与温度传感器节点供监控（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- **事实 5：** 库仑计数以积分电流×时间得到 mAh，再除以标称容量得到 SOC 百分比（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- **事实 6：** OCV 查表建议静置 30 min 以上以减小极化电压影响，并按温度修正（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- **事实 7：** 均衡开启阈值示例 50 mV、迟滞 20 mV，避免临界点反复开关（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- **事实 8：** 单路均衡电流控制在 100 mA 以内并核算 MOSFET/电阻温升（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1454/4095、Vref 3300 mV 换算约 1171 mV；PWM 周期 2550 tick、占空比 844‰ 对应比较值 2152（D15-new-004）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 nRF52840 产品规格书（https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html），核验日期 2026-12-16（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）

## 场景拆解与适用边界：R04 专题：ADC 采样…（D15-new-004）

「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」面向需要交付结果的读者：读完应能说清对象 nRF52840 SAADC / STM32G4 ADC+OPAMP /…、关键参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min… 与如何证明结果正确。

从风险控制看，检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放 必须前置检查；同时要防止 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）。建议把两项写成失败注入或反例，并在 idf.py set-target esp32s3 && idf.py build 的复验记录中附上原始输出与结论（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）。

记录 D15-new-004 的复核提示：把 nRF52840 产品规格书 的章节号、本地命令输出与失败样本放进同一证据目录；涉及 核对参考电压、衰减、采样时间、标定系数与 DMA 缓冲；结合 电量计与电池均衡… 的判断写清输入、预期、实测和差异，便于另一位工程师复现 adc-calibration。

## 核心操作要点（D15-new-004）

1. **范围与完成定义。** 在「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」开始前固定范围：对象是 nRF52840 SAADC / STM32G4 ADC+OPAMP /…，验收以「对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…」为唯一完成定义，超出部分记录到后续清单。 记录 D15-new-004 的对象为 nRF52840 SAADC / STM32G4 ADC+OPAMP /…，范围为 电量计与电池均衡 的规格、实现、测试与验收证据（D15-new-004）。
2. **输入证据与上下文。** 整理「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」输入时区分常驻规则、任务输入与按需证据三层：常驻层放 SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节…，按需层只给与 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min… 相关的片段，未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据 全部排除。 本页输入标识 adc-calibration，来源锚点 nRF52840 产品规格书，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min…；寄存器/配置项按 SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）。 核验口径 D15-new-004：参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min…；手册依据 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 执行按小步推进：先运行 `git diff --stat && git diff --check && idf.py…` 记录基线，再实施与 核对参考电压、衰减、采样时间、标定系数与 DMA 缓冲；结合 电量计与电池均衡… 相关的最小改动，每步运行 `idf.py set-target esp32s3 && idf.py build` 并保存退出码、输出摘要与耗时。 步骤记录 D15-new-004：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」的通过标准不是“能跑”，而是 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数… 可重复复现；涉及硬件时明确区分主机模型验证与上板验证，不得混写。 通过标准（D15-new-004）：对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（电量计与电池均衡）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）。
6. **失败模式与纠偏。** 最常见失误是把 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放 当成小问题跳过，结果在 nRF52840 SAADC / STM32G4 ADC+OPAMP /… 上表现为间歇性故障、重复返工或无法复现的回归；把它写成反例与失败注入（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）。 反例记录（D15-new-004）：检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）。 边界记录（D15-new-004）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）。 复查安排（D15-new-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）。

### 数据手册协作任务书与硬件核对（D15-new-004）

```markdown
# R04 嵌入式任务书（D15-new-004）
- 芯片/封装/版本：nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC（实际型号、封装与板卡 revision 在任务卡中填写具体值）
- 一手来源：nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux hwmon 文档
- 引脚与复用：10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与 Kelvin 走线
- 寄存器/地址/位域：SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道
- 时序/电气约束：OCV 静置 30 min 后查表，库仑积分周期 1 s，均衡阈值 50 mV、迟滞 20 mV、单路均衡电流 ≤100 mA
- 任务：核对参考电压、衰减、采样时间、标定系数与 DMA 缓冲；结合 电量计与电池均衡（nRF52840 SAADC /…
- 验收证据：对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数
- 禁止：未标注手册版本的寄存器地址、凭记忆编造 API、跳过上板证据
- 核验命令：idf.py set-target esp32s3 && idf.py build
```

| 核对项 | 官方依据（章节/版本/日期） | 证据形式 | 状态（D15-new-004） |
| --- | --- | --- | --- |
| 引脚/复用 | nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF… | 原理图+寄存器读回 | 记录 D15-new-004 |
| 寄存器/位域 | SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道 | 手册章节+头文件对照 | 待上板核对 |
| 时序/电气 | OCV 静置 30 min 后查表，库仑积分周期 1 s，均衡阈值 50 mV、迟滞 20 mV… | 示波器/逻辑分析仪 | 主机模型与上板分开标注 |
| 风险与边界 | 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放 | 反例与故障注入 | 记录 D15-new-004 |

## 判定矩阵与证据：R04 专题：ADC 采样…（D15-new-004）

| 检查维度 | 「R04 专题：ADC 采样、校准与滤波实现核对…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D15-new-004） |
| 事实来源 | 是否标注 nRF52840 产品规格书 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D15-new-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D15-new-004） |
| 风险样例 | 是否覆盖 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… | 反例、日志或测试用例 | 记录 D15-new-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D15-new-004 |

## 反例与修正（D15-new-004）

1. **误区（D15-new-004）：** 在「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」中把「核对参考电压、衰减、采样时间、标定系数与 DMA 缓冲；结合…」当口号，没有写成可执行验收标准（D15-new-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化…，留档输出与未覆盖边界。
2. **误区（D15-new-004）：** 处理「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」时忽略 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… 的触发条件，只按顺利路径测试（D15-new-004）；**纠正：** 为 D15-new-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D15-new-004）：** 撰写「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」时引用未标版本的二手资料或模型自造参数，替代 nRF52840 产品规格书（D15-new-004）；**纠正：** 回到 D15-new-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D15-new-004）：** 推进「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」时放任范围扩张、密钥进入上下文或无关文件被改写（D15-new-004）；**纠正：** 对 D15-new-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D15-new-004）：** 交付「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」时只记录成功结果，不保存失败尝试、耗时与成本口径（D15-new-004）；**纠正：** 为 D15-new-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D15-new-004）

- [ ] 已写明「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」的范围、禁止项与完成定义（D15-new-004）
- [ ] 已核对 nRF52840 产品规格书 的版本/章节并记录核验日期 2026-12-16（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- [ ] 已确认关键参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC… 与 nRF52840 SAADC / STM32G4… 实际版本一致（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- [ ] 已为 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… 准备失败注入或反例检查（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）

## 关联页面（D15-new-004）

- R04 配套深化页：[r04-deepen-004-adc-calibration-measured-note.md](r04-deepen-004-adc-calibration-measured-note.md)
- 同模块关联：[r04-006-power-rail-design.md](r04-006-power-rail-design.md)
- 跨模块阅读 D18：[r04-001-task-brief-tpl.md](../d18-checklists-templates/r04-001-task-brief-tpl.md)（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）

## 来源与核验日期（D15-new-004）

以下来源用于「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」口径核对（记录 D15-new-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- Linux Kernel hwmon 子系统文档：[https://docs.kernel.org/hwmon/index.html](https://docs.kernel.org/hwmon/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-004）（补充：见「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-new-004）
