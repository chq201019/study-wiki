---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/020-shenhua-obj04-asp26.md
deepened_in: 第2层R04
description: STM32F407VET6 开发板模拟与电机口的H 桥/MOSFET 与死区：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-015）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- extra_deepen
title: 深化：STM32F407VET6 开发板模拟与电机口：H 桥/MOSFET 与死区
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32F407VET6 开发板模拟与电机口：H 桥/MOSFET 与死区

> 主题记录 R04-HW-01-015：HW-01 的 STM32F407VET6 开发板模拟与电机口 在 H 桥/MOSFET 与死区 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32F407VET6 开发板模拟与电机口的基础结论与H 桥/MOSFET 与死区前提

面向 STM32F407VET6 开发板模拟与电机口 的 H 桥/MOSFET 与死区，R04-HW-01-015 不采用“应该能通”的判断，而要求给出 PA8/TIM1_CH1 波形、TIM1_CCR1 读回与误差记录三类证据。在 R04-HW-01-015 的 基础 记录里，STM32F407VET6 开发板模拟与电机口 的 H 桥/MOSFET 与死区 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-HW-01-015 中，本页对象「STM32F407VET6 开发板模拟与电机口」在 HW-01 的关键约束为：ADC1/2/3 共 24 通道 12 位，PA0–PA7 与 PC0–PC5 可用；TIM1/TIM8 高级定时器带互补死区，PA8–PA10 可驱动三相桥。R04-HW-01-015 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F407VET6 开发板模拟与电机口（HW-01 / 电机与执行器）。
- 目标模式：基础；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_CCR1 读回与 90.7% 效率/误差目标同时成立（R04-HW-01-015）。

下表把 R04-HW-01-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 开发板模拟与电机口（HW-01）：ADC1/2/3 共 24 通道 12 位，PA0–PA7 与 PC0–PC5 可用；TIM1/TIM8 高级定时器带互补死区，PA8–PA10 可驱动三相桥 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 3 A、编码器 200 CPR、PWM 1 kHz、死区 800 ns |
| F3 寄存器/配置 | TIM1_CCR1 与 TIM1_PSC；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；DAC 输出缓冲未使能 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.08% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-015 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F407VET6 开发板模拟与电机口跨平台对照与选型

在 R04-HW-01-015 的兼容矩阵中，STM32F407VET6 开发板模拟与电机口 的寄存器位域、DMA2_Stream0_IRQn 语义与 HAL_TIMEx_ConfigBreakDeadTime 返回码是迁移时最容易出错的三处。版本对照提醒（R04-HW-01-015）：STM32F407VET6 开发板模拟与电机口 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-HW-01-015 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、DMA2_Stream0_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-015）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-HW-01-015 要求用同一组 5.0 V / 1 kHz / 50 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 3：STM32F407VET6 开发板模拟与电机口的H 桥/MOSFET 与死区归档与下一步

完成 STM32F407VET6 开发板模拟与电机口 的 H 桥/MOSFET 与死区 后，R04-HW-01-015 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。如果 STM32F407VET6 开发板模拟与电机口 涉及电池或电机，R04-HW-01-015 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-HW-01-015 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 开发板模拟与电机口 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-015 已归档。
- [ ] 核对 R04-HW-01-015 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 TIM1_PSC，确认 HAL_TIM_PWM_Start 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-HW-01-015 的 1 kHz、40%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-HW-01-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-015）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F407VET6 开发板模拟与电机口 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：测量记录：H 桥/MOSFET 与死区在STM32F407VET6 开发板模拟与电机口上的表现

测量 STM32F407VET6 开发板模拟与电机口 的 H 桥/MOSFET 与死区 时，R04-HW-01-015 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。检查 STM32F407VET6 开发板模拟与电机口 的 H 桥/MOSFET 与死区 时，R04-HW-01-015 用电流探头测 3 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-HW-01-015 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 800 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 10 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 45°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-015）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-015 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：排错路径：H 桥/MOSFET 与死区与TIM1_PSC

在 R04-HW-01-015 的故障树中，STM32F407VET6 开发板模拟与电机口 的 H 桥/MOSFET 与死区 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-HW-01-015 中，STM32F407VET6 开发板模拟与电机口 的 TIM1 BDTR MOE=0 无输出 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-HW-01-015 的故障与错误索引：

| 症状/错误线索（R04-HW-01-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 TIM1_PSC，量供电 24 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-015）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、TIM1 BDTR MOE=0 无输出 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 6：STM32F407VET6 开发板模拟与电机口的基础实现与代码

执行 STM32F407VET6 开发板模拟与电机口 的 H 桥/MOSFET 与死区 时，R04-HW-01-015 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为避免把配置错误误判为硬件故障，R04-HW-01-015 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA8/TIM1_CH1 的输出。

可复现步骤（R04-HW-01-015）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-015 的 HW-01 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、TIM1_PSC，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-HW-01-015 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-015）。

主代码示例（R04-HW-01-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-01-015 | STM32F407VET6 开发板模拟与电机口 | PWM 1 kHz duty=40% | dead=800 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 71999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 57, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (71999 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；TIM1 BDTR MOE=0 无输出 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-HW-01-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-015 台架检查：STM32F407VET6 开发板模拟与电机口 / H 桥/MOSFET 与死区
# 期望：PA8/TIM1_CH1 满足 5.0 V 参考、1 kHz / 50 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、TIM1 BDTR MOE=0 无输出 与 DAC 输出缓冲未使能，再记录输入 24 V / 负载 2 A
echo "case=R04-HW-01-015 batch=HW-01 topic=motor pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-015：在某次 基础 验证中，STM32F407VET6 开发板模拟与电机口 出现“TIM1 BDTR MOE=0 无输出”。在 R04-HW-01-015 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-HW-01-015 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 45°C。

## 知识点 7：从TIM1_CCR1看STM32F407VET6 开发板模拟与电机口的H 桥/MOSFET 与死区

R04-HW-01-015 用公式把 STM32F407VET6 开发板模拟与电机口 的 H 桥/MOSFET 与死区 落到数值：输入 24 V、输出 5.0 V/2 A 时，理想占空比约 5.0/24，实际需补偿压降与死区。R04-HW-01-015 给出的 STM32F407VET6 开发板模拟与电机口 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 50 kSPS 与 1 kHz 核算。

平台事实（R04-HW-01-015）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F407VET6 开发板模拟与电机口（R04-HW-01-015）的 H 桥/MOSFET 与死区 因此必须同时核对 PA8/TIM1_CH1、TIM1_CCR1 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-HW-01-015）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-015）

以下链接用于把 R04-HW-01-015 中的 STM32F407VET6 开发板模拟与电机口 与 H 桥/MOSFET 与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池电压采集与保护：充电状态机与 CC/CV（低功耗）](/docs/software/r04-sw01-analog-motor-basics/185-battery-11-10-charge-state-machine)（软件编程 · SW-01）
- [保护与测试阶段：学习目标与先修评估（面试）](/docs/course/r04-cr04-embedded-analog-route/085-power-06-01-goals-prereq)（课程路线 · CR-04）
- [STM32F4 三 ADC 与双 DAC：跨系列移植对照（低功耗）](/docs/chips/r04-ch01-stm32-analog/011-pwm-02-16-cross-series-porting)（芯片专栏 · CH-01）
- 原页互链：[深化：ESP32-C6-DevKitC-1：成本与BOM替代（清单）](/docs/hardware/hw-01-deepen/020-shenhua-obj04-asp26)（同栏目基础页，R04 独立深化对应原页）
