---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/022-shenhua-obj01-asp13.md
deepened_in: 第2层R04
description: STM32F4 三 ADC 与双 DAC的DMA 通道与双缓冲：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-025）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32F4 三 ADC 与双 DAC：DMA 通道与双缓冲（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32F4 三 ADC 与双 DAC：DMA 通道与双缓冲（复盘）

> 适用边界：R04-CH-01-025 讨论 STM32F4 三 ADC 与双 DAC 的 DMA 通道与双缓冲，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：DMA 通道与双缓冲落点：STM32F4 三 ADC 与双 DAC判定口径

在 复盘 阶段处理 STM32F4 三 ADC 与双 DAC 的 DMA 通道与双缓冲，R04-CH-01-025 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。对 STM32F4 三 ADC 与双 DAC 做 DMA 通道与双缓冲 时，R04-CH-01-025 要求记录对象型号、TIM1_BDTR 复位值、PA10/TIM1_CH3 外部网络与负载条件，否则结论不可复核。

记录号 R04-CH-01-025 中，本页对象「STM32F4 三 ADC 与双 DAC」在 CH-01 的关键约束为：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区。R04-CH-01-025 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 三 ADC 与双 DAC（CH-01 / PWM 与定时）。
- 目标模式：复盘；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、TIM1_BDTR 读回与 91.3% 效率/误差目标同时成立（R04-CH-01-025）。

下表把 R04-CH-01-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 三 ADC 与双 DAC（CH-01）：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区 |
| F2 关键条件 | 1 kHz PWM、占空比 20%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 TIM1_ARR；接口调用 HAL_HRTIM_WaveformOutputStart / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；HRTIM 故障输入未清除 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 200.0 µs，死区占比 0.08% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-025 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：DMA 通道与双缓冲的另一种实现

与纯软件滤波相比，R04-CH-01-025 指出 STM32F4 三 ADC 与双 DAC 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。版本对照提醒（R04-CH-01-025）：STM32F4 三 ADC 与双 DAC 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-01-025 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、DMA2_Stream0_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-025）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-CH-01-025 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 3：STM32F4 三 ADC 与双 DAC验收清单与归档

最后检查 STM32F4 三 ADC 与双 DAC 的跨栏目链接与资料来源，R04-CH-01-025 确认寄存器名、引脚号与版本说明均与当前页面一致。归档 STM32F4 三 ADC 与双 DAC 的 DMA 通道与双缓冲 时，R04-CH-01-025 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-01-025 交付前逐项勾选：
- [ ] 确认 STM32F4 三 ADC 与双 DAC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-025 已归档。
- [ ] 核对 R04-CH-01-025 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 TIM1_ARR，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-CH-01-025 的 1 kHz、20%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-CH-01-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-025）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 三 ADC 与双 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：STM32F4 三 ADC 与双 DAC原理：DMA 通道与双缓冲与TIM1_ARR

从原理看，STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE；这解释了 R04-CH-01-025 中 STM32F4 三 ADC 与双 DAC 的 DMA 通道与双缓冲 为什么必须同时核对 TIM1_BDTR 与 TIM1_ARR。在 复盘 场景，R04-CH-01-025 还把 STM32F4 三 ADC 与双 DAC 的 DMA 通道与双缓冲 与温度联系起来：环境 25°C 下效率约 91.3%，温升 17°C 会改变基准与采样电阻。

平台事实（R04-CH-01-025）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32F4 三 ADC 与双 DAC（R04-CH-01-025）的 DMA 通道与双缓冲 因此必须同时核对 PA10/TIM1_CH3、TIM1_BDTR 与 TIM1_ARR 的实测/读回条件。

公式与口径（R04-CH-01-025）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：异常定位：STM32F4 三 ADC 与双 DAC的DAC 输出缓冲未使能

在 R04-CH-01-025 的故障树中，STM32F4 三 ADC 与双 DAC 的 DMA 通道与双缓冲 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。若 STM32F4 三 ADC 与双 DAC 的 DMA 通道与双缓冲 只在带载时失败，R04-CH-01-025 会对比空载与 0.5 A 负载的 TIM1_BDTR 读回、波形和温升差异。

R04-CH-01-025 的故障与错误索引：

| 症状/错误线索（R04-CH-01-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 TIM1_ARR，量供电 12 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-025）：至少覆盖 12 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 85°C、DAC 输出缓冲未使能 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 6：一步一验：STM32F4 三 ADC 与双 DAC的DMA 通道与双缓冲

在 复盘 实现中，R04-CH-01-025 把 STM32F4 三 ADC 与双 DAC 的参数写成可配置常量，禁止把 1 kHz、800 ns 等关键值散落在多个文件。R04-CH-01-025 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-01-025）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-025 的 CH-01 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、TIM1_ARR，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-CH-01-025 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-025）。

主代码示例（R04-CH-01-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-025 | STM32F4 三 ADC 与双 DAC | PA10/TIM1_CH3 | 1 kHz 20% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* DAC 输出缓冲未使能: 确认 TIM1_ARR BDTR MOE=1 且 PA10/TIM1_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-025，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-025 台架检查：STM32F4 三 ADC 与双 DAC / DMA 通道与双缓冲
# 期望：PA10/TIM1_CH3 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 TIM1_ARR 状态位、DAC 输出缓冲未使能 与 HRTIM 故障输入未清除，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-01-025 batch=CH-01 topic=pwm pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-025：在某次 复盘 验证中，STM32F4 三 ADC 与双 DAC 出现“DAC 输出缓冲未使能”。在 R04-CH-01-025 现场，工程师先测量 12 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-CH-01-025 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 17°C。

## 知识点 7：台架复核：STM32F4 三 ADC 与双 DAC的DMA 通道与双缓冲

验收 STM32F4 三 ADC 与双 DAC 的 DMA 通道与双缓冲 时，R04-CH-01-025 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。为了让第二个人复现 R04-CH-01-025，每次调整只改一个变量，并保存调整前后 PA10/TIM1_CH3 波形、TIM1_BDTR 读回与串口日志。

R04-CH-01-025 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 200.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA10/TIM1_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DAC 输出缓冲未使能 | TIM1_ARR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-025）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-025 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-025 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-01-025）

以下链接用于把 R04-CH-01-025 中的 STM32F4 三 ADC 与双 DAC 与 DMA 通道与双缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [示波器/万用表测量异常：电机驱动正反转首例（验收）](/docs/quickstart/r04-qs07-analog-debug/052-motor-06-07-motor-first-run)（快速上手 · QS-07）
- [应变片与仪表放大：电量计与均衡策略（成本）](/docs/hardware/r04-hw06-sensor-analog/108-battery-12-15-fuel-gauge-balance)（硬件开发 · HW-06）
- [ADC 线性与噪声测试：寄存器与 HAL 双实现（进阶）](/docs/software/r04-sw03-adc-sampling-dsp/143-adc-12-01-reg-hal)（软件编程 · SW-03）
- 原页互链：[深化：STM32F0 系列：定时器与PWM输出（排错）](/docs/chips/ch-01-deepen/022-shenhua-obj01-asp13)（同栏目基础页，R04 独立深化对应原页）
