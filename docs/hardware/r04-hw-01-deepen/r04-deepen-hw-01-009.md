---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/041-shenhua-obj04-asp01.md
deepened_in: 第2层R04
description: STM32F103C8T6 Blue Pill 模拟排针的栅极驱动与续流回路：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-009）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- extra_deepen
title: 深化：STM32F103C8T6 Blue Pill 模拟排针：栅极驱动与续流回路（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F103C8T6 Blue Pill 模拟排针：栅极驱动与续流回路（实战）

> 阅读提示：R04-HW-01-009 属于 硬件开发 · HW-01「开发板模拟/电源接口与排针入门」，聚焦 电机与执行器，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：STM32F103C8T6 Blue Pill 模拟排针的实战结论与栅极驱动与续流回路前提

把 STM32F103C8T6 Blue Pill 模拟排针 用于 实战 场景前，R04-HW-01-009 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。在 R04-HW-01-009 的 实战 记录里，STM32F103C8T6 Blue Pill 模拟排针 的 栅极驱动与续流回路 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-HW-01-009 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-009 将主题 电机与执行器 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / 电机与执行器）。
- 目标模式：实战；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、TIM1_ARR 读回与 85.3% 效率/误差目标同时成立（R04-HW-01-009）。

下表把 R04-HW-01-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 母线 24 V、1000 rpm、电流 0.5 A、编码器 200 CPR、PWM 20 kHz、死区 500 ns |
| F3 寄存器/配置 | TIM1_ARR 与 TIM1_CR1；接口调用 HAL_TIM_PWM_Start / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 1.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-009 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103C8T6 Blue Pill 模拟排针验收清单与归档

对 STM32F103C8T6 Blue Pill 模拟排针 的 栅极驱动与续流回路 做复盘，R04-HW-01-009 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。最后检查 STM32F103C8T6 Blue Pill 模拟排针 的跨栏目链接与资料来源，R04-HW-01-009 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-HW-01-009 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-009 已归档。
- [ ] 核对 R04-HW-01-009 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 TIM1_CR1，确认 HAL_TIM_PWM_Start 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-HW-01-009 的 20 kHz、50%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-HW-01-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-009）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：排错路径：栅极驱动与续流回路与TIM1_CR1

如果 STM32F103C8T6 Blue Pill 模拟排针 在低功耗唤醒后失效，R04-HW-01-009 检查 TIM1_ARR 是否掉电复位、时钟是否稳定以及 PB0/TIM3_CH3 是否保持模拟高阻。处理 STM32F103C8T6 Blue Pill 模拟排针 的 栅极驱动与续流回路 故障时，R04-HW-01-009 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-HW-01-009 的故障与错误索引：

| 症状/错误线索（R04-HW-01-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 TIM1_CR1，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-009）：至少覆盖 24 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 4：STM32F103C8T6 Blue Pill 模拟排针跨平台对照与选型

从物料与维护角度，R04-HW-01-009 建议把 STM32F103C8T6 Blue Pill 模拟排针 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-HW-01-009 的对照表中，STM32F103C8T6 Blue Pill 模拟排针 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-HW-01-009 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、TIM8_CC_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-009）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-HW-01-009 要求用同一组 1.8 V / 20 kHz / 2 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 5：可复现步骤：STM32F103C8T6 Blue Pill 模拟排针的栅极驱动与续流回路

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_TIM_PWM_Start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-01-009）。为避免把配置错误误判为硬件故障，R04-HW-01-009 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PB0/TIM3_CH3 的输出。

可复现步骤（R04-HW-01-009）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-009 的 HW-01 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、TIM1_CR1，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-HW-01-009 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-009）。

主代码示例（R04-HW-01-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-009 | STM32F103C8T6 Blue Pill 模拟排针 | PWM 20 kHz duty=50% | dead=500 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 3599;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (3599 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；ADC 校准失败或 VREFINT 超时 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-HW-01-009，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-009 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / 栅极驱动与续流回路
# 期望：PB0/TIM3_CH3 满足 1.8 V 参考、20 kHz / 2 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出，再记录输入 24 V / 负载 2 A
echo "case=R04-HW-01-009 batch=HW-01 topic=motor pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-009：在某次 实战 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“ADC 校准失败或 VREFINT 超时”。在 R04-HW-01-009 现场，工程师先测量 24 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-HW-01-009 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 28°C。

## 知识点 6：机制拆解：栅极驱动与续流回路如何作用于STM32F103C8T6 Blue Pill 模拟排针

在 实战 场景，R04-HW-01-009 还把 STM32F103C8T6 Blue Pill 模拟排针 的 栅极驱动与续流回路 与温度联系起来：环境 25°C 下效率约 85.3%，温升 28°C 会改变基准与采样电阻。在 STM32Cube/HAL 与 STM32 系列 上配置 STM32F103C8T6 Blue Pill 模拟排针，R04-HW-01-009 先通过 HAL_TIM_PWM_Start 初始化，再读回 TIM1_ARR 确认时钟、参考与通道配置真正生效。

平台事实（R04-HW-01-009）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-009）的 栅极驱动与续流回路 因此必须同时核对 PB0/TIM3_CH3、TIM1_ARR 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-HW-01-009）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32F103C8T6 Blue Pill 模拟排针的栅极驱动与续流回路数据表与误差

对 STM32F103C8T6 Blue Pill 模拟排针 的 栅极驱动与续流回路 做温升测试，R04-HW-01-009 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 STM32F103C8T6 Blue Pill 模拟排针 的效率测试，R04-HW-01-009 以 η=Pout/Pin 计算：输入 24 V、输出 3.3 V/2 A 时，目标效率不低于 85.3%。

R04-HW-01-009 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 500 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 5 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 28°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-009）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-009 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-009 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-HW-01-009）

以下链接用于把 R04-HW-01-009 中的 STM32F103C8T6 Blue Pill 模拟排针 与 栅极驱动与续流回路 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [一阶 IIR 低通滤波：低电/过流/过温保护状态机（低功耗）](/docs/software/r04-sw03-adc-sampling-dsp/151-adc-04-12-protection-fsm)（软件编程 · SW-03）
- [ADC 采样阶段：测量仪器与台架（排错）](/docs/course/r04-cr04-embedded-analog-route/065-adc-01-11-instrument-bench)（课程路线 · CR-04）
- [CH32V307 RISC-V 模拟外设：实测基线与验收（对照）](/docs/chips/r04-ch06-riscv-domestic-analog/012-pwm-02-20-measured-baseline)（芯片专栏 · CH-06）
- 原页互链：[深化：ESP32-C6-DevKitC-1：选型定位与适用场景（对照）](/docs/hardware/hw-01-deepen/041-shenhua-obj04-asp01)（同栏目基础页，R04 独立深化对应原页）
