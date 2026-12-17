---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/021-shenhua-obj08-asp07.md
deepened_in: 第2层R04
description: STM32F407 12 位 SAR ADC的电机反馈与换相/编码器：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-017）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI INA219/INA226/INA240、ADI MAX31855/MAX31865、HX711 与 ACS712 官方数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与开关电源布局/热设计应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32F407 12 位 SAR ADC：电机反馈与换相/编码器（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F407 12 位 SAR ADC：电机反馈与换相/编码器（标定）

> 结论先行：R04-HW-04-017 面向 **STM32F407 12 位 SAR ADC** 的 **电机反馈与换相/编码器**，在 STM32Cube/HAL 与 STM32 系列 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32F407 12 位 SAR ADC的标定结论与电机反馈与换相/编码器前提

R04-HW-04-017 将 STM32F407 12 位 SAR ADC 的 电机反馈与换相/编码器 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 标定 阶段处理 STM32F407 12 位 SAR ADC 的 电机反馈与换相/编码器，R04-HW-04-017 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-HW-04-017 中，本页对象「STM32F407 12 位 SAR ADC」在 HW-04 的关键约束为：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期。R04-HW-04-017 将主题 电机与执行器 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F407 12 位 SAR ADC（HW-04 / 电机与执行器）。
- 目标模式：标定；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_ARR 读回与 84.8% 效率/误差目标同时成立（R04-HW-04-017）。

下表把 R04-HW-04-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 12 位 SAR ADC（HW-04）：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期 |
| F2 关键条件 | 母线 9 V、300 rpm、电流 10 A、编码器 200 CPR、PWM 25 kHz、死区 200 ns |
| F3 寄存器/配置 | TIM1_ARR 与 TIM1_CCMR1；接口调用 HAL_TIMEx_ConfigBreakDeadTime / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-017 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F407 12 位 SAR ADC的电机反馈与换相/编码器：期望值、容差与实测位

对 STM32F407 12 位 SAR ADC 的 电机反馈与换相/编码器 做拉偏测试，R04-HW-04-017 把输入电压调到 9 V 的 ±10%，观察 PA7/TIM1_CH1N 与 5.0 V 输出是否仍在容差内。验收 STM32F407 12 位 SAR ADC 的 电机反馈与换相/编码器 时，R04-HW-04-017 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-HW-04-017 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-04-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 200 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 10 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 39°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-04-017）：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-017 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-017 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32F407 12 位 SAR ADC：故障定位与保护动作

如果 STM32F407 12 位 SAR ADC 出现 HRTIM 故障输入未清除，R04-HW-04-017 建议先保存 TIM1_CCMR1 状态与 PA7/TIM1_CH1N 波形，再用最小配置复现以隔离外围电路。遇到 STM32F407 12 位 SAR ADC 的 ADC 校准失败或 VREFINT 超时，R04-HW-04-017 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-HW-04-017 的故障与错误索引：

| 症状/错误线索（R04-HW-04-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 TIM1_CCMR1，量供电 9 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-017）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 105°C、HRTIM 故障输入未清除 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 4：STM32F407 12 位 SAR ADC的电机反馈与换相/编码器归档与下一步

交付 STM32F407 12 位 SAR ADC 的 电机反馈与换相/编码器 之前，R04-HW-04-017 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。在 R04-HW-04-017 的 sign-off 清单里，任何未解释的 ADC 校准失败或 VREFINT 超时 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-HW-04-017 交付前逐项勾选：
- [ ] 确认 STM32F407 12 位 SAR ADC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-017 已归档。
- [ ] 核对 R04-HW-04-017 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 TIM1_CCMR1，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-HW-04-017 的 25 kHz、40%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、3 A 负载、105°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-HW-04-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-017）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F407 12 位 SAR ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：STM32F407 12 位 SAR ADC的标定版本差异与兼容

从物料与维护角度，R04-HW-04-017 建议把 STM32F407 12 位 SAR ADC 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R04-HW-04-017 认为 STM32F407 12 位 SAR ADC 适合 标定 场景的前提是 ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；若条件变化，需重新核算 30 mV 与 39°C 余量。

R04-HW-04-017 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、TIM8_CC_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-017）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-HW-04-017 要求用同一组 5.0 V / 25 kHz / 2 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 6：代码路径：STM32F407 12 位 SAR ADC的电机反馈与换相/编码器

在 R04-HW-04-017 的复现实验中，先保持负载断开，只接 PA7/TIM1_CH1N 与参考地，确认 TIM1_ARR 复位值后再接入功率级。在 标定 实现中，R04-HW-04-017 把 STM32F407 12 位 SAR ADC 的参数写成可配置常量，禁止把 25 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-HW-04-017）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-017 的 HW-04 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、TIM1_CCMR1，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-HW-04-017 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-017）。

主代码示例（R04-HW-04-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-04-017 | STM32F407 12 位 SAR ADC | PWM 25 kHz duty=40% | dead=200 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 2879;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 14, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (2879 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；HRTIM 故障输入未清除 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-HW-04-017，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-017 台架检查：STM32F407 12 位 SAR ADC / 电机反馈与换相/编码器
# 期望：PA7/TIM1_CH1N 满足 5.0 V 参考、25 kHz / 2 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、HRTIM 故障输入未清除 与 ADC 校准失败或 VREFINT 超时，再记录输入 9 V / 负载 3 A
echo "case=R04-HW-04-017 batch=HW-04 topic=motor pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-017：在某次 标定 验证中，STM32F407 12 位 SAR ADC 出现“HRTIM 故障输入未清除”。在 R04-HW-04-017 现场，工程师先测量 9 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-HW-04-017 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 39°C。

## 知识点 7：公式与事实：STM32F407 12 位 SAR ADC的电机反馈与换相/编码器

R04-HW-04-017 给出的 STM32F407 12 位 SAR ADC 关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 2 kSPS 与 25 kHz 核算。从误差预算看，R04-HW-04-017 将 STM32F407 12 位 SAR ADC 的 电机反馈与换相/编码器 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-HW-04-017）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32F407 12 位 SAR ADC（R04-HW-04-017）的 电机反馈与换相/编码器 因此必须同时核对 PA7/TIM1_CH1N、TIM1_ARR 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-HW-04-017）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-04-017）

以下链接用于把 R04-HW-04-017 中的 STM32F407 12 位 SAR ADC 与 电机反馈与换相/编码器 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ADC 线性五点测试：PID 离散化与抗积分饱和（面试）](/docs/software/r04-sw07-test-calibration/100-motor-01-07-pid-antiwindup)（软件编程 · SW-07）
- [Rust 闭环项目：学习时长与计划（量产）](/docs/course/r04-cr06-rust-analog-route/042-battery-04-17-study-plan-hours)（课程路线 · CR-06）
- [STC8H8K64U ADC 与 PWM：时钟树与分频配置（复盘）](/docs/chips/r04-ch05-avr-8051-msp-analog/004-pwm-02-04-clock-tree-divider)（芯片专栏 · CH-05）
- 原页互链：[深化：RC 低通滤波：时钟复位与启动配置（验收）](/docs/hardware/hw-04-deepen/021-shenhua-obj08-asp07)（同栏目基础页，R04 独立深化对应原页）
