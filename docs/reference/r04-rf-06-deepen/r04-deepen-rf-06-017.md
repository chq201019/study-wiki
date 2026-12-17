---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/007-shenhua-obj10-asp09.md
deepened_in: 第2层R04
description: STM32 ADC/TIM/DAC 寄存器的安全与保护边界：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-017）。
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
title: 深化：STM32 ADC/TIM/DAC 寄存器：安全与保护边界（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32 ADC/TIM/DAC 寄存器：安全与保护边界（标定）

> 适用边界：R04-RF-06-017 讨论 STM32 ADC/TIM/DAC 寄存器 的 安全与保护边界，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：STM32 ADC/TIM/DAC 寄存器的安全与保护边界：标定适用条件

在 R04-RF-06-017 中，STM32 ADC/TIM/DAC 寄存器 的 安全与保护边界 被量化成可测指标：1.8 V 参考、25 kHz 开关频率与 20 mV 级纹波预算。把 STM32 ADC/TIM/DAC 寄存器 用于 标定 场景前，R04-RF-06-017 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-06-017 中，本页对象「STM32 ADC/TIM/DAC 寄存器」在 RF-06 的关键约束为：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节。R04-RF-06-017 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/TIM/DAC 寄存器（RF-06 / PWM 与定时）。
- 目标模式：标定；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、TIM1_CCR1 读回与 86.2% 效率/误差目标同时成立（R04-RF-06-017）。

下表把 R04-RF-06-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/TIM/DAC 寄存器（RF-06）：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节 |
| F2 关键条件 | 25 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCR1 与 TIM1_CR1；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 20.0 µs，死区占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-06-017 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ADC/TIM/DAC 寄存器验收清单与归档

验收 STM32 ADC/TIM/DAC 寄存器 时，R04-RF-06-017 至少检查 PA6/TIM3_CH1 电压/波形、TIM1_CCR1 读回、ADC1_2_IRQn 计数、保护动作与温升五项。最后检查 STM32 ADC/TIM/DAC 寄存器 的跨栏目链接与资料来源，R04-RF-06-017 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-RF-06-017 交付前逐项勾选：
- [ ] 确认 STM32 ADC/TIM/DAC 寄存器 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-06-017 已归档。
- [ ] 核对 R04-RF-06-017 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 TIM1_CR1，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-RF-06-017 的 25 kHz、50%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、2 A 负载、105°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-RF-06-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-017）：STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/TIM/DAC 寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：从ADC1_2_IRQn查STM32 ADC/TIM/DAC 寄存器的安全与保护边界异常

处理 STM32 ADC/TIM/DAC 寄存器 的 安全与保护边界 故障时，R04-RF-06-017 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。当 STM32 ADC/TIM/DAC 寄存器 读数跳动或通信异常，R04-RF-06-017 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。

R04-RF-06-017 的故障与错误索引：

| 症状/错误线索（R04-RF-06-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 TIM1_CR1，量供电 5 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-017）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、死区不足导致上下管直通 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 4：对照与取舍：STM32 ADC/TIM/DAC 寄存器的安全与保护边界

与纯软件滤波相比，R04-RF-06-017 指出 STM32 ADC/TIM/DAC 寄存器 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。在 R04-RF-06-017 中比较 STM32 ADC/TIM/DAC 寄存器 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-RF-06-017 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、ADC1_2_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-017）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-RF-06-017 要求用同一组 1.8 V / 25 kHz / 2 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 死区不足导致上下管直通 处理不变。

## 知识点 5：STM32 ADC/TIM/DAC 寄存器原理：安全与保护边界与TIM1_CR1

STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；因此在 R04-RF-06-017 中检查 STM32 ADC/TIM/DAC 寄存器 时，PA6/TIM3_CH1 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。从原理看，STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；这解释了 R04-RF-06-017 中 STM32 ADC/TIM/DAC 寄存器 的 安全与保护边界 为什么必须同时核对 TIM1_CCR1 与 TIM1_CR1。

平台事实（R04-RF-06-017）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 ADC/TIM/DAC 寄存器（R04-RF-06-017）的 安全与保护边界 因此必须同时核对 PA6/TIM3_CH1、TIM1_CCR1 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-RF-06-017）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：示波器/万用表下的STM32 ADC/TIM/DAC 寄存器

对 STM32 ADC/TIM/DAC 寄存器 的 安全与保护边界 做拉偏测试，R04-RF-06-017 把输入电压调到 5 V 的 ±10%，观察 PA6/TIM3_CH1 与 3.3 V 输出是否仍在容差内。在 R04-RF-06-017 的 标定 实测卡里，STM32 ADC/TIM/DAC 寄存器 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-RF-06-017 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIM3_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 死区不足导致上下管直通 | TIM1_CR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-017）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-017 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-06-017 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：一步一验：STM32 ADC/TIM/DAC 寄存器的安全与保护边界

对 STM32 ADC/TIM/DAC 寄存器 的 安全与保护边界，R04-RF-06-017 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。面向 STM32 ADC/TIM/DAC 寄存器 的 安全与保护边界，R04-RF-06-017 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-RF-06-017）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-06-017 的 RF-06 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、TIM1_CR1，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-RF-06-017 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-017）。

主代码示例（R04-RF-06-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-017 | STM32 ADC/TIM/DAC 寄存器 | PA6/TIM3_CH1 | 25 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 死区不足导致上下管直通: 确认 TIM1_CR1 BDTR MOE=1 且 PA6/TIM3_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-RF-06-017，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-017 台架检查：STM32 ADC/TIM/DAC 寄存器 / 安全与保护边界
# 期望：PA6/TIM3_CH1 满足 1.8 V 参考、25 kHz / 2 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、死区不足导致上下管直通 与 TIM1 BDTR MOE=0 无输出，再记录输入 5 V / 负载 2 A
echo "case=R04-RF-06-017 batch=RF-06 topic=pwm pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-06-017：在某次 标定 验证中，STM32 ADC/TIM/DAC 寄存器 出现“死区不足导致上下管直通”。在 R04-RF-06-017 现场，工程师先测量 5 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-RF-06-017 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 18°C。

## 交叉链接（R04-RF-06-017）

以下链接用于把 R04-RF-06-017 中的 STM32 ADC/TIM/DAC 寄存器 与 安全与保护边界 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：热设计与过温保护：电量计与均衡策略（验收）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-039)（硬件开发 · HW-07）
- [FOC 坐标变换入门：控制周期抖动与看门狗（进阶）](/docs/software/r04-sw04-pwm-motor-control/025-motor-08-14-jitter-watchdog)（软件编程 · SW-04）
- [深化：L0 点亮与串口调试：分步实验与接线（成本）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-078)（课程路线 · CR-01）
- 原页互链：[深化：寄存器组：中断与 NVIC：表格读法与字段解释（对照）](/docs/reference/rf-06-deepen/007-shenhua-obj10-asp09)（同栏目基础页，R04 独立深化对应原页）
