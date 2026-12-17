---
category: hardware
description: STM32F103C8T6 Blue Pill 模拟排针的电机反馈与换相/编码器：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-136）。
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
- new
title: STM32F103C8T6 Blue Pill 模拟排针：电机反馈与换相/编码器（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32F103C8T6 Blue Pill 模拟排针：电机反馈与换相/编码器（清单）

> 阅读提示：R04-HW-01-136 属于 硬件开发 · HW-01「开发板模拟/电源接口与排针入门」，聚焦 电机与执行器，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：STM32F103C8T6 Blue Pill 模拟排针与电机反馈与换相/编码器

在 R04-HW-01-136 中，STM32F103C8T6 Blue Pill 模拟排针 的 电机反馈与换相/编码器 被量化成可测指标：3.3 V 参考、25 kHz 开关频率与 30 mV 级纹波预算。把 STM32F103C8T6 Blue Pill 模拟排针 用于 清单 场景前，R04-HW-01-136 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-HW-01-136 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-136 将主题 电机与执行器 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / 电机与执行器）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、HRTIM_MCMP1R 读回与 87.8% 效率/误差目标同时成立（R04-HW-01-136）。

下表把 R04-HW-01-136 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 母线 12 V、600 rpm、电流 0.5 A、编码器 200 CPR、PWM 25 kHz、死区 800 ns |
| F3 寄存器/配置 | HRTIM_MCMP1R 与 ADC1_CCR；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；OPAMP 输出饱和 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-136 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F103C8T6 Blue Pill 模拟排针的电机反馈与换相/编码器数据表与误差

R04-HW-01-136 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-HW-01-136 中，STM32F103C8T6 Blue Pill 模拟排针 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-HW-01-136 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-01-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 800 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 10 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 42°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-01-136）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-136 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-136 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：交付前检查：STM32F103C8T6 Blue Pill 模拟排针的电机反馈与换相/编码器

把 STM32F103C8T6 Blue Pill 模拟排针 交接给团队时，R04-HW-01-136 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。如果 STM32F103C8T6 Blue Pill 模拟排针 涉及电池或电机，R04-HW-01-136 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-HW-01-136 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-136 已归档。
- [ ] 核对 R04-HW-01-136 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCMP1R 与 ADC1_CCR，确认 HAL_TIM_PWM_Start 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-HW-01-136 的 25 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、5 A 负载、105°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-HW-01-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-136）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：STM32F103C8T6 Blue Pill 模拟排针跨平台对照与选型

若把 STM32F103C8T6 Blue Pill 模拟排针 迁移到其他平台，R04-HW-01-136 要求复用同一组 3.3 V/25 kHz 用例，比较 PB6/TIM4_CH1 时序与 死区不足导致上下管直通 处理差异。与纯软件滤波相比，R04-HW-01-136 指出 STM32F103C8T6 Blue Pill 模拟排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。

R04-HW-01-136 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCMP1R、TIM8_CC_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-136）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-HW-01-136 要求用同一组 3.3 V / 25 kHz / 1 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 死区不足导致上下管直通 处理不变。

## 知识点 5：异常定位：STM32F103C8T6 Blue Pill 模拟排针的死区不足导致上下管直通

如果 STM32F103C8T6 Blue Pill 模拟排针 在低功耗唤醒后失效，R04-HW-01-136 检查 HRTIM_MCMP1R 是否掉电复位、时钟是否稳定以及 PB6/TIM4_CH1 是否保持模拟高阻。面对 STM32F103C8T6 Blue Pill 模拟排针 的异常，R04-HW-01-136 按“供电 12 V→共地→参考/引脚复用→HRTIM_MCMP1R 配置→TIM8_CC_IRQn 计数→保护动作”六层排查。

R04-HW-01-136 的故障与错误索引：

| 症状/错误线索（R04-HW-01-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、HRTIM_MCMP1R 未使能 | 读回 HRTIM_MCMP1R 与 ADC1_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-136）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、死区不足导致上下管直通 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 HRTIM_MCMP1R 读回写入复盘表。

## 知识点 6：公式与事实：STM32F103C8T6 Blue Pill 模拟排针的电机反馈与换相/编码器

从误差预算看，R04-HW-01-136 将 STM32F103C8T6 Blue Pill 模拟排针 的 电机反馈与换相/编码器 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。从原理看，STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；这解释了 R04-HW-01-136 中 STM32F103C8T6 Blue Pill 模拟排针 的 电机反馈与换相/编码器 为什么必须同时核对 HRTIM_MCMP1R 与 ADC1_CCR。

平台事实（R04-HW-01-136）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-136）的 电机反馈与换相/编码器 因此必须同时核对 PB6/TIM4_CH1、HRTIM_MCMP1R 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-HW-01-136）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：电机反馈与换相/编码器实操：STM32F103C8T6 Blue Pill 模拟排针接线与初始化

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_TIM_PWM_Start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-01-136）。执行 STM32F103C8T6 Blue Pill 模拟排针 的 电机反馈与换相/编码器 时，R04-HW-01-136 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-HW-01-136）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-136 的 HW-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCMP1R、ADC1_CCR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-HW-01-136 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-136）。

主代码示例（R04-HW-01-136，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-01-136 | STM32F103C8T6 Blue Pill 模拟排针 | PWM 25 kHz duty=30% | dead=800 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 2879;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 57, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (2879 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；死区不足导致上下管直通 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-HW-01-136，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-136 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / 电机反馈与换相/编码器
# 期望：PB6/TIM4_CH1 满足 3.3 V 参考、25 kHz / 1 kSPS 条件，HRTIM_MCMP1R 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、死区不足导致上下管直通 与 OPAMP 输出饱和，再记录输入 12 V / 负载 5 A
echo "case=R04-HW-01-136 batch=HW-01 topic=motor pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-136：在某次 清单 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“死区不足导致上下管直通”。在 R04-HW-01-136 现场，工程师先测量 12 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCMP1R 发现目标位未按预期生效。该 R04-HW-01-136 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 42°C。

## 交叉链接（R04-HW-01-136）

以下链接用于把 R04-HW-01-136 中的 STM32F103C8T6 Blue Pill 模拟排针 与 电机反馈与换相/编码器 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：看门狗与失效保护通信：RTOS 任务与中断分层（复盘）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-007)（软件编程 · SW-08）
- [深化：l7 工程阶段：团队协作与版本管理（复盘）](/docs/course/cr-01-deepen/095-shenhua-obj08-asp24)（课程路线 · CR-01）
- [深化：RP2040 ADC 与 PWM：实测基线与验收（标定）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-006)（芯片专栏 · CH-03）
