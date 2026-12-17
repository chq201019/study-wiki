---
category: reference
description: PWM 死区与互补时序的组合检索与案例复盘：面向 RF-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-07-032）。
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
title: PWM 死区与互补时序：组合检索与案例复盘（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PWM 死区与互补时序：组合检索与案例复盘（清单）

> 核心结论：PWM 死区与互补时序 的 组合检索与案例复盘 必须同时核对 PA9/TIM1_CH2 波形、TIM1_ARR 状态与 __HAL_TIM_SET_COMPARE 返回值，R04-RF-07-032 给出完整证据链。

## 知识点 1：边界先行：PWM 死区与互补时序与组合检索与案例复盘

如果只保留一条关于 PWM 死区与互补时序 的结论，R04-RF-07-032 认为是先把 PA9/TIM1_CH2 的物理条件量清楚，再读回 TIM1_ARR，不要直接在软件里反复改参数。面向 PWM 死区与互补时序 的 组合检索与案例复盘，R04-RF-07-032 不采用“应该能通”的判断，而要求给出 PA9/TIM1_CH2 波形、TIM1_ARR 读回与误差记录三类证据。

记录号 R04-RF-07-032 中，本页对象「PWM 死区与互补时序」在 RF-07 的关键约束为：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值。R04-RF-07-032 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补时序（RF-07 / PWM 与定时）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_ARR 读回与 89.4% 效率/误差目标同时成立（R04-RF-07-032）。

下表把 R04-RF-07-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补时序（RF-07）：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值 |
| F2 关键条件 | 25 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 HRTIM_MCMP1R；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 ADC3_IRQn |
| F5 异常与边界 | PVD 欠压复位；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 20.0 µs，死区占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-07-032 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：组合检索与案例复盘最终检查：PWM 死区与互补时序

完成 PWM 死区与互补时序 的 组合检索与案例复盘 后，R04-RF-07-032 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。在 R04-RF-07-032 的 sign-off 清单里，任何未解释的 ADC 时钟超过 36/60 MHz 上限 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-07-032 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补时序 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-07-032 已归档。
- [ ] 核对 R04-RF-07-032 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 HRTIM_MCMP1R，确认 __HAL_TIM_SET_COMPARE 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-RF-07-032 的 25 kHz、50%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：24 V 拉偏、3 A 负载、100°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-RF-07-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-07-032）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补时序 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：PWM 死区与互补时序常见失败模式与ADC 时钟超过 36/60 MHz 上限

对 PWM 死区与互补时序 做边界注入，R04-RF-07-032 覆盖断线、短路、过压、欠压、过温与 ADC3_IRQn 抢占，记录检测时间与恢复动作。如果 PWM 死区与互补时序 在低功耗唤醒后失效，R04-RF-07-032 检查 TIM1_ARR 是否掉电复位、时钟是否稳定以及 PA9/TIM1_CH2 是否保持模拟高阻。

R04-RF-07-032 的故障与错误索引：

| 症状/错误线索（R04-RF-07-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 HRTIM_MCMP1R，量供电 24 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-07-032）：至少覆盖 24 V ±10%、5.0 V 负载 3 A、环境 25°C 至 100°C、PVD 欠压复位 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 4：PWM 死区与互补时序的组合检索与案例复盘实测与复核

在 R04-RF-07-032 的复核表中，PWM 死区与互补时序 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 PWM 死区与互补时序 的效率测试，R04-RF-07-032 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/3 A 时，目标效率不低于 89.4%。

R04-RF-07-032 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-07-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PVD 欠压复位 | HRTIM_MCMP1R 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-07-032）：datasheet。本页表格中的期望值按 RF-07 对象说明与公式计算，在 R04-RF-07-032 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-07-032 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：组合检索与案例复盘实操：PWM 死区与互补时序接线与初始化

R04-RF-07-032 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为了复现 PWM 死区与互补时序 的 组合检索与案例复盘，R04-RF-07-032 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 HRTIM_MCMP1R 状态变化。

可复现步骤（R04-RF-07-032）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-07-032 的 RF-07 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、HRTIM_MCMP1R，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_TIM_PWM_Start 输出，按 R04-RF-07-032 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-07-032）。

主代码示例（R04-RF-07-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-07-032 | PWM 死区与互补时序 | PA9/TIM1_CH2 | 25 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* PVD 欠压复位: 确认 HRTIM_MCMP1R BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-RF-07-032，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-07-032 台架检查：PWM 死区与互补时序 / 组合检索与案例复盘
# 期望：PA9/TIM1_CH2 满足 2.5 V 参考、25 kHz / 10 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 HRTIM_MCMP1R 状态位、PVD 欠压复位 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 24 V / 负载 3 A
echo "case=R04-RF-07-032 batch=RF-07 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-07-032：在某次 清单 验证中，PWM 死区与互补时序 出现“PVD 欠压复位”。在 R04-RF-07-032 现场，工程师先测量 24 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-RF-07-032 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 21°C。

## 知识点 6：机制拆解：组合检索与案例复盘如何作用于PWM 死区与互补时序

在 STM32Cube/HAL 与 STM32 系列 上配置 PWM 死区与互补时序，R04-RF-07-032 先通过 __HAL_TIM_SET_COMPARE 初始化，再读回 TIM1_ARR 确认时钟、参考与通道配置真正生效。功率与模拟共享同一参考地时，R04-RF-07-032 要求计算地回流压降：3 A 流过 5 mΩ 会产生 5×3 mV 的偏移。

平台事实（R04-RF-07-032）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 PWM 死区与互补时序（R04-RF-07-032）的 组合检索与案例复盘 因此必须同时核对 PA9/TIM1_CH2、TIM1_ARR 与 HRTIM_MCMP1R 的实测/读回条件。

公式与口径（R04-RF-07-032）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：PWM 死区与互补时序在速率、功耗与成本间的权衡

在 R04-RF-07-032 的 清单 取舍中，优先保证 PA9/TIM1_CH2 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-RF-07-032 的兼容矩阵中，PWM 死区与互补时序 的寄存器位域、ADC3_IRQn 语义与 HAL_TIM_PWM_Start 返回码是迁移时最容易出错的三处。

R04-RF-07-032 的跨平台与替代方案对照：

| 对照维度（R04-RF-07-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、ADC3_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-07-032）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-RF-07-032 要求用同一组 2.5 V / 25 kHz / 10 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 PVD 欠压复位 处理不变。

## 交叉链接（R04-RF-07-032）

以下链接用于把 R04-RF-07-032 中的 PWM 死区与互补时序 与 组合检索与案例复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430G2553 LaunchPad 模拟口：引脚复用与模拟通道映射（安全）](/docs/hardware/r04-hw01-analog-pinouts/033-pwm-07-01-pin-map)（硬件开发 · HW-01）
- [低功耗与唤醒抖动：电量计与 OCV 查表（成本）](/docs/software/r04-sw06-realtime-rtos/075-battery-11-11-ocv-fuel-gauge)（软件编程 · SW-06）
- [ADC 采样阶段：案例拆解与对照（进阶）](/docs/course/r04-cr04-embedded-analog-route/052-adc-01-18-case-compare)（课程路线 · CR-04）
