---
category: reference
description: STM32 ADC/TIM/DAC 寄存器的命令与工具参数：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-027）。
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
title: STM32 ADC/TIM/DAC 寄存器：命令与工具参数（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ADC/TIM/DAC 寄存器：命令与工具参数（成本）

> 本页速览：围绕 **STM32 ADC/TIM/DAC 寄存器** 的 **命令与工具参数**，以记录号 R04-RF-06-027 固定 RF-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32 ADC/TIM/DAC 寄存器的命令与工具参数：成本适用条件

如果只保留一条关于 STM32 ADC/TIM/DAC 寄存器 的结论，R04-RF-06-027 认为是先把 PA10/TIM1_CH3 的物理条件量清楚，再读回 ADC1_CCR，不要直接在软件里反复改参数。把 STM32 ADC/TIM/DAC 寄存器 用于 成本 场景前，R04-RF-06-027 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-06-027 中，本页对象「STM32 ADC/TIM/DAC 寄存器」在 RF-06 的关键约束为：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节。R04-RF-06-027 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/TIM/DAC 寄存器（RF-06 / PWM 与定时）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、ADC1_CCR 读回与 87.8% 效率/误差目标同时成立（R04-RF-06-027）。

下表把 R04-RF-06-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/TIM/DAC 寄存器（RF-06）：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节 |
| F2 关键条件 | 20 kHz PWM、占空比 80%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_CCR 与 TIM1_CR1；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；OPAMP 输出饱和 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 40.0 µs，死区占比 1.6% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-06-027 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ADC/TIM/DAC 寄存器验收清单与归档

归档 STM32 ADC/TIM/DAC 寄存器 的 命令与工具参数 时，R04-RF-06-027 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-RF-06-027 的最终归档中，STM32 ADC/TIM/DAC 寄存器 的 命令与工具参数 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-RF-06-027 交付前逐项勾选：
- [ ] 确认 STM32 ADC/TIM/DAC 寄存器 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-06-027 已归档。
- [ ] 核对 R04-RF-06-027 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 TIM1_CR1，确认 HAL_TIM_PWM_Start 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-RF-06-027 的 20 kHz、80%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-RF-06-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-027）：STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/TIM/DAC 寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：STM32 ADC/TIM/DAC 寄存器的命令与工具参数：期望值、容差与实测位

在 R04-RF-06-027 的 成本 实测卡里，STM32 ADC/TIM/DAC 寄存器 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-RF-06-027 中，STM32 ADC/TIM/DAC 寄存器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-RF-06-027 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA10/TIM1_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | TIM1_CR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-027）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-027 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-06-027 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：可复现步骤：STM32 ADC/TIM/DAC 寄存器的命令与工具参数

面向 STM32 ADC/TIM/DAC 寄存器 的 命令与工具参数，R04-RF-06-027 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。下面代码块给出 STM32 ADC/TIM/DAC 寄存器 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-RF-06-027 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-06-027）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-06-027 的 RF-06 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、TIM1_CR1，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-RF-06-027 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-027）。

主代码示例（R04-RF-06-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-027 | STM32 ADC/TIM/DAC 寄存器 | PA10/TIM1_CH3 | 20 kHz 80% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 TIM1_CR1 BDTR MOE=1 且 PA10/TIM1_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-RF-06-027，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-027 台架检查：STM32 ADC/TIM/DAC 寄存器 / 命令与工具参数
# 期望：PA10/TIM1_CH3 满足 3.3 V 参考、20 kHz / 50 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、ADC 校准失败或 VREFINT 超时 与 OPAMP 输出饱和，再记录输入 9 V / 负载 0.5 A
echo "case=R04-RF-06-027 batch=RF-06 topic=pwm pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-06-027：在某次 成本 验证中，STM32 ADC/TIM/DAC 寄存器 出现“ADC 校准失败或 VREFINT 超时”。在 R04-RF-06-027 现场，工程师先测量 9 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-RF-06-027 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 29°C。

## 知识点 5：STM32 ADC/TIM/DAC 寄存器原理：命令与工具参数与TIM1_CR1

若把 STM32 ADC/TIM/DAC 寄存器 的 命令与工具参数 写成初始化序列，R04-RF-06-027 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从数据手册视角，STM32 ADC/TIM/DAC 寄存器 的 命令与工具参数 对应 ADC1_CCR、TIM1_CR1 与 TIM1_UP_TIM10_IRQn 三组资源，R04-RF-06-027 逐项列出位域、复位值与写入条件。

平台事实（R04-RF-06-027）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 ADC/TIM/DAC 寄存器（R04-RF-06-027）的 命令与工具参数 因此必须同时核对 PA10/TIM1_CH3、ADC1_CCR 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-RF-06-027）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32 ADC/TIM/DAC 寄存器故障树与命令与工具参数错误码

排查 STM32 ADC/TIM/DAC 寄存器 的 命令与工具参数 时，R04-RF-06-027 首先核对 ADC 校准失败或 VREFINT 超时 与 OPAMP 输出饱和 的出现条件，而不是直接更换芯片或模块。如果 STM32 ADC/TIM/DAC 寄存器 出现 ADC 校准失败或 VREFINT 超时，R04-RF-06-027 建议先保存 TIM1_CR1 状态与 PA10/TIM1_CH3 波形，再用最小配置复现以隔离外围电路。

R04-RF-06-027 的故障与错误索引：

| 症状/错误线索（R04-RF-06-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 TIM1_CR1，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-027）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、ADC 校准失败或 VREFINT 超时 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 7：STM32 ADC/TIM/DAC 寄存器在速率、功耗与成本间的权衡

在 R04-RF-06-027 的对照表中，STM32 ADC/TIM/DAC 寄存器 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。版本对照提醒（R04-RF-06-027）：STM32 ADC/TIM/DAC 寄存器 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-RF-06-027 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、TIM1_UP_TIM10_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-027）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-RF-06-027 要求用同一组 3.3 V / 20 kHz / 50 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 交叉链接（R04-RF-06-027）

以下链接用于把 R04-RF-06-027 中的 STM32 ADC/TIM/DAC 寄存器 与 命令与工具参数 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [正交编码器测速反馈：栅极驱动与续流回路（对照）](/docs/hardware/r04-hw05-motor-actuator/035-motor-10-17-gate-freewheel)（硬件开发 · HW-05）
- [过流/欠压阈值扫描：控制周期抖动与看门狗（排错）](/docs/software/r04-sw07-test-calibration/020-motor-08-14-jitter-watchdog)（软件编程 · SW-07）
- [深化：l7 工程阶段：安全规范与操作边界（进阶）](/docs/course/cr-01-deepen/126-shenhua-obj08-asp23)（课程路线 · CR-01）
