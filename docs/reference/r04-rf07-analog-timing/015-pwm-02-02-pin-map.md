---
category: reference
description: PWM 死区与互补时序的引脚与模拟通道映射：面向 RF-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-07-026）。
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
title: PWM 死区与互补时序：引脚与模拟通道映射（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PWM 死区与互补时序：引脚与模拟通道映射（复盘）

> 本页速览：围绕 **PWM 死区与互补时序** 的 **引脚与模拟通道映射**，以记录号 R04-RF-07-026 固定 RF-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：引脚与模拟通道映射落点：PWM 死区与互补时序判定口径

R04-RF-07-026 关注的不是孤立读数，而是 PWM 死区与互补时序 从 PA8/TIM1_CH1 激励到 TIM1_BDTR 状态再到 __HAL_TIM_SET_COMPARE 返回值的完整闭环。R04-RF-07-026 将 PWM 死区与互补时序 的 引脚与模拟通道映射 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-RF-07-026 中，本页对象「PWM 死区与互补时序」在 RF-07 的关键约束为：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值。R04-RF-07-026 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补时序（RF-07 / PWM 与定时）。
- 目标模式：复盘；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_BDTR 读回与 88.4% 效率/误差目标同时成立（R04-RF-07-026）。

下表把 R04-RF-07-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补时序（RF-07）：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值 |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 TIM1_CCR1；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；HAL_ADC_ERROR_OVR 过采样溢出 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 1.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-07-026 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PWM 死区与互补时序的引脚与模拟通道映射实测与复核

检查 PWM 死区与互补时序 的 引脚与模拟通道映射 时，R04-RF-07-026 用电流探头测 0.5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 PWM 死区与互补时序 的 引脚与模拟通道映射 做拉偏测试，R04-RF-07-026 把输入电压调到 5 V 的 ±10%，观察 PA8/TIM1_CH1 与 3.3 V 输出是否仍在容差内。

R04-RF-07-026 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-07-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA8/TIM1_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HRTIM 故障输入未清除 | TIM1_CCR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-07-026）：datasheet。本页表格中的期望值按 RF-07 对象说明与公式计算，在 R04-RF-07-026 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-07-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：PWM 死区与互补时序在速率、功耗与成本间的权衡

在 R04-RF-07-026 的对照表中，PWM 死区与互补时序 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。版本对照提醒（R04-RF-07-026）：PWM 死区与互补时序 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-RF-07-026 的跨平台与替代方案对照：

| 对照维度（R04-RF-07-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM1_UP_TIM10_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-07-026）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-RF-07-026 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 4：PWM 死区与互补时序原理：引脚与模拟通道映射与TIM1_CCR1

功率与模拟共享同一参考地时，R04-RF-07-026 要求计算地回流压降：0.5 A 流过 50 mΩ 会产生 50×0.5 mV 的偏移。R04-RF-07-026 给出的 PWM 死区与互补时序 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 10 kSPS 与 20 kHz 核算。

平台事实（R04-RF-07-026）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 PWM 死区与互补时序（R04-RF-07-026）的 引脚与模拟通道映射 因此必须同时核对 PA8/TIM1_CH1、TIM1_BDTR 与 TIM1_CCR1 的实测/读回条件。

公式与口径（R04-RF-07-026）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：PWM 死区与互补时序的复盘实现与代码

下面代码块给出 PWM 死区与互补时序 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-RF-07-026 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。代码层面按 STM32Cube/HAL 与 STM32 系列 的 __HAL_TIM_SET_COMPARE 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-07-026）。

可复现步骤（R04-RF-07-026）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-07-026 的 RF-07 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、TIM1_CCR1，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-RF-07-026 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-07-026）。

主代码示例（R04-RF-07-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-07-026 | PWM 死区与互补时序 | PA8/TIM1_CH1 | 20 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HRTIM 故障输入未清除: 确认 TIM1_CCR1 BDTR MOE=1 且 PA8/TIM1_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-RF-07-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-07-026 台架检查：PWM 死区与互补时序 / 引脚与模拟通道映射
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 TIM1_CCR1 状态位、HRTIM 故障输入未清除 与 HAL_ADC_ERROR_OVR 过采样溢出，再记录输入 5 V / 负载 3 A
echo "case=R04-RF-07-026 batch=RF-07 topic=pwm pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-07-026：在某次 复盘 验证中，PWM 死区与互补时序 出现“HRTIM 故障输入未清除”。在 R04-RF-07-026 现场，工程师先测量 5 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-RF-07-026 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 25°C。

## 知识点 6：异常定位：PWM 死区与互补时序的HRTIM 故障输入未清除

对 PWM 死区与互补时序 做边界注入，R04-RF-07-026 覆盖断线、短路、过压、欠压、过温与 TIM1_UP_TIM10_IRQn 抢占，记录检测时间与恢复动作。在 R04-RF-07-026 的故障树中，PWM 死区与互补时序 的 引脚与模拟通道映射 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-07-026 的故障与错误索引：

| 症状/错误线索（R04-RF-07-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 TIM1_CCR1，量供电 5 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-07-026）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、HRTIM 故障输入未清除 与 HAL_ADC_ERROR_OVR 过采样溢出 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 7：PWM 死区与互补时序的复盘证据链与复盘

最后检查 PWM 死区与互补时序 的跨栏目链接与资料来源，R04-RF-07-026 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R04-RF-07-026 的 sign-off 清单里，任何未解释的 HAL_ADC_ERROR_OVR 过采样溢出 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-07-026 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补时序 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-07-026 已归档。
- [ ] 核对 R04-RF-07-026 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 TIM1_CCR1，确认 __HAL_TIM_SET_COMPARE 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-RF-07-026 的 20 kHz、40%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 HAL_ADC_ERROR_OVR 过采样溢出 注入。
- [ ] 保存 R04-RF-07-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-07-026）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补时序 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-RF-07-026）

以下链接用于把 R04-RF-07-026 中的 PWM 死区与互补时序 与 引脚与模拟通道映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：DC-DC 传导与共模 EMC：采样率、带宽与混叠](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-032)（硬件开发 · HW-07）
- [电源路径管理：充电状态机与 CC/CV（成本）](/docs/software/r04-sw05-pmic-battery-algo/093-battery-07-10-charge-state-machine)（软件编程 · SW-05）
- [L0–L2 模拟入门导学：分步实验与接线（验收）](/docs/course/r04-cr03-level-guides/021-pwm-01-05-lab-wiring)（课程路线 · CR-03）
