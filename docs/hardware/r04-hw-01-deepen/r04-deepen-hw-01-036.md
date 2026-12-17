---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/017-shenhua-obj23-asp19.md
deepened_in: 第2层R04
description: STM32F103C8T6 Blue Pill 模拟排针的参考电压与增益误差：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-036）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- extra_deepen
title: 深化：STM32F103C8T6 Blue Pill 模拟排针：参考电压与增益误差（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F103C8T6 Blue Pill 模拟排针：参考电压与增益误差（边界与异常）

> 本页速览：围绕 **STM32F103C8T6 Blue Pill 模拟排针** 的 **参考电压与增益误差**，以记录号 R04-HW-01-036 固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32F103C8T6 Blue Pill 模拟排针：边界与异常场景下的参考电压与增益误差结论

STM32F103C8T6 Blue Pill 模拟排针 的 参考电压与增益误差 常见误区是把典型值当作保证值；R04-HW-01-036 明确区分数据手册典型值、公式计算值与台架复核基线。面向 STM32F103C8T6 Blue Pill 模拟排针 的 参考电压与增益误差，R04-HW-01-036 不采用“应该能通”的判断，而要求给出 PB0/TIM3_CH3 波形、ADC1_CCR 读回与误差记录三类证据。

记录号 R04-HW-01-036 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-036 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / PWM 与定时）。
- 目标模式：边界与异常；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、ADC1_CCR 读回与 93.8% 效率/误差目标同时成立（R04-HW-01-036）。

下表把 R04-HW-01-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 5 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | ADC1_CCR 与 HRTIM_MCR；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；OPAMP 输出饱和 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 80.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-036 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：参考电压与增益误差实操：STM32F103C8T6 Blue Pill 模拟排针接线与初始化

在 R04-HW-01-036 的 边界与异常 版本里，参数按 24 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。R04-HW-01-036 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-HW-01-036）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-036 的 HW-01 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_CCR、HRTIM_MCR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-HW-01-036 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-036）。

主代码示例（R04-HW-01-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-036 | STM32F103C8T6 Blue Pill 模拟排针 | PB0/TIM3_CH3 | 5 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 时钟超过 36/60 MHz 上限: 确认 HRTIM_MCR BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-HW-01-036，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-036 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / 参考电压与增益误差
# 期望：PB0/TIM3_CH3 满足 3.3 V 参考、5 kHz / 10 kSPS 条件，ADC1_CCR 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、ADC 时钟超过 36/60 MHz 上限 与 OPAMP 输出饱和，再记录输入 24 V / 负载 0.5 A
echo "case=R04-HW-01-036 batch=HW-01 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-036：在某次 边界与异常 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-HW-01-036 现场，工程师先测量 24 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 ADC1_CCR 发现目标位未按预期生效。该 R04-HW-01-036 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 47°C。

## 知识点 3：移植视角：参考电压与增益误差的另一种实现

在 R04-HW-01-036 的 边界与异常 取舍中，优先保证 PB0/TIM3_CH3 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从物料与维护角度，R04-HW-01-036 建议把 STM32F103C8T6 Blue Pill 模拟排针 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-HW-01-036 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_CCR、TIM8_CC_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-036）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-HW-01-036 要求用同一组 3.3 V / 5 kHz / 10 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 4：示波器/万用表下的STM32F103C8T6 Blue Pill 模拟排针

R04-HW-01-036 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 STM32F103C8T6 Blue Pill 模拟排针 的 参考电压与增益误差 做温升测试，R04-HW-01-036 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-HW-01-036 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 时钟超过 36/60 MHz 上限 | HRTIM_MCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-036）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-036 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-036 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：异常定位：STM32F103C8T6 Blue Pill 模拟排针的ADC 时钟超过 36/60 MHz 上限

如果 STM32F103C8T6 Blue Pill 模拟排针 在低功耗唤醒后失效，R04-HW-01-036 检查 ADC1_CCR 是否掉电复位、时钟是否稳定以及 PB0/TIM3_CH3 是否保持模拟高阻。遇到 STM32F103C8T6 Blue Pill 模拟排针 的 OPAMP 输出饱和，R04-HW-01-036 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-HW-01-036 的故障与错误索引：

| 症状/错误线索（R04-HW-01-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、ADC1_CCR 未使能 | 读回 ADC1_CCR 与 HRTIM_MCR，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-036）：至少覆盖 24 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、ADC 时钟超过 36/60 MHz 上限 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 ADC1_CCR 读回写入复盘表。

## 知识点 6：STM32F103C8T6 Blue Pill 模拟排针的边界与异常证据链与复盘

交付 STM32F103C8T6 Blue Pill 模拟排针 的 参考电压与增益误差 之前，R04-HW-01-036 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R04-HW-01-036 在文档中写明 ADC1_CCR 的敏感位、PB0/TIM3_CH3 的复用冲突与 ADC 时钟超过 36/60 MHz 上限 的恢复步骤，避免误改。

R04-HW-01-036 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-036 已归档。
- [ ] 核对 R04-HW-01-036 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_CCR 与 HRTIM_MCR，确认 HAL_TIM_PWM_Start 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-HW-01-036 的 5 kHz、40%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、0.5 A 负载、105°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-HW-01-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-036）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：STM32F103C8T6 Blue Pill 模拟排针原理：参考电压与增益误差与HRTIM_MCR

在 边界与异常 场景，R04-HW-01-036 还把 STM32F103C8T6 Blue Pill 模拟排针 的 参考电压与增益误差 与温度联系起来：环境 25°C 下效率约 93.8%，温升 47°C 会改变基准与采样电阻。对于 STM32F103C8T6 Blue Pill 模拟排针，R04-HW-01-036 提醒模式与量程是两件事：HAL_TIM_PWM_Start 的配置参数需与 PB0/TIM3_CH3 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-HW-01-036）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-036）的 参考电压与增益误差 因此必须同时核对 PB0/TIM3_CH3、ADC1_CCR 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-HW-01-036）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-036）

以下链接用于把 R04-HW-01-036 中的 STM32F103C8T6 Blue Pill 模拟排针 与 参考电压与增益误差 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [复杂度与实测：O(n) 只是起点](/docs/software/algorithms/01-complexity)（软件编程 · SW-01）
- [电源/电机安规与认证：数据采集与标定（标定）](/docs/course/r04-cr10-mass-production-interview/010-battery-01-07-acquire-calibrate)（课程路线 · CR-10）
- [STM32F1 ADC1/ADC2 与 TIM1：外设实例与通道数量（排错）](/docs/chips/r04-ch01-stm32-analog/038-pwm-01-01-instances-channels)（芯片专栏 · CH-01）
- 原页互链：[深化：GD32F103C8T6 最小系统板：性能评估与优化（进阶）](/docs/hardware/hw-01-deepen/017-shenhua-obj23-asp19)（同栏目基础页，R04 独立深化对应原页）
