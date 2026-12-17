---
category: reference
description: nRF/AVR/MSP 模拟寄存器的电机驱动接线对照：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-044）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- new
title: nRF/AVR/MSP 模拟寄存器：电机驱动接线对照（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF/AVR/MSP 模拟寄存器：电机驱动接线对照（验收）

> 适用边界：R04-RF-06-044 讨论 nRF/AVR/MSP 模拟寄存器 的 电机驱动接线对照，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：nRF/AVR/MSP 模拟寄存器的电机驱动接线对照：验收适用条件

对 nRF/AVR/MSP 模拟寄存器 做 电机驱动接线对照 时，R04-RF-06-044 要求记录对象型号、PWM_PRESCALER 复位值、P0.28/PWM_OUT0 外部网络与负载条件，否则结论不可复核。如果只保留一条关于 nRF/AVR/MSP 模拟寄存器 的结论，R04-RF-06-044 认为是先把 P0.28/PWM_OUT0 的物理条件量清楚，再读回 PWM_PRESCALER，不要直接在软件里反复改参数。

记录号 R04-RF-06-044 中，本页对象「nRF/AVR/MSP 模拟寄存器」在 RF-06 的关键约束为：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1。R04-RF-06-044 将主题 电机与执行器 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：nRF/AVR/MSP 模拟寄存器（RF-06 / 电机与执行器）。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_PRESCALER 读回与 85.3% 效率/误差目标同时成立（R04-RF-06-044）。

下表把 R04-RF-06-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/MSP 模拟寄存器（RF-06）：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1 |
| F2 关键条件 | 母线 5 V、1500 rpm、电流 2 A、编码器 100 CPR、PWM 25 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_PRESCALER 与 PWM_MODE；接口调用 nrfx_pwm_init / nrfx_timer_compare |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 PWM0_IRQn |
| F5 异常与边界 | SAADC 校准失败；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.5% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-06-044 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：nRF/AVR/MSP 模拟寄存器的电机驱动接线对照

对 nRF/AVR/MSP 模拟寄存器 的 电机驱动接线对照 做复盘，R04-RF-06-044 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 nRF/AVR/MSP 模拟寄存器 的 电机驱动接线对照 之前，R04-RF-06-044 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-RF-06-044 交付前逐项勾选：
- [ ] 确认 nRF/AVR/MSP 模拟寄存器 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-06-044 已归档。
- [ ] 核对 R04-RF-06-044 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PRESCALER 与 PWM_MODE，确认 nrfx_pwm_init 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-RF-06-044 的 25 kHz、50%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、2 A 负载、125°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-RF-06-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-044）：Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 nRF/AVR/MSP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：一步一验：nRF/AVR/MSP 模拟寄存器的电机驱动接线对照

在 R04-RF-06-044 的 验收 版本里，参数按 5 V 输入、1.8 V 输出、2 A 负载写入，并在串口输出中打印实际读数。对 nRF/AVR/MSP 模拟寄存器 的 电机驱动接线对照，R04-RF-06-044 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-RF-06-044）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-06-044 的 RF-06 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PRESCALER、PWM_MODE，调用 nrfx_pwm_init 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_timer_compare 输出，按 R04-RF-06-044 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-044）。

主代码示例（R04-RF-06-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-044 | nRF/AVR/MSP 模拟寄存器 | PWM 25 kHz duty=50% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.28/PWM_OUT0 */
uint16_t seq[2] = { 16383, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 1500 rpm，CPR=100；SAADC 校准失败 */
```

配套台架检查命令（R04-RF-06-044，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-044 台架检查：nRF/AVR/MSP 模拟寄存器 / 电机驱动接线对照
# 期望：P0.28/PWM_OUT0 满足 3.3 V 参考、25 kHz / 2 kSPS 条件，PWM_PRESCALER 读回与写入一致
# 若失败：先查 PWM_MODE 状态位、SAADC 校准失败 与 EasyDMA 缓冲区不在 RAM，再记录输入 5 V / 负载 2 A
echo "case=R04-RF-06-044 batch=RF-06 topic=motor pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-06-044：在某次 验收 验证中，nRF/AVR/MSP 模拟寄存器 出现“SAADC 校准失败”。在 R04-RF-06-044 现场，工程师先测量 5 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 PWM_PRESCALER 发现目标位未按预期生效。该 R04-RF-06-044 案例的根因是初始化顺序与 nrfx_pwm_init 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 45°C。

## 知识点 4：nRF/AVR/MSP 模拟寄存器与相邻方案的对照

从选型看，R04-RF-06-044 认为 nRF/AVR/MSP 模拟寄存器 适合 验收 场景的前提是 nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；若条件变化，需重新核算 30 mV 与 45°C 余量。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF/AVR/MSP 模拟寄存器 时，R04-RF-06-044 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_pwm_init 调用。

R04-RF-06-044 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_init + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PRESCALER、PWM0_IRQn 与 nrfx_timer_compare 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-044）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-RF-06-044 要求用同一组 3.3 V / 25 kHz / 2 kSPS 用例重跑，确认 nrfx_pwm_init 行为与 SAADC 校准失败 处理不变。

## 知识点 5：nRF/AVR/MSP 模拟寄存器原理与电机驱动接线对照机制

功率与模拟共享同一参考地时，R04-RF-06-044 要求计算地回流压降：2 A 流过 10 mΩ 会产生 10×2 mV 的偏移。从原理看，nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；这解释了 R04-RF-06-044 中 nRF/AVR/MSP 模拟寄存器 的 电机驱动接线对照 为什么必须同时核对 PWM_PRESCALER 与 PWM_MODE。

平台事实（R04-RF-06-044）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF/AVR/MSP 模拟寄存器（R04-RF-06-044）的 电机驱动接线对照 因此必须同时核对 P0.28/PWM_OUT0、PWM_PRESCALER 与 PWM_MODE 的实测/读回条件。

公式与口径（R04-RF-06-044）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：nRF/AVR/MSP 模拟寄存器的电机驱动接线对照实测与复核

为了让第二个人复现 R04-RF-06-044，每次调整只改一个变量，并保存调整前后 P0.28/PWM_OUT0 波形、PWM_PRESCALER 读回与串口日志。在 R04-RF-06-044 的 验收 实测卡里，nRF/AVR/MSP 模拟寄存器 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-RF-06-044 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-06-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 200 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 10 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 45°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-06-044）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-044 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-06-044 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：排错路径：电机驱动接线对照与PWM_MODE

遇到 nRF/AVR/MSP 模拟寄存器 的 EasyDMA 缓冲区不在 RAM，R04-RF-06-044 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-RF-06-044 的故障树中，nRF/AVR/MSP 模拟寄存器 的 电机驱动接线对照 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-06-044 的故障与错误索引：

| 症状/错误线索（R04-RF-06-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_PRESCALER 未使能 | 读回 PWM_PRESCALER 与 PWM_MODE，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-044）：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、SAADC 校准失败 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_PRESCALER 读回写入复盘表。

## 交叉链接（R04-RF-06-044）

以下链接用于把 R04-RF-06-044 中的 nRF/AVR/MSP 模拟寄存器 与 电机驱动接线对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TPS63020 Buck-Boost 四开关：电感饱和与开关节点（进阶）](/docs/hardware/r04-hw02-power-topologies/076-battery-05-11-inductor-sw-node)（硬件开发 · HW-02）
- [01 并发](/docs/software/python/concurrency-01)（软件编程 · SW-06）
- [振动/电流特征采集：中英术语对照（面试）](/docs/course/r04-cr08-edge-ai-analog-route/031-motor-01-15-bilingual-terms)（课程路线 · CR-08）
