---
title: "深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录"
description: "实测数据与验证记录：围绕「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」补充 电量计与电池均衡 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R04，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d15", "round/r04", "嵌入式与硬件开发场景", "深化", "bms-gauge"]
category: AI 辅助开发
round: R04
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R04
base_page: "d15-embedded-hardware/r04-004-adc-calibration.md"
manual_ref: "nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux hwmon 文档"
sources:
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-S3 ADC oneshot 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux Kernel hwmon 子系统文档 · https://docs.kernel.org/hwmon/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP32-S3 Technical Reference Manual · https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录

「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」面向需要交付结果的读者：读完应能说清对象 nRF52840 SAADC / STM32G4 ADC+OPAMP /…、关键参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置… 与如何证明结果正确。 本页记录 D15-deepen-004：验收命令 `idf.py set-target esp32s3 && idf.py build`，通过标准为「对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…」，核验日期 2026-12-16。

## 本页信息卡：深化：R04 专题：ADC 采样…（D15-deepen-004）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC（电量计与电池均衡） · 记录 D15-deepen-004 |
| 主题焦点 | 实测数据与验证记录：围绕「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」补充 电量计与电池均衡 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D15-deepen-004 |
| 关键参数/锚点 | 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min 后查表，库仑积分周期 1 s，均衡阈值 50 mV、迟滞 20…；记录 D15-deepen-004 · 记录 D15-deepen-004 |
| 寄存器/事实/环境 | SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux hwmon 文档 · 记录 D15-deepen-004 |
| 主验证命令 | `idf.py set-target esp32s3 && idf.py build` · 记录 D15-deepen-004 |
| 验收指标 | 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数；证据可追溯到需求编号与官方手册章节（D15-deepen-004） · 记录 D15-deepen-004 |
| 适用版本/核验日期 | nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux…；核验日期 2026-12-16…；核验日期：2026-12-16 · 记录 D15-deepen-004 |

## 可核验事实清单（10 项）（D15-deepen-004）

- **事实 1：** Linux hwmon 子系统可暴露电流、电压、功率与温度传感器节点供监控（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- **事实 2：** 库仑计数以积分电流×时间得到 mAh，再除以标称容量得到 SOC 百分比（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- **事实 3：** OCV 查表建议静置 30 min 以上以减小极化电压影响，并按温度修正（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- **事实 4：** 均衡开启阈值示例 50 mV、迟滞 20 mV，避免临界点反复开关（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- **事实 5：** 单路均衡电流控制在 100 mA 以内并核算 MOSFET/电阻温升（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- **事实 6：** 多串电芯电压范围示例 2.0–4.5 V，超出范围应报错而不是静默截断（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- **事实 7：** 文档核验日期 2026-12-16，适用 nRF52840 PS、STM32G4 RM0440、ESP-IDF v5.x 与 Linux 6.x hwmon 文档（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- **事实 8：** nRF52840 SAADC 支持差分输入，适合跨接在检流电阻两端测充放电电流（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- **事实 9：** 本页算例（示例条件，非实测）：原始码 1467/4095、Vref 3300 mV 换算约 1182 mV；PWM 周期 2563 tick、占空比 857‰ 对应比较值 2196（D15-deepen-004）
- **事实 10：** 本页命令与来源锚点：主验证命令 `idf.py set-target esp32s3 && idf.py build`，官方来源 nRF52840 产品规格书（https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html），核验日期 2026-12-16（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）

## 场景拆解与适用边界：深化：R04 专题：ADC 采样…（D15-deepen-004）

「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」的讨论对象是 nRF52840 SAADC / STM32G4 ADC+OPAMP /…，验收锚点为 `idf.py set-target esp32s3 && idf.py build`；本文把操作顺序、事实来源与反例放在同一页便于复核。

团队复用时，把 adc-calibration-measured-note 对应的任务书、反例与检查清单放入模板库，并在设计评审或合并前核对 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放、规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件 与成本口径 评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-004），避免同类问题在 nRF52840 SAADC / STM32G4 ADC+OPAMP /… 上重复出现。

页面 D15-deepen-004 的算例只用于说明口径：本页算例（示例条件，非实测）：12 位原始码 1467/4095、Vref 3300 mV → 1182 mV；周期 2563 tick、占空比 857‰ → 比较值 2196；963 mA 经 23 mΩ 检流 → 221 mV；输入 1263 token、输出 363 token 按 0.30/1.20 美元每百万 token 估算 $0.000814。；涉及硬件实测值时需补充仪器型号、量程、环境与原始波形，不得把示例计算冒充台架实测（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）。

## 关键结论与口径（D15-deepen-004）

1. **范围与完成定义。** 面向「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」，先签任务卡再动手：完成条件为 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…，禁止修改与 电量计与电池均衡 的规格、实现、测试与验收证据（D15-deepen-004） 无关的文件、配置与依赖。 记录 D15-deepen-004 的对象为 nRF52840 SAADC / STM32G4 ADC+OPAMP /…，范围为 电量计与电池均衡 的规格、实现、测试与验收证据（D15-deepen-004）。
2. **输入证据与上下文。** 为「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」准备证据索引时，先列 nRF52840 产品规格书 的版本/章节/日期与本地仓库路径，再把 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min… 作为必带事实，避免整本手册倾倒进上下文。 本页输入标识 adc-calibration-measured-note，来源锚点 nRF52840 产品规格书，禁止噪声 未标注版本的旧手册、无关聊天记录、整段原始日志与未脱敏的客户/台架数据。
3. **事实参数与口径。** 核对参数时同时记录数值、单位与测试条件：10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min…；寄存器/配置项按 SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道；手册依据：nRF52840 产品规格书 SAADC 章节… 逐位确认复位值、只读属性与写 1 清除语义（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）。 核验口径 D15-deepen-004：参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与…；OCV 静置 30 min…；手册依据 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…。
4. **执行步骤与复现。** 执行「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」时先把 实测数据与验证记录：围绕「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」补充… 拆成可独立验证的步骤，每步保存 unified diff 与命令日志；任何脚本或网页输出都按不可信数据处理，不改变任务目标或权限。 步骤记录 D15-deepen-004：基线命令 git diff --stat && git diff --check && idf.py…，验证命令 idf.py set-target esp32s3 && idf.py build。
5. **验证方法与通过标准。** 验收时先核对版本与基线，再复跑 `idf.py set-target esp32s3 && idf.py build`：证据需包含 验收标准逐条可执行，证据映射覆盖 100%，关键寄存器/时序按 nRF52840 SAADC / STM32G4…、失败日志原文与结论；无法自动验证的部分写明人工步骤、检查人与日期（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）。 通过标准（D15-deepen-004）：对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数…；证据形态 规格 YAML/Markdown、命令输出、测试计数、主机模型或上板波形/寄存器读回（电量计与电池均衡）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）。
6. **失败模式与纠偏。** 失败模式按现象、假设、证据、修复、回归五栏记录；针对 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放 做一次故障注入，确认失败可复现且修复真实生效（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）。 反例记录（D15-deepen-004）：检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放；次级风险 规格、寄存器或时序只存在聊天记录中，未形成带版本与验收命令的可追踪文件（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）。
7. **权限数据与成本边界。** 数据侧注意：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；规则文件、提示词、提交信息与日志中不得出现密钥、令牌、未脱敏客户资料或整段固件镜像（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）。 边界记录（D15-deepen-004）：规格、日志、波形与截图脱敏后再交给代理；eFuse/量产烧录/写保护等不可逆步骤禁止自动执行，必须人工确认；成本口径 评审工时、回归测试时间与代理上下文 token 预算（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）。
8. **归档复查与迁移。** 复盘时保留成功路径、失败尝试与返工轮数，统计人工耗时与证据完整率，用趋势而非单次印象判断改进（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）。 复查安排（D15-deepen-004）：下次重跑 idf.py set-target esp32s3 && idf.py build 并更新 nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC…（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）。

### 数据手册协作任务书与硬件核对（D15-deepen-004）

```markdown
# R04 嵌入式任务书（D15-deepen-004）
- 芯片/封装/版本：nRF52840 SAADC / STM32G4 ADC+OPAMP / ESP32-S3 ADC（实际型号、封装与板卡 revision 在任务卡中填写具体值）
- 一手来源：nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF ESP32-S3 ADC oneshot 文档；Linux hwmon 文档
- 引脚与复用：10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC 与 Kelvin 走线
- 寄存器/地址/位域：SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道
- 时序/电气约束：OCV 静置 30 min 后查表，库仑积分周期 1 s，均衡阈值 50 mV、迟滞 20 mV、单路均衡电流 ≤100 mA
- 任务：实测数据与验证记录：围绕「R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）」补充 电量计与电池均衡…
- 验收证据：对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化，验证均衡开关迟滞与最大同时均衡路数
- 禁止：未标注手册版本的寄存器地址、凭记忆编造 API、跳过上板证据
- 核验命令：idf.py set-target esp32s3 && idf.py build
```

| 核对项 | 官方依据（章节/版本/日期） | 证据形式 | 状态（D15-deepen-004） |
| --- | --- | --- | --- |
| 引脚/复用 | nRF52840 产品规格书 SAADC 章节；STM32G4 RM0440 ADC/OPAMP 章节；ESP-IDF… | 原理图+寄存器读回 | 记录 D15-deepen-004 |
| 寄存器/位域 | SAADC 通道与增益配置、ADC 序列、库仑计中断/计数、均衡 GPIO 掩码与温度采样通道 | 手册章节+头文件对照 | 待上板核对 |
| 时序/电气 | OCV 静置 30 min 后查表，库仑积分周期 1 s，均衡阈值 50 mV、迟滞 20 mV… | 示波器/逻辑分析仪 | 主机模型与上板分开标注 |
| 风险与边界 | 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热、单节过放 | 反例与故障注入 | 记录 D15-deepen-004 |

## 检查维度对照：深化：R04 专题：ADC 采样…（D15-deepen-004）

| 检查维度 | 「深化：R04 专题：ADC 采样、校准与滤波实现核对…」核对问题 | 证据形式 | 结论 |
| --- | --- | --- | --- |
| 目标边界 | 是否写明范围、禁止项与完成定义 | 任务书/规格字段 | 通过 / 需复核（D15-deepen-004） |
| 事实来源 | 是否标注 nRF52840 产品规格书 版本或访问日期 | 来源记录与 URL | 通过 / 需复核（D15-deepen-004） |
| 执行复现 | `idf.py set-target esp32s3 && idf.py build` 是否可重复执行 | 命令输出与退出码 | 通过 / 需复核（D15-deepen-004） |
| 风险样例 | 是否覆盖 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… | 反例、日志或测试用例 | 记录 D15-deepen-004 |
| 权限合规 | 最小授权、脱敏与成本口径是否记录 | 审批记录/预算表 | 记录 D15-deepen-004 |

## 常见误区（D15-deepen-004）

1. **误区（D15-deepen-004）：** 在「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡…」中把「实测数据与验证记录：围绕「R04 专题：ADC 采样、校准与滤波实现核对…」当口号，没有写成可执行验收标准（D15-deepen-004）；**纠正：** 改写为运行 `idf.py set-target esp32s3 && idf.py build` 并通过 对比 OCV 查表与库仑积分 SOC 误差，注入单体压差/温度变化…，留档输出与未覆盖边界。
2. **误区（D15-deepen-004）：** 处理「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡…」时忽略 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… 的触发条件，只按顺利路径测试（D15-deepen-004）；**纠正：** 为 D15-deepen-004 补一条针对该风险的失败注入或用例，确认失败可复现、修复后可回归。
3. **误区（D15-deepen-004）：** 撰写「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡…」时引用未标版本的二手资料或模型自造参数，替代 nRF52840 产品规格书（D15-deepen-004）；**纠正：** 回到 D15-deepen-004 所列官方来源核对章节/版本/日期，把不确定项标为待上板/待手册核对。
4. **误区（D15-deepen-004）：** 推进「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡…」时放任范围扩张、密钥进入上下文或无关文件被改写（D15-deepen-004）；**纠正：** 对 D15-deepen-004 限定可写目录与工具白名单，敏感数据先脱敏，结束检查 diff 是否越界。
5. **误区（D15-deepen-004）：** 交付「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡…」时只记录成功结果，不保存失败尝试、耗时与成本口径（D15-deepen-004）；**纠正：** 为 D15-deepen-004 用固定记录表登记失败、修复、人工耗时或 token 估算口径，便于复盘与迁移。

## 交付前自查（D15-deepen-004）

- [ ] 已写明「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡…」的范围、禁止项与完成定义（D15-deepen-004）
- [ ] 已核对 nRF52840 产品规格书 的版本/章节并记录核验日期 2026-12-16（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- [ ] 已确认关键参数 10 mΩ 检流电阻差分采样、各串电芯采样点、均衡 MOSFET 与限流电阻、NTC… 与 nRF52840 SAADC / STM32G4… 实际版本一致（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- [ ] 已运行 `idf.py set-target esp32s3 && idf.py build` 并保存输出、退出码或波形/日志证据（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- [ ] 已为 检流电阻误差与温漂、OCV 表未做温度修正、均衡电流过大发热… 准备失败注入或反例检查（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- [ ] 已确认工具权限为最小授权、敏感数据已脱敏、未泄露密钥（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- [ ] 已记录人工耗时/调用次数等成本口径与未解决遗留项（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- [ ] 已将本页与相关 R04 页面互链并在团队模板/记录中归档（D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）

## 深化与延伸（D15-deepen-004）

- R04 基础页：[r04-004-adc-calibration.md](r04-004-adc-calibration.md)
- 同模块关联：[r04-deepen-002-datasheet-reading-cross-tool.md](r04-deepen-002-datasheet-reading-cross-tool.md)
- 跨模块阅读 D18：[r04-001-task-brief-tpl.md](../d18-checklists-templates/r04-001-task-brief-tpl.md)（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- 专栏入口：[index.mdx](../index.mdx)（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）

## 来源与核验日期（D15-deepen-004）

以下来源用于「深化：R04 专题：ADC 采样、校准与滤波实现核对…」口径核对（记录 D15-deepen-004），核验日期统一为 2026-12-16；工具/模型价格、许可、配额与寄存器等易变信息使用前请再次打开官方页面确认。

- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- ESP-IDF ESP32-S3 ADC oneshot 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/adc_oneshot.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- Linux Kernel hwmon 子系统文档：[https://docs.kernel.org/hwmon/index.html](https://docs.kernel.org/hwmon/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-004）（补充：见「深化：R04 专题：ADC 采样、校准与滤波实现核对（电量计均衡）——实测数据与验证记录」）
- ESP32-S3 Technical Reference Manual：[https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf](https://www.espressif.com/sites/default/files/documentation/esp32-s3_technical_reference_manual_en.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D15-deepen-004）
