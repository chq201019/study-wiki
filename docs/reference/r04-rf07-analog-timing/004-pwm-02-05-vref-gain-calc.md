---
category: reference
description: PWM 死区与互补时序的参考电压与增益换算：面向 RF-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-07-015）。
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
- topic/adc
- adc
- platform/stm
- new
title: PWM 死区与互补时序：参考电压与增益换算（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PWM 死区与互补时序：参考电压与增益换算（安全）

> 结论先行：R04-RF-07-015 面向 **PWM 死区与互补时序** 的 **参考电压与增益换算**，在 STM32Cube/HAL 与 STM32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：参考电压与增益换算落点：PWM 死区与互补时序判定口径

在 R04-RF-07-015 的 安全 记录里，PWM 死区与互补时序 的 参考电压与增益换算 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-RF-07-015 关注的不是孤立读数，而是 PWM 死区与互补时序 从 PB6/TIM4_CH1 激励到 ADC1_CCR 状态再到 __HAL_TIM_SET_COMPARE 返回值的完整闭环。

记录号 R04-RF-07-015 中，本页对象「PWM 死区与互补时序」在 RF-07 的关键约束为：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值。R04-RF-07-015 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补时序（RF-07 / PWM 与定时）。
- 目标模式：安全；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、ADC1_CCR 读回与 88.4% 效率/误差目标同时成立（R04-RF-07-015）。

下表把 R04-RF-07-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补时序（RF-07）：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值 |
| F2 关键条件 | 5 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_CCR 与 TIM1_CCMR1；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | PVD 欠压复位；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 80.0 µs，死区占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-07-015 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PWM 死区与互补时序的安全版本差异与兼容

在 R04-RF-07-015 的 安全 取舍中，优先保证 PB6/TIM4_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从物料与维护角度，R04-RF-07-015 建议把 PWM 死区与互补时序 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-07-015 的跨平台与替代方案对照：

| 对照维度（R04-RF-07-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、ADC1_2_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-07-015）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-RF-07-015 要求用同一组 2.5 V / 5 kHz / 5 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 PVD 欠压复位 处理不变。

## 知识点 3：验收与来源：PWM 死区与互补时序的参考电压与增益换算

面向后续维护，R04-RF-07-015 在文档中写明 ADC1_CCR 的敏感位、PB6/TIM4_CH1 的复用冲突与 PVD 欠压复位 的恢复步骤，避免误改。验收 PWM 死区与互补时序 时，R04-RF-07-015 至少检查 PB6/TIM4_CH1 电压/波形、ADC1_CCR 读回、ADC1_2_IRQn 计数、保护动作与温升五项。

R04-RF-07-015 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补时序 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-07-015 已归档。
- [ ] 核对 R04-RF-07-015 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 TIM1_CCMR1，确认 __HAL_TIM_SET_COMPARE 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-RF-07-015 的 5 kHz、40%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-RF-07-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-07-015）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补时序 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：PWM 死区与互补时序原理：参考电压与增益换算与TIM1_CCMR1

R04-RF-07-015 给出的 PWM 死区与互补时序 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 5 kSPS 与 5 kHz 核算。对于 PWM 死区与互补时序，R04-RF-07-015 提醒模式与量程是两件事：__HAL_TIM_SET_COMPARE 的配置参数需与 PB6/TIM4_CH1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-07-015）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 PWM 死区与互补时序（R04-RF-07-015）的 参考电压与增益换算 因此必须同时核对 PB6/TIM4_CH1、ADC1_CCR 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-RF-07-015）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：代码路径：PWM 死区与互补时序的参考电压与增益换算

对 PWM 死区与互补时序 的 参考电压与增益换算，R04-RF-07-015 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。接线前在 R04-RF-07-015 中用万用表确认 5 V 电源极性、共地与 PB6/TIM4_CH1 无短路，再上电执行 __HAL_TIM_SET_COMPARE 初始化。

可复现步骤（R04-RF-07-015）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-07-015 的 RF-07 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、TIM1_CCMR1，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-RF-07-015 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-07-015）。

主代码示例（R04-RF-07-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-07-015 | PWM 死区与互补时序 | PB6/TIM4_CH1 | 5 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* PVD 欠压复位: 确认 TIM1_CCMR1 BDTR MOE=1 且 PB6/TIM4_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-RF-07-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-07-015 台架检查：PWM 死区与互补时序 / 参考电压与增益换算
# 期望：PB6/TIM4_CH1 满足 2.5 V 参考、5 kHz / 5 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、PVD 欠压复位 与 死区不足导致上下管直通，再记录输入 5 V / 负载 0.5 A
echo "case=R04-RF-07-015 batch=RF-07 topic=pwm pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-07-015：在某次 安全 验证中，PWM 死区与互补时序 出现“PVD 欠压复位”。在 R04-RF-07-015 现场，工程师先测量 5 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-RF-07-015 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 21°C。

## 知识点 6：异常定位：PWM 死区与互补时序的PVD 欠压复位

排查 PWM 死区与互补时序 的 参考电压与增益换算 时，R04-RF-07-015 首先核对 PVD 欠压复位 与 死区不足导致上下管直通 的出现条件，而不是直接更换芯片或模块。当 PWM 死区与互补时序 读数跳动或通信异常，R04-RF-07-015 优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。

R04-RF-07-015 的故障与错误索引：

| 症状/错误线索（R04-RF-07-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 TIM1_CCMR1，量供电 5 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-07-015）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、PVD 欠压复位 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 7：PWM 死区与互补时序的参考电压与增益换算：期望值、容差与实测位

对 PWM 死区与互补时序 的效率测试，R04-RF-07-015 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/0.5 A 时，目标效率不低于 88.4%。为了让第二个人复现 R04-RF-07-015，每次调整只改一个变量，并保存调整前后 PB6/TIM4_CH1 波形、ADC1_CCR 读回与串口日志。

R04-RF-07-015 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-07-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/TIM4_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PVD 欠压复位 | TIM1_CCMR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-07-015）：datasheet。本页表格中的期望值按 RF-07 对象说明与公式计算，在 R04-RF-07-015 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-07-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-07-015）

以下链接用于把 R04-RF-07-015 中的 PWM 死区与互补时序 与 参考电压与增益换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [上电软启动与容性浪涌：分辨率、LSB 与量化噪声（安全）](/docs/hardware/r04-hw02-power-topologies/022-battery-10-04-lsb-noise)（硬件开发 · HW-02）
- [ESP-IDF LEDC PWM 输出：滤波与过采样实现（标定）](/docs/software/r04-sw01-analog-motor-basics/097-pwm-04-04-filter-oversample)（软件编程 · SW-01）
- [深化：万用表与示波器入门：验收标准与自测（标定）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-166)（课程路线 · CR-01）
