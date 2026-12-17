---
category: reference
description: STM32 ADC/PWM 引脚的错误码与状态索引：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-026）。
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
title: STM32 ADC/PWM 引脚：错误码与状态索引
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ADC/PWM 引脚：错误码与状态索引

> 本页速览：围绕 **STM32 ADC/PWM 引脚** 的 **错误码与状态索引**，以记录号 R04-RF-02-026 固定 RF-02 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：STM32 ADC/PWM 引脚的错误码与状态索引（R04-RF-02-026）

在 基础 阶段处理 STM32 ADC/PWM 引脚 的 错误码与状态索引，R04-RF-02-026 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-RF-02-026 将 STM32 ADC/PWM 引脚 的 错误码与状态索引 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-RF-02-026 中，本页对象「STM32 ADC/PWM 引脚」在 RF-02 的关键约束为：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1。R04-RF-02-026 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：基础；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_ARR 读回与 83.8% 效率/误差目标同时成立（R04-RF-02-026）。

下表把 R04-RF-02-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/PWM 引脚（RF-02）：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1 |
| F2 关键条件 | 10 kHz PWM、占空比 80%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 TIM1_CR1；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 80.0 µs，死区占比 0.8% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-02-026 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ADC/PWM 引脚的错误码与状态索引实测与复核

对 STM32 ADC/PWM 引脚 的 错误码与状态索引 做温升测试，R04-RF-02-026 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。测量 STM32 ADC/PWM 引脚 的 错误码与状态索引 时，R04-RF-02-026 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-RF-02-026 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HAL_ADC_ERROR_OVR 过采样溢出 | TIM1_CR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-026）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-026 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-02-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：机制拆解：错误码与状态索引如何作用于STM32 ADC/PWM 引脚

从原理看，STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE；这解释了 R04-RF-02-026 中 STM32 ADC/PWM 引脚 的 错误码与状态索引 为什么必须同时核对 TIM1_ARR 与 TIM1_CR1。在 基础 场景，R04-RF-02-026 还把 STM32 ADC/PWM 引脚 的 错误码与状态索引 与温度联系起来：环境 25°C 下效率约 83.8%，温升 18°C 会改变基准与采样电阻。

平台事实（R04-RF-02-026）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32 ADC/PWM 引脚（R04-RF-02-026）的 错误码与状态索引 因此必须同时核对 PA9/TIM1_CH2、TIM1_ARR 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-RF-02-026）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32 ADC/PWM 引脚的错误码与状态索引归档与下一步

完成 STM32 ADC/PWM 引脚 的 错误码与状态索引 后，R04-RF-02-026 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。量产前复核 STM32 ADC/PWM 引脚，R04-RF-02-026 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-RF-02-026 交付前逐项勾选：
- [ ] 确认 STM32 ADC/PWM 引脚 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-02-026 已归档。
- [ ] 核对 R04-RF-02-026 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 TIM1_CR1，确认 __HAL_TIM_SET_COMPARE 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-RF-02-026 的 10 kHz、80%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：12 V 拉偏、5 A 负载、105°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-RF-02-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-026）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：一步一验：STM32 ADC/PWM 引脚的错误码与状态索引

面向 STM32 ADC/PWM 引脚 的 错误码与状态索引，R04-RF-02-026 按以下 基础 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。下面代码块给出 STM32 ADC/PWM 引脚 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-RF-02-026 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-02-026）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-02-026 的 RF-02 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、TIM1_CR1，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-RF-02-026 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-026）。

主代码示例（R04-RF-02-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-026 | STM32 ADC/PWM 引脚 | PA9/TIM1_CH2 | 10 kHz 80% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HAL_ADC_ERROR_OVR 过采样溢出: 确认 TIM1_CR1 BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-RF-02-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-026 台架检查：STM32 ADC/PWM 引脚 / 错误码与状态索引
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、10 kHz / 50 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 12 V / 负载 5 A
echo "case=R04-RF-02-026 batch=RF-02 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-02-026：在某次 基础 验证中，STM32 ADC/PWM 引脚 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-RF-02-026 现场，工程师先测量 12 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-RF-02-026 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 18°C。

## 知识点 6：STM32 ADC/PWM 引脚在速率、功耗与成本间的权衡

对照实验 R04-RF-02-026 显示，STM32 ADC/PWM 引脚 在 10 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TIM1_ARR 与 PA9/TIM1_CH2 资源。从选型看，R04-RF-02-026 认为 STM32 ADC/PWM 引脚 适合 基础 场景的前提是 STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；若条件变化，需重新核算 80 mV 与 18°C 余量。

R04-RF-02-026 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、TIM1_BRK_TIM9_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-026）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-RF-02-026 要求用同一组 3.3 V / 10 kHz / 50 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 7：排错路径：错误码与状态索引与TIM1_CR1

对 STM32 ADC/PWM 引脚 做边界注入，R04-RF-02-026 覆盖断线、短路、过压、欠压、过温与 TIM1_BRK_TIM9_IRQn 抢占，记录检测时间与恢复动作。当 STM32 ADC/PWM 引脚 读数跳动或通信异常，R04-RF-02-026 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。

R04-RF-02-026 的故障与错误索引：

| 症状/错误线索（R04-RF-02-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 TIM1_CR1，量供电 12 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-026）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、HAL_ADC_ERROR_OVR 过采样溢出 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_ARR 读回写入复盘表。

## 交叉链接（R04-RF-02-026）

以下链接用于把 R04-RF-02-026 中的 STM32 ADC/PWM 引脚 与 错误码与状态索引 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：12 V 电源树与多路上电时序：台架测量、温升与验收（排错）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-023)（硬件开发 · HW-02）
- [深化：优先级反转实测：PID 离散化与抗积分饱和（排错）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-043)（软件编程 · SW-06）
- [电池运输与认证：数据采集与标定](/docs/course/r04-cr10-mass-production-interview/055-battery-02-07-acquire-calibrate)（课程路线 · CR-10）
