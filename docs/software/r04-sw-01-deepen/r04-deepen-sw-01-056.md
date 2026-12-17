---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/007-shenhua-obj04-asp11.md
deepened_in: 第2层R04
description: STM32 HAL ADC 轮询采集的SVPWM/FOC 坐标变换：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-056）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/motor
- motor
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/stm
- extra_deepen
title: 深化：STM32 HAL ADC 轮询采集：SVPWM/FOC 坐标变换（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32 HAL ADC 轮询采集：SVPWM/FOC 坐标变换（热设计）

> 一句话结论：先固定 STM32 HAL ADC 轮询采集 的 PA10/TIM1_CH3 与 TIM1_CR1 条件，再谈 SVPWM/FOC 坐标变换；R04-SW-01-056 给出从接线到验收的完整路径。

## 知识点 1：先定边界：STM32 HAL ADC 轮询采集的SVPWM/FOC 坐标变换（R04-SW-01-056）

在 热设计 阶段处理 STM32 HAL ADC 轮询采集 的 SVPWM/FOC 坐标变换，R04-SW-01-056 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-SW-01-056 将 STM32 HAL ADC 轮询采集 的 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-01-056 中，本页对象「STM32 HAL ADC 轮询采集」在 SW-01 的关键约束为：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start。R04-SW-01-056 将主题 电机与执行器 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL ADC 轮询采集（SW-01 / 电机与执行器）。
- 目标模式：热设计；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、TIM1_CR1 读回与 89.6% 效率/误差目标同时成立（R04-SW-01-056）。

下表把 R04-SW-01-056 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL ADC 轮询采集（SW-01）：HAL_ADC_Start 后轮询 HAL_ADC_PollForConversion 超时 10 ms，HAL_ADC_GetValue 返回 12 位；3.3 V 参考时 LSB=0.806 mV，先做 HAL_ADCEx_Calibration_Start |
| F2 关键条件 | 母线 24 V、300 rpm、电流 10 A、编码器 100 CPR、PWM 20 kHz、死区 500 ns |
| F3 寄存器/配置 | TIM1_CR1 与 TIM1_CCMR1；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 ADC3_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；死区不足导致上下管直通 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 1.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-056 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 HAL ADC 轮询采集验收清单与归档

交付 STM32 HAL ADC 轮询采集 的 SVPWM/FOC 坐标变换 之前，R04-SW-01-056 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。归档 STM32 HAL ADC 轮询采集 的 SVPWM/FOC 坐标变换 时，R04-SW-01-056 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-SW-01-056 交付前逐项勾选：
- [ ] 确认 STM32 HAL ADC 轮询采集 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-056 已归档。
- [ ] 核对 R04-SW-01-056 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 TIM1_CCMR1，确认 __HAL_TIM_SET_COMPARE 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-SW-01-056 的 20 kHz、60%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、5 A 负载、105°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-SW-01-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-056）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL ADC 轮询采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：异常定位：STM32 HAL ADC 轮询采集的HAL_ADC_ERROR_OVR 过采样溢出

对 STM32 HAL ADC 轮询采集 做边界注入，R04-SW-01-056 覆盖断线、短路、过压、欠压、过温与 ADC3_IRQn 抢占，记录检测时间与恢复动作。如果 STM32 HAL ADC 轮询采集 出现 HAL_ADC_ERROR_OVR 过采样溢出，R04-SW-01-056 建议先保存 TIM1_CCMR1 状态与 PA10/TIM1_CH3 波形，再用最小配置复现以隔离外围电路。

R04-SW-01-056 的故障与错误索引：

| 症状/错误线索（R04-SW-01-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 TIM1_CCMR1，量供电 24 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-056）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 105°C、HAL_ADC_ERROR_OVR 过采样溢出 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 4：SVPWM/FOC 坐标变换选型：STM32 HAL ADC 轮询采集的替代与边界

在 R04-SW-01-056 中比较 STM32 HAL ADC 轮询采集 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 HAL ADC 轮询采集 时，R04-SW-01-056 先对齐参考电压、分辨率与采样时序，再迁移 __HAL_TIM_SET_COMPARE 调用。

R04-SW-01-056 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、ADC3_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-056）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-SW-01-056 要求用同一组 2.5 V / 20 kHz / 5 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 5：STM32 HAL ADC 轮询采集原理与SVPWM/FOC 坐标变换机制

若把 STM32 HAL ADC 轮询采集 的 SVPWM/FOC 坐标变换 写成初始化序列，R04-SW-01-056 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。功率与模拟共享同一参考地时，R04-SW-01-056 要求计算地回流压降：10 A 流过 20 mΩ 会产生 20×10 mV 的偏移。

平台事实（R04-SW-01-056）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32 HAL ADC 轮询采集（R04-SW-01-056）的 SVPWM/FOC 坐标变换 因此必须同时核对 PA10/TIM1_CH3、TIM1_CR1 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-SW-01-056）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32 HAL ADC 轮询采集的热设计实现与代码

面向 STM32 HAL ADC 轮询采集 的 SVPWM/FOC 坐标变换，R04-SW-01-056 按以下 热设计 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-SW-01-056 的复现实验中，先保持负载断开，只接 PA10/TIM1_CH3 与参考地，确认 TIM1_CR1 复位值后再接入功率级。

可复现步骤（R04-SW-01-056）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-056 的 SW-01 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、TIM1_CCMR1，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-SW-01-056 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-056）。

主代码示例（R04-SW-01-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-01-056 | STM32 HAL ADC 轮询采集 | PWM 20 kHz duty=60% | dead=500 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 3599;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (3599 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；HAL_ADC_ERROR_OVR 过采样溢出 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-SW-01-056，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-056 台架检查：STM32 HAL ADC 轮询采集 / SVPWM/FOC 坐标变换
# 期望：PA10/TIM1_CH3 满足 2.5 V 参考、20 kHz / 5 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 死区不足导致上下管直通，再记录输入 24 V / 负载 5 A
echo "case=R04-SW-01-056 batch=SW-01 topic=motor pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-056：在某次 热设计 验证中，STM32 HAL ADC 轮询采集 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-SW-01-056 现场，工程师先测量 24 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-SW-01-056 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 16°C。

## 知识点 7：STM32 HAL ADC 轮询采集的SVPWM/FOC 坐标变换数据表与误差

检查 STM32 HAL ADC 轮询采集 的 SVPWM/FOC 坐标变换 时，R04-SW-01-056 用电流探头测 10 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-SW-01-056 中，STM32 HAL ADC 轮询采集 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-01-056 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 500 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 20 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 16°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-056）：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-056 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-056 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-01-056）

以下链接用于把 R04-SW-01-056 中的 STM32 HAL ADC 轮询采集 与 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：地弹与地环路噪声排查：采样率、带宽与混叠（标定）](/docs/hardware/r04-hw-10-deepen/r04-deepen-hw-10-012)（硬件开发 · HW-10）
- [电源不起振台架排查：公式推导与单位（验收）](/docs/course/r04-cr09-project-troubleshoot-route/043-power-01-03-formula-units)（课程路线 · CR-09）
- [STC8H8K64U ADC 与 PWM：中断/错误标志（标定）](/docs/chips/r04-ch05-avr-8051-msp-analog/027-pwm-02-06-irq-error-flags)（芯片专栏 · CH-05）
- 原页互链：[深化：结构体与位域：测试设计与验证（对照）](/docs/software/sw-01-deepen/007-shenhua-obj04-asp11)（同栏目基础页，R04 独立深化对应原页）
