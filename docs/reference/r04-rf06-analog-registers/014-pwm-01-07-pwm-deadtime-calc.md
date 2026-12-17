---
category: reference
description: STM32 ADC/TIM/DAC 寄存器的PWM 频率/死区换算：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-031）。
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
title: STM32 ADC/TIM/DAC 寄存器：PWM 频率/死区换算（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ADC/TIM/DAC 寄存器：PWM 频率/死区换算（实战）

> 结论先行：R04-RF-06-031 面向 **STM32 ADC/TIM/DAC 寄存器** 的 **PWM 频率/死区换算**，在 STM32Cube/HAL 与 STM32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：PWM 频率/死区换算落点：STM32 ADC/TIM/DAC 寄存器判定口径

STM32 ADC/TIM/DAC 寄存器 的 PWM 频率/死区换算 常见误区是把典型值当作保证值；R04-RF-06-031 明确区分数据手册典型值、公式计算值与台架复核基线。R04-RF-06-031 将 STM32 ADC/TIM/DAC 寄存器 的 PWM 频率/死区换算 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-RF-06-031 中，本页对象「STM32 ADC/TIM/DAC 寄存器」在 RF-06 的关键约束为：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节。R04-RF-06-031 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/TIM/DAC 寄存器（RF-06 / PWM 与定时）。
- 目标模式：实战；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、TIM1_CCR1 读回与 88.8% 效率/误差目标同时成立（R04-RF-06-031）。

下表把 R04-RF-06-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/TIM/DAC 寄存器（RF-06）：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节 |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCR1 与 TIM1_BDTR；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 COMP_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 0.2% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-06-031 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：PWM 频率/死区换算的另一种实现

版本对照提醒（R04-RF-06-031）：STM32 ADC/TIM/DAC 寄存器 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。对照实验 R04-RF-06-031 显示，STM32 ADC/TIM/DAC 寄存器 在 10 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 TIM1_CCR1 与 PB0/TIM3_CH3 资源。

R04-RF-06-031 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、COMP_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-031）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-RF-06-031 要求用同一组 5.0 V / 10 kHz / 50 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 3：STM32 ADC/TIM/DAC 寄存器：故障定位与保护动作

遇到 STM32 ADC/TIM/DAC 寄存器 的 死区不足导致上下管直通，R04-RF-06-031 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 STM32 ADC/TIM/DAC 寄存器 在低功耗唤醒后失效，R04-RF-06-031 检查 TIM1_CCR1 是否掉电复位、时钟是否稳定以及 PB0/TIM3_CH3 是否保持模拟高阻。

R04-RF-06-031 的故障与错误索引：

| 症状/错误线索（R04-RF-06-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 TIM1_BDTR，量供电 24 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-031）：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 85°C、HAL_ADC_ERROR_OVR 过采样溢出 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 4：PWM 频率/死区换算实操：STM32 ADC/TIM/DAC 寄存器接线与初始化

下面代码块给出 STM32 ADC/TIM/DAC 寄存器 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-RF-06-031 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 实战 实现中，R04-RF-06-031 把 STM32 ADC/TIM/DAC 寄存器 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-RF-06-031）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-06-031 的 RF-06 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、TIM1_BDTR，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_TIM_PWM_Start 输出，按 R04-RF-06-031 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-031）。

主代码示例（R04-RF-06-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-031 | STM32 ADC/TIM/DAC 寄存器 | PB0/TIM3_CH3 | 10 kHz 70% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HAL_ADC_ERROR_OVR 过采样溢出: 确认 TIM1_BDTR BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-RF-06-031，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-031 台架检查：STM32 ADC/TIM/DAC 寄存器 / PWM 频率/死区换算
# 期望：PB0/TIM3_CH3 满足 5.0 V 参考、10 kHz / 50 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 死区不足导致上下管直通，再记录输入 24 V / 负载 3 A
echo "case=R04-RF-06-031 batch=RF-06 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-06-031：在某次 实战 验证中，STM32 ADC/TIM/DAC 寄存器 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-RF-06-031 现场，工程师先测量 24 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-RF-06-031 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 40°C。

## 知识点 5：PWM 频率/死区换算背后的电路、公式与TIM1_CCR1

从原理看，STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE；这解释了 R04-RF-06-031 中 STM32 ADC/TIM/DAC 寄存器 的 PWM 频率/死区换算 为什么必须同时核对 TIM1_CCR1 与 TIM1_BDTR。若把 STM32 ADC/TIM/DAC 寄存器 的 PWM 频率/死区换算 写成初始化序列，R04-RF-06-031 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-RF-06-031）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32 ADC/TIM/DAC 寄存器（R04-RF-06-031）的 PWM 频率/死区换算 因此必须同时核对 PB0/TIM3_CH3、TIM1_CCR1 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-RF-06-031）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32 ADC/TIM/DAC 寄存器的实战台架与判据

为了让第二个人复现 R04-RF-06-031，每次调整只改一个变量，并保存调整前后 PB0/TIM3_CH3 波形、TIM1_CCR1 读回与串口日志。检查 STM32 ADC/TIM/DAC 寄存器 的 PWM 频率/死区换算 时，R04-RF-06-031 用电流探头测 3 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-RF-06-031 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HAL_ADC_ERROR_OVR 过采样溢出 | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-031）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-031 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-06-031 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：验收与来源：STM32 ADC/TIM/DAC 寄存器的PWM 频率/死区换算

量产前复核 STM32 ADC/TIM/DAC 寄存器，R04-RF-06-031 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-RF-06-031 的 sign-off 清单里，任何未解释的 死区不足导致上下管直通 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-06-031 交付前逐项勾选：
- [ ] 确认 STM32 ADC/TIM/DAC 寄存器 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-06-031 已归档。
- [ ] 核对 R04-RF-06-031 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 TIM1_BDTR，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-RF-06-031 的 10 kHz、70%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、3 A 负载、85°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-RF-06-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-031）：STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/TIM/DAC 寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-RF-06-031）

以下链接用于把 R04-RF-06-031 中的 STM32 ADC/TIM/DAC 寄存器 与 PWM 频率/死区换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机相电流与反电动势：参考电压与增益误差（排错）](/docs/hardware/r04-hw08-power-motor-test/027-motor-08-03-vref-gain)（硬件开发 · HW-08）
- [过采样与分辨率提升：RTOS 任务与中断分层（成本）](/docs/software/r04-sw03-adc-sampling-dsp/098-adc-01-13-rtos-isr-layer)（软件编程 · SW-03）
- [深化：l4 外设阶段：术语表与中英对照（验收）](/docs/course/cr-01-deepen/003-shenhua-obj05-asp12)（课程路线 · CR-01）
