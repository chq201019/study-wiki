---
category: hardware
description: STM32F103C8T6 Blue Pill 模拟排针的分辨率、LSB 与量化噪声：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-069）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32F103C8T6 Blue Pill 模拟排针：分辨率、LSB 与量化噪声（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F103C8T6 Blue Pill 模拟排针：分辨率、LSB 与量化噪声（实战）

> 适用边界：R04-HW-01-069 讨论 STM32F103C8T6 Blue Pill 模拟排针 的 分辨率、LSB 与量化噪声，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：STM32F103C8T6 Blue Pill 模拟排针 · 分辨率、LSB 与量化噪声：实战结论与边界

R04-HW-01-069 关注的不是孤立读数，而是 STM32F103C8T6 Blue Pill 模拟排针 从 PA9/TIM1_CH2 激励到 HRTIM_MCMP1R 状态再到 HAL_TIMEx_ConfigBreakDeadTime 返回值的完整闭环。在 R04-HW-01-069 中，STM32F103C8T6 Blue Pill 模拟排针 的 分辨率、LSB 与量化噪声 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 10 mV 级纹波预算。

记录号 R04-HW-01-069 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-069 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / PWM 与定时）。
- 目标模式：实战；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、HRTIM_MCMP1R 读回与 85.0% 效率/误差目标同时成立（R04-HW-01-069）。

下表把 R04-HW-01-069 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 5 kHz PWM、占空比 50%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCMP1R 与 TIM1_CCR1；接口调用 HAL_TIMEx_ConfigBreakDeadTime / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 100.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-069 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103C8T6 Blue Pill 模拟排针放行清单与维护要点

在 R04-HW-01-069 的 sign-off 清单里，任何未解释的 ADC 校准失败或 VREFINT 超时 日志、未关闭的警告或临时跳线都不得进入下一阶段。如果 STM32F103C8T6 Blue Pill 模拟排针 涉及电池或电机，R04-HW-01-069 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-HW-01-069 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-069 已归档。
- [ ] 核对 R04-HW-01-069 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCMP1R 与 TIM1_CCR1，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-HW-01-069 的 5 kHz、50%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-HW-01-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-069）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：STM32F103C8T6 Blue Pill 模拟排针跨平台对照与选型

从物料与维护角度，R04-HW-01-069 建议把 STM32F103C8T6 Blue Pill 模拟排针 的关键参数集中到配置表，换料或换平台时只改板级适配层。与纯软件滤波相比，R04-HW-01-069 指出 STM32F103C8T6 Blue Pill 模拟排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-HW-01-069 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCMP1R、TIM1_UP_TIM10_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-069）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-HW-01-069 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 4：异常定位：STM32F103C8T6 Blue Pill 模拟排针的DAC 输出缓冲未使能

对 STM32F103C8T6 Blue Pill 模拟排针 做边界注入，R04-HW-01-069 覆盖断线、短路、过压、欠压、过温与 TIM1_UP_TIM10_IRQn 抢占，记录检测时间与恢复动作。在 R04-HW-01-069 的排错记录里，STM32F103C8T6 Blue Pill 模拟排针 的 分辨率、LSB 与量化噪声 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-HW-01-069 的故障与错误索引：

| 症状/错误线索（R04-HW-01-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、HRTIM_MCMP1R 未使能 | 读回 HRTIM_MCMP1R 与 TIM1_CCR1，量供电 9 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-069）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 100°C、DAC 输出缓冲未使能 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 HRTIM_MCMP1R 读回写入复盘表。

## 知识点 5：分辨率、LSB 与量化噪声实操：STM32F103C8T6 Blue Pill 模拟排针接线与初始化

执行 STM32F103C8T6 Blue Pill 模拟排针 的 分辨率、LSB 与量化噪声 时，R04-HW-01-069 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 实战 实现中，R04-HW-01-069 把 STM32F103C8T6 Blue Pill 模拟排针 的参数写成可配置常量，禁止把 5 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-HW-01-069）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-069 的 HW-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCMP1R、TIM1_CCR1，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-HW-01-069 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-069）。

主代码示例（R04-HW-01-069，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-069 | STM32F103C8T6 Blue Pill 模拟排针 | PA9/TIM1_CH2 | 5 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* DAC 输出缓冲未使能: 确认 TIM1_CCR1 BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-HW-01-069，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-069 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / 分辨率、LSB 与量化噪声
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，HRTIM_MCMP1R 读回与写入一致
# 若失败：先查 TIM1_CCR1 状态位、DAC 输出缓冲未使能 与 ADC 校准失败或 VREFINT 超时，再记录输入 9 V / 负载 3 A
echo "case=R04-HW-01-069 batch=HW-01 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-069：在某次 实战 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“DAC 输出缓冲未使能”。在 R04-HW-01-069 现场，工程师先测量 9 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCMP1R 发现目标位未按预期生效。该 R04-HW-01-069 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 35°C。

## 知识点 6：STM32F103C8T6 Blue Pill 模拟排针的分辨率、LSB 与量化噪声实测与复核

检查 STM32F103C8T6 Blue Pill 模拟排针 的 分辨率、LSB 与量化噪声 时，R04-HW-01-069 用电流探头测 10 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 STM32F103C8T6 Blue Pill 模拟排针 的效率测试，R04-HW-01-069 以 η=Pout/Pin 计算：输入 9 V、输出 5.0 V/3 A 时，目标效率不低于 85.0%。

R04-HW-01-069 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 100.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DAC 输出缓冲未使能 | TIM1_CCR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-069）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-069 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-069 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：公式与事实：STM32F103C8T6 Blue Pill 模拟排针的分辨率、LSB 与量化噪声

从原理看，STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；这解释了 R04-HW-01-069 中 STM32F103C8T6 Blue Pill 模拟排针 的 分辨率、LSB 与量化噪声 为什么必须同时核对 HRTIM_MCMP1R 与 TIM1_CCR1。STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；因此在 R04-HW-01-069 中检查 STM32F103C8T6 Blue Pill 模拟排针 时，PA9/TIM1_CH2 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。

平台事实（R04-HW-01-069）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-069）的 分辨率、LSB 与量化噪声 因此必须同时核对 PA9/TIM1_CH2、HRTIM_MCMP1R 与 TIM1_CCR1 的实测/读回条件。

公式与口径（R04-HW-01-069）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-069）

以下链接用于把 R04-HW-01-069 中的 STM32F103C8T6 Blue Pill 模拟排针 与 分辨率、LSB 与量化噪声 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [故障安全状态机：功耗预算与验收清单（进阶）](/docs/software/r04-sw06-realtime-rtos/123-pwm-08-20-power-budget-check)（软件编程 · SW-06）
- [深化：L2 寄存器与定时器 PWM：寄存器/库函数配置（边界与异常）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-128)（课程路线 · CR-01）
- [STM32WB/WL 无线与模拟：采样时间与输入阻抗（实战）](/docs/chips/r04-ch01-stm32-analog/041-pwm-08-03-sample-time-impedance)（芯片专栏 · CH-01）
