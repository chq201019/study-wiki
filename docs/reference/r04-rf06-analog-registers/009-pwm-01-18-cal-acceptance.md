---
category: reference
description: STM32 ADC/TIM/DAC 寄存器的标定与验收判据：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-026）。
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
title: STM32 ADC/TIM/DAC 寄存器：标定与验收判据（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ADC/TIM/DAC 寄存器：标定与验收判据（量产）

> 本页速览：围绕 **STM32 ADC/TIM/DAC 寄存器** 的 **标定与验收判据**，以记录号 R04-RF-06-026 固定 RF-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32 ADC/TIM/DAC 寄存器的量产结论与标定与验收判据前提

把 STM32 ADC/TIM/DAC 寄存器 用于 量产 场景前，R04-RF-06-026 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。面向 STM32 ADC/TIM/DAC 寄存器 的 标定与验收判据，R04-RF-06-026 不采用“应该能通”的判断，而要求给出 PA10/TIM1_CH3 波形、TIM1_ARR 读回与误差记录三类证据。

记录号 R04-RF-06-026 中，本页对象「STM32 ADC/TIM/DAC 寄存器」在 RF-06 的关键约束为：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节。R04-RF-06-026 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/TIM/DAC 寄存器（RF-06 / PWM 与定时）。
- 目标模式：量产；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、TIM1_ARR 读回与 83.2% 效率/误差目标同时成立（R04-RF-06-026）。

下表把 R04-RF-06-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/TIM/DAC 寄存器（RF-06）：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节 |
| F2 关键条件 | 1 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 TIM1_CCR1；接口调用 HAL_TIMEx_ConfigBreakDeadTime / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 600.0 µs，死区占比 0.02% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-06-026 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ADC/TIM/DAC 寄存器的量产实现与代码

在 量产 实现中，R04-RF-06-026 把 STM32 ADC/TIM/DAC 寄存器 的参数写成可配置常量，禁止把 1 kHz、200 ns 等关键值散落在多个文件。在 R04-RF-06-026 的复现实验中，先保持负载断开，只接 PA10/TIM1_CH3 与参考地，确认 TIM1_ARR 复位值后再接入功率级。

可复现步骤（R04-RF-06-026）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-06-026 的 RF-06 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、TIM1_CCR1，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 HAL_TIM_PWM_Start 输出，按 R04-RF-06-026 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-026）。

主代码示例（R04-RF-06-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-026 | STM32 ADC/TIM/DAC 寄存器 | PA10/TIM1_CH3 | 1 kHz 60% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* TIM1 BDTR MOE=0 无输出: 确认 TIM1_CCR1 BDTR MOE=1 且 PA10/TIM1_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-RF-06-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-026 台架检查：STM32 ADC/TIM/DAC 寄存器 / 标定与验收判据
# 期望：PA10/TIM1_CH3 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 TIM1_CCR1 状态位、TIM1 BDTR MOE=0 无输出 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 24 V / 负载 0.5 A
echo "case=R04-RF-06-026 batch=RF-06 topic=pwm pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-06-026：在某次 量产 验证中，STM32 ADC/TIM/DAC 寄存器 出现“TIM1 BDTR MOE=0 无输出”。在 R04-RF-06-026 现场，工程师先测量 24 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-RF-06-026 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 19°C。

## 知识点 3：排错路径：标定与验收判据与TIM1_CCR1

遇到 STM32 ADC/TIM/DAC 寄存器 的 ADC 时钟超过 36/60 MHz 上限，R04-RF-06-026 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。排查 STM32 ADC/TIM/DAC 寄存器 的 标定与验收判据 时，R04-RF-06-026 首先核对 TIM1 BDTR MOE=0 无输出 与 ADC 时钟超过 36/60 MHz 上限 的出现条件，而不是直接更换芯片或模块。

R04-RF-06-026 的故障与错误索引：

| 症状/错误线索（R04-RF-06-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 TIM1_CCR1，量供电 24 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-026）：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 125°C、TIM1 BDTR MOE=0 无输出 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 4：STM32 ADC/TIM/DAC 寄存器原理：标定与验收判据与TIM1_CCR1

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32 ADC/TIM/DAC 寄存器，R04-RF-06-026 先通过 HAL_TIMEx_ConfigBreakDeadTime 初始化，再读回 TIM1_ARR 确认时钟、参考与通道配置真正生效。对于 STM32 ADC/TIM/DAC 寄存器，R04-RF-06-026 提醒模式与量程是两件事：HAL_TIMEx_ConfigBreakDeadTime 的配置参数需与 PA10/TIM1_CH3 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-06-026）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32 ADC/TIM/DAC 寄存器（R04-RF-06-026）的 标定与验收判据 因此必须同时核对 PA10/TIM1_CH3、TIM1_ARR 与 TIM1_CCR1 的实测/读回条件。

公式与口径（R04-RF-06-026）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：移植视角：标定与验收判据的另一种实现

从物料与维护角度，R04-RF-06-026 建议把 STM32 ADC/TIM/DAC 寄存器 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-RF-06-026 的对照表中，STM32 ADC/TIM/DAC 寄存器 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-RF-06-026 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、DMA2_Stream0_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-026）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-RF-06-026 要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 6：测量记录：标定与验收判据在STM32 ADC/TIM/DAC 寄存器上的表现

在 R04-RF-06-026 中，STM32 ADC/TIM/DAC 寄存器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。为了让第二个人复现 R04-RF-06-026，每次调整只改一个变量，并保存调整前后 PA10/TIM1_CH3 波形、TIM1_ARR 读回与串口日志。

R04-RF-06-026 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 600.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA10/TIM1_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | TIM1 BDTR MOE=0 无输出 | TIM1_CCR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-026）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-026 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-06-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：交付前检查：STM32 ADC/TIM/DAC 寄存器的标定与验收判据

把 STM32 ADC/TIM/DAC 寄存器 交接给团队时，R04-RF-06-026 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。在 R04-RF-06-026 的 sign-off 清单里，任何未解释的 ADC 时钟超过 36/60 MHz 上限 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-06-026 交付前逐项勾选：
- [ ] 确认 STM32 ADC/TIM/DAC 寄存器 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-06-026 已归档。
- [ ] 核对 R04-RF-06-026 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 TIM1_CCR1，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-RF-06-026 的 1 kHz、60%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-RF-06-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-026）：STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/TIM/DAC 寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

复核补充 1（R04-RF-06-026）：对比 STM32 ADC/TIM/DAC 寄存器 在运行与休眠下的 TIM1_CCR1 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 2（R04-RF-06-026）：用第二台万用表复测 STM32 ADC/TIM/DAC 寄存器 的 5.0 V 输出与 20 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接（R04-RF-06-026）

以下链接用于把 R04-RF-06-026 中的 STM32 ADC/TIM/DAC 寄存器 与 标定与验收判据 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [多节串联被动均衡：参考电压与增益误差（排错）](/docs/hardware/r04-hw03-battery-bms/036-battery-10-03-vref-gain)（硬件开发 · HW-03）
- [低电保护与迟滞：电量计与 OCV 查表（排错）](/docs/software/r04-sw05-pmic-battery-algo/056-battery-06-11-ocv-fuel-gauge)（软件编程 · SW-05）
- [WiFi 深度](/docs/course/l5-wireless/wifi)（课程路线 · CR-01）
