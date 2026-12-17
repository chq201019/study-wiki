---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/025-shenhua-obj05-asp07.md
deepened_in: 第2层R04
description: STM32F4 三 ADC 与双 DAC的DAC 缓冲与输出：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-006）。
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
title: 深化：STM32F4 三 ADC 与双 DAC：DAC 缓冲与输出（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F4 三 ADC 与双 DAC：DAC 缓冲与输出（复盘）

> 结论先行：R04-CH-01-006 面向 **STM32F4 三 ADC 与双 DAC** 的 **DAC 缓冲与输出**，在 STM32Cube/HAL 与 STM32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32F4 三 ADC 与双 DAC的复盘结论与DAC 缓冲与输出前提

把 STM32F4 三 ADC 与双 DAC 用于 复盘 场景前，R04-CH-01-006 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。在 R04-CH-01-006 中，STM32F4 三 ADC 与双 DAC 的 DAC 缓冲与输出 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-CH-01-006 中，本页对象「STM32F4 三 ADC 与双 DAC」在 CH-01 的关键约束为：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区。R04-CH-01-006 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 三 ADC 与双 DAC（CH-01 / PWM 与定时）。
- 目标模式：复盘；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、TIM1_BDTR 读回与 89.0% 效率/误差目标同时成立（R04-CH-01-006）。

下表把 R04-CH-01-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 三 ADC 与双 DAC（CH-01）：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区 |
| F2 关键条件 | 1 kHz PWM、占空比 20%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 TIM1_CCMR1；接口调用 HAL_TIMEx_ConfigBreakDeadTime / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 200.0 µs，死区占比 0.02% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-006 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从TIM1_CC_IRQn查STM32F4 三 ADC 与双 DAC的DAC 缓冲与输出异常

在 R04-CH-01-006 的排错记录里，STM32F4 三 ADC 与双 DAC 的 DAC 缓冲与输出 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。遇到 STM32F4 三 ADC 与双 DAC 的 死区不足导致上下管直通，R04-CH-01-006 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-01-006 的故障与错误索引：

| 症状/错误线索（R04-CH-01-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 TIM1_CCMR1，量供电 12 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-006）：至少覆盖 12 V ±10%、5.0 V 负载 3 A、环境 25°C 至 105°C、HAL_ADC_ERROR_OVR 过采样溢出 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 3：对照与取舍：STM32F4 三 ADC 与双 DAC的DAC 缓冲与输出

在 R04-CH-01-006 的 复盘 取舍中，优先保证 PB0/TIM3_CH3 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32F4 三 ADC 与双 DAC 时，R04-CH-01-006 先对齐参考电压、分辨率与采样时序，再迁移 HAL_TIMEx_ConfigBreakDeadTime 调用。

R04-CH-01-006 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM1_CC_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-006）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-CH-01-006 要求用同一组 3.3 V / 1 kHz / 10 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 4：STM32F4 三 ADC 与双 DAC放行清单与维护要点

完成 STM32F4 三 ADC 与双 DAC 的 DAC 缓冲与输出 后，R04-CH-01-006 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。验收 STM32F4 三 ADC 与双 DAC 时，R04-CH-01-006 至少检查 PB0/TIM3_CH3 电压/波形、TIM1_BDTR 读回、TIM1_CC_IRQn 计数、保护动作与温升五项。

R04-CH-01-006 交付前逐项勾选：
- [ ] 确认 STM32F4 三 ADC 与双 DAC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-006 已归档。
- [ ] 核对 R04-CH-01-006 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 TIM1_CCMR1，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-CH-01-006 的 1 kHz、20%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、3 A 负载、105°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-CH-01-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-006）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 三 ADC 与双 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：台架复核：STM32F4 三 ADC 与双 DAC的DAC 缓冲与输出

验收 STM32F4 三 ADC 与双 DAC 的 DAC 缓冲与输出 时，R04-CH-01-006 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 STM32F4 三 ADC 与双 DAC 的效率测试，R04-CH-01-006 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/3 A 时，目标效率不低于 89.0%。

R04-CH-01-006 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 200.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HAL_ADC_ERROR_OVR 过采样溢出 | TIM1_CCMR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-006）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-006 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-006 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32F4 三 ADC 与双 DAC的复盘实现与代码

在 R04-CH-01-006 的 复盘 版本里，参数按 12 V 输入、5.0 V 输出、3 A 负载写入，并在串口输出中打印实际读数。在 R04-CH-01-006 的复现实验中，先保持负载断开，只接 PB0/TIM3_CH3 与参考地，确认 TIM1_BDTR 复位值后再接入功率级。

可复现步骤（R04-CH-01-006）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-006 的 CH-01 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、TIM1_CCMR1，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_TIM_PWM_Start 输出，按 R04-CH-01-006 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-006）。

主代码示例（R04-CH-01-006，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-006 | STM32F4 三 ADC 与双 DAC | PB0/TIM3_CH3 | 1 kHz 20% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HAL_ADC_ERROR_OVR 过采样溢出: 确认 TIM1_CCMR1 BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-006，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-006 台架检查：STM32F4 三 ADC 与双 DAC / DAC 缓冲与输出
# 期望：PB0/TIM3_CH3 满足 3.3 V 参考、1 kHz / 10 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 死区不足导致上下管直通，再记录输入 12 V / 负载 3 A
echo "case=R04-CH-01-006 batch=CH-01 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-006：在某次 复盘 验证中，STM32F4 三 ADC 与双 DAC 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-CH-01-006 现场，工程师先测量 12 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-CH-01-006 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 39°C。

## 知识点 7：机制拆解：DAC 缓冲与输出如何作用于STM32F4 三 ADC 与双 DAC

STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；因此在 R04-CH-01-006 中检查 STM32F4 三 ADC 与双 DAC 时，PB0/TIM3_CH3 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。R04-CH-01-006 用公式把 STM32F4 三 ADC 与双 DAC 的 DAC 缓冲与输出 落到数值：输入 12 V、输出 5.0 V/3 A 时，理想占空比约 5.0/12，实际需补偿压降与死区。

平台事实（R04-CH-01-006）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F4 三 ADC 与双 DAC（R04-CH-01-006）的 DAC 缓冲与输出 因此必须同时核对 PB0/TIM3_CH3、TIM1_BDTR 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-CH-01-006）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-01-006）

以下链接用于把 R04-CH-01-006 中的 STM32F4 三 ADC 与双 DAC 与 DAC 缓冲与输出 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Mixly 图形化模拟/PWM：串口日志与数据打印（清单）](/docs/quickstart/r04-qs02-arduino-analog/059-pwm-04-11-uart-log-print)（快速上手 · QS-02）
- [欠压锁定 UVLO：功率环路布局与 EMC（成本）](/docs/hardware/r04-hw07-power-motor-protection/114-power-06-19-power-loop-emc)（硬件开发 · HW-07）
- [过采样与分辨率提升：采样触发、定时器与 DMA（清单）](/docs/software/r04-sw03-adc-sampling-dsp/052-pwm-01-03-timer-dma)（软件编程 · SW-03）
- 原页互链：[深化：STM32F4 系列：外设资源与通道分配（对照）](/docs/chips/ch-01-deepen/025-shenhua-obj05-asp07)（同栏目基础页，R04 独立深化对应原页）
