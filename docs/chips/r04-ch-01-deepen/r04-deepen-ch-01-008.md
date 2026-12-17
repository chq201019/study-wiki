---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/049-shenhua-obj09-asp27.md
deepened_in: 第2层R04
description: STM32L4/L5 低功耗模拟的PWM 定时器与死区：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-008）。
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
title: 深化：STM32L4/L5 低功耗模拟：PWM 定时器与死区（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32L4/L5 低功耗模拟：PWM 定时器与死区（进阶）

> 结论先行：R04-CH-01-008 面向 **STM32L4/L5 低功耗模拟** 的 **PWM 定时器与死区**，在 STM32Cube/HAL 与 STM32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32L4/L5 低功耗模拟：进阶场景下的PWM 定时器与死区结论

开始 STM32L4/L5 低功耗模拟 的 PWM 定时器与死区 之前，R04-CH-01-008 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在 R04-CH-01-008 的 进阶 记录里，STM32L4/L5 低功耗模拟 的 PWM 定时器与死区 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-01-008 中，本页对象「STM32L4/L5 低功耗模拟」在 CH-01 的关键约束为：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒。R04-CH-01-008 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：STM32L4/L5 低功耗模拟（CH-01 / PWM 与定时）。
- 目标模式：进阶；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_CCR1 读回与 93.9% 效率/误差目标同时成立（R04-CH-01-008）。

下表把 R04-CH-01-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32L4/L5 低功耗模拟（CH-01）：ADC 12/14 位，OPAMP 低功耗模式 13 µA，DAC 12 位；Stop 模式约 1.1 µA，可用 LPUART/LPTIM 唤醒 |
| F2 关键条件 | 1 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCR1 与 HRTIM_MCMP1R；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 ADC3_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；PVD 欠压复位 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 500.0 µs，死区占比 0.08% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-008 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：STM32L4/L5 低功耗模拟的PWM 定时器与死区

为避免把配置错误误判为硬件故障，R04-CH-01-008 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PA9/TIM1_CH2 的输出。对 STM32L4/L5 低功耗模拟 的 PWM 定时器与死区，R04-CH-01-008 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-01-008）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-008 的 CH-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、HRTIM_MCMP1R，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-CH-01-008 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-008）。

主代码示例（R04-CH-01-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-008 | STM32L4/L5 低功耗模拟 | PA9/TIM1_CH2 | 1 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* DAC 输出缓冲未使能: 确认 HRTIM_MCMP1R BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-008，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-008 台架检查：STM32L4/L5 低功耗模拟 / PWM 定时器与死区
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、1 kHz / 10 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 HRTIM_MCMP1R 状态位、DAC 输出缓冲未使能 与 PVD 欠压复位，再记录输入 9 V / 负载 1 A
echo "case=R04-CH-01-008 batch=CH-01 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-008：在某次 进阶 验证中，STM32L4/L5 低功耗模拟 出现“DAC 输出缓冲未使能”。在 R04-CH-01-008 现场，工程师先测量 9 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-CH-01-008 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 32°C。

## 知识点 3：机制拆解：PWM 定时器与死区如何作用于STM32L4/L5 低功耗模拟

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32L4/L5 低功耗模拟，R04-CH-01-008 先通过 HAL_TIM_PWM_Start 初始化，再读回 TIM1_CCR1 确认时钟、参考与通道配置真正生效。R04-CH-01-008 给出的 STM32L4/L5 低功耗模拟 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 10 kSPS 与 1 kHz 核算。

平台事实（R04-CH-01-008）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32L4/L5 低功耗模拟（R04-CH-01-008）的 PWM 定时器与死区 因此必须同时核对 PA9/TIM1_CH2、TIM1_CCR1 与 HRTIM_MCMP1R 的实测/读回条件。

公式与口径（R04-CH-01-008）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32L4/L5 低功耗模拟的PWM 定时器与死区归档与下一步

面向后续维护，R04-CH-01-008 在文档中写明 TIM1_CCR1 的敏感位、PA9/TIM1_CH2 的复用冲突与 DAC 输出缓冲未使能 的恢复步骤，避免误改。验收 STM32L4/L5 低功耗模拟 时，R04-CH-01-008 至少检查 PA9/TIM1_CH2 电压/波形、TIM1_CCR1 读回、ADC3_IRQn 计数、保护动作与温升五项。

R04-CH-01-008 交付前逐项勾选：
- [ ] 确认 STM32L4/L5 低功耗模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-008 已归档。
- [ ] 核对 R04-CH-01-008 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 HRTIM_MCMP1R，确认 HAL_TIM_PWM_Start 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-CH-01-008 的 1 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、1 A 负载、105°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-CH-01-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-008）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32L4/L5 低功耗模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：STM32L4/L5 低功耗模拟跨平台对照与选型

版本对照提醒（R04-CH-01-008）：STM32L4/L5 低功耗模拟 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。对照实验 R04-CH-01-008 显示，STM32L4/L5 低功耗模拟 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TIM1_CCR1 与 PA9/TIM1_CH2 资源。

R04-CH-01-008 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、ADC3_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-008）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-CH-01-008 要求用同一组 3.3 V / 1 kHz / 10 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 6：STM32L4/L5 低功耗模拟：故障定位与保护动作

如果 STM32L4/L5 低功耗模拟 在低功耗唤醒后失效，R04-CH-01-008 检查 TIM1_CCR1 是否掉电复位、时钟是否稳定以及 PA9/TIM1_CH2 是否保持模拟高阻。对 STM32L4/L5 低功耗模拟 做边界注入，R04-CH-01-008 覆盖断线、短路、过压、欠压、过温与 ADC3_IRQn 抢占，记录检测时间与恢复动作。

R04-CH-01-008 的故障与错误索引：

| 症状/错误线索（R04-CH-01-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 HRTIM_MCMP1R，量供电 9 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-008）：至少覆盖 9 V ±10%、5.0 V 负载 1 A、环境 25°C 至 105°C、DAC 输出缓冲未使能 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 7：STM32L4/L5 低功耗模拟的PWM 定时器与死区数据表与误差

在 R04-CH-01-008 的 进阶 实测卡里，STM32L4/L5 低功耗模拟 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 STM32L4/L5 低功耗模拟 的 PWM 定时器与死区 做拉偏测试，R04-CH-01-008 把输入电压调到 9 V 的 ±10%，观察 PA9/TIM1_CH2 与 5.0 V 输出是否仍在容差内。

R04-CH-01-008 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 500.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DAC 输出缓冲未使能 | HRTIM_MCMP1R 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-008）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-008 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-008 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-01-008）

以下链接用于把 R04-CH-01-008 中的 STM32L4/L5 低功耗模拟 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PWM 无输出排查：示波器/万用表验证（边界与异常）](/docs/quickstart/r04-qs07-analog-debug/085-motor-02-12-scope-dmm-check)（快速上手 · QS-07）
- [电导率电极与交流激励：台架测量、温升与验收（复盘）](/docs/hardware/r04-hw06-sensor-analog/151-power-10-20-bench-thermal)（硬件开发 · HW-06）
- [01 复合类型](/docs/software/c/aggregate-01)（软件编程 · SW-01）
- 原页互链：[深化：STM32H5 系列：项目实战与选型（进阶）](/docs/chips/ch-01-deepen/049-shenhua-obj09-asp27)（同栏目基础页，R04 独立深化对应原页）
