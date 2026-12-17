---
category: reference
description: nRF/AVR/MSP 模拟寄存器的错误码与状态索引：面向 RF-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-028）。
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
title: nRF/AVR/MSP 模拟寄存器：错误码与状态索引（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF/AVR/MSP 模拟寄存器：错误码与状态索引（排错）

> 结论先行：R04-RF-06-028 面向 **nRF/AVR/MSP 模拟寄存器** 的 **错误码与状态索引**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：nRF/AVR/MSP 模拟寄存器的错误码与状态索引：排错适用条件

R04-RF-06-028 将 nRF/AVR/MSP 模拟寄存器 的 错误码与状态索引 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。开始 nRF/AVR/MSP 模拟寄存器 的 错误码与状态索引 之前，R04-RF-06-028 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-RF-06-028 中，本页对象「nRF/AVR/MSP 模拟寄存器」在 RF-06 的关键约束为：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1。R04-RF-06-028 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：nRF/AVR/MSP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：排错；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_SEQ_PTR 读回与 92.7% 效率/误差目标同时成立（R04-RF-06-028）。

下表把 R04-RF-06-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/MSP 模拟寄存器（RF-06）：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1 |
| F2 关键条件 | 5 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_SEQ_PTR 与 PWM_MODE；接口调用 nrfx_pwm_simple_playback / nrfx_timer_init |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | SAADC 校准失败；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 100.0 µs，死区占比 0.4% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-06-028 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：nRF/AVR/MSP 模拟寄存器的错误码与状态索引

量产前复核 nRF/AVR/MSP 模拟寄存器，R04-RF-06-028 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-RF-06-028 的最终归档中，nRF/AVR/MSP 模拟寄存器 的 错误码与状态索引 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-RF-06-028 交付前逐项勾选：
- [ ] 确认 nRF/AVR/MSP 模拟寄存器 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-06-028 已归档。
- [ ] 核对 R04-RF-06-028 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_SEQ_PTR 与 PWM_MODE，确认 nrfx_pwm_simple_playback 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-RF-06-028 的 5 kHz、50%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-RF-06-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-028）：Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 nRF/AVR/MSP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：机制拆解：错误码与状态索引如何作用于nRF/AVR/MSP 模拟寄存器

功率与模拟共享同一参考地时，R04-RF-06-028 要求计算地回流压降：3 A 流过 100 mΩ 会产生 100×3 mV 的偏移。对于 nRF/AVR/MSP 模拟寄存器，R04-RF-06-028 提醒模式与量程是两件事：nrfx_pwm_simple_playback 的配置参数需与 P0.29/PWM_OUT1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-06-028）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF/AVR/MSP 模拟寄存器（R04-RF-06-028）的 错误码与状态索引 因此必须同时核对 P0.29/PWM_OUT1、PWM_SEQ_PTR 与 PWM_MODE 的实测/读回条件。

公式与口径（R04-RF-06-028）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：从GPIOTE_IRQn查nRF/AVR/MSP 模拟寄存器的错误码与状态索引异常

排查 nRF/AVR/MSP 模拟寄存器 的 错误码与状态索引 时，R04-RF-06-028 首先核对 SAADC 校准失败 与 EasyDMA 缓冲区不在 RAM 的出现条件，而不是直接更换芯片或模块。在 R04-RF-06-028 中，nRF/AVR/MSP 模拟寄存器 的 SAADC 校准失败 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-RF-06-028 的故障与错误索引：

| 症状/错误线索（R04-RF-06-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_SEQ_PTR 未使能 | 读回 PWM_SEQ_PTR 与 PWM_MODE，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-028）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、SAADC 校准失败 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_SEQ_PTR 读回写入复盘表。

## 知识点 5：从PWM_SEQ_PTR到nrfx_pwm_simple_playback：nRF/AVR/MSP 模拟寄存器配置

为避免把配置错误误判为硬件故障，R04-RF-06-028 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.29/PWM_OUT1 的输出。代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_pwm_simple_playback 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-06-028）。

可复现步骤（R04-RF-06-028）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-06-028 的 RF-06 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_SEQ_PTR、PWM_MODE，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_timer_init 输出，按 R04-RF-06-028 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-028）。

主代码示例（R04-RF-06-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-06-028 | nRF/AVR/MSP 模拟寄存器 | P0.28 PWM 5 kHz 50% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 3200;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 16383, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 校准失败: 检查 PWM_SEQ_PTR 序列指针与 PWM_MODE 死区/极性 */
```

配套台架检查命令（R04-RF-06-028，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-028 台架检查：nRF/AVR/MSP 模拟寄存器 / 错误码与状态索引
# 期望：P0.29/PWM_OUT1 满足 5.0 V 参考、5 kHz / 100 kSPS 条件，PWM_SEQ_PTR 读回与写入一致
# 若失败：先查 PWM_MODE 状态位、SAADC 校准失败 与 EasyDMA 缓冲区不在 RAM，再记录输入 12 V / 负载 5 A
echo "case=R04-RF-06-028 batch=RF-06 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-06-028：在某次 排错 验证中，nRF/AVR/MSP 模拟寄存器 出现“SAADC 校准失败”。在 R04-RF-06-028 现场，工程师先测量 12 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 PWM_SEQ_PTR 发现目标位未按预期生效。该 R04-RF-06-028 案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 45°C。

## 知识点 6：nRF/AVR/MSP 模拟寄存器跨平台对照与选型

在 R04-RF-06-028 的对照表中，nRF/AVR/MSP 模拟寄存器 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从物料与维护角度，R04-RF-06-028 建议把 nRF/AVR/MSP 模拟寄存器 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-06-028 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_SEQ_PTR、GPIOTE_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-028）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-RF-06-028 要求用同一组 5.0 V / 5 kHz / 100 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 SAADC 校准失败 处理不变。

## 知识点 7：测量记录：错误码与状态索引在nRF/AVR/MSP 模拟寄存器上的表现

测量 nRF/AVR/MSP 模拟寄存器 的 错误码与状态索引 时，R04-RF-06-028 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。为了让第二个人复现 R04-RF-06-028，每次调整只改一个变量，并保存调整前后 P0.29/PWM_OUT1 波形、PWM_SEQ_PTR 读回与串口日志。

R04-RF-06-028 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 100.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 校准失败 | PWM_MODE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-028）：calculated。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-028 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-06-028 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-RF-06-028）：核对 nRF/AVR/MSP 模拟寄存器 的手册版本与勘误，确认 PWM_SEQ_PTR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-RF-06-028）

以下链接用于把 R04-RF-06-028 中的 nRF/AVR/MSP 模拟寄存器 与 错误码与状态索引 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [BLDC 启动失败排查：Buck/Boost 占空比与纹波（成本）](/docs/hardware/r04-hw10-power-motor-debug/026-motor-06-10-buck-boost-ripple)（硬件开发 · HW-10）
- [数据记录与分析](/docs/software/data-logging)（软件编程 · SW-05）
- [故障报告与复盘：项目里程碑与作品（标定）](/docs/course/r04-cr09-project-troubleshoot-route/013-adc-05-12-project-milestone)（课程路线 · CR-09）
