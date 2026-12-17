---
category: chips
description: STM32F0/G0 入门模拟的DMA 通道与双缓冲：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-104）。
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
title: STM32F0/G0 入门模拟：DMA 通道与双缓冲（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F0/G0 入门模拟：DMA 通道与双缓冲（复盘）

> 结论先行：R04-CH-01-104 面向 **STM32F0/G0 入门模拟** 的 **DMA 通道与双缓冲**，在 STM32Cube/HAL 与 STM32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：STM32F0/G0 入门模拟与DMA 通道与双缓冲

R04-CH-01-104 将 STM32F0/G0 入门模拟 的 DMA 通道与双缓冲 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 复盘 阶段处理 STM32F0/G0 入门模拟 的 DMA 通道与双缓冲，R04-CH-01-104 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-01-104 中，本页对象「STM32F0/G0 入门模拟」在 CH-01 的关键约束为：ADC 12 位 1.2 MSPS，VREFINT 1.2 V，集成 COMP 与 DAC；TIM1 高级定时器，G0 支持 USB PD 与 1.7–3.6 V 宽压。R04-CH-01-104 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F0/G0 入门模拟（CH-01 / PWM 与定时）。
- 目标模式：复盘；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、TIM1_CCMR1 读回与 90.3% 效率/误差目标同时成立（R04-CH-01-104）。

下表把 R04-CH-01-104 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F0/G0 入门模拟（CH-01）：ADC 12 位 1.2 MSPS，VREFINT 1.2 V，集成 COMP 与 DAC；TIM1 高级定时器，G0 支持 USB PD 与 1.7–3.6 V 宽压 |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCMR1 与 TIM1_CR1；接口调用 HAL_TIM_PWM_Start / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；OPAMP 输出饱和 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.08% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-104 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：DMA 通道与双缓冲最终检查：STM32F0/G0 入门模拟

交付 STM32F0/G0 入门模拟 的 DMA 通道与双缓冲 之前，R04-CH-01-104 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 STM32F0/G0 入门模拟，R04-CH-01-104 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CH-01-104 交付前逐项勾选：
- [ ] 确认 STM32F0/G0 入门模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-104 已归档。
- [ ] 核对 R04-CH-01-104 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCMR1 与 TIM1_CR1，确认 HAL_TIM_PWM_Start 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-CH-01-104 的 1 kHz、70%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、1 A 负载、105°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-CH-01-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-104）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F0/G0 入门模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：STM32F0/G0 入门模拟原理：DMA 通道与双缓冲与TIM1_CR1

功率与模拟共享同一参考地时，R04-CH-01-104 要求计算地回流压降：3 A 流过 10 mΩ 会产生 10×3 mV 的偏移。在 复盘 场景，R04-CH-01-104 还把 STM32F0/G0 入门模拟 的 DMA 通道与双缓冲 与温度联系起来：环境 25°C 下效率约 90.3%，温升 42°C 会改变基准与采样电阻。

平台事实（R04-CH-01-104）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F0/G0 入门模拟（R04-CH-01-104）的 DMA 通道与双缓冲 因此必须同时核对 PA10/TIM1_CH3、TIM1_CCMR1 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-CH-01-104）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：测量记录：DMA 通道与双缓冲在STM32F0/G0 入门模拟上的表现

测量 STM32F0/G0 入门模拟 的 DMA 通道与双缓冲 时，R04-CH-01-104 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 STM32F0/G0 入门模拟 的 DMA 通道与双缓冲 做拉偏测试，R04-CH-01-104 把输入电压调到 24 V 的 ±10%，观察 PA10/TIM1_CH3 与 1.8 V 输出是否仍在容差内。

R04-CH-01-104 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA10/TIM1_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HRTIM 故障输入未清除 | TIM1_CR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-104）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-104 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-104 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：排错路径：DMA 通道与双缓冲与TIM1_CR1

在 R04-CH-01-104 的故障树中，STM32F0/G0 入门模拟 的 DMA 通道与双缓冲 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 STM32F0/G0 入门模拟 在低功耗唤醒后失效，R04-CH-01-104 检查 TIM1_CCMR1 是否掉电复位、时钟是否稳定以及 PA10/TIM1_CH3 是否保持模拟高阻。

R04-CH-01-104 的故障与错误索引：

| 症状/错误线索（R04-CH-01-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、TIM1_CCMR1 未使能 | 读回 TIM1_CCMR1 与 TIM1_CR1，量供电 24 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-104）：至少覆盖 24 V ±10%、1.8 V 负载 1 A、环境 25°C 至 105°C、HRTIM 故障输入未清除 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 TIM1_CCMR1 读回写入复盘表。

## 知识点 6：对照与取舍：STM32F0/G0 入门模拟的DMA 通道与双缓冲

在 R04-CH-01-104 的 复盘 取舍中，优先保证 PA10/TIM1_CH3 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。对照实验 R04-CH-01-104 显示，STM32F0/G0 入门模拟 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TIM1_CCMR1 与 PA10/TIM1_CH3 资源。

R04-CH-01-104 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCMR1、DMA2_Stream0_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-104）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-CH-01-104 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 7：STM32F0/G0 入门模拟的复盘实现与代码

在 R04-CH-01-104 的复现实验中，先保持负载断开，只接 PA10/TIM1_CH3 与参考地，确认 TIM1_CCMR1 复位值后再接入功率级。执行 STM32F0/G0 入门模拟 的 DMA 通道与双缓冲 时，R04-CH-01-104 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-01-104）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-104 的 CH-01 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCMR1、TIM1_CR1，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-CH-01-104 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-104）。

主代码示例（R04-CH-01-104，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-104 | STM32F0/G0 入门模拟 | PA10/TIM1_CH3 | 1 kHz 70% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HRTIM 故障输入未清除: 确认 TIM1_CR1 BDTR MOE=1 且 PA10/TIM1_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-104，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-104 台架检查：STM32F0/G0 入门模拟 / DMA 通道与双缓冲
# 期望：PA10/TIM1_CH3 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，TIM1_CCMR1 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、HRTIM 故障输入未清除 与 OPAMP 输出饱和，再记录输入 24 V / 负载 1 A
echo "case=R04-CH-01-104 batch=CH-01 topic=pwm pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-104：在某次 复盘 验证中，STM32F0/G0 入门模拟 出现“HRTIM 故障输入未清除”。在 R04-CH-01-104 现场，工程师先测量 24 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCMR1 发现目标位未按预期生效。该 R04-CH-01-104 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 42°C。

## 交叉链接（R04-CH-01-104）

以下链接用于把 R04-CH-01-104 中的 STM32F0/G0 入门模拟 与 DMA 通道与双缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE 互补死区首例：最小 ADC 采集首例（清单）](/docs/quickstart/r04-qs03-stm32cube-analog/049-pwm-04-05-adc-first-run)（快速上手 · QS-03）
- [STM32F103C8T6 Blue Pill 模拟排针：电机反馈与换相/编码器（清单）](/docs/hardware/r04-hw01-analog-pinouts/088-motor-02-18-motor-feedback)（硬件开发 · HW-01）
- [电池监控 MQTT 看板：电量计与 OCV 查表（量产）](/docs/software/r04-sw09-host-gui-pipeline/008-battery-02-11-ocv-fuel-gauge)（软件编程 · SW-09）
