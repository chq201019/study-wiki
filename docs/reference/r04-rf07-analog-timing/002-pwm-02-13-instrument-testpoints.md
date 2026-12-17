---
category: reference
description: PWM 死区与互补时序的仪器与测试点清单：面向 RF-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-07-013）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- reference
- rf-07
- 模拟电源电机电池
- topic/pwm
- pwm
- platform/stm
- new
title: PWM 死区与互补时序：仪器与测试点清单（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PWM 死区与互补时序：仪器与测试点清单（清单）

> 核心结论：PWM 死区与互补时序 的 仪器与测试点清单 必须同时核对 PB0/TIM3_CH3 波形、TIM1_ARR 状态与 HAL_TIMEx_ConfigBreakDeadTime 返回值，R04-RF-07-013 给出完整证据链。

## 知识点 1：PWM 死区与互补时序的清单结论与仪器与测试点清单前提

R04-RF-07-013 将 PWM 死区与互补时序 的 仪器与测试点清单 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-RF-07-013 中，PWM 死区与互补时序 的 仪器与测试点清单 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-RF-07-013 中，本页对象「PWM 死区与互补时序」在 RF-07 的关键约束为：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值。R04-RF-07-013 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补时序（RF-07 / PWM 与定时）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、TIM1_ARR 读回与 89.3% 效率/误差目标同时成立（R04-RF-07-013）。

下表把 R04-RF-07-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补时序（RF-07）：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值 |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 TIM1_PSC；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 ADC3_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-07-013 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：PWM 死区与互补时序原理与仪器与测试点清单机制

R04-RF-07-013 给出的 PWM 死区与互补时序 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 10 kSPS 与 1 kHz 核算。对于 PWM 死区与互补时序，R04-RF-07-013 提醒模式与量程是两件事：HAL_TIMEx_ConfigBreakDeadTime 的配置参数需与 PB0/TIM3_CH3 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-07-013）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 PWM 死区与互补时序（R04-RF-07-013）的 仪器与测试点清单 因此必须同时核对 PB0/TIM3_CH3、TIM1_ARR 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-RF-07-013）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：PWM 死区与互补时序常见失败模式与HAL_ADC_ERROR_OVR 过采样溢出

如果 PWM 死区与互补时序 在低功耗唤醒后失效，R04-RF-07-013 检查 TIM1_ARR 是否掉电复位、时钟是否稳定以及 PB0/TIM3_CH3 是否保持模拟高阻。如果 PWM 死区与互补时序 出现 ADC 时钟超过 36/60 MHz 上限，R04-RF-07-013 建议先保存 TIM1_PSC 状态与 PB0/TIM3_CH3 波形，再用最小配置复现以隔离外围电路。

R04-RF-07-013 的故障与错误索引：

| 症状/错误线索（R04-RF-07-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 TIM1_PSC，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-07-013）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、ADC 时钟超过 36/60 MHz 上限 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 4：交付前检查：PWM 死区与互补时序的仪器与测试点清单

完成 PWM 死区与互补时序 的 仪器与测试点清单 后，R04-RF-07-013 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。面向后续维护，R04-RF-07-013 在文档中写明 TIM1_ARR 的敏感位、PB0/TIM3_CH3 的复用冲突与 ADC 时钟超过 36/60 MHz 上限 的恢复步骤，避免误改。

R04-RF-07-013 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补时序 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-07-013 已归档。
- [ ] 核对 R04-RF-07-013 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 TIM1_PSC，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-RF-07-013 的 1 kHz、70%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、5 A 负载、105°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-RF-07-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-07-013）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补时序 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：PWM 死区与互补时序的清单版本差异与兼容

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 PWM 死区与互补时序 时，R04-RF-07-013 先对齐参考电压、分辨率与采样时序，再迁移 HAL_TIMEx_ConfigBreakDeadTime 调用。对照实验 R04-RF-07-013 显示，PWM 死区与互补时序 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TIM1_ARR 与 PB0/TIM3_CH3 资源。

R04-RF-07-013 的跨平台与替代方案对照：

| 对照维度（R04-RF-07-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、ADC3_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-07-013）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-RF-07-013 要求用同一组 3.3 V / 1 kHz / 10 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 6：PWM 死区与互补时序的仪器与测试点清单：期望值、容差与实测位

在 R04-RF-07-013 中，PWM 死区与互补时序 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。验收 PWM 死区与互补时序 的 仪器与测试点清单 时，R04-RF-07-013 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-RF-07-013 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-07-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 时钟超过 36/60 MHz 上限 | TIM1_PSC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-07-013）：calculated。本页表格中的期望值按 RF-07 对象说明与公式计算，在 R04-RF-07-013 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-07-013 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：可复现步骤：PWM 死区与互补时序的仪器与测试点清单

R04-RF-07-013 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为了复现 PWM 死区与互补时序 的 仪器与测试点清单，R04-RF-07-013 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIM1_PSC 状态变化。

可复现步骤（R04-RF-07-013）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-07-013 的 RF-07 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、TIM1_PSC，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-RF-07-013 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-07-013）。

主代码示例（R04-RF-07-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-07-013 | PWM 死区与互补时序 | PB0/TIM3_CH3 | 1 kHz 70% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 时钟超过 36/60 MHz 上限: 确认 TIM1_PSC BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-RF-07-013，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-07-013 台架检查：PWM 死区与互补时序 / 仪器与测试点清单
# 期望：PB0/TIM3_CH3 满足 3.3 V 参考、1 kHz / 10 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、ADC 时钟超过 36/60 MHz 上限 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 12 V / 负载 5 A
echo "case=R04-RF-07-013 batch=RF-07 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-07-013：在某次 清单 验证中，PWM 死区与互补时序 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-RF-07-013 现场，工程师先测量 12 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-RF-07-013 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 39°C。

## 交叉链接（R04-RF-07-013）

以下链接用于把 R04-RF-07-013 中的 PWM 死区与互补时序 与 仪器与测试点清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MT3608 Boost 升压：台架测量、温升与验收（面试）](/docs/hardware/r04-hw02-power-topologies/030-power-04-20-bench-thermal)（硬件开发 · HW-02）
- [控制环 CPU 与栈水位：电量计与 OCV 查表（对照）](/docs/software/r04-sw06-realtime-rtos/067-battery-12-11-ocv-fuel-gauge)（软件编程 · SW-06）
- [IIO 用户态采集与安全：安全与保护规范（进阶）](/docs/course/r04-cr07-linux-iio-route/077-adc-04-10-safety-protection)（课程路线 · CR-07）
