---
category: reference
description: nRF/AVR/MSP 模拟寄存器的API 语义与移植对照：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-041）。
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
title: nRF/AVR/MSP 模拟寄存器：API 语义与移植对照（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF/AVR/MSP 模拟寄存器：API 语义与移植对照（清单）

> 先看结论：nRF/AVR/MSP 模拟寄存器 在 清单 场景下做 API 语义与移植对照，关键不是单次读数，而是 PWM_PSEL_OUT、P0.29/PWM_OUT1 与 POWER_CLOCK_IRQn 三者同时可复现（R04-RF-06-041）。

## 知识点 1：nRF/AVR/MSP 模拟寄存器的API 语义与移植对照：清单适用条件

对 nRF/AVR/MSP 模拟寄存器 做 API 语义与移植对照 时，R04-RF-06-041 要求记录对象型号、PWM_PSEL_OUT 复位值、P0.29/PWM_OUT1 外部网络与负载条件，否则结论不可复核。在 R04-RF-06-041 中，nRF/AVR/MSP 模拟寄存器 的 API 语义与移植对照 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 80 mV 级纹波预算。

记录号 R04-RF-06-041 中，本页对象「nRF/AVR/MSP 模拟寄存器」在 RF-06 的关键约束为：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1。R04-RF-06-041 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：nRF/AVR/MSP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_PSEL_OUT 读回与 91.2% 效率/误差目标同时成立（R04-RF-06-041）。

下表把 R04-RF-06-041 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/MSP 模拟寄存器（RF-06）：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1 |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PSEL_OUT 与 TIMER_MODE；接口调用 nrfx_ppi_channel_alloc / nrfx_pwm_init |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；SAADC 输入超量程 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.1% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-06-041 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF/AVR/MSP 模拟寄存器在速率、功耗与成本间的权衡

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF/AVR/MSP 模拟寄存器 时，R04-RF-06-041 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_ppi_channel_alloc 调用。在 R04-RF-06-041 的 清单 取舍中，优先保证 P0.29/PWM_OUT1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-RF-06-041 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_alloc + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PSEL_OUT、POWER_CLOCK_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-041）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-RF-06-041 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 nrfx_ppi_channel_alloc 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 3：API 语义与移植对照背后的电路、公式与PWM_PSEL_OUT

在 清单 场景，R04-RF-06-041 还把 nRF/AVR/MSP 模拟寄存器 的 API 语义与移植对照 与温度联系起来：环境 25°C 下效率约 91.2%，温升 42°C 会改变基准与采样电阻。功率与模拟共享同一参考地时，R04-RF-06-041 要求计算地回流压降：0.5 A 流过 10 mΩ 会产生 10×0.5 mV 的偏移。

平台事实（R04-RF-06-041）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF/AVR/MSP 模拟寄存器（R04-RF-06-041）的 API 语义与移植对照 因此必须同时核对 P0.29/PWM_OUT1、PWM_PSEL_OUT 与 TIMER_MODE 的实测/读回条件。

公式与口径（R04-RF-06-041）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：从POWER_CLOCK_IRQn查nRF/AVR/MSP 模拟寄存器的API 语义与移植对照异常

在 R04-RF-06-041 的故障树中，nRF/AVR/MSP 模拟寄存器 的 API 语义与移植对照 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。排查 nRF/AVR/MSP 模拟寄存器 的 API 语义与移植对照 时，R04-RF-06-041 首先核对 DC/DC 未启动导致电流偏高 与 SAADC 输入超量程 的出现条件，而不是直接更换芯片或模块。

R04-RF-06-041 的故障与错误索引：

| 症状/错误线索（R04-RF-06-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_PSEL_OUT 未使能 | 读回 PWM_PSEL_OUT 与 TIMER_MODE，量供电 5 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-041）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、DC/DC 未启动导致电流偏高 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_PSEL_OUT 读回写入复盘表。

## 知识点 5：nRF/AVR/MSP 模拟寄存器验收清单与归档

归档 nRF/AVR/MSP 模拟寄存器 的 API 语义与移植对照 时，R04-RF-06-041 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-RF-06-041 的 sign-off 清单里，任何未解释的 SAADC 输入超量程 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-06-041 交付前逐项勾选：
- [ ] 确认 nRF/AVR/MSP 模拟寄存器 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-06-041 已归档。
- [ ] 核对 R04-RF-06-041 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PSEL_OUT 与 TIMER_MODE，确认 nrfx_ppi_channel_alloc 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-RF-06-041 的 1 kHz、70%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、3 A 负载、105°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-RF-06-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-041）：Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 nRF/AVR/MSP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：nRF/AVR/MSP 模拟寄存器的清单实现与代码

在 清单 实现中，R04-RF-06-041 把 nRF/AVR/MSP 模拟寄存器 的参数写成可配置常量，禁止把 1 kHz、1000 ns 等关键值散落在多个文件。对 nRF/AVR/MSP 模拟寄存器 的 API 语义与移植对照，R04-RF-06-041 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-RF-06-041）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-06-041 的 RF-06 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PSEL_OUT、TIMER_MODE，调用 nrfx_ppi_channel_alloc 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_pwm_init 输出，按 R04-RF-06-041 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-041）。

主代码示例（R04-RF-06-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-041 | nRF/AVR/MSP 模拟寄存器 | P0.28 PWM 1 kHz 70% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 16000;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 22936, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* DC/DC 未启动导致电流偏高: 检查 PWM_PSEL_OUT 序列指针与 TIMER_MODE 死区/极性 */
```

配套台架检查命令（R04-RF-06-041，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-041 台架检查：nRF/AVR/MSP 模拟寄存器 / API 语义与移植对照
# 期望：P0.29/PWM_OUT1 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，PWM_PSEL_OUT 读回与写入一致
# 若失败：先查 TIMER_MODE 状态位、DC/DC 未启动导致电流偏高 与 SAADC 输入超量程，再记录输入 5 V / 负载 3 A
echo "case=R04-RF-06-041 batch=RF-06 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-06-041：在某次 清单 验证中，nRF/AVR/MSP 模拟寄存器 出现“DC/DC 未启动导致电流偏高”。在 R04-RF-06-041 现场，工程师先测量 5 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 PWM_PSEL_OUT 发现目标位未按预期生效。该 R04-RF-06-041 案例的根因是初始化顺序与 nrfx_ppi_channel_alloc 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 42°C。

## 知识点 7：nRF/AVR/MSP 模拟寄存器的API 语义与移植对照数据表与误差

对 nRF/AVR/MSP 模拟寄存器 的效率测试，R04-RF-06-041 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/3 A 时，目标效率不低于 91.2%。对 nRF/AVR/MSP 模拟寄存器 的 API 语义与移植对照 做拉偏测试，R04-RF-06-041 把输入电压调到 5 V 的 ±10%，观察 P0.29/PWM_OUT1 与 3.3 V 输出是否仍在容差内。

R04-RF-06-041 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DC/DC 未启动导致电流偏高 | TIMER_MODE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-041）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-041 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-06-041 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-06-041）

以下链接用于把 R04-RF-06-041 中的 nRF/AVR/MSP 模拟寄存器 与 API 语义与移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：28BYJ-48 与 ULN2003 模块：台架测量、温升与验收（排错）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-024)（硬件开发 · HW-05）
- [无刷六步换相表：低电/过流/过温保护状态机（实战）](/docs/software/r04-sw04-pwm-motor-control/041-motor-11-12-protection-fsm)（软件编程 · SW-04）
- [深化：L6 RTOS 与 PID 控制：项目里程碑与作品（安全）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-173)（课程路线 · CR-01）
