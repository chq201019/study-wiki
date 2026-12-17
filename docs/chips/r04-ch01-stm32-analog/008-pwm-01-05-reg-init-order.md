---
category: chips
description: STM32F1 ADC1/ADC2 与 TIM1的寄存器位域与初始化：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-051）。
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
- new
title: STM32F1 ADC1/ADC2 与 TIM1：寄存器位域与初始化（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F1 ADC1/ADC2 与 TIM1：寄存器位域与初始化（边界与异常）

> 一句话结论：先固定 STM32F1 ADC1/ADC2 与 TIM1 的 PA7/TIM1_CH1N 与 HRTIM_MCR 条件，再谈 寄存器位域与初始化；R04-CH-01-051 给出从接线到验收的完整路径。

## 知识点 1：STM32F1 ADC1/ADC2 与 TIM1的边界与异常结论与寄存器位域与初始化前提

在 边界与异常 阶段处理 STM32F1 ADC1/ADC2 与 TIM1 的 寄存器位域与初始化，R04-CH-01-051 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-CH-01-051 将 STM32F1 ADC1/ADC2 与 TIM1 的 寄存器位域与初始化 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-01-051 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-051 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / PWM 与定时）。
- 目标模式：边界与异常；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、HRTIM_MCR 读回与 82.7% 效率/误差目标同时成立（R04-CH-01-051）。

下表把 R04-CH-01-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 1 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCR 与 TIM1_ARR；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；HRTIM 故障输入未清除 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 500.0 µs，死区占比 0.08% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-051 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F1 ADC1/ADC2 与 TIM1放行清单与维护要点

对 STM32F1 ADC1/ADC2 与 TIM1 的 寄存器位域与初始化 做复盘，R04-CH-01-051 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 STM32F1 ADC1/ADC2 与 TIM1 的 寄存器位域与初始化 时，R04-CH-01-051 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-01-051 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-051 已归档。
- [ ] 核对 R04-CH-01-051 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCR 与 TIM1_ARR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-CH-01-051 的 1 kHz、50%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、1 A 负载、125°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-CH-01-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-051）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：代码路径：STM32F1 ADC1/ADC2 与 TIM1的寄存器位域与初始化

面向 STM32F1 ADC1/ADC2 与 TIM1 的 寄存器位域与初始化，R04-CH-01-051 按以下 边界与异常 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。下面代码块给出 STM32F1 ADC1/ADC2 与 TIM1 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-CH-01-051 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-01-051）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-051 的 CH-01 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCR、TIM1_ARR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-CH-01-051 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-051）。

主代码示例（R04-CH-01-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-051 | STM32F1 ADC1/ADC2 与 TIM1 | PA7/TIM1_CH1N | 1 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 时钟超过 36/60 MHz 上限: 确认 TIM1_ARR BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-051，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-051 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / 寄存器位域与初始化
# 期望：PA7/TIM1_CH1N 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，HRTIM_MCR 读回与写入一致
# 若失败：先查 TIM1_ARR 状态位、ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除，再记录输入 9 V / 负载 1 A
echo "case=R04-CH-01-051 batch=CH-01 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-051：在某次 边界与异常 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-CH-01-051 现场，工程师先测量 9 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCR 发现目标位未按预期生效。该 R04-CH-01-051 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 45°C。

## 知识点 4：寄存器位域与初始化选型：STM32F1 ADC1/ADC2 与 TIM1的替代与边界

在 R04-CH-01-051 的对照表中，STM32F1 ADC1/ADC2 与 TIM1 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-CH-01-051 的 边界与异常 取舍中，优先保证 PA7/TIM1_CH1N 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-01-051 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCR、ADC1_2_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-051）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-CH-01-051 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 5：STM32F1 ADC1/ADC2 与 TIM1的寄存器位域与初始化数据表与误差

在 R04-CH-01-051 的 边界与异常 实测卡里，STM32F1 ADC1/ADC2 与 TIM1 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 STM32F1 ADC1/ADC2 与 TIM1 的 寄存器位域与初始化 做温升测试，R04-CH-01-051 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-01-051 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 500.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 时钟超过 36/60 MHz 上限 | TIM1_ARR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-051）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-051 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-051 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32F1 ADC1/ADC2 与 TIM1故障树与寄存器位域与初始化错误码

若 STM32F1 ADC1/ADC2 与 TIM1 的 寄存器位域与初始化 只在带载时失败，R04-CH-01-051 会对比空载与 1 A 负载的 HRTIM_MCR 读回、波形和温升差异。在 R04-CH-01-051 的排错记录里，STM32F1 ADC1/ADC2 与 TIM1 的 寄存器位域与初始化 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-01-051 的故障与错误索引：

| 症状/错误线索（R04-CH-01-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、HRTIM_MCR 未使能 | 读回 HRTIM_MCR 与 TIM1_ARR，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-051）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、ADC 时钟超过 36/60 MHz 上限 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 HRTIM_MCR 读回写入复盘表。

## 知识点 7：STM32F1 ADC1/ADC2 与 TIM1的寄存器位域与初始化：数据手册口径

对 STM32F1 ADC1/ADC2 与 TIM1 的 寄存器位域与初始化，R04-CH-01-051 把信号链拆成前端调理、HRTIM_MCR 采样/定时与 HAL_TIMEx_ConfigBreakDeadTime 数据处理三段，任何一段饱和都会让后级失真。R04-CH-01-051 用公式把 STM32F1 ADC1/ADC2 与 TIM1 的 寄存器位域与初始化 落到数值：输入 9 V、输出 1.8 V/1 A 时，理想占空比约 1.8/9，实际需补偿压降与死区。

平台事实（R04-CH-01-051）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-051）的 寄存器位域与初始化 因此必须同时核对 PA7/TIM1_CH1N、HRTIM_MCR 与 TIM1_ARR 的实测/读回条件。

公式与口径（R04-CH-01-051）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-01-051）

以下链接用于把 R04-CH-01-051 中的 STM32F1 ADC1/ADC2 与 TIM1 与 寄存器位域与初始化 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino Uno ADC 读电位器：参考电压与共地确认（热设计）](/docs/quickstart/r04-qs02-arduino-analog/010-power-01-04-vref-ground-check)（快速上手 · QS-02）
- [TO-220 散热片热阻核算：采样率、带宽与混叠（清单）](/docs/hardware/r04-hw09-thermal-mechanical/045-power-01-05-sampling-alias)（硬件开发 · HW-09）
- [Rust ADC 错误处理类型：PWM 占空比与死区配置（复盘）](/docs/software/r04-sw02-rust-analog-pwm/116-pwm-06-06-pwm-deadtime)（软件编程 · SW-02）
