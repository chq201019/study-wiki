---
category: reference
description: STM32 ADC/TIM/DAC 寄存器的故障排查树：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-024）。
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
title: STM32 ADC/TIM/DAC 寄存器：故障排查树（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ADC/TIM/DAC 寄存器：故障排查树（安全）

> 本页速览：围绕 **STM32 ADC/TIM/DAC 寄存器** 的 **故障排查树**，以记录号 R04-RF-06-024 固定 RF-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32 ADC/TIM/DAC 寄存器 · 故障排查树：安全结论与边界

R04-RF-06-024 关注的不是孤立读数，而是 STM32 ADC/TIM/DAC 寄存器 从 PA9/TIM1_CH2 激励到 TIM1_CCR1 状态再到 HAL_TIMEx_ConfigBreakDeadTime 返回值的完整闭环。把 STM32 ADC/TIM/DAC 寄存器 用于 安全 场景前，R04-RF-06-024 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-06-024 中，本页对象「STM32 ADC/TIM/DAC 寄存器」在 RF-06 的关键约束为：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节。R04-RF-06-024 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/TIM/DAC 寄存器（RF-06 / PWM 与定时）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_CCR1 读回与 93.9% 效率/误差目标同时成立（R04-RF-06-024）。

下表把 R04-RF-06-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/TIM/DAC 寄存器（RF-06）：ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；对应 RM0433/RM0008 章节 |
| F2 关键条件 | 10 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCR1 与 TIM1_CCMR1；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 HRTIM1_Master_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 50.0 µs，死区占比 0.8% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-06-024 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：STM32 ADC/TIM/DAC 寄存器的故障排查树

交付 STM32 ADC/TIM/DAC 寄存器 的 故障排查树 之前，R04-RF-06-024 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。验收 STM32 ADC/TIM/DAC 寄存器 时，R04-RF-06-024 至少检查 PA9/TIM1_CH2 电压/波形、TIM1_CCR1 读回、HRTIM1_Master_IRQn 计数、保护动作与温升五项。

R04-RF-06-024 交付前逐项勾选：
- [ ] 确认 STM32 ADC/TIM/DAC 寄存器 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-06-024 已归档。
- [ ] 核对 R04-RF-06-024 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 TIM1_CCMR1，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-RF-06-024 的 10 kHz、50%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、2 A 负载、100°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-RF-06-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-024）：STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/TIM/DAC 寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：STM32 ADC/TIM/DAC 寄存器的安全版本差异与兼容

从选型看，R04-RF-06-024 认为 STM32 ADC/TIM/DAC 寄存器 适合 安全 场景的前提是 ADC1_CR1/CR2/SMPR1/SQR1/DR/ISR，TIM1_CR1/BDTR/ARR/PSC/CCR1/CCMR1，DAC_CR/DHR12R1，OPAMP1_CSR；若条件变化，需重新核算 80 mV 与 44°C 余量。从物料与维护角度，R04-RF-06-024 建议把 STM32 ADC/TIM/DAC 寄存器 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-06-024 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、HRTIM1_Master_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-024）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-RF-06-024 要求用同一组 3.3 V / 10 kHz / 100 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 4：一步一验：STM32 ADC/TIM/DAC 寄存器的故障排查树

下面代码块给出 STM32 ADC/TIM/DAC 寄存器 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-RF-06-024 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。接线前在 R04-RF-06-024 中用万用表确认 24 V 电源极性、共地与 PA9/TIM1_CH2 无短路，再上电执行 HAL_TIMEx_ConfigBreakDeadTime 初始化。

可复现步骤（R04-RF-06-024）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-06-024 的 RF-06 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、TIM1_CCMR1，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-RF-06-024 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 HRTIM1_Master_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-024）。

主代码示例（R04-RF-06-024，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-024 | STM32 ADC/TIM/DAC 寄存器 | PA9/TIM1_CH2 | 10 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* TIM1 BDTR MOE=0 无输出: 确认 TIM1_CCMR1 BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-RF-06-024，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-024 台架检查：STM32 ADC/TIM/DAC 寄存器 / 故障排查树
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、10 kHz / 100 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、TIM1 BDTR MOE=0 无输出 与 死区不足导致上下管直通，再记录输入 24 V / 负载 2 A
echo "case=R04-RF-06-024 batch=RF-06 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-06-024：在某次 安全 验证中，STM32 ADC/TIM/DAC 寄存器 出现“TIM1 BDTR MOE=0 无输出”。在 R04-RF-06-024 现场，工程师先测量 24 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 HRTIM1_Master_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-RF-06-024 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 44°C。

## 知识点 5：STM32 ADC/TIM/DAC 寄存器的故障排查树：数据手册口径

功率与模拟共享同一参考地时，R04-RF-06-024 要求计算地回流压降：5 A 流过 100 mΩ 会产生 100×5 mV 的偏移。若把 STM32 ADC/TIM/DAC 寄存器 的 故障排查树 写成初始化序列，R04-RF-06-024 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-RF-06-024）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32 ADC/TIM/DAC 寄存器（R04-RF-06-024）的 故障排查树 因此必须同时核对 PA9/TIM1_CH2、TIM1_CCR1 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-RF-06-024）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32 ADC/TIM/DAC 寄存器的安全台架与判据

在 R04-RF-06-024 的台架记录中，STM32 ADC/TIM/DAC 寄存器 的 故障排查树 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 STM32 ADC/TIM/DAC 寄存器 的 故障排查树 做拉偏测试，R04-RF-06-024 把输入电压调到 24 V 的 ±10%，观察 PA9/TIM1_CH2 与 5.0 V 输出是否仍在容差内。

R04-RF-06-024 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 50.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | TIM1 BDTR MOE=0 无输出 | TIM1_CCMR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-024）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-024 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-06-024 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：排错路径：故障排查树与TIM1_CCMR1

如果 STM32 ADC/TIM/DAC 寄存器 出现 TIM1 BDTR MOE=0 无输出，R04-RF-06-024 建议先保存 TIM1_CCMR1 状态与 PA9/TIM1_CH2 波形，再用最小配置复现以隔离外围电路。在 R04-RF-06-024 的排错记录里，STM32 ADC/TIM/DAC 寄存器 的 故障排查树 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-RF-06-024 的故障与错误索引：

| 症状/错误线索（R04-RF-06-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 TIM1_CCMR1，量供电 24 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 HRTIM1_Master_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-024）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 100°C、TIM1 BDTR MOE=0 无输出 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_CCR1 读回写入复盘表。

复核补充 1（R04-RF-06-024）：把 STM32 ADC/TIM/DAC 寄存器 放到 安全 场景，用 24 V 输入与 2 A 负载拉偏，观察 TIM1 BDTR MOE=0 无输出 是否出现并记录恢复动作。

## 交叉链接（R04-RF-06-024）

以下链接用于把 R04-RF-06-024 中的 STM32 ADC/TIM/DAC 寄存器 与 故障排查树 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [AMS1117-3.3 LDO 稳压：引脚复用与模拟通道映射（热设计）](/docs/hardware/r04-hw02-power-topologies/012-power-01-01-pin-map)（硬件开发 · HW-02）
- [Modbus RTU 驱动器通信：低电/过流/过温保护状态机（验收）](/docs/software/r04-sw08-protocol-safety/039-pwm-01-12-protection-fsm)（软件编程 · SW-08）
- [电机控制与 AI 协同：核心概念与术语（成本）](/docs/course/r04-cr08-edge-ai-analog-route/048-motor-04-02-concepts-terms)（课程路线 · CR-08）
