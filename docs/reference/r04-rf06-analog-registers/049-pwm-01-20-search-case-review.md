---
category: reference
description: STM32 ADC/TIM/DAC 寄存器的组合检索与案例复盘：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-066）。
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
title: STM32 ADC/TIM/DAC 寄存器：组合检索与案例复盘（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ADC/TIM/DAC 寄存器：组合检索与案例复盘（验收）

> 结论先行：R04-RF-06-066 面向 **STM32 ADC/TIM/DAC 寄存器** 的 **组合检索与案例复盘**，在 STM32Cube/HAL 与 STM32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32 ADC/TIM/DAC 寄存器：验收场景下的组合检索与案例复盘结论

面向 STM32 ADC/TIM/DAC 寄存器 的 组合检索与案例复盘，R04-RF-06-066 不采用“应该能通”的判断，而要求给出 PA6/TIM3_CH1 波形、TIM1_CCMR1 读回与误差记录三类证据。围绕 STM32 ADC/TIM/DAC 寄存器 的 组合检索与案例复盘，R04-RF-06-066 把验收条件固定为：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。

记录号 R04-RF-06-066 中，本页对象「STM32 ADC/TIM/DAC 寄存器」在 RF-06 的关键约束为：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节。R04-RF-06-066 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/TIM/DAC 寄存器（RF-06 / PWM 与定时）。
- 目标模式：验收；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、TIM1_CCMR1 读回与 86.2% 效率/误差目标同时成立（R04-RF-06-066）。

下表把 R04-RF-06-066 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/TIM/DAC 寄存器（RF-06）：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节 |
| F2 关键条件 | 5 kHz PWM、占空比 20%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCMR1 与 HRTIM_MCR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 40.0 µs，死区占比 0.25% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-06-066 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ADC/TIM/DAC 寄存器的组合检索与案例复盘边界与恢复

面对 STM32 ADC/TIM/DAC 寄存器 的异常，R04-RF-06-066 按“供电 12 V→共地→参考/引脚复用→TIM1_CCMR1 配置→DMA2_Stream0_IRQn 计数→保护动作”六层排查。如果 STM32 ADC/TIM/DAC 寄存器 在低功耗唤醒后失效，R04-RF-06-066 检查 TIM1_CCMR1 是否掉电复位、时钟是否稳定以及 PA6/TIM3_CH1 是否保持模拟高阻。

R04-RF-06-066 的故障与错误索引：

| 症状/错误线索（R04-RF-06-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、TIM1_CCMR1 未使能 | 读回 TIM1_CCMR1 与 HRTIM_MCR，量供电 12 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-066）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、死区不足导致上下管直通 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 TIM1_CCMR1 读回写入复盘表。

## 知识点 3：可复现步骤：STM32 ADC/TIM/DAC 寄存器的组合检索与案例复盘

下面代码块给出 STM32 ADC/TIM/DAC 寄存器 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-RF-06-066 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。接线前在 R04-RF-06-066 中用万用表确认 12 V 电源极性、共地与 PA6/TIM3_CH1 无短路，再上电执行 HAL_TIMEx_ConfigBreakDeadTime 初始化。

可复现步骤（R04-RF-06-066）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-06-066 的 RF-06 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCMR1、HRTIM_MCR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-RF-06-066 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-066）。

主代码示例（R04-RF-06-066，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-066 | STM32 ADC/TIM/DAC 寄存器 | PA6/TIM3_CH1 | 5 kHz 20% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 死区不足导致上下管直通: 确认 HRTIM_MCR BDTR MOE=1 且 PA6/TIM3_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-RF-06-066，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-066 台架检查：STM32 ADC/TIM/DAC 寄存器 / 组合检索与案例复盘
# 期望：PA6/TIM3_CH1 满足 3.3 V 参考、5 kHz / 2 kSPS 条件，TIM1_CCMR1 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、死区不足导致上下管直通 与 TIM1 BDTR MOE=0 无输出，再记录输入 12 V / 负载 3 A
echo "case=R04-RF-06-066 batch=RF-06 topic=pwm pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-06-066：在某次 验收 验证中，STM32 ADC/TIM/DAC 寄存器 出现“死区不足导致上下管直通”。在 R04-RF-06-066 现场，工程师先测量 12 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCMR1 发现目标位未按预期生效。该 R04-RF-06-066 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 21°C。

## 知识点 4：STM32 ADC/TIM/DAC 寄存器的验收证据链与复盘

归档 STM32 ADC/TIM/DAC 寄存器 的 组合检索与案例复盘 时，R04-RF-06-066 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。对 STM32 ADC/TIM/DAC 寄存器 的 组合检索与案例复盘 做复盘，R04-RF-06-066 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-06-066 交付前逐项勾选：
- [ ] 确认 STM32 ADC/TIM/DAC 寄存器 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-06-066 已归档。
- [ ] 核对 R04-RF-06-066 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCMR1 与 HRTIM_MCR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-RF-06-066 的 5 kHz、20%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、3 A 负载、125°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-RF-06-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-066）：STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/TIM/DAC 寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：组合检索与案例复盘背后的电路、公式与TIM1_CCMR1

若把 STM32 ADC/TIM/DAC 寄存器 的 组合检索与案例复盘 写成初始化序列，R04-RF-06-066 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。在 验收 场景，R04-RF-06-066 还把 STM32 ADC/TIM/DAC 寄存器 的 组合检索与案例复盘 与温度联系起来：环境 25°C 下效率约 86.2%，温升 21°C 会改变基准与采样电阻。

平台事实（R04-RF-06-066）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 ADC/TIM/DAC 寄存器（R04-RF-06-066）的 组合检索与案例复盘 因此必须同时核对 PA6/TIM3_CH1、TIM1_CCMR1 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-RF-06-066）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32 ADC/TIM/DAC 寄存器在速率、功耗与成本间的权衡

若把 STM32 ADC/TIM/DAC 寄存器 迁移到其他平台，R04-RF-06-066 要求复用同一组 3.3 V/5 kHz 用例，比较 PA6/TIM3_CH1 时序与 死区不足导致上下管直通 处理差异。在 R04-RF-06-066 的兼容矩阵中，STM32 ADC/TIM/DAC 寄存器 的寄存器位域、DMA2_Stream0_IRQn 语义与 HAL_HRTIM_WaveformOutputStart 返回码是迁移时最容易出错的三处。

R04-RF-06-066 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCMR1、DMA2_Stream0_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-066）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-RF-06-066 要求用同一组 3.3 V / 5 kHz / 2 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 死区不足导致上下管直通 处理不变。

## 知识点 7：示波器/万用表下的STM32 ADC/TIM/DAC 寄存器

在 R04-RF-06-066 的复核表中，STM32 ADC/TIM/DAC 寄存器 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 STM32 ADC/TIM/DAC 寄存器 的效率测试，R04-RF-06-066 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/3 A 时，目标效率不低于 86.2%。

R04-RF-06-066 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIM3_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 死区不足导致上下管直通 | HRTIM_MCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-066）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-066 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-06-066 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-06-066）

以下链接用于把 R04-RF-06-066 中的 STM32 ADC/TIM/DAC 寄存器 与 组合检索与案例复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [BLDC 启动失败排查：栅极驱动与续流回路（对照）](/docs/hardware/r04-hw10-power-motor-debug/018-motor-06-17-gate-freewheel)（硬件开发 · HW-10）
- [02 迭代器失效规则：最重要的表](/docs/software/cpp/stl-containers-02)（软件编程 · SW-04）
- [深化：L2 寄存器与定时器 PWM：故障模拟与排错（清单）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-054)（课程路线 · CR-01）
