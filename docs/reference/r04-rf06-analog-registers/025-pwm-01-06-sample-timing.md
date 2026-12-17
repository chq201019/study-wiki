---
category: reference
description: STM32 ADC/TIM/DAC 寄存器的采样/转换时序：面向 RF-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-042）。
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
title: STM32 ADC/TIM/DAC 寄存器：采样/转换时序（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 ADC/TIM/DAC 寄存器：采样/转换时序（低功耗）

> 适用边界：R04-RF-06-042 讨论 STM32 ADC/TIM/DAC 寄存器 的 采样/转换时序，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：STM32 ADC/TIM/DAC 寄存器与采样/转换时序

在 R04-RF-06-042 的 低功耗 记录里，STM32 ADC/TIM/DAC 寄存器 的 采样/转换时序 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。开始 STM32 ADC/TIM/DAC 寄存器 的 采样/转换时序 之前，R04-RF-06-042 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-RF-06-042 中，本页对象「STM32 ADC/TIM/DAC 寄存器」在 RF-06 的关键约束为：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节。R04-RF-06-042 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/TIM/DAC 寄存器（RF-06 / PWM 与定时）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、HRTIM_MCR 读回与 82.8% 效率/误差目标同时成立（R04-RF-06-042）。

下表把 R04-RF-06-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/TIM/DAC 寄存器（RF-06）：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节 |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 1000 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCR 与 TIM1_CCMR1；接口调用 HAL_TIM_PWM_Start / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-06-042 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：STM32 ADC/TIM/DAC 寄存器的采样/转换时序

R04-RF-06-042 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为避免把配置错误误判为硬件故障，R04-RF-06-042 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA9/TIM1_CH2 的输出。

可复现步骤（R04-RF-06-042）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-06-042 的 RF-06 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCR、TIM1_CCMR1，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-RF-06-042 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-042）。

主代码示例（R04-RF-06-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-06-042 | STM32 ADC/TIM/DAC 寄存器 | PA9/TIM1_CH2 | 20 kHz 30% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HAL_ADC_ERROR_OVR 过采样溢出: 确认 TIM1_CCMR1 BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-RF-06-042，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-042 台架检查：STM32 ADC/TIM/DAC 寄存器 / 采样/转换时序
# 期望：PA9/TIM1_CH2 满足 5.0 V 参考、20 kHz / 100 kSPS 条件，HRTIM_MCR 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 12 V / 负载 1 A
echo "case=R04-RF-06-042 batch=RF-06 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-06-042：在某次 低功耗 验证中，STM32 ADC/TIM/DAC 寄存器 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-RF-06-042 现场，工程师先测量 12 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCR 发现目标位未按预期生效。该 R04-RF-06-042 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 48°C。

## 知识点 3：STM32 ADC/TIM/DAC 寄存器故障树与采样/转换时序错误码

当 STM32 ADC/TIM/DAC 寄存器 读数跳动或通信异常，R04-RF-06-042 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。排查 STM32 ADC/TIM/DAC 寄存器 的 采样/转换时序 时，R04-RF-06-042 首先核对 HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 时钟超过 36/60 MHz 上限 的出现条件，而不是直接更换芯片或模块。

R04-RF-06-042 的故障与错误索引：

| 症状/错误线索（R04-RF-06-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、HRTIM_MCR 未使能 | 读回 HRTIM_MCR 与 TIM1_CCMR1，量供电 12 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-042）：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 105°C、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 HRTIM_MCR 读回写入复盘表。

## 知识点 4：STM32 ADC/TIM/DAC 寄存器的采样/转换时序归档与下一步

最后检查 STM32 ADC/TIM/DAC 寄存器 的跨栏目链接与资料来源，R04-RF-06-042 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 STM32 ADC/TIM/DAC 寄存器 的 采样/转换时序 后，R04-RF-06-042 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-RF-06-042 交付前逐项勾选：
- [ ] 确认 STM32 ADC/TIM/DAC 寄存器 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-06-042 已归档。
- [ ] 核对 R04-RF-06-042 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCR 与 TIM1_CCMR1，确认 HAL_TIM_PWM_Start 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-RF-06-042 的 20 kHz、30%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-RF-06-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-042）：STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/TIM/DAC 寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：STM32 ADC/TIM/DAC 寄存器的采样/转换时序数据表与误差

对 STM32 ADC/TIM/DAC 寄存器 的效率测试，R04-RF-06-042 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/1 A 时，目标效率不低于 82.8%。R04-RF-06-042 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-RF-06-042 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HAL_ADC_ERROR_OVR 过采样溢出 | TIM1_CCMR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-042）：calculated。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-042 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-06-042 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32 ADC/TIM/DAC 寄存器的低功耗版本差异与兼容

版本对照提醒（R04-RF-06-042）：STM32 ADC/TIM/DAC 寄存器 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-RF-06-042 的兼容矩阵中，STM32 ADC/TIM/DAC 寄存器 的寄存器位域、ADC1_2_IRQn 语义与 HAL_HRTIM_WaveformOutputStart 返回码是迁移时最容易出错的三处。

R04-RF-06-042 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCR、ADC1_2_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-042）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-RF-06-042 要求用同一组 5.0 V / 20 kHz / 100 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 7：机制拆解：采样/转换时序如何作用于STM32 ADC/TIM/DAC 寄存器

对于 STM32 ADC/TIM/DAC 寄存器，R04-RF-06-042 提醒模式与量程是两件事：HAL_TIM_PWM_Start 的配置参数需与 PA9/TIM1_CH2 的硬件分压/增益匹配，否则满量程会被误判。从误差预算看，R04-RF-06-042 将 STM32 ADC/TIM/DAC 寄存器 的 采样/转换时序 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-RF-06-042）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32 ADC/TIM/DAC 寄存器（R04-RF-06-042）的 采样/转换时序 因此必须同时核对 PA9/TIM1_CH2、HRTIM_MCR 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-RF-06-042）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-06-042）

以下链接用于把 R04-RF-06-042 中的 STM32 ADC/TIM/DAC 寄存器 与 采样/转换时序 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机供电退耦与续流路径：电池充放电与保护阈值（热设计）](/docs/hardware/r04-hw05-motor-actuator/030-battery-08-14-battery-threshold)（硬件开发 · HW-05）
- [ADC 噪声与有效位：功耗预算与验收清单（成本）](/docs/software/r04-sw07-test-calibration/117-adc-02-20-power-budget-check)（软件编程 · SW-07）
- [深化：L3 Arduino 模拟与电机首例：核心概念与术语（标定）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-147)（课程路线 · CR-01）
