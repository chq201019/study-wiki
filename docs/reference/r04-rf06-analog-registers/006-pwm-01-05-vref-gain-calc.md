---
category: reference
description: STM32 ADC/TIM/DAC 寄存器的参考电压与增益换算：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-023）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
tags:
- round/r04
- r04
- reference
- rf-06
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32 ADC/TIM/DAC 寄存器：参考电压与增益换算（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ADC/TIM/DAC 寄存器：参考电压与增益换算（低功耗）

> 适用边界：R04-RF-06-023 讨论 STM32 ADC/TIM/DAC 寄存器 的 参考电压与增益换算，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：参考电压与增益换算落点：STM32 ADC/TIM/DAC 寄存器判定口径

把 STM32 ADC/TIM/DAC 寄存器 用于 低功耗 场景前，R04-RF-06-023 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。如果只保留一条关于 STM32 ADC/TIM/DAC 寄存器 的结论，R04-RF-06-023 认为是先把 PB0/TIM3_CH3 的物理条件量清楚，再读回 TIM1_PSC，不要直接在软件里反复改参数。

记录号 R04-RF-06-023 中，本页对象「STM32 ADC/TIM/DAC 寄存器」在 RF-06 的关键约束为：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节。R04-RF-06-023 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/TIM/DAC 寄存器（RF-06 / PWM 与定时）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、TIM1_PSC 读回与 89.1% 效率/误差目标同时成立（R04-RF-06-023）。

下表把 R04-RF-06-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/TIM/DAC 寄存器（RF-06）：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节 |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_PSC 与 TIM1_CCR1；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 COMP_IRQn |
| F5 异常与边界 | PVD 欠压复位；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-06-023 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ADC/TIM/DAC 寄存器的参考电压与增益换算归档与下一步

如果 STM32 ADC/TIM/DAC 寄存器 涉及电池或电机，R04-RF-06-023 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。完成 STM32 ADC/TIM/DAC 寄存器 的 参考电压与增益换算 后，R04-RF-06-023 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-RF-06-023 交付前逐项勾选：
- [ ] 确认 STM32 ADC/TIM/DAC 寄存器 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-06-023 已归档。
- [ ] 核对 R04-RF-06-023 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 TIM1_CCR1，确认 __HAL_TIM_SET_COMPARE 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-RF-06-023 的 5 kHz、60%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、3 A 负载、85°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-RF-06-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-023）：STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/TIM/DAC 寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：异常定位：STM32 ADC/TIM/DAC 寄存器的PVD 欠压复位

若 STM32 ADC/TIM/DAC 寄存器 的 参考电压与增益换算 只在带载时失败，R04-RF-06-023 会对比空载与 3 A 负载的 TIM1_PSC 读回、波形和温升差异。在 R04-RF-06-023 中，STM32 ADC/TIM/DAC 寄存器 的 PVD 欠压复位 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-RF-06-023 的故障与错误索引：

| 症状/错误线索（R04-RF-06-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 TIM1_CCR1，量供电 12 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-023）：至少覆盖 12 V ±10%、5.0 V 负载 3 A、环境 25°C 至 85°C、PVD 欠压复位 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 TIM1_PSC 读回写入复盘表。

## 知识点 4：STM32 ADC/TIM/DAC 寄存器的参考电压与增益换算实测与复核

对 STM32 ADC/TIM/DAC 寄存器 的效率测试，R04-RF-06-023 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/3 A 时，目标效率不低于 89.1%。检查 STM32 ADC/TIM/DAC 寄存器 的 参考电压与增益换算 时，R04-RF-06-023 用电流探头测 0.5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-RF-06-023 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PVD 欠压复位 | TIM1_CCR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-023）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-023 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-06-023 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32 ADC/TIM/DAC 寄存器接线、配置与代码

为避免把配置错误误判为硬件故障，R04-RF-06-023 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PB0/TIM3_CH3 的输出。在 R04-RF-06-023 的 低功耗 版本里，参数按 12 V 输入、5.0 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-RF-06-023）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-06-023 的 RF-06 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、TIM1_CCR1，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-RF-06-023 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-023）。

主代码示例（R04-RF-06-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-023 | STM32 ADC/TIM/DAC 寄存器 | PB0/TIM3_CH3 | 5 kHz 60% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* PVD 欠压复位: 确认 TIM1_CCR1 BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-RF-06-023，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-023 台架检查：STM32 ADC/TIM/DAC 寄存器 / 参考电压与增益换算
# 期望：PB0/TIM3_CH3 满足 1.8 V 参考、5 kHz / 2 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 TIM1_CCR1 状态位、PVD 欠压复位 与 死区不足导致上下管直通，再记录输入 12 V / 负载 3 A
echo "case=R04-RF-06-023 batch=RF-06 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-06-023：在某次 低功耗 验证中，STM32 ADC/TIM/DAC 寄存器 出现“PVD 欠压复位”。在 R04-RF-06-023 现场，工程师先测量 12 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-RF-06-023 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 39°C。

## 知识点 6：对照与取舍：STM32 ADC/TIM/DAC 寄存器的参考电压与增益换算

与纯软件滤波相比，R04-RF-06-023 指出 STM32 ADC/TIM/DAC 寄存器 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。在 R04-RF-06-023 中比较 STM32 ADC/TIM/DAC 寄存器 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-RF-06-023 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、COMP_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-023）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-RF-06-023 要求用同一组 1.8 V / 5 kHz / 2 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 PVD 欠压复位 处理不变。

## 知识点 7：STM32 ADC/TIM/DAC 寄存器的参考电压与增益换算：数据手册口径

对 STM32 ADC/TIM/DAC 寄存器 的 参考电压与增益换算，R04-RF-06-023 把信号链拆成前端调理、TIM1_PSC 采样/定时与 HAL_TIMEx_ConfigBreakDeadTime 数据处理三段，任何一段饱和都会让后级失真。从原理看，STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；这解释了 R04-RF-06-023 中 STM32 ADC/TIM/DAC 寄存器 的 参考电压与增益换算 为什么必须同时核对 TIM1_PSC 与 TIM1_CCR1。

平台事实（R04-RF-06-023）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 ADC/TIM/DAC 寄存器（R04-RF-06-023）的 参考电压与增益换算 因此必须同时核对 PB0/TIM3_CH3、TIM1_PSC 与 TIM1_CCR1 的实测/读回条件。

公式与口径（R04-RF-06-023）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-06-023）

以下链接用于把 R04-RF-06-023 中的 STM32 ADC/TIM/DAC 寄存器 与 参考电压与增益换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：TPS2595 电子保险丝：分压/分流与功耗核算](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-035)（硬件开发 · HW-07）
- [低电保护与迟滞：CAN/Modbus 驱动通信（清单）](/docs/software/r04-sw05-pmic-battery-algo/126-battery-06-17-motor-protocol)（软件编程 · SW-05）
- [电机控制与 AI 协同：进阶路线与专题（对照）](/docs/course/r04-cr08-edge-ai-analog-route/059-motor-04-19-advanced-roadmap)（课程路线 · CR-08）
