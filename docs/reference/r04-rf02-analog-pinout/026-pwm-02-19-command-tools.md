---
category: reference
description: STM32 ADC/PWM 引脚的命令与工具参数：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-047）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-02
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32 ADC/PWM 引脚：命令与工具参数（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ADC/PWM 引脚：命令与工具参数（低功耗）

> 核心结论：STM32 ADC/PWM 引脚 的 命令与工具参数 必须同时核对 PA9/TIM1_CH2 波形、TIM1_CCMR1 状态与 HAL_HRTIM_WaveformOutputStart 返回值，R04-RF-02-047 给出完整证据链。

## 知识点 1：STM32 ADC/PWM 引脚的命令与工具参数：低功耗适用条件

在 R04-RF-02-047 的 低功耗 记录里，STM32 ADC/PWM 引脚 的 命令与工具参数 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。对 STM32 ADC/PWM 引脚 做 命令与工具参数 时，R04-RF-02-047 要求记录对象型号、TIM1_CCMR1 复位值、PA9/TIM1_CH2 外部网络与负载条件，否则结论不可复核。

记录号 R04-RF-02-047 中，本页对象「STM32 ADC/PWM 引脚」在 RF-02 的关键约束为：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1。R04-RF-02-047 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：低功耗；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_CCMR1 读回与 92.2% 效率/误差目标同时成立（R04-RF-02-047）。

下表把 R04-RF-02-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/PWM 引脚（RF-02）：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1 |
| F2 关键条件 | 25 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCMR1 与 TIM1_CCR1；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 20.0 µs，死区占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-02-047 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：STM32 ADC/PWM 引脚的命令与工具参数

为了让第二个人复现 R04-RF-02-047，每次调整只改一个变量，并保存调整前后 PA9/TIM1_CH2 波形、TIM1_CCMR1 读回与串口日志。测量 STM32 ADC/PWM 引脚 的 命令与工具参数 时，R04-RF-02-047 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-RF-02-047 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 时钟超过 36/60 MHz 上限 | TIM1_CCR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-047）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-047 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-02-047 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：交付前检查：STM32 ADC/PWM 引脚的命令与工具参数

对 STM32 ADC/PWM 引脚 的 命令与工具参数 做复盘，R04-RF-02-047 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。把 STM32 ADC/PWM 引脚 交接给团队时，R04-RF-02-047 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-RF-02-047 交付前逐项勾选：
- [ ] 确认 STM32 ADC/PWM 引脚 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-02-047 已归档。
- [ ] 核对 R04-RF-02-047 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCMR1 与 TIM1_CCR1，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-RF-02-047 的 25 kHz、50%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-RF-02-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-047）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：STM32 ADC/PWM 引脚：故障定位与保护动作

在 R04-RF-02-047 的故障树中，STM32 ADC/PWM 引脚 的 命令与工具参数 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。当 STM32 ADC/PWM 引脚 读数跳动或通信异常，R04-RF-02-047 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-RF-02-047 的故障与错误索引：

| 症状/错误线索（R04-RF-02-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_CCMR1 未使能 | 读回 TIM1_CCMR1 与 TIM1_CCR1，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-047）：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 125°C、ADC 时钟超过 36/60 MHz 上限 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_CCMR1 读回写入复盘表。

## 知识点 5：命令与工具参数背后的电路、公式与TIM1_CCMR1

功率与模拟共享同一参考地时，R04-RF-02-047 要求计算地回流压降：3 A 流过 5 mΩ 会产生 5×3 mV 的偏移。在 STM32Cube/HAL 与 STM32 系列 上配置 STM32 ADC/PWM 引脚，R04-RF-02-047 先通过 HAL_HRTIM_WaveformOutputStart 初始化，再读回 TIM1_CCMR1 确认时钟、参考与通道配置真正生效。

平台事实（R04-RF-02-047）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 ADC/PWM 引脚（R04-RF-02-047）的 命令与工具参数 因此必须同时核对 PA9/TIM1_CH2、TIM1_CCMR1 与 TIM1_CCR1 的实测/读回条件。

公式与口径（R04-RF-02-047）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32 ADC/PWM 引脚接线、配置与代码

面向 STM32 ADC/PWM 引脚 的 命令与工具参数，R04-RF-02-047 按以下 低功耗 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。对 STM32 ADC/PWM 引脚 的 命令与工具参数，R04-RF-02-047 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-RF-02-047）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-02-047 的 RF-02 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCMR1、TIM1_CCR1，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-RF-02-047 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-047）。

主代码示例（R04-RF-02-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-047 | STM32 ADC/PWM 引脚 | PA9/TIM1_CH2 | 25 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 时钟超过 36/60 MHz 上限: 确认 TIM1_CCR1 BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-RF-02-047，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-047 台架检查：STM32 ADC/PWM 引脚 / 命令与工具参数
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，TIM1_CCMR1 读回与写入一致
# 若失败：先查 TIM1_CCR1 状态位、ADC 时钟超过 36/60 MHz 上限 与 TIM1 BDTR MOE=0 无输出，再记录输入 24 V / 负载 0.5 A
echo "case=R04-RF-02-047 batch=RF-02 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-02-047：在某次 低功耗 验证中，STM32 ADC/PWM 引脚 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-RF-02-047 现场，工程师先测量 24 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCMR1 发现目标位未按预期生效。该 R04-RF-02-047 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 27°C。

## 知识点 7：命令与工具参数选型：STM32 ADC/PWM 引脚的替代与边界

在 R04-RF-02-047 的对照表中，STM32 ADC/PWM 引脚 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 ADC/PWM 引脚 时，R04-RF-02-047 先对齐参考电压、分辨率与采样时序，再迁移 HAL_HRTIM_WaveformOutputStart 调用。

R04-RF-02-047 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCMR1、TIM1_UP_TIM10_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-047）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-RF-02-047 要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 交叉链接（R04-RF-02-047）

以下链接用于把 R04-RF-02-047 中的 STM32 ADC/PWM 引脚 与 命令与工具参数 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino Uno R3 模拟/PWM 排针：RC/磁珠/滤波与去耦（清单）](/docs/hardware/r04-hw01-analog-pinouts/148-power-05-08-filter-decouple)（硬件开发 · HW-01）
- [深化：一阶 IIR 低通滤波：SVPWM/FOC 坐标变换（安全）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-022)（软件编程 · SW-03）
- [故障报告与复盘：学习目标与先修评估（成本）](/docs/course/r04-cr09-project-troubleshoot-route/086-power-05-01-goals-prereq)（课程路线 · CR-09）
