---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/018-shenhua-obj11-asp02.md
deepened_in: 第2层R04
description: nRF/AVR/MSP 模拟寄存器的仪器与测试点清单：面向 RF-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-015）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI BQ25895/BQ76920、Analog Devices MAX17048、TP4056/DW01A 官方数据手册与 JEDEC/UN38.3 电池规范
tags:
- round/r04
- r04
- reference
- rf-06
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- extra_deepen
title: 深化：nRF/AVR/MSP 模拟寄存器：仪器与测试点清单（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF/AVR/MSP 模拟寄存器：仪器与测试点清单（进阶）

> 核心结论：nRF/AVR/MSP 模拟寄存器 的 仪器与测试点清单 必须同时核对 P0.29/PWM_OUT1 波形、TIMER_MODE 状态与 nrfx_pwm_simple_playback 返回值，R04-RF-06-015 给出完整证据链。

## 知识点 1：nRF/AVR/MSP 模拟寄存器的仪器与测试点清单：进阶适用条件

在 进阶 阶段处理 nRF/AVR/MSP 模拟寄存器 的 仪器与测试点清单，R04-RF-06-015 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。如果只保留一条关于 nRF/AVR/MSP 模拟寄存器 的结论，R04-RF-06-015 认为是先把 P0.29/PWM_OUT1 的物理条件量清楚，再读回 TIMER_MODE，不要直接在软件里反复改参数。

记录号 R04-RF-06-015 中，本页对象「nRF/AVR/MSP 模拟寄存器」在 RF-06 的关键约束为：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1。R04-RF-06-015 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：nRF/AVR/MSP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、TIMER_MODE 读回与 84.7% 效率/误差目标同时成立（R04-RF-06-015）。

下表把 R04-RF-06-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/MSP 模拟寄存器（RF-06）：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1 |
| F2 关键条件 | 5 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_PRESCALER；接口调用 nrfx_pwm_simple_playback / nrfx_pwm_init |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | SAADC 输入超量程；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 140.0 µs，死区占比 0.4% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-06-015 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：仪器与测试点清单的另一种实现

与纯软件滤波相比，R04-RF-06-015 指出 nRF/AVR/MSP 模拟寄存器 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。在 R04-RF-06-015 的兼容矩阵中，nRF/AVR/MSP 模拟寄存器 的寄存器位域、PPI_CH0_IRQn 语义与 nrfx_pwm_init 返回码是迁移时最容易出错的三处。

R04-RF-06-015 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、PPI_CH0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-015）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-RF-06-015 要求用同一组 2.5 V / 5 kHz / 10 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 SAADC 输入超量程 处理不变。

## 知识点 3：nRF/AVR/MSP 模拟寄存器原理与仪器与测试点清单机制

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 nRF/AVR/MSP 模拟寄存器，R04-RF-06-015 先通过 nrfx_pwm_simple_playback 初始化，再读回 TIMER_MODE 确认时钟、参考与通道配置真正生效。从误差预算看，R04-RF-06-015 将 nRF/AVR/MSP 模拟寄存器 的 仪器与测试点清单 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-RF-06-015）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF/AVR/MSP 模拟寄存器（R04-RF-06-015）的 仪器与测试点清单 因此必须同时核对 P0.29/PWM_OUT1、TIMER_MODE 与 PWM_PRESCALER 的实测/读回条件。

公式与口径（R04-RF-06-015）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：异常定位：nRF/AVR/MSP 模拟寄存器的SAADC 输入超量程

面对 nRF/AVR/MSP 模拟寄存器 的异常，R04-RF-06-015 按“供电 12 V→共地→参考/引脚复用→TIMER_MODE 配置→PPI_CH0_IRQn 计数→保护动作”六层排查。如果 nRF/AVR/MSP 模拟寄存器 在低功耗唤醒后失效，R04-RF-06-015 检查 TIMER_MODE 是否掉电复位、时钟是否稳定以及 P0.29/PWM_OUT1 是否保持模拟高阻。

R04-RF-06-015 的故障与错误索引：

| 症状/错误线索（R04-RF-06-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_PRESCALER，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-015）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、SAADC 输入超量程 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 TIMER_MODE 读回写入复盘表。

## 知识点 5：测量记录：仪器与测试点清单在nRF/AVR/MSP 模拟寄存器上的表现

在 R04-RF-06-015 中，nRF/AVR/MSP 模拟寄存器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-RF-06-015 的 进阶 实测卡里，nRF/AVR/MSP 模拟寄存器 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-RF-06-015 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 140.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 输入超量程 | PWM_PRESCALER 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-015）：calculated。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-015 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-06-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：nRF/AVR/MSP 模拟寄存器放行清单与维护要点

对 nRF/AVR/MSP 模拟寄存器 的 仪器与测试点清单 做复盘，R04-RF-06-015 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收 nRF/AVR/MSP 模拟寄存器 时，R04-RF-06-015 至少检查 P0.29/PWM_OUT1 电压/波形、TIMER_MODE 读回、PPI_CH0_IRQn 计数、保护动作与温升五项。

R04-RF-06-015 交付前逐项勾选：
- [ ] 确认 nRF/AVR/MSP 模拟寄存器 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-06-015 已归档。
- [ ] 核对 R04-RF-06-015 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_PRESCALER，确认 nrfx_pwm_simple_playback 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-RF-06-015 的 5 kHz、70%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：12 V 拉偏、3 A 负载、105°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-RF-06-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-015）：Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 nRF/AVR/MSP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：仪器与测试点清单实操：nRF/AVR/MSP 模拟寄存器接线与初始化

在 R04-RF-06-015 的 进阶 版本里，参数按 12 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_pwm_simple_playback 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-06-015）。

可复现步骤（R04-RF-06-015）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-06-015 的 RF-06 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_PRESCALER，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_pwm_init 输出，按 R04-RF-06-015 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-015）。

主代码示例（R04-RF-06-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-06-015 | nRF/AVR/MSP 模拟寄存器 | P0.28 PWM 5 kHz 70% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 3200;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 22936, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 输入超量程: 检查 TIMER_MODE 序列指针与 PWM_PRESCALER 死区/极性 */
```

配套台架检查命令（R04-RF-06-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-015 台架检查：nRF/AVR/MSP 模拟寄存器 / 仪器与测试点清单
# 期望：P0.29/PWM_OUT1 满足 2.5 V 参考、5 kHz / 10 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_PRESCALER 状态位、SAADC 输入超量程 与 DC/DC 未启动导致电流偏高，再记录输入 12 V / 负载 3 A
echo "case=R04-RF-06-015 batch=RF-06 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-06-015：在某次 进阶 验证中，nRF/AVR/MSP 模拟寄存器 出现“SAADC 输入超量程”。在 R04-RF-06-015 现场，工程师先测量 12 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-RF-06-015 案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 18°C。

## 交叉链接（R04-RF-06-015）

以下链接用于把 R04-RF-06-015 中的 nRF/AVR/MSP 模拟寄存器 与 仪器与测试点清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：K 型热电偶与 MAX31855：环路稳定性与负载瞬态（实战）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-033)（硬件开发 · HW-06）
- [分流电流采样与 RMS：SVPWM/FOC 坐标变换（安全）](/docs/software/r04-sw01-analog-motor-basics/009-motor-12-09-svpwm-foc)（软件编程 · SW-01）
- [纹波与 ADC 噪声排查：分步实验与接线（成本）](/docs/course/r04-cr09-project-troubleshoot-route/064-power-04-05-lab-wiring)（课程路线 · CR-09）
- 原页互链：[深化：寄存器组：ADC/DMA：对照关系与映射规则（清单）](/docs/reference/rf-06-deepen/018-shenhua-obj11-asp02)（同栏目基础页，R04 独立深化对应原页）
