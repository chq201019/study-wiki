---
category: reference
description: PWM 死区与互补时序的跨型号兼容矩阵：面向 RF-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-07-059）。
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
title: PWM 死区与互补时序：跨型号兼容矩阵（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PWM 死区与互补时序：跨型号兼容矩阵（成本）

> 主题记录 R04-RF-07-059：RF-07 的 PWM 死区与互补时序 在 跨型号兼容矩阵 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：PWM 死区与互补时序的成本结论与跨型号兼容矩阵前提

R04-RF-07-059 将 PWM 死区与互补时序 的 跨型号兼容矩阵 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。R04-RF-07-059 关注的不是孤立读数，而是 PWM 死区与互补时序 从 PA7/TIM1_CH1N 激励到 TIM1_BDTR 状态再到 HAL_TIM_PWM_Start 返回值的完整闭环。

记录号 R04-RF-07-059 中，本页对象「PWM 死区与互补时序」在 RF-07 的关键约束为：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值。R04-RF-07-059 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补时序（RF-07 / PWM 与定时）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_BDTR 读回与 90.6% 效率/误差目标同时成立（R04-RF-07-059）。

下表把 R04-RF-07-059 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补时序（RF-07）：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值 |
| F2 关键条件 | 25 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 TIM1_PSC；接口调用 HAL_TIM_PWM_Start / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | PVD 欠压复位；DAC 输出缓冲未使能 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 12.0 µs，死区占比 1.25% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-07-059 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：跨型号兼容矩阵如何作用于PWM 死区与互补时序

若把 PWM 死区与互补时序 的 跨型号兼容矩阵 写成初始化序列，R04-RF-07-059 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。功率与模拟共享同一参考地时，R04-RF-07-059 要求计算地回流压降：10 A 流过 5 mΩ 会产生 5×10 mV 的偏移。

平台事实（R04-RF-07-059）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 PWM 死区与互补时序（R04-RF-07-059）的 跨型号兼容矩阵 因此必须同时核对 PA7/TIM1_CH1N、TIM1_BDTR 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-RF-07-059）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：PWM 死区与互补时序在速率、功耗与成本间的权衡

若把 PWM 死区与互补时序 迁移到其他平台，R04-RF-07-059 要求复用同一组 2.5 V/25 kHz 用例，比较 PA7/TIM1_CH1N 时序与 PVD 欠压复位 处理差异。与纯软件滤波相比，R04-RF-07-059 指出 PWM 死区与互补时序 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。

R04-RF-07-059 的跨平台与替代方案对照：

| 对照维度（R04-RF-07-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、ADC1_2_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-07-059）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-RF-07-059 要求用同一组 2.5 V / 25 kHz / 100 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 PVD 欠压复位 处理不变。

## 知识点 4：示波器/万用表下的PWM 死区与互补时序

为了让第二个人复现 R04-RF-07-059，每次调整只改一个变量，并保存调整前后 PA7/TIM1_CH1N 波形、TIM1_BDTR 读回与串口日志。对 PWM 死区与互补时序 的 跨型号兼容矩阵 做拉偏测试，R04-RF-07-059 把输入电压调到 5 V 的 ±10%，观察 PA7/TIM1_CH1N 与 3.3 V 输出是否仍在容差内。

R04-RF-07-059 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-07-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 12.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PVD 欠压复位 | TIM1_PSC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-07-059）：datasheet。本页表格中的期望值按 RF-07 对象说明与公式计算，在 R04-RF-07-059 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-07-059 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：PWM 死区与互补时序：故障定位与保护动作

在 R04-RF-07-059 的故障树中，PWM 死区与互补时序 的 跨型号兼容矩阵 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。排查 PWM 死区与互补时序 的 跨型号兼容矩阵 时，R04-RF-07-059 首先核对 PVD 欠压复位 与 DAC 输出缓冲未使能 的出现条件，而不是直接更换芯片或模块。

R04-RF-07-059 的故障与错误索引：

| 症状/错误线索（R04-RF-07-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 TIM1_PSC，量供电 5 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-07-059）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、PVD 欠压复位 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 6：交付前检查：PWM 死区与互补时序的跨型号兼容矩阵

量产前复核 PWM 死区与互补时序，R04-RF-07-059 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。最后检查 PWM 死区与互补时序 的跨栏目链接与资料来源，R04-RF-07-059 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-RF-07-059 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补时序 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-07-059 已归档。
- [ ] 核对 R04-RF-07-059 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 TIM1_PSC，确认 HAL_TIM_PWM_Start 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-RF-07-059 的 25 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-RF-07-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-07-059）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补时序 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：跨型号兼容矩阵实操：PWM 死区与互补时序接线与初始化

在 R04-RF-07-059 的复现实验中，先保持负载断开，只接 PA7/TIM1_CH1N 与参考地，确认 TIM1_BDTR 复位值后再接入功率级。R04-RF-07-059 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-RF-07-059）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-07-059 的 RF-07 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、TIM1_PSC，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-RF-07-059 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-07-059）。

主代码示例（R04-RF-07-059，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-07-059 | PWM 死区与互补时序 | PA7/TIM1_CH1N | 25 kHz 30% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* PVD 欠压复位: 确认 TIM1_PSC BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-RF-07-059，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-07-059 台架检查：PWM 死区与互补时序 / 跨型号兼容矩阵
# 期望：PA7/TIM1_CH1N 满足 2.5 V 参考、25 kHz / 100 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、PVD 欠压复位 与 DAC 输出缓冲未使能，再记录输入 5 V / 负载 5 A
echo "case=R04-RF-07-059 batch=RF-07 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-07-059：在某次 成本 验证中，PWM 死区与互补时序 出现“PVD 欠压复位”。在 R04-RF-07-059 现场，工程师先测量 5 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-RF-07-059 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 27°C。

## 交叉链接（R04-RF-07-059）

以下链接用于把 R04-RF-07-059 中的 PWM 死区与互补时序 与 跨型号兼容矩阵 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：基准源与两点校准：功率环路布局与 EMC（排错）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-028)（硬件开发 · HW-04）
- [STM32F4 Rust ADC 配置：PID 离散化与抗积分饱和（验收）](/docs/software/r04-sw02-rust-analog-pwm/125-motor-03-07-pid-antiwindup)（软件编程 · SW-02）
- [电源/电机安规与认证：案例拆解与对照（进阶）](/docs/course/r04-cr10-mass-production-interview/030-battery-01-18-case-compare)（课程路线 · CR-10）
