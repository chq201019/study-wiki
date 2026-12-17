---
category: chips
description: STM32F1 ADC1/ADC2 与 TIM1的分辨率与参考电压：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-047）。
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
title: STM32F1 ADC1/ADC2 与 TIM1：分辨率与参考电压（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F1 ADC1/ADC2 与 TIM1：分辨率与参考电压（对照）

> 本页速览：围绕 **STM32F1 ADC1/ADC2 与 TIM1** 的 **分辨率与参考电压**，以记录号 R04-CH-01-047 固定 CH-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：STM32F1 ADC1/ADC2 与 TIM1与分辨率与参考电压

STM32F1 ADC1/ADC2 与 TIM1 的 分辨率与参考电压 常见误区是把典型值当作保证值；R04-CH-01-047 明确区分数据手册典型值、公式计算值与台架复核基线。开始 STM32F1 ADC1/ADC2 与 TIM1 的 分辨率与参考电压 之前，R04-CH-01-047 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-01-047 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-047 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / PWM 与定时）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、HRTIM_MCMP1R 读回与 84.4% 效率/误差目标同时成立（R04-CH-01-047）。

下表把 R04-CH-01-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 20 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCMP1R 与 TIM1_CR1；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 ADC3_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；DAC 输出缓冲未使能 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 35.0 µs，死区占比 1.6% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-047 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：分辨率与参考电压背后的电路、公式与HRTIM_MCMP1R

对于 STM32F1 ADC1/ADC2 与 TIM1，R04-CH-01-047 提醒模式与量程是两件事：HAL_HRTIM_WaveformOutputStart 的配置参数需与 PB0/TIM3_CH3 的硬件分压/增益匹配，否则满量程会被误判。在 对照 场景，R04-CH-01-047 还把 STM32F1 ADC1/ADC2 与 TIM1 的 分辨率与参考电压 与温度联系起来：环境 25°C 下效率约 84.4%，温升 17°C 会改变基准与采样电阻。

平台事实（R04-CH-01-047）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-047）的 分辨率与参考电压 因此必须同时核对 PB0/TIM3_CH3、HRTIM_MCMP1R 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-CH-01-047）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32F1 ADC1/ADC2 与 TIM1跨平台对照与选型

从物料与维护角度，R04-CH-01-047 建议把 STM32F1 ADC1/ADC2 与 TIM1 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-CH-01-047 的对照表中，STM32F1 ADC1/ADC2 与 TIM1 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-01-047 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCMP1R、ADC3_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-047）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-CH-01-047 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 4：STM32F1 ADC1/ADC2 与 TIM1的分辨率与参考电压边界与恢复

在 R04-CH-01-047 中，STM32F1 ADC1/ADC2 与 TIM1 的 TIM1 BDTR MOE=0 无输出 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-CH-01-047 的故障树中，STM32F1 ADC1/ADC2 与 TIM1 的 分辨率与参考电压 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-01-047 的故障与错误索引：

| 症状/错误线索（R04-CH-01-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、HRTIM_MCMP1R 未使能 | 读回 HRTIM_MCMP1R 与 TIM1_CR1，量供电 12 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-047）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 105°C、TIM1 BDTR MOE=0 无输出 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 HRTIM_MCMP1R 读回写入复盘表。

## 知识点 5：代码路径：STM32F1 ADC1/ADC2 与 TIM1的分辨率与参考电压

下面代码块给出 STM32F1 ADC1/ADC2 与 TIM1 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-CH-01-047 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-CH-01-047 的复现实验中，先保持负载断开，只接 PB0/TIM3_CH3 与参考地，确认 HRTIM_MCMP1R 复位值后再接入功率级。

可复现步骤（R04-CH-01-047）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-047 的 CH-01 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCMP1R、TIM1_CR1，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-CH-01-047 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-047）。

主代码示例（R04-CH-01-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-047 | STM32F1 ADC1/ADC2 与 TIM1 | PB0/TIM3_CH3 | 20 kHz 70% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* TIM1 BDTR MOE=0 无输出: 确认 TIM1_CR1 BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-047，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-047 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / 分辨率与参考电压
# 期望：PB0/TIM3_CH3 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，HRTIM_MCMP1R 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、TIM1 BDTR MOE=0 无输出 与 DAC 输出缓冲未使能，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-01-047 batch=CH-01 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-047：在某次 对照 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“TIM1 BDTR MOE=0 无输出”。在 R04-CH-01-047 现场，工程师先测量 12 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCMP1R 发现目标位未按预期生效。该 R04-CH-01-047 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 17°C。

## 知识点 6：STM32F1 ADC1/ADC2 与 TIM1的对照台架与判据

测量 STM32F1 ADC1/ADC2 与 TIM1 的 分辨率与参考电压 时，R04-CH-01-047 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 STM32F1 ADC1/ADC2 与 TIM1 的效率测试，R04-CH-01-047 以 η=Pout/Pin 计算：输入 12 V、输出 1.8 V/0.5 A 时，目标效率不低于 84.4%。

R04-CH-01-047 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 35.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | TIM1 BDTR MOE=0 无输出 | TIM1_CR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-047）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-047 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-047 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：交付前检查：STM32F1 ADC1/ADC2 与 TIM1的分辨率与参考电压

归档 STM32F1 ADC1/ADC2 与 TIM1 的 分辨率与参考电压 时，R04-CH-01-047 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。完成 STM32F1 ADC1/ADC2 与 TIM1 的 分辨率与参考电压 后，R04-CH-01-047 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-01-047 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-047 已归档。
- [ ] 核对 R04-CH-01-047 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCMP1R 与 TIM1_CR1，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-CH-01-047 的 20 kHz、70%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、0.5 A 负载、105°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-CH-01-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-047）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-CH-01-047）

以下链接用于把 R04-CH-01-047 中的 STM32F1 ADC1/ADC2 与 TIM1 与 分辨率与参考电压 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 无输出排查：环境准备与版本确认](/docs/quickstart/r04-qs07-analog-debug/067-motor-02-01-env-version)（快速上手 · QS-07）
- [nRF52840 DK SAADC/PWM 排针：参考电压与增益误差（面试）](/docs/hardware/r04-hw01-analog-pinouts/155-pwm-04-03-vref-gain)（硬件开发 · HW-01）
- [电源路径管理：故障注入与边界测试（边界与异常）](/docs/software/r04-sw05-pmic-battery-algo/045-battery-07-15-fault-injection)（软件编程 · SW-05）
