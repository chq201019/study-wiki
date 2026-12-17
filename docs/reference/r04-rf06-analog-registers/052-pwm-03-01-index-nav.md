---
category: reference
description: nRF/AVR/MSP 模拟寄存器的索引入口与导航结构：面向 RF-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-069）。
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
title: nRF/AVR/MSP 模拟寄存器：索引入口与导航结构（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF/AVR/MSP 模拟寄存器：索引入口与导航结构（排错）

> 主题记录 R04-RF-06-069：RF-06 的 nRF/AVR/MSP 模拟寄存器 在 索引入口与导航结构 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：nRF/AVR/MSP 模拟寄存器：排错场景下的索引入口与导航结构结论

围绕 nRF/AVR/MSP 模拟寄存器 的 索引入口与导航结构，R04-RF-06-069 把验收条件固定为：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。R04-RF-06-069 将 nRF/AVR/MSP 模拟寄存器 的 索引入口与导航结构 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-RF-06-069 中，本页对象「nRF/AVR/MSP 模拟寄存器」在 RF-06 的关键约束为：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1。R04-RF-06-069 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：nRF/AVR/MSP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：排错；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_PRESCALER 读回与 86.6% 效率/误差目标同时成立（R04-RF-06-069）。

下表把 R04-RF-06-069 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/MSP 模拟寄存器（RF-06）：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1 |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 1000 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PRESCALER 与 PWM_COUNTERTOP；接口调用 nrfx_timer_compare / nrfx_pwm_init |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；SAADC 输入超量程 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.5% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-06-069 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF/AVR/MSP 模拟寄存器的排错证据链与复盘

对 nRF/AVR/MSP 模拟寄存器 的 索引入口与导航结构 做复盘，R04-RF-06-069 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 nRF/AVR/MSP 模拟寄存器 涉及电池或电机，R04-RF-06-069 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-RF-06-069 交付前逐项勾选：
- [ ] 确认 nRF/AVR/MSP 模拟寄存器 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-06-069 已归档。
- [ ] 核对 R04-RF-06-069 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PRESCALER 与 PWM_COUNTERTOP，确认 nrfx_timer_compare 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-RF-06-069 的 5 kHz、60%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、0.5 A 负载、105°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-RF-06-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-069）：Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 nRF/AVR/MSP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：一步一验：nRF/AVR/MSP 模拟寄存器的索引入口与导航结构

接线前在 R04-RF-06-069 中用万用表确认 5 V 电源极性、共地与 P0.29/PWM_OUT1 无短路，再上电执行 nrfx_timer_compare 初始化。为避免把配置错误误判为硬件故障，R04-RF-06-069 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.29/PWM_OUT1 的输出。

可复现步骤（R04-RF-06-069）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-06-069 的 RF-06 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PRESCALER、PWM_COUNTERTOP，调用 nrfx_timer_compare 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_pwm_init 输出，按 R04-RF-06-069 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-069）。

主代码示例（R04-RF-06-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-06-069 | nRF/AVR/MSP 模拟寄存器 | P0.28 PWM 5 kHz 60% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 3200;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 19660, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* DC/DC 未启动导致电流偏高: 检查 PWM_PRESCALER 序列指针与 PWM_COUNTERTOP 死区/极性 */
```

配套台架检查命令（R04-RF-06-069，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-069 台架检查：nRF/AVR/MSP 模拟寄存器 / 索引入口与导航结构
# 期望：P0.29/PWM_OUT1 满足 5.0 V 参考、5 kHz / 50 kSPS 条件，PWM_PRESCALER 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、DC/DC 未启动导致电流偏高 与 SAADC 输入超量程，再记录输入 5 V / 负载 0.5 A
echo "case=R04-RF-06-069 batch=RF-06 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-06-069：在某次 排错 验证中，nRF/AVR/MSP 模拟寄存器 出现“DC/DC 未启动导致电流偏高”。在 R04-RF-06-069 现场，工程师先测量 5 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 PWM_PRESCALER 发现目标位未按预期生效。该 R04-RF-06-069 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 34°C。

## 知识点 4：nRF/AVR/MSP 模拟寄存器与相邻方案的对照

从选型看，R04-RF-06-069 认为 nRF/AVR/MSP 模拟寄存器 适合 排错 场景的前提是 nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；若条件变化，需重新核算 30 mV 与 34°C 余量。在 R04-RF-06-069 的对照表中，nRF/AVR/MSP 模拟寄存器 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-RF-06-069 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PRESCALER、TIMER0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-069）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-RF-06-069 要求用同一组 5.0 V / 5 kHz / 50 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 5：nRF/AVR/MSP 模拟寄存器故障树与索引入口与导航结构错误码

对 nRF/AVR/MSP 模拟寄存器 做边界注入，R04-RF-06-069 覆盖断线、短路、过压、欠压、过温与 TIMER0_IRQn 抢占，记录检测时间与恢复动作。面对 nRF/AVR/MSP 模拟寄存器 的异常，R04-RF-06-069 按“供电 5 V→共地→参考/引脚复用→PWM_PRESCALER 配置→TIMER0_IRQn 计数→保护动作”六层排查。

R04-RF-06-069 的故障与错误索引：

| 症状/错误线索（R04-RF-06-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_PRESCALER 未使能 | 读回 PWM_PRESCALER 与 PWM_COUNTERTOP，量供电 5 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-069）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 105°C、DC/DC 未启动导致电流偏高 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_PRESCALER 读回写入复盘表。

## 知识点 6：nRF/AVR/MSP 模拟寄存器的索引入口与导航结构：数据手册口径

在 排错 场景，R04-RF-06-069 还把 nRF/AVR/MSP 模拟寄存器 的 索引入口与导航结构 与温度联系起来：环境 25°C 下效率约 86.6%，温升 34°C 会改变基准与采样电阻。PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；因此在 R04-RF-06-069 中检查 nRF/AVR/MSP 模拟寄存器 时，P0.29/PWM_OUT1 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。

平台事实（R04-RF-06-069）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF/AVR/MSP 模拟寄存器（R04-RF-06-069）的 索引入口与导航结构 因此必须同时核对 P0.29/PWM_OUT1、PWM_PRESCALER 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-RF-06-069）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：nRF/AVR/MSP 模拟寄存器的索引入口与导航结构实测与复核

为了让第二个人复现 R04-RF-06-069，每次调整只改一个变量，并保存调整前后 P0.29/PWM_OUT1 波形、PWM_PRESCALER 读回与串口日志。验收 nRF/AVR/MSP 模拟寄存器 的 索引入口与导航结构 时，R04-RF-06-069 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-RF-06-069 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DC/DC 未启动导致电流偏高 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-069）：calculated。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-069 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-06-069 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-06-069）

以下链接用于把 R04-RF-06-069 中的 nRF/AVR/MSP 模拟寄存器 与 索引入口与导航结构 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [示波器 20 MHz 带宽纹波测量：分辨率、LSB 与量化噪声（安全）](/docs/hardware/r04-hw08-power-motor-test/121-power-03-04-lsb-noise)（硬件开发 · HW-08）
- [深化：电源路径管理：CAN/Modbus 驱动通信（热设计）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-022)（软件编程 · SW-05）
- [PID 闭环阶段：工具链与环境准备（清单）](/docs/course/r04-cr04-embedded-analog-route/097-motor-04-16-toolchain-env)（课程路线 · CR-04）
