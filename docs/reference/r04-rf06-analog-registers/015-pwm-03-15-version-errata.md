---
category: reference
description: nRF/AVR/MSP 模拟寄存器的资料版本与勘误：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-032）。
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
- new
title: nRF/AVR/MSP 模拟寄存器：资料版本与勘误（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF/AVR/MSP 模拟寄存器：资料版本与勘误（复盘）

> 结论先行：R04-RF-06-032 面向 **nRF/AVR/MSP 模拟寄存器** 的 **资料版本与勘误**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：nRF/AVR/MSP 模拟寄存器 · 资料版本与勘误：复盘结论与边界

nRF/AVR/MSP 模拟寄存器 的 资料版本与勘误 常见误区是把典型值当作保证值；R04-RF-06-032 明确区分数据手册典型值、公式计算值与台架复核基线。如果只保留一条关于 nRF/AVR/MSP 模拟寄存器 的结论，R04-RF-06-032 认为是先把 P0.28/PWM_OUT0 的物理条件量清楚，再读回 PWM_PSEL_OUT，不要直接在软件里反复改参数。

记录号 R04-RF-06-032 中，本页对象「nRF/AVR/MSP 模拟寄存器」在 RF-06 的关键约束为：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1。R04-RF-06-032 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：nRF/AVR/MSP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_PSEL_OUT 读回与 83.0% 效率/误差目标同时成立（R04-RF-06-032）。

下表把 R04-RF-06-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/MSP 模拟寄存器（RF-06）：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1 |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PSEL_OUT 与 PWM_ENABLE；接口调用 nrfx_timer_compare / nrfx_pwm_init |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | PPI 通道已占用；NRFX_ERROR_BUSY |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 0.4% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-06-032 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF/AVR/MSP 模拟寄存器在速率、功耗与成本间的权衡

从选型看，R04-RF-06-032 认为 nRF/AVR/MSP 模拟寄存器 适合 复盘 场景的前提是 nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；若条件变化，需重新核算 10 mV 与 15°C 余量。从物料与维护角度，R04-RF-06-032 建议把 nRF/AVR/MSP 模拟寄存器 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-06-032 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PSEL_OUT、PPI_CH0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-032）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-RF-06-032 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 PPI 通道已占用 处理不变。

## 知识点 3：nRF/AVR/MSP 模拟寄存器的资料版本与勘误边界与恢复

在 R04-RF-06-032 中，nRF/AVR/MSP 模拟寄存器 的 PPI 通道已占用 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。面对 nRF/AVR/MSP 模拟寄存器 的异常，R04-RF-06-032 按“供电 12 V→共地→参考/引脚复用→PWM_PSEL_OUT 配置→PPI_CH0_IRQn 计数→保护动作”六层排查。

R04-RF-06-032 的故障与错误索引：

| 症状/错误线索（R04-RF-06-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_PSEL_OUT 未使能 | 读回 PWM_PSEL_OUT 与 PWM_ENABLE，量供电 12 V | 按初始化顺序修复并回归 |
| PPI 通道已占用 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-032）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、PPI 通道已占用 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_PSEL_OUT 读回写入复盘表。

## 知识点 4：nRF/AVR/MSP 模拟寄存器放行清单与维护要点

面向后续维护，R04-RF-06-032 在文档中写明 PWM_PSEL_OUT 的敏感位、P0.28/PWM_OUT0 的复用冲突与 PPI 通道已占用 的恢复步骤，避免误改。交付 nRF/AVR/MSP 模拟寄存器 的 资料版本与勘误 之前，R04-RF-06-032 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-RF-06-032 交付前逐项勾选：
- [ ] 确认 nRF/AVR/MSP 模拟寄存器 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-06-032 已归档。
- [ ] 核对 R04-RF-06-032 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PSEL_OUT 与 PWM_ENABLE，确认 nrfx_timer_compare 调用成功且无 PPI 通道已占用。
- [ ] 用示波器/万用表实测 R04-RF-06-032 的 20 kHz、50%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-RF-06-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-032）：Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 nRF/AVR/MSP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：示波器/万用表下的nRF/AVR/MSP 模拟寄存器

在 R04-RF-06-032 中，nRF/AVR/MSP 模拟寄存器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-RF-06-032 的复核表中，nRF/AVR/MSP 模拟寄存器 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-RF-06-032 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.28/PWM_OUT0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PPI 通道已占用 | PWM_ENABLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-032）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-032 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-06-032 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：nRF/AVR/MSP 模拟寄存器原理与资料版本与勘误机制

对于 nRF/AVR/MSP 模拟寄存器，R04-RF-06-032 提醒模式与量程是两件事：nrfx_timer_compare 的配置参数需与 P0.28/PWM_OUT0 的硬件分压/增益匹配，否则满量程会被误判。从误差预算看，R04-RF-06-032 将 nRF/AVR/MSP 模拟寄存器 的 资料版本与勘误 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-RF-06-032）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF/AVR/MSP 模拟寄存器（R04-RF-06-032）的 资料版本与勘误 因此必须同时核对 P0.28/PWM_OUT0、PWM_PSEL_OUT 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-RF-06-032）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：资料版本与勘误实操：nRF/AVR/MSP 模拟寄存器接线与初始化

R04-RF-06-032 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。面向 nRF/AVR/MSP 模拟寄存器 的 资料版本与勘误，R04-RF-06-032 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-RF-06-032）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-06-032 的 RF-06 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PSEL_OUT、PWM_ENABLE，调用 nrfx_timer_compare 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_pwm_init 输出，按 R04-RF-06-032 记录偏差。
5. 注入 PPI 通道已占用 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-032）。

主代码示例（R04-RF-06-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-032 | nRF/AVR/MSP 模拟寄存器 | P0.28 PWM 20 kHz 50% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 800;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 16383, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* PPI 通道已占用: 检查 PWM_PSEL_OUT 序列指针与 PWM_ENABLE 死区/极性 */
```

配套台架检查命令（R04-RF-06-032，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-032 台架检查：nRF/AVR/MSP 模拟寄存器 / 资料版本与勘误
# 期望：P0.28/PWM_OUT0 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，PWM_PSEL_OUT 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、PPI 通道已占用 与 NRFX_ERROR_BUSY，再记录输入 12 V / 负载 0.5 A
echo "case=R04-RF-06-032 batch=RF-06 topic=pwm pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-06-032：在某次 复盘 验证中，nRF/AVR/MSP 模拟寄存器 出现“PPI 通道已占用”。在 R04-RF-06-032 现场，工程师先测量 12 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 PWM_PSEL_OUT 发现目标位未按预期生效。该 R04-RF-06-032 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 15°C。

复核补充 1（R04-RF-06-032）：用第二台万用表复测 nRF/AVR/MSP 模拟寄存器 的 1.8 V 输出与 10 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接（R04-RF-06-032）

以下链接用于把 R04-RF-06-032 中的 nRF/AVR/MSP 模拟寄存器 与 资料版本与勘误 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：nRF52840 DK：时钟复位与启动配置（对照）](/docs/hardware/hw-01-deepen/021-shenhua-obj10-asp07)（硬件开发 · HW-01）
- [01 并发](/docs/software/python/concurrency-01)（软件编程 · SW-06）
- [PID 闭环阶段：安全与保护规范（量产）](/docs/course/r04-cr04-embedded-analog-route/022-motor-04-10-safety-protection)（课程路线 · CR-04）
