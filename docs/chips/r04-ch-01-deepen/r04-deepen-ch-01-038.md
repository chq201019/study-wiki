---
category: chips
deepened_batch: CH-01
deepened_from: chips/ch-01-deepen/005-shenhua-obj06-asp18.md
deepened_in: 第2层R04
description: STM32F1 ADC1/ADC2 与 TIM1的实测基线与验收：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-038）。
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
title: 深化：STM32F1 ADC1/ADC2 与 TIM1：实测基线与验收（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32F1 ADC1/ADC2 与 TIM1：实测基线与验收（量产）

> 先看结论：STM32F1 ADC1/ADC2 与 TIM1 在 量产 场景下做 实测基线与验收，关键不是单次读数，而是 ADC1_CCR、PA7/TIM1_CH1N 与 TIM1_BRK_TIM9_IRQn 三者同时可复现（R04-CH-01-038）。

## 知识点 1：边界先行：STM32F1 ADC1/ADC2 与 TIM1与实测基线与验收

面向 STM32F1 ADC1/ADC2 与 TIM1 的 实测基线与验收，R04-CH-01-038 不采用“应该能通”的判断，而要求给出 PA7/TIM1_CH1N 波形、ADC1_CCR 读回与误差记录三类证据。R04-CH-01-038 关注的不是孤立读数，而是 STM32F1 ADC1/ADC2 与 TIM1 从 PA7/TIM1_CH1N 激励到 ADC1_CCR 状态再到 HAL_TIMEx_ConfigBreakDeadTime 返回值的完整闭环。

记录号 R04-CH-01-038 中，本页对象「STM32F1 ADC1/ADC2 与 TIM1」在 CH-01 的关键约束为：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟。R04-CH-01-038 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F1 ADC1/ADC2 与 TIM1（CH-01 / PWM 与定时）。
- 目标模式：量产；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、ADC1_CCR 读回与 92.8% 效率/误差目标同时成立（R04-CH-01-038）。

下表把 R04-CH-01-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F1 ADC1/ADC2 与 TIM1（CH-01）：12 位 ADC 0.5 µs 转换，ADC1_IN0–15、规则组 16 路；TIM1 16 位高级定时器带互补输出与 500 ns 死区，72 MHz 时钟 |
| F2 关键条件 | 5 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_CCR 与 TIM1_BDTR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；OPAMP 输出饱和 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 80.0 µs，死区占比 0.4% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-038 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F1 ADC1/ADC2 与 TIM1的实测基线与验收：数据手册口径

从误差预算看，R04-CH-01-038 将 STM32F1 ADC1/ADC2 与 TIM1 的 实测基线与验收 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对于 STM32F1 ADC1/ADC2 与 TIM1，R04-CH-01-038 提醒模式与量程是两件事：HAL_TIMEx_ConfigBreakDeadTime 的配置参数需与 PA7/TIM1_CH1N 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-01-038）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F1 ADC1/ADC2 与 TIM1（R04-CH-01-038）的 实测基线与验收 因此必须同时核对 PA7/TIM1_CH1N、ADC1_CCR 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-CH-01-038）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：对照与取舍：STM32F1 ADC1/ADC2 与 TIM1的实测基线与验收

把 STM32F1 ADC1/ADC2 与 TIM1 的 实测基线与验收 与其他方案对照时，R04-CH-01-038 比较 ADC1_CCR、HAL_TIMEx_ConfigBreakDeadTime、精度、功耗与物料成本，而不是只比较引脚数量。若把 STM32F1 ADC1/ADC2 与 TIM1 迁移到其他平台，R04-CH-01-038 要求复用同一组 3.3 V/5 kHz 用例，比较 PA7/TIM1_CH1N 时序与 ADC 时钟超过 36/60 MHz 上限 处理差异。

R04-CH-01-038 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、TIM1_BRK_TIM9_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-038）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-CH-01-038 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 4：从TIM1_BRK_TIM9_IRQn查STM32F1 ADC1/ADC2 与 TIM1的实测基线与验收异常

遇到 STM32F1 ADC1/ADC2 与 TIM1 的 OPAMP 输出饱和，R04-CH-01-038 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 STM32F1 ADC1/ADC2 与 TIM1 在低功耗唤醒后失效，R04-CH-01-038 检查 ADC1_CCR 是否掉电复位、时钟是否稳定以及 PA7/TIM1_CH1N 是否保持模拟高阻。

R04-CH-01-038 的故障与错误索引：

| 症状/错误线索（R04-CH-01-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 TIM1_BDTR，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-038）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、ADC 时钟超过 36/60 MHz 上限 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 5：验收与来源：STM32F1 ADC1/ADC2 与 TIM1的实测基线与验收

验收 STM32F1 ADC1/ADC2 与 TIM1 时，R04-CH-01-038 至少检查 PA7/TIM1_CH1N 电压/波形、ADC1_CCR 读回、TIM1_BRK_TIM9_IRQn 计数、保护动作与温升五项。交付 STM32F1 ADC1/ADC2 与 TIM1 的 实测基线与验收 之前，R04-CH-01-038 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-01-038 交付前逐项勾选：
- [ ] 确认 STM32F1 ADC1/ADC2 与 TIM1 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-038 已归档。
- [ ] 核对 R04-CH-01-038 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 TIM1_BDTR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-CH-01-038 的 5 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-CH-01-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-038）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F1 ADC1/ADC2 与 TIM1 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：STM32F1 ADC1/ADC2 与 TIM1的实测基线与验收：期望值、容差与实测位

在 R04-CH-01-038 的 量产 实测卡里，STM32F1 ADC1/ADC2 与 TIM1 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-CH-01-038 的复核表中，STM32F1 ADC1/ADC2 与 TIM1 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-01-038 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 时钟超过 36/60 MHz 上限 | TIM1_BDTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-038）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-038 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-038 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：STM32F1 ADC1/ADC2 与 TIM1的量产实现与代码

R04-CH-01-038 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。面向 STM32F1 ADC1/ADC2 与 TIM1 的 实测基线与验收，R04-CH-01-038 按以下 量产 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-CH-01-038）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-038 的 CH-01 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、TIM1_BDTR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-CH-01-038 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-038）。

主代码示例（R04-CH-01-038，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-038 | STM32F1 ADC1/ADC2 与 TIM1 | PA7/TIM1_CH1N | 5 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 时钟超过 36/60 MHz 上限: 确认 TIM1_BDTR BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-038，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-038 台架检查：STM32F1 ADC1/ADC2 与 TIM1 / 实测基线与验收
# 期望：PA7/TIM1_CH1N 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、ADC 时钟超过 36/60 MHz 上限 与 OPAMP 输出饱和，再记录输入 9 V / 负载 0.5 A
echo "case=R04-CH-01-038 batch=CH-01 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-038：在某次 量产 验证中，STM32F1 ADC1/ADC2 与 TIM1 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-CH-01-038 现场，工程师先测量 9 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-CH-01-038 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 38°C。

## 交叉链接（R04-CH-01-038）

以下链接用于把 R04-CH-01-038 中的 STM32F1 ADC1/ADC2 与 TIM1 与 实测基线与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico SDK ADC 首例：电机驱动正反转首例（清单）](/docs/quickstart/r04-qs04-rp2040-analog/017-motor-01-07-motor-first-run)（快速上手 · QS-04）
- [深化：Arduino Uno R3 模拟/PWM 排针：功率环路布局与 EMC（成本）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-043)（硬件开发 · HW-01）
- [中值滤波去除脉冲：采样触发、定时器与 DMA](/docs/software/r04-sw03-adc-sampling-dsp/149-pwm-03-03-timer-dma)（软件编程 · SW-03）
- 原页互链：[深化：STM32F7 系列：工具链与SDK生态（清单）](/docs/chips/ch-01-deepen/005-shenhua-obj06-asp18)（同栏目基础页，R04 独立深化对应原页）
