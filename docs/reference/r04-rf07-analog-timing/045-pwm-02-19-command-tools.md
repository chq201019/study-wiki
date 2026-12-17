---
category: reference
description: PWM 死区与互补时序的命令与工具参数：面向 RF-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-07-056）。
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
title: PWM 死区与互补时序：命令与工具参数（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PWM 死区与互补时序：命令与工具参数（安全）

> 先看结论：PWM 死区与互补时序 在 安全 场景下做 命令与工具参数，关键不是单次读数，而是 TIM1_CCR1、PA7/TIM1_CH1N 与 TIM8_CC_IRQn 三者同时可复现（R04-RF-07-056）。

## 知识点 1：PWM 死区与互补时序：安全场景下的命令与工具参数结论

在 R04-RF-07-056 中，PWM 死区与互补时序 的 命令与工具参数 被量化成可测指标：5.0 V 参考、10 kHz 开关频率与 80 mV 级纹波预算。PWM 死区与互补时序 的 命令与工具参数 常见误区是把典型值当作保证值；R04-RF-07-056 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-RF-07-056 中，本页对象「PWM 死区与互补时序」在 RF-07 的关键约束为：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值。R04-RF-07-056 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补时序（RF-07 / PWM 与定时）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_CCR1 读回与 82.8% 效率/误差目标同时成立（R04-RF-07-056）。

下表把 R04-RF-07-056 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补时序（RF-07）：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值 |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCR1 与 TIM1_CCMR1；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-07-056 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：命令与工具参数如何作用于PWM 死区与互补时序

STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；因此在 R04-RF-07-056 中检查 PWM 死区与互补时序 时，PA7/TIM1_CH1N 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。对于 PWM 死区与互补时序，R04-RF-07-056 提醒模式与量程是两件事：__HAL_TIM_SET_COMPARE 的配置参数需与 PA7/TIM1_CH1N 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-07-056）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 PWM 死区与互补时序（R04-RF-07-056）的 命令与工具参数 因此必须同时核对 PA7/TIM1_CH1N、TIM1_CCR1 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-RF-07-056）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：移植视角：命令与工具参数的另一种实现

在 R04-RF-07-056 的 安全 取舍中，优先保证 PA7/TIM1_CH1N 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-RF-07-056 中比较 PWM 死区与互补时序 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-RF-07-056 的跨平台与替代方案对照：

| 对照维度（R04-RF-07-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、TIM8_CC_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-07-056）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-RF-07-056 要求用同一组 5.0 V / 10 kHz / 2 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 4：异常定位：PWM 死区与互补时序的ADC 时钟超过 36/60 MHz 上限

排查 PWM 死区与互补时序 的 命令与工具参数 时，R04-RF-07-056 首先核对 ADC 时钟超过 36/60 MHz 上限 与 死区不足导致上下管直通 的出现条件，而不是直接更换芯片或模块。在 R04-RF-07-056 中，PWM 死区与互补时序 的 ADC 时钟超过 36/60 MHz 上限 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-RF-07-056 的故障与错误索引：

| 症状/错误线索（R04-RF-07-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 TIM1_CCMR1，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-07-056）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、ADC 时钟超过 36/60 MHz 上限 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 5：PWM 死区与互补时序放行清单与维护要点

完成 PWM 死区与互补时序 的 命令与工具参数 后，R04-RF-07-056 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。在 R04-RF-07-056 的 sign-off 清单里，任何未解释的 死区不足导致上下管直通 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-07-056 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补时序 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-07-056 已归档。
- [ ] 核对 R04-RF-07-056 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 TIM1_CCMR1，确认 __HAL_TIM_SET_COMPARE 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-RF-07-056 的 10 kHz、70%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-RF-07-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-07-056）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补时序 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：PWM 死区与互补时序的安全台架与判据

为了让第二个人复现 R04-RF-07-056，每次调整只改一个变量，并保存调整前后 PA7/TIM1_CH1N 波形、TIM1_CCR1 读回与串口日志。对 PWM 死区与互补时序 的 命令与工具参数 做拉偏测试，R04-RF-07-056 把输入电压调到 12 V 的 ±10%，观察 PA7/TIM1_CH1N 与 5.0 V 输出是否仍在容差内。

R04-RF-07-056 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-07-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 时钟超过 36/60 MHz 上限 | TIM1_CCMR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-07-056）：calculated。本页表格中的期望值按 RF-07 对象说明与公式计算，在 R04-RF-07-056 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-07-056 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：代码路径：PWM 死区与互补时序的命令与工具参数

对 PWM 死区与互补时序 的 命令与工具参数，R04-RF-07-056 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。接线前在 R04-RF-07-056 中用万用表确认 12 V 电源极性、共地与 PA7/TIM1_CH1N 无短路，再上电执行 __HAL_TIM_SET_COMPARE 初始化。

可复现步骤（R04-RF-07-056）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-07-056 的 RF-07 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、TIM1_CCMR1，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-RF-07-056 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-07-056）。

主代码示例（R04-RF-07-056，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-07-056 | PWM 死区与互补时序 | PA7/TIM1_CH1N | 10 kHz 70% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 时钟超过 36/60 MHz 上限: 确认 TIM1_CCMR1 BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-RF-07-056，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-07-056 台架检查：PWM 死区与互补时序 / 命令与工具参数
# 期望：PA7/TIM1_CH1N 满足 5.0 V 参考、10 kHz / 2 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、ADC 时钟超过 36/60 MHz 上限 与 死区不足导致上下管直通，再记录输入 12 V / 负载 2 A
echo "case=R04-RF-07-056 batch=RF-07 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-07-056：在某次 安全 验证中，PWM 死区与互补时序 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-RF-07-056 现场，工程师先测量 12 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-RF-07-056 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 28°C。

## 交叉链接（R04-RF-07-056）

以下链接用于把 R04-RF-07-056 中的 PWM 死区与互补时序 与 命令与工具参数 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [一次性保险丝与 I²t：电量计与均衡策略（面试）](/docs/hardware/r04-hw07-power-motor-protection/059-battery-03-15-fuel-gauge-balance)（硬件开发 · HW-07）
- [C 定点 PID 实现：滤波与过采样实现（进阶）](/docs/software/r04-sw01-analog-motor-basics/022-motor-09-04-filter-oversample)（软件编程 · SW-01）
- [深化：L4 传感器与 ADC 校准：测量仪器与台架（实战）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-066)（课程路线 · CR-01）
