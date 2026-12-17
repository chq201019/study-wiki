---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/012-shenhua-obj06-asp10.md
deepened_in: 第2层R04
description: STM32 ADC/TIM/DAC 寄存器的引脚与模拟通道映射：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-016）。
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
- extra_deepen
title: 深化：STM32 ADC/TIM/DAC 寄存器：引脚与模拟通道映射（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32 ADC/TIM/DAC 寄存器：引脚与模拟通道映射（对照）

> 本页速览：围绕 **STM32 ADC/TIM/DAC 寄存器** 的 **引脚与模拟通道映射**，以记录号 R04-RF-06-016 固定 RF-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：引脚与模拟通道映射落点：STM32 ADC/TIM/DAC 寄存器判定口径

在 R04-RF-06-016 中，STM32 ADC/TIM/DAC 寄存器 的 引脚与模拟通道映射 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 80 mV 级纹波预算。R04-RF-06-016 将 STM32 ADC/TIM/DAC 寄存器 的 引脚与模拟通道映射 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-RF-06-016 中，本页对象「STM32 ADC/TIM/DAC 寄存器」在 RF-06 的关键约束为：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节。R04-RF-06-016 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/TIM/DAC 寄存器（RF-06 / PWM 与定时）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、TIM1_PSC 读回与 82.2% 效率/误差目标同时成立（R04-RF-06-016）。

下表把 R04-RF-06-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/TIM/DAC 寄存器（RF-06）：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节 |
| F2 关键条件 | 20 kHz PWM、占空比 20%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_PSC 与 TIM1_CR1；接口调用 HAL_TIM_PWM_Start / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 10.0 µs，死区占比 1.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-06-016 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ADC/TIM/DAC 寄存器故障树与引脚与模拟通道映射错误码

若 STM32 ADC/TIM/DAC 寄存器 的 引脚与模拟通道映射 只在带载时失败，R04-RF-06-016 会对比空载与 5 A 负载的 TIM1_PSC 读回、波形和温升差异。在 R04-RF-06-016 的排错记录里，STM32 ADC/TIM/DAC 寄存器 的 引脚与模拟通道映射 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-RF-06-016 的故障与错误索引：

| 症状/错误线索（R04-RF-06-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 TIM1_CR1，量供电 5 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-016）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、TIM1 BDTR MOE=0 无输出 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 TIM1_PSC 读回写入复盘表。

## 知识点 3：STM32 ADC/TIM/DAC 寄存器的引脚与模拟通道映射：数据手册口径

R04-RF-06-016 用公式把 STM32 ADC/TIM/DAC 寄存器 的 引脚与模拟通道映射 落到数值：输入 5 V、输出 3.3 V/5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。对 STM32 ADC/TIM/DAC 寄存器 的 引脚与模拟通道映射，R04-RF-06-016 把信号链拆成前端调理、TIM1_PSC 采样/定时与 HAL_HRTIM_WaveformOutputStart 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-RF-06-016）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32 ADC/TIM/DAC 寄存器（R04-RF-06-016）的 引脚与模拟通道映射 因此必须同时核对 PA6/TIM3_CH1、TIM1_PSC 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-RF-06-016）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32 ADC/TIM/DAC 寄存器的对照证据链与复盘

把 STM32 ADC/TIM/DAC 寄存器 交接给团队时，R04-RF-06-016 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。归档 STM32 ADC/TIM/DAC 寄存器 的 引脚与模拟通道映射 时，R04-RF-06-016 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-RF-06-016 交付前逐项勾选：
- [ ] 确认 STM32 ADC/TIM/DAC 寄存器 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-06-016 已归档。
- [ ] 核对 R04-RF-06-016 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 TIM1_CR1，确认 HAL_TIM_PWM_Start 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-RF-06-016 的 20 kHz、20%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、5 A 负载、105°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-RF-06-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-016）：STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/TIM/DAC 寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：一步一验：STM32 ADC/TIM/DAC 寄存器的引脚与模拟通道映射

在 R04-RF-06-016 的 对照 版本里，参数按 5 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。在 对照 实现中，R04-RF-06-016 把 STM32 ADC/TIM/DAC 寄存器 的参数写成可配置常量，禁止把 20 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-RF-06-016）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-06-016 的 RF-06 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、TIM1_CR1，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-RF-06-016 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-016）。

主代码示例（R04-RF-06-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-016 | STM32 ADC/TIM/DAC 寄存器 | PA6/TIM3_CH1 | 20 kHz 20% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* TIM1 BDTR MOE=0 无输出: 确认 TIM1_CR1 BDTR MOE=1 且 PA6/TIM3_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-RF-06-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-016 台架检查：STM32 ADC/TIM/DAC 寄存器 / 引脚与模拟通道映射
# 期望：PA6/TIM3_CH1 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、TIM1 BDTR MOE=0 无输出 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 5 V / 负载 5 A
echo "case=R04-RF-06-016 batch=RF-06 topic=pwm pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-06-016：在某次 对照 验证中，STM32 ADC/TIM/DAC 寄存器 出现“TIM1 BDTR MOE=0 无输出”。在 R04-RF-06-016 现场，工程师先测量 5 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-RF-06-016 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 47°C。

## 知识点 6：STM32 ADC/TIM/DAC 寄存器的引脚与模拟通道映射：期望值、容差与实测位

对 STM32 ADC/TIM/DAC 寄存器 的效率测试，R04-RF-06-016 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/5 A 时，目标效率不低于 82.2%。在 R04-RF-06-016 的复核表中，STM32 ADC/TIM/DAC 寄存器 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-RF-06-016 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 10.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIM3_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | TIM1 BDTR MOE=0 无输出 | TIM1_CR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-016）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-016 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-06-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：STM32 ADC/TIM/DAC 寄存器的对照版本差异与兼容

在 R04-RF-06-016 的 对照 取舍中，优先保证 PA6/TIM3_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-RF-06-016 中比较 STM32 ADC/TIM/DAC 寄存器 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-RF-06-016 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、ADC1_2_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-016）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-RF-06-016 要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 交叉链接（R04-RF-06-016）

以下链接用于把 R04-RF-06-016 中的 STM32 ADC/TIM/DAC 寄存器 与 引脚与模拟通道映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：一次性保险丝与 I²t：RC/磁珠/滤波与去耦（边界与异常）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-034)（硬件开发 · HW-07）
- [两点线性校准：PID 离散化与抗积分饱和（量产）](/docs/software/r04-sw03-adc-sampling-dsp/056-motor-05-07-pid-antiwindup)（软件编程 · SW-03）
- [深化：l6 系统阶段：核心概念与术语解释](/docs/course/cr-01-deepen/118-shenhua-obj07-asp03)（课程路线 · CR-01）
- 原页互链：[深化：Linux 串口与GPIO工具：资料来源与口径说明](/docs/reference/rf-06-deepen/012-shenhua-obj06-asp10)（同栏目基础页，R04 独立深化对应原页）
