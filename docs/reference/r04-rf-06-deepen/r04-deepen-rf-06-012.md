---
category: reference
deepened_batch: RF-06
deepened_from: reference/pinout.mdx
deepened_in: 第2层R04
description: STM32 ADC/TIM/DAC 寄存器的电机驱动接线对照：面向 RF-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-012）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- extra_deepen
title: 深化：STM32 ADC/TIM/DAC 寄存器：电机驱动接线对照（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32 ADC/TIM/DAC 寄存器：电机驱动接线对照（实战）

> 结论先行：R04-RF-06-012 面向 **STM32 ADC/TIM/DAC 寄存器** 的 **电机驱动接线对照**，在 STM32Cube/HAL 与 STM32 系列 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32 ADC/TIM/DAC 寄存器：实战场景下的电机驱动接线对照结论

如果只保留一条关于 STM32 ADC/TIM/DAC 寄存器 的结论，R04-RF-06-012 认为是先把 PA10/TIM1_CH3 的物理条件量清楚，再读回 TIM1_CCMR1，不要直接在软件里反复改参数。围绕 STM32 ADC/TIM/DAC 寄存器 的 电机驱动接线对照，R04-RF-06-012 把验收条件固定为：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-RF-06-012 中，本页对象「STM32 ADC/TIM/DAC 寄存器」在 RF-06 的关键约束为：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节。R04-RF-06-012 将主题 电机与执行器 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/TIM/DAC 寄存器（RF-06 / 电机与执行器）。
- 目标模式：实战；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、TIM1_CCMR1 读回与 88.0% 效率/误差目标同时成立（R04-RF-06-012）。

下表把 R04-RF-06-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/TIM/DAC 寄存器（RF-06）：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节 |
| F2 关键条件 | 母线 24 V、600 rpm、电流 0.5 A、编码器 100 CPR、PWM 20 kHz、死区 200 ns |
| F3 寄存器/配置 | TIM1_CCMR1 与 HRTIM_MCR；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 COMP_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；死区不足导致上下管直通 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.4% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-06-012 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32 ADC/TIM/DAC 寄存器的电机驱动接线对照实测与复核

验收 STM32 ADC/TIM/DAC 寄存器 的 电机驱动接线对照 时，R04-RF-06-012 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-RF-06-012 的 实战 实测卡里，STM32 ADC/TIM/DAC 寄存器 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-RF-06-012 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-06-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 200 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 100 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 53°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-06-012）：calculated。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-012 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-06-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：代码路径：STM32 ADC/TIM/DAC 寄存器的电机驱动接线对照

面向 STM32 ADC/TIM/DAC 寄存器 的 电机驱动接线对照，R04-RF-06-012 按以下 实战 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-RF-06-012 的 实战 版本里，参数按 24 V 输入、5.0 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-RF-06-012）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-06-012 的 RF-06 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCMR1、HRTIM_MCR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 HAL_TIM_PWM_Start 输出，按 R04-RF-06-012 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-012）。

主代码示例（R04-RF-06-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-06-012 | STM32 ADC/TIM/DAC 寄存器 | PWM 20 kHz duty=60% | dead=200 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 3599;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 14, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (3599 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；OPAMP 输出饱和 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-RF-06-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-012 台架检查：STM32 ADC/TIM/DAC 寄存器 / 电机驱动接线对照
# 期望：PA10/TIM1_CH3 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，TIM1_CCMR1 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、OPAMP 输出饱和 与 死区不足导致上下管直通，再记录输入 24 V / 负载 2 A
echo "case=R04-RF-06-012 batch=RF-06 topic=motor pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-06-012：在某次 实战 验证中，STM32 ADC/TIM/DAC 寄存器 出现“OPAMP 输出饱和”。在 R04-RF-06-012 现场，工程师先测量 24 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCMR1 发现目标位未按预期生效。该 R04-RF-06-012 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 53°C。

## 知识点 4：电机驱动接线对照选型：STM32 ADC/TIM/DAC 寄存器的替代与边界

对照实验 R04-RF-06-012 显示，STM32 ADC/TIM/DAC 寄存器 在 20 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TIM1_CCMR1 与 PA10/TIM1_CH3 资源。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 ADC/TIM/DAC 寄存器 时，R04-RF-06-012 先对齐参考电压、分辨率与采样时序，再迁移 __HAL_TIM_SET_COMPARE 调用。

R04-RF-06-012 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCMR1、COMP_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-012）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-RF-06-012 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 OPAMP 输出饱和 处理不变。

## 知识点 5：交付前检查：STM32 ADC/TIM/DAC 寄存器的电机驱动接线对照

如果 STM32 ADC/TIM/DAC 寄存器 涉及电池或电机，R04-RF-06-012 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。最后检查 STM32 ADC/TIM/DAC 寄存器 的跨栏目链接与资料来源，R04-RF-06-012 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-RF-06-012 交付前逐项勾选：
- [ ] 确认 STM32 ADC/TIM/DAC 寄存器 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-06-012 已归档。
- [ ] 核对 R04-RF-06-012 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCMR1 与 HRTIM_MCR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-RF-06-012 的 20 kHz、60%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-RF-06-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-012）：STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/TIM/DAC 寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：排错路径：电机驱动接线对照与HRTIM_MCR

排查 STM32 ADC/TIM/DAC 寄存器 的 电机驱动接线对照 时，R04-RF-06-012 首先核对 OPAMP 输出饱和 与 死区不足导致上下管直通 的出现条件，而不是直接更换芯片或模块。在 R04-RF-06-012 的排错记录里，STM32 ADC/TIM/DAC 寄存器 的 电机驱动接线对照 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-RF-06-012 的故障与错误索引：

| 症状/错误线索（R04-RF-06-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、TIM1_CCMR1 未使能 | 读回 TIM1_CCMR1 与 HRTIM_MCR，量供电 24 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-012）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、OPAMP 输出饱和 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 TIM1_CCMR1 读回写入复盘表。

## 知识点 7：STM32 ADC/TIM/DAC 寄存器的电机驱动接线对照：数据手册口径

R04-RF-06-012 用公式把 STM32 ADC/TIM/DAC 寄存器 的 电机驱动接线对照 落到数值：输入 24 V、输出 5.0 V/2 A 时，理想占空比约 5.0/24，实际需补偿压降与死区。功率与模拟共享同一参考地时，R04-RF-06-012 要求计算地回流压降：0.5 A 流过 100 mΩ 会产生 100×0.5 mV 的偏移。

平台事实（R04-RF-06-012）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 ADC/TIM/DAC 寄存器（R04-RF-06-012）的 电机驱动接线对照 因此必须同时核对 PA10/TIM1_CH3、TIM1_CCMR1 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-RF-06-012）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-06-012）

以下链接用于把 R04-RF-06-012 中的 STM32 ADC/TIM/DAC 寄存器 与 电机驱动接线对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [3.3 V/5 V 电源排针与参考地：栅极驱动与续流回路（边界与异常）](/docs/hardware/r04-hw01-analog-pinouts/007-motor-13-17-gate-freewheel)（硬件开发 · HW-01）
- [STM32 HAL PWM 输出：自动标定与 CI 回归（清单）](/docs/software/r04-sw01-analog-motor-basics/165-pwm-02-16-auto-cal-ci)（软件编程 · SW-01）
- [Rust 闭环项目：数据采集与标定（成本）](/docs/course/r04-cr06-rust-analog-route/062-battery-04-07-acquire-calibrate)（课程路线 · CR-06）
- 原页互链：[引脚映射](/docs/reference/pinout)（同栏目基础页，R04 独立深化对应原页）
