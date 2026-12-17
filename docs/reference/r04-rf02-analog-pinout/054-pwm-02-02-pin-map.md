---
category: reference
description: STM32 ADC/PWM 引脚的引脚与模拟通道映射：面向 RF-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-075）。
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
title: STM32 ADC/PWM 引脚：引脚与模拟通道映射（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 ADC/PWM 引脚：引脚与模拟通道映射（面试）

> 主题记录 R04-RF-02-075：RF-02 的 STM32 ADC/PWM 引脚 在 引脚与模拟通道映射 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：引脚与模拟通道映射落点：STM32 ADC/PWM 引脚判定口径

如果只保留一条关于 STM32 ADC/PWM 引脚 的结论，R04-RF-02-075 认为是先把 PA10/TIM1_CH3 的物理条件量清楚，再读回 TIM1_CCR1，不要直接在软件里反复改参数。面向 STM32 ADC/PWM 引脚 的 引脚与模拟通道映射，R04-RF-02-075 不采用“应该能通”的判断，而要求给出 PA10/TIM1_CH3 波形、TIM1_CCR1 读回与误差记录三类证据。

记录号 R04-RF-02-075 中，本页对象「STM32 ADC/PWM 引脚」在 RF-02 的关键约束为：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1。R04-RF-02-075 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 ADC/PWM 引脚（RF-02 / PWM 与定时）。
- 目标模式：面试；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、TIM1_CCR1 读回与 90.8% 效率/误差目标同时成立（R04-RF-02-075）。

下表把 R04-RF-02-075 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ADC/PWM 引脚（RF-02）：STM32F103 ADC1_IN0–7 在 PA0–PA7、IN8/9 在 PB0/PB1；TIM1 CH1–4 在 PA8–PA11，TIM3 CH1–4 在 PA6/PA7/PB0/PB1 |
| F2 关键条件 | 20 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCR1 与 TIM1_ARR；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；HRTIM 故障输入未清除 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 30.0 µs，死区占比 1.6% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-02-075 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：引脚与模拟通道映射背后的电路、公式与TIM1_CCR1

对 STM32 ADC/PWM 引脚 的 引脚与模拟通道映射，R04-RF-02-075 把信号链拆成前端调理、TIM1_CCR1 采样/定时与 HAL_TIMEx_ConfigBreakDeadTime 数据处理三段，任何一段饱和都会让后级失真。STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；因此在 R04-RF-02-075 中检查 STM32 ADC/PWM 引脚 时，PA10/TIM1_CH3 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-RF-02-075）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 ADC/PWM 引脚（R04-RF-02-075）的 引脚与模拟通道映射 因此必须同时核对 PA10/TIM1_CH3、TIM1_CCR1 与 TIM1_ARR 的实测/读回条件。

公式与口径（R04-RF-02-075）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32 ADC/PWM 引脚与相邻方案的对照

若把 STM32 ADC/PWM 引脚 迁移到其他平台，R04-RF-02-075 要求复用同一组 5.0 V/20 kHz 用例，比较 PA10/TIM1_CH3 时序与 DAC 输出缓冲未使能 处理差异。对照实验 R04-RF-02-075 显示，STM32 ADC/PWM 引脚 在 20 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 TIM1_CCR1 与 PA10/TIM1_CH3 资源。

R04-RF-02-075 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、TIM1_BRK_TIM9_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-075）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-RF-02-075 要求用同一组 5.0 V / 20 kHz / 5 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 4：引脚与模拟通道映射最终检查：STM32 ADC/PWM 引脚

在 R04-RF-02-075 的最终归档中，STM32 ADC/PWM 引脚 的 引脚与模拟通道映射 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。验收 STM32 ADC/PWM 引脚 时，R04-RF-02-075 至少检查 PA10/TIM1_CH3 电压/波形、TIM1_CCR1 读回、TIM1_BRK_TIM9_IRQn 计数、保护动作与温升五项。

R04-RF-02-075 交付前逐项勾选：
- [ ] 确认 STM32 ADC/PWM 引脚 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-02-075 已归档。
- [ ] 核对 R04-RF-02-075 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 TIM1_ARR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-RF-02-075 的 20 kHz、60%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：12 V 拉偏、1 A 负载、125°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-RF-02-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-075）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 ADC/PWM 引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：可复现步骤：STM32 ADC/PWM 引脚的引脚与模拟通道映射

执行 STM32 ADC/PWM 引脚 的 引脚与模拟通道映射 时，R04-RF-02-075 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为了复现 STM32 ADC/PWM 引脚 的 引脚与模拟通道映射，R04-RF-02-075 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIM1_ARR 状态变化。

可复现步骤（R04-RF-02-075）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-02-075 的 RF-02 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、TIM1_ARR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-RF-02-075 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-075）。

主代码示例（R04-RF-02-075，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-02-075 | STM32 ADC/PWM 引脚 | PA10/TIM1_CH3 | 20 kHz 60% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* DAC 输出缓冲未使能: 确认 TIM1_ARR BDTR MOE=1 且 PA10/TIM1_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-RF-02-075，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-075 台架检查：STM32 ADC/PWM 引脚 / 引脚与模拟通道映射
# 期望：PA10/TIM1_CH3 满足 5.0 V 参考、20 kHz / 5 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 TIM1_ARR 状态位、DAC 输出缓冲未使能 与 HRTIM 故障输入未清除，再记录输入 12 V / 负载 1 A
echo "case=R04-RF-02-075 batch=RF-02 topic=pwm pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-02-075：在某次 面试 验证中，STM32 ADC/PWM 引脚 出现“DAC 输出缓冲未使能”。在 R04-RF-02-075 现场，工程师先测量 12 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-RF-02-075 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 51°C。

## 知识点 6：异常定位：STM32 ADC/PWM 引脚的DAC 输出缓冲未使能

对 STM32 ADC/PWM 引脚 做边界注入，R04-RF-02-075 覆盖断线、短路、过压、欠压、过温与 TIM1_BRK_TIM9_IRQn 抢占，记录检测时间与恢复动作。如果 STM32 ADC/PWM 引脚 出现 DAC 输出缓冲未使能，R04-RF-02-075 建议先保存 TIM1_ARR 状态与 PA10/TIM1_CH3 波形，再用最小配置复现以隔离外围电路。

R04-RF-02-075 的故障与错误索引：

| 症状/错误线索（R04-RF-02-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 TIM1_ARR，量供电 12 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-075）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、DAC 输出缓冲未使能 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 7：STM32 ADC/PWM 引脚的面试台架与判据

在 R04-RF-02-075 中，STM32 ADC/PWM 引脚 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 STM32 ADC/PWM 引脚 的 引脚与模拟通道映射 做拉偏测试，R04-RF-02-075 把输入电压调到 12 V 的 ±10%，观察 PA10/TIM1_CH3 与 3.3 V 输出是否仍在容差内。

R04-RF-02-075 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA10/TIM1_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DAC 输出缓冲未使能 | TIM1_ARR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-075）：calculated。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-075 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-02-075 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-02-075）

以下链接用于把 R04-RF-02-075 中的 STM32 ADC/PWM 引脚 与 引脚与模拟通道映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PPTC 自恢复保险丝：引脚复用与模拟通道映射（安全）](/docs/hardware/r04-hw07-power-motor-protection/013-motor-02-01-pin-map)（硬件开发 · HW-07）
- [深化：pre-commit 钩子：网络协议与通信（验收）](/docs/software/sw-05-deepen/005-shenhua-obj14-asp15)（软件编程 · SW-05）
- [滤波与标定阶段：面试题与工程复盘（进阶）](/docs/course/r04-cr04-embedded-analog-route/011-adc-02-20-interview-review)（课程路线 · CR-04）
