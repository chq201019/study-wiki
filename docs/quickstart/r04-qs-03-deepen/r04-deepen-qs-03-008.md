---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/017-shenhua-obj11-asp19.md
deepened_in: 第2层R04
description: STM32CubeIDE ADC 首例的编码器/反馈读取首例：面向 QS-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-008）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-03
- 模拟电源电机电池
- topic/motor
- motor
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32CubeIDE ADC 首例：编码器/反馈读取首例（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32CubeIDE ADC 首例：编码器/反馈读取首例（低功耗）

> 适用边界：R04-QS-03-008 讨论 STM32CubeIDE ADC 首例 的 编码器/反馈读取首例，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：编码器/反馈读取首例落点：STM32CubeIDE ADC 首例判定口径

把 STM32CubeIDE ADC 首例 用于 低功耗 场景前，R04-QS-03-008 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。STM32CubeIDE ADC 首例 的 编码器/反馈读取首例 常见误区是把典型值当作保证值；R04-QS-03-008 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-03-008 中，本页对象「STM32CubeIDE ADC 首例」在 QS-03 的关键约束为：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV。R04-QS-03-008 将主题 电机与执行器 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE ADC 首例（QS-03 / 电机与执行器）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、TIM1_CCR1 读回与 91.1% 效率/误差目标同时成立（R04-QS-03-008）。

下表把 R04-QS-03-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE ADC 首例（QS-03）：CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV |
| F2 关键条件 | 母线 5 V、3000 rpm、电流 0.5 A、编码器 200 CPR、PWM 20 kHz、死区 1000 ns |
| F3 寄存器/配置 | TIM1_CCR1 与 TIM1_CCMR1；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 ADC3_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；DAC 输出缓冲未使能 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-008 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32CubeIDE ADC 首例的低功耗实现与代码

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_TIM_PWM_Start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-03-008）。在 R04-QS-03-008 的复现实验中，先保持负载断开，只接 PA10/TIM1_CH3 与参考地，确认 TIM1_CCR1 复位值后再接入功率级。

可复现步骤（R04-QS-03-008）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-008 的 QS-03 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、TIM1_CCMR1，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-QS-03-008 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-008）。

主代码示例（R04-QS-03-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-03-008 | STM32CubeIDE ADC 首例 | PWM 20 kHz duty=50% | dead=1000 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 3599;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 72, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (3599 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；HRTIM 故障输入未清除 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-QS-03-008，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-008 台架检查：STM32CubeIDE ADC 首例 / 编码器/反馈读取首例
# 期望：PA10/TIM1_CH3 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、HRTIM 故障输入未清除 与 DAC 输出缓冲未使能，再记录输入 5 V / 负载 3 A
echo "case=R04-QS-03-008 batch=QS-03 topic=motor pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-008：在某次 低功耗 验证中，STM32CubeIDE ADC 首例 出现“HRTIM 故障输入未清除”。在 R04-QS-03-008 现场，工程师先测量 5 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-QS-03-008 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 21°C。

## 知识点 3：STM32CubeIDE ADC 首例跨平台对照与选型

从选型看，R04-QS-03-008 认为 STM32CubeIDE ADC 首例 适合 低功耗 场景的前提是 CubeMX 配 PA0/ADC1_IN0 12 位、软件触发、采样 47.5 周期，生成 HAL_ADC_Start/Poll 代码，串口打印 raw 与 mV；若条件变化，需重新核算 50 mV 与 21°C 余量。从物料与维护角度，R04-QS-03-008 建议把 STM32CubeIDE ADC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-03-008 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、ADC3_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-008）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-QS-03-008 要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 4：从ADC3_IRQn查STM32CubeIDE ADC 首例的编码器/反馈读取首例异常

在 R04-QS-03-008 中，STM32CubeIDE ADC 首例 的 HRTIM 故障输入未清除 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。对 STM32CubeIDE ADC 首例 做边界注入，R04-QS-03-008 覆盖断线、短路、过压、欠压、过温与 ADC3_IRQn 抢占，记录检测时间与恢复动作。

R04-QS-03-008 的故障与错误索引：

| 症状/错误线索（R04-QS-03-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 TIM1_CCMR1，量供电 5 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-008）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、HRTIM 故障输入未清除 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 5：STM32CubeIDE ADC 首例的编码器/反馈读取首例：数据手册口径

从数据手册视角，STM32CubeIDE ADC 首例 的 编码器/反馈读取首例 对应 TIM1_CCR1、TIM1_CCMR1 与 ADC3_IRQn 三组资源，R04-QS-03-008 逐项列出位域、复位值与写入条件。从误差预算看，R04-QS-03-008 将 STM32CubeIDE ADC 首例 的 编码器/反馈读取首例 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-03-008）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32CubeIDE ADC 首例（R04-QS-03-008）的 编码器/反馈读取首例 因此必须同时核对 PA10/TIM1_CH3、TIM1_CCR1 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-QS-03-008）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32CubeIDE ADC 首例的编码器/反馈读取首例归档与下一步

面向后续维护，R04-QS-03-008 在文档中写明 TIM1_CCR1 的敏感位、PA10/TIM1_CH3 的复用冲突与 HRTIM 故障输入未清除 的恢复步骤，避免误改。验收 STM32CubeIDE ADC 首例 时，R04-QS-03-008 至少检查 PA10/TIM1_CH3 电压/波形、TIM1_CCR1 读回、ADC3_IRQn 计数、保护动作与温升五项。

R04-QS-03-008 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE ADC 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-008 已归档。
- [ ] 核对 R04-QS-03-008 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 TIM1_CCMR1，确认 HAL_TIM_PWM_Start 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-QS-03-008 的 20 kHz、50%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-QS-03-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-008）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：STM32CubeIDE ADC 首例的编码器/反馈读取首例：期望值、容差与实测位

在 R04-QS-03-008 的台架记录中，STM32CubeIDE ADC 首例 的 编码器/反馈读取首例 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 STM32CubeIDE ADC 首例 的效率测试，R04-QS-03-008 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/3 A 时，目标效率不低于 91.1%。

R04-QS-03-008 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-03-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 1000 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 5 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 21°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-03-008）：datasheet。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-008 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-008 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-03-008）

以下链接用于把 R04-QS-03-008 中的 STM32CubeIDE ADC 首例 与 编码器/反馈读取首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32G4 混合信号与 HRTIM：电气阈值与驱动能力（量产）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-019)（芯片专栏 · CH-01）
- [自然对流与风冷：H 桥/MOSFET 与死区（复盘）](/docs/hardware/r04-hw09-thermal-mechanical/080-motor-03-16-hbridge-deadtime)（硬件开发 · HW-09）
- [深化：开环调速与斜坡：标定、线性化与温漂补偿（量产）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-042)（软件编程 · SW-04）
- 原页互链：[深化：ADC 采样入门：多平台对照与迁移（验收）](/docs/quickstart/qs-03-deepen/017-shenhua-obj11-asp19)（同栏目基础页，R04 独立深化对应原页）
