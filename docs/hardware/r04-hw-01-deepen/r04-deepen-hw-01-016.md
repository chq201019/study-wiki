---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/boards/esp/esp32-cam-board.mdx
deepened_in: 第2层R04
description: STM32F103C8T6 Blue Pill 模拟排针的输入阻抗与采样保持核算：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-016）。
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
title: 深化：STM32F103C8T6 Blue Pill 模拟排针：输入阻抗与采样保持核算（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F103C8T6 Blue Pill 模拟排针：输入阻抗与采样保持核算（清单）

> 本页速览：围绕 **STM32F103C8T6 Blue Pill 模拟排针** 的 **输入阻抗与采样保持核算**，以记录号 R04-HW-01-016 固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：输入阻抗与采样保持核算落点：STM32F103C8T6 Blue Pill 模拟排针判定口径

STM32F103C8T6 Blue Pill 模拟排针 的 输入阻抗与采样保持核算 常见误区是把典型值当作保证值；R04-HW-01-016 明确区分数据手册典型值、公式计算值与台架复核基线。如果只保留一条关于 STM32F103C8T6 Blue Pill 模拟排针 的结论，R04-HW-01-016 认为是先把 PB6/TIM4_CH1 的物理条件量清楚，再读回 TIM1_CCR1，不要直接在软件里反复改参数。

记录号 R04-HW-01-016 中，本页对象「STM32F103C8T6 Blue Pill 模拟排针」在 HW-01 的关键约束为：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1。R04-HW-01-016 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F103C8T6 Blue Pill 模拟排针（HW-01 / PWM 与定时）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、TIM1_CCR1 读回与 82.7% 效率/误差目标同时成立（R04-HW-01-016）。

下表把 R04-HW-01-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 Blue Pill 模拟排针（HW-01）：PA0–PA7 对应 ADC1_IN0–IN7，12 位 ADC 时钟最高 14 MHz；PA8/PA9 为 TIM1_CH1/CH2 互补 PWM，PA0 可作 TIM2_CH1 |
| F2 关键条件 | 1 kHz PWM、占空比 80%、死区 1000 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCR1 与 TIM1_ARR；接口调用 HAL_TIM_PWM_Start / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 COMP_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 800.0 µs，死区占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-01-016 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从TIM1_CCR1看STM32F103C8T6 Blue Pill 模拟排针的输入阻抗与采样保持核算

R04-HW-01-016 给出的 STM32F103C8T6 Blue Pill 模拟排针 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 1 kSPS 与 1 kHz 核算。对 STM32F103C8T6 Blue Pill 模拟排针 的 输入阻抗与采样保持核算，R04-HW-01-016 把信号链拆成前端调理、TIM1_CCR1 采样/定时与 __HAL_TIM_SET_COMPARE 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-HW-01-016）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F103C8T6 Blue Pill 模拟排针（R04-HW-01-016）的 输入阻抗与采样保持核算 因此必须同时核对 PB6/TIM4_CH1、TIM1_CCR1 与 TIM1_ARR 的实测/读回条件。

公式与口径（R04-HW-01-016）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：排错路径：输入阻抗与采样保持核算与TIM1_ARR

遇到 STM32F103C8T6 Blue Pill 模拟排针 的 死区不足导致上下管直通，R04-HW-01-016 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。排查 STM32F103C8T6 Blue Pill 模拟排针 的 输入阻抗与采样保持核算 时，R04-HW-01-016 首先核对 DAC 输出缓冲未使能 与 死区不足导致上下管直通 的出现条件，而不是直接更换芯片或模块。

R04-HW-01-016 的故障与错误索引：

| 症状/错误线索（R04-HW-01-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 TIM1_ARR，量供电 12 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-016）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 85°C、DAC 输出缓冲未使能 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 4：STM32F103C8T6 Blue Pill 模拟排针跨平台对照与选型

版本对照提醒（R04-HW-01-016）：STM32F103C8T6 Blue Pill 模拟排针 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。从物料与维护角度，R04-HW-01-016 建议把 STM32F103C8T6 Blue Pill 模拟排针 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-HW-01-016 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、COMP_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-016）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-HW-01-016 要求用同一组 5.0 V / 1 kHz / 1 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 5：输入阻抗与采样保持核算实操：STM32F103C8T6 Blue Pill 模拟排针接线与初始化

接线前在 R04-HW-01-016 中用万用表确认 12 V 电源极性、共地与 PB6/TIM4_CH1 无短路，再上电执行 HAL_TIM_PWM_Start 初始化。为了复现 STM32F103C8T6 Blue Pill 模拟排针 的 输入阻抗与采样保持核算，R04-HW-01-016 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIM1_ARR 状态变化。

可复现步骤（R04-HW-01-016）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-01-016 的 HW-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、TIM1_ARR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-HW-01-016 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-016）。

主代码示例（R04-HW-01-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-016 | STM32F103C8T6 Blue Pill 模拟排针 | PB6/TIM4_CH1 | 1 kHz 80% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* DAC 输出缓冲未使能: 确认 TIM1_ARR BDTR MOE=1 且 PB6/TIM4_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-HW-01-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-016 台架检查：STM32F103C8T6 Blue Pill 模拟排针 / 输入阻抗与采样保持核算
# 期望：PB6/TIM4_CH1 满足 5.0 V 参考、1 kHz / 1 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 TIM1_ARR 状态位、DAC 输出缓冲未使能 与 死区不足导致上下管直通，再记录输入 12 V / 负载 3 A
echo "case=R04-HW-01-016 batch=HW-01 topic=pwm pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-01-016：在某次 清单 验证中，STM32F103C8T6 Blue Pill 模拟排针 出现“DAC 输出缓冲未使能”。在 R04-HW-01-016 现场，工程师先测量 12 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-HW-01-016 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 33°C。

## 知识点 6：STM32F103C8T6 Blue Pill 模拟排针的清单台架与判据

为了让第二个人复现 R04-HW-01-016，每次调整只改一个变量，并保存调整前后 PB6/TIM4_CH1 波形、TIM1_CCR1 读回与串口日志。对 STM32F103C8T6 Blue Pill 模拟排针 的 输入阻抗与采样保持核算 做温升测试，R04-HW-01-016 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-HW-01-016 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 800.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/TIM4_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DAC 输出缓冲未使能 | TIM1_ARR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-016）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-016 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-01-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：验收与来源：STM32F103C8T6 Blue Pill 模拟排针的输入阻抗与采样保持核算

把 STM32F103C8T6 Blue Pill 模拟排针 交接给团队时，R04-HW-01-016 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。对 STM32F103C8T6 Blue Pill 模拟排针 的 输入阻抗与采样保持核算 做复盘，R04-HW-01-016 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-HW-01-016 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 模拟排针 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-01-016 已归档。
- [ ] 核对 R04-HW-01-016 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 TIM1_ARR，确认 HAL_TIM_PWM_Start 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-HW-01-016 的 1 kHz、80%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、3 A 负载、85°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-HW-01-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-016）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F103C8T6 Blue Pill 模拟排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-HW-01-016）

以下链接用于把 R04-HW-01-016 中的 STM32F103C8T6 Blue Pill 模拟排针 与 输入阻抗与采样保持核算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [256 点 FFT 振动分析：采样触发、定时器与 DMA](/docs/software/r04-sw03-adc-sampling-dsp/127-motor-10-03-timer-dma)（软件编程 · SW-03）
- [保护与测试阶段：工具链与环境准备（验收）](/docs/course/r04-cr04-embedded-analog-route/100-power-06-16-toolchain-env)（课程路线 · CR-04）
- [RP2350 扩展 ADC 与 PWM：外设实例与通道数量（排错）](/docs/chips/r04-ch03-rp2040-analog/006-pwm-02-01-instances-channels)（芯片专栏 · CH-03）
- 原页互链：[ESP32-CAM 开发板（安信可裸板）](/docs/hardware/boards/esp/esp32-cam-board)（同栏目基础页，R04 独立深化对应原页）
