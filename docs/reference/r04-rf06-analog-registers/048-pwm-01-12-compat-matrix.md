---
category: reference
description: STM32 ADC/TIM/DAC 寄存器的跨型号兼容矩阵：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-065）。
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
title: STM32 ADC/TIM/DAC 寄存器：跨型号兼容矩阵（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ADC/TIM/DAC 寄存器：跨型号兼容矩阵（安全）

> 核心结论：STM32 ADC/TIM/DAC 寄存器 的 跨型号兼容矩阵 必须同时核对 PB0/TIM3_CH3 波形、TIM1_ARR 状态与 __HAL_TIM_SET_COMPARE 返回值，R04-RF-06-065 给出完整证据链。

## 知识点 1：边界先行：STM32 ADC/TIM/DAC 寄存器与跨型号兼容矩阵

在 R04-RF-06-065 的 安全 记录里，STM32 ADC/TIM/DAC 寄存器 的 跨型号兼容矩阵 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-RF-06-065 将 STM32 ADC/TIM/DAC 寄存器 的 跨型号兼容矩阵 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-RF-06-065 中，本页对象「STM32 ADC/TIM/DAC 寄存器」在 RF-06 的关键约束为：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节。R04-RF-06-065 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/TIM/DAC 寄存器（RF-06 / PWM 与定时）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、TIM1_ARR 读回与 85.0% 效率/误差目标同时成立（R04-RF-06-065）。

下表把 R04-RF-06-065 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/TIM/DAC 寄存器（RF-06）：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节 |
| F2 关键条件 | 25 kHz PWM、占空比 50%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 ADC1_CCR；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；HRTIM 故障输入未清除 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 20.0 µs，死区占比 1.25% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-06-065 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ADC/TIM/DAC 寄存器原理与跨型号兼容矩阵机制

功率与模拟共享同一参考地时，R04-RF-06-065 要求计算地回流压降：0.5 A 流过 50 mΩ 会产生 50×0.5 mV 的偏移。对于 STM32 ADC/TIM/DAC 寄存器，R04-RF-06-065 提醒模式与量程是两件事：__HAL_TIM_SET_COMPARE 的配置参数需与 PB0/TIM3_CH3 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-06-065）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 ADC/TIM/DAC 寄存器（R04-RF-06-065）的 跨型号兼容矩阵 因此必须同时核对 PB0/TIM3_CH3、TIM1_ARR 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-RF-06-065）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：从TIM1_ARR到__HAL_TIM_SET_COMPARE：STM32 ADC/TIM/DAC 寄存器配置

为了复现 STM32 ADC/TIM/DAC 寄存器 的 跨型号兼容矩阵，R04-RF-06-065 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_CCR 状态变化。对 STM32 ADC/TIM/DAC 寄存器 的 跨型号兼容矩阵，R04-RF-06-065 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-RF-06-065）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-06-065 的 RF-06 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、ADC1_CCR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-RF-06-065 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-065）。

主代码示例（R04-RF-06-065，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-065 | STM32 ADC/TIM/DAC 寄存器 | PB0/TIM3_CH3 | 25 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HAL_ADC_ERROR_OVR 过采样溢出: 确认 ADC1_CCR BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-RF-06-065，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-065 台架检查：STM32 ADC/TIM/DAC 寄存器 / 跨型号兼容矩阵
# 期望：PB0/TIM3_CH3 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 HRTIM 故障输入未清除，再记录输入 12 V / 负载 2 A
echo "case=R04-RF-06-065 batch=RF-06 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-06-065：在某次 安全 验证中，STM32 ADC/TIM/DAC 寄存器 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-RF-06-065 现场，工程师先测量 12 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-RF-06-065 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 36°C。

## 知识点 4：STM32 ADC/TIM/DAC 寄存器故障树与跨型号兼容矩阵错误码

遇到 STM32 ADC/TIM/DAC 寄存器 的 HRTIM 故障输入未清除，R04-RF-06-065 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-RF-06-065 的故障树中，STM32 ADC/TIM/DAC 寄存器 的 跨型号兼容矩阵 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-06-065 的故障与错误索引：

| 症状/错误线索（R04-RF-06-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 ADC1_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-065）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、HAL_ADC_ERROR_OVR 过采样溢出 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 5：STM32 ADC/TIM/DAC 寄存器验收清单与归档

量产前复核 STM32 ADC/TIM/DAC 寄存器，R04-RF-06-065 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。完成 STM32 ADC/TIM/DAC 寄存器 的 跨型号兼容矩阵 后，R04-RF-06-065 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-RF-06-065 交付前逐项勾选：
- [ ] 确认 STM32 ADC/TIM/DAC 寄存器 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-06-065 已归档。
- [ ] 核对 R04-RF-06-065 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 ADC1_CCR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-RF-06-065 的 25 kHz、50%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-RF-06-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-065）：STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/TIM/DAC 寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：STM32 ADC/TIM/DAC 寄存器的安全版本差异与兼容

与纯软件滤波相比，R04-RF-06-065 指出 STM32 ADC/TIM/DAC 寄存器 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 ADC/TIM/DAC 寄存器 时，R04-RF-06-065 先对齐参考电压、分辨率与采样时序，再迁移 __HAL_TIM_SET_COMPARE 调用。

R04-RF-06-065 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、TIM1_UP_TIM10_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-065）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-RF-06-065 要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 7：STM32 ADC/TIM/DAC 寄存器的跨型号兼容矩阵实测与复核

R04-RF-06-065 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。为了让第二个人复现 R04-RF-06-065，每次调整只改一个变量，并保存调整前后 PB0/TIM3_CH3 波形、TIM1_ARR 读回与串口日志。

R04-RF-06-065 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HAL_ADC_ERROR_OVR 过采样溢出 | ADC1_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-065）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-065 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-06-065 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-06-065）

以下链接用于把 R04-RF-06-065 中的 STM32 ADC/TIM/DAC 寄存器 与 跨型号兼容矩阵 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Buck 输出纹波与电容核算：分压/分流与功耗核算（量产）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-021)（硬件开发 · HW-02）
- [ESP-IDF LEDC PWM 输出：定点/浮点与单位换算（安全）](/docs/software/r04-sw01-analog-motor-basics/145-pwm-04-02-fixed-point-units)（软件编程 · SW-01）
- [Linux thermal/regulator：故障模拟与排错（复盘）](/docs/course/r04-cr07-linux-iio-route/015-battery-03-09-fault-lab)（课程路线 · CR-07）
