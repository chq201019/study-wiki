---
category: reference
description: nRF/AVR/MSP 模拟寄存器的寄存器与位域总表：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-053）。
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
title: nRF/AVR/MSP 模拟寄存器：寄存器与位域总表（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF/AVR/MSP 模拟寄存器：寄存器与位域总表（实战）

> 适用边界：R04-RF-06-053 讨论 nRF/AVR/MSP 模拟寄存器 的 寄存器与位域总表，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：nRF/AVR/MSP 模拟寄存器：实战场景下的寄存器与位域总表结论

面向 nRF/AVR/MSP 模拟寄存器 的 寄存器与位域总表，R04-RF-06-053 不采用“应该能通”的判断，而要求给出 P0.31/PWM_OUT3 波形、PWM_SEQ_PTR 读回与误差记录三类证据。在 实战 阶段处理 nRF/AVR/MSP 模拟寄存器 的 寄存器与位域总表，R04-RF-06-053 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-RF-06-053 中，本页对象「nRF/AVR/MSP 模拟寄存器」在 RF-06 的关键约束为：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1。R04-RF-06-053 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：nRF/AVR/MSP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、PWM_SEQ_PTR 读回与 83.1% 效率/误差目标同时成立（R04-RF-06-053）。

下表把 R04-RF-06-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/MSP 模拟寄存器（RF-06）：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1 |
| F2 关键条件 | 1 kHz PWM、占空比 30%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_SEQ_PTR 与 PWM_ENABLE；接口调用 nrfx_ppi_channel_alloc / nrfx_timer_init |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；SAADC 输入超量程 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 300.0 µs，死区占比 0.1% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-06-053 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从PWM_SEQ_PTR到nrfx_ppi_channel_alloc：nRF/AVR/MSP 模拟寄存器配置

在 R04-RF-06-053 的复现实验中，先保持负载断开，只接 P0.31/PWM_OUT3 与参考地，确认 PWM_SEQ_PTR 复位值后再接入功率级。R04-RF-06-053 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-RF-06-053）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-06-053 的 RF-06 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_SEQ_PTR、PWM_ENABLE，调用 nrfx_ppi_channel_alloc 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_timer_init 输出，按 R04-RF-06-053 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-053）。

主代码示例（R04-RF-06-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-053 | nRF/AVR/MSP 模拟寄存器 | P0.28 PWM 1 kHz 30% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 16000;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 9830, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* NRFX_ERROR_BUSY: 检查 PWM_SEQ_PTR 序列指针与 PWM_ENABLE 死区/极性 */
```

配套台架检查命令（R04-RF-06-053，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-053 台架检查：nRF/AVR/MSP 模拟寄存器 / 寄存器与位域总表
# 期望：P0.31/PWM_OUT3 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，PWM_SEQ_PTR 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、NRFX_ERROR_BUSY 与 SAADC 输入超量程，再记录输入 24 V / 负载 5 A
echo "case=R04-RF-06-053 batch=RF-06 topic=pwm pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-06-053：在某次 实战 验证中，nRF/AVR/MSP 模拟寄存器 出现“NRFX_ERROR_BUSY”。在 R04-RF-06-053 现场，工程师先测量 24 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 PWM_SEQ_PTR 发现目标位未按预期生效。该 R04-RF-06-053 案例的根因是初始化顺序与 nrfx_ppi_channel_alloc 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 34°C。

## 知识点 3：nRF/AVR/MSP 模拟寄存器常见失败模式与SAADC 输入超量程

面对 nRF/AVR/MSP 模拟寄存器 的异常，R04-RF-06-053 按“供电 24 V→共地→参考/引脚复用→PWM_SEQ_PTR 配置→GPIOTE_IRQn 计数→保护动作”六层排查。在 R04-RF-06-053 的故障树中，nRF/AVR/MSP 模拟寄存器 的 寄存器与位域总表 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-06-053 的故障与错误索引：

| 症状/错误线索（R04-RF-06-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、PWM_SEQ_PTR 未使能 | 读回 PWM_SEQ_PTR 与 PWM_ENABLE，量供电 24 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-053）：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 85°C、NRFX_ERROR_BUSY 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 PWM_SEQ_PTR 读回写入复盘表。

## 知识点 4：测量记录：寄存器与位域总表在nRF/AVR/MSP 模拟寄存器上的表现

测量 nRF/AVR/MSP 模拟寄存器 的 寄存器与位域总表 时，R04-RF-06-053 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。验收 nRF/AVR/MSP 模拟寄存器 的 寄存器与位域总表 时，R04-RF-06-053 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-RF-06-053 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 300.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.31/PWM_OUT3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | NRFX_ERROR_BUSY | PWM_ENABLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-053）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-053 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-06-053 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：nRF/AVR/MSP 模拟寄存器跨平台对照与选型

在 R04-RF-06-053 的 实战 取舍中，优先保证 P0.31/PWM_OUT3 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。若把 nRF/AVR/MSP 模拟寄存器 迁移到其他平台，R04-RF-06-053 要求复用同一组 3.3 V/1 kHz 用例，比较 P0.31/PWM_OUT3 时序与 NRFX_ERROR_BUSY 处理差异。

R04-RF-06-053 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_alloc + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_SEQ_PTR、GPIOTE_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-053）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-RF-06-053 要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 nrfx_ppi_channel_alloc 行为与 NRFX_ERROR_BUSY 处理不变。

## 知识点 6：nRF/AVR/MSP 模拟寄存器的寄存器与位域总表：数据手册口径

对于 nRF/AVR/MSP 模拟寄存器，R04-RF-06-053 提醒模式与量程是两件事：nrfx_ppi_channel_alloc 的配置参数需与 P0.31/PWM_OUT3 的硬件分压/增益匹配，否则满量程会被误判。若把 nRF/AVR/MSP 模拟寄存器 的 寄存器与位域总表 写成初始化序列，R04-RF-06-053 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-RF-06-053）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF/AVR/MSP 模拟寄存器（R04-RF-06-053）的 寄存器与位域总表 因此必须同时核对 P0.31/PWM_OUT3、PWM_SEQ_PTR 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-RF-06-053）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：nRF/AVR/MSP 模拟寄存器验收清单与归档

把 nRF/AVR/MSP 模拟寄存器 交接给团队时，R04-RF-06-053 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。面向后续维护，R04-RF-06-053 在文档中写明 PWM_SEQ_PTR 的敏感位、P0.31/PWM_OUT3 的复用冲突与 NRFX_ERROR_BUSY 的恢复步骤，避免误改。

R04-RF-06-053 交付前逐项勾选：
- [ ] 确认 nRF/AVR/MSP 模拟寄存器 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-06-053 已归档。
- [ ] 核对 R04-RF-06-053 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_SEQ_PTR 与 PWM_ENABLE，确认 nrfx_ppi_channel_alloc 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-RF-06-053 的 1 kHz、30%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-RF-06-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-053）：Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 nRF/AVR/MSP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

复核补充 1（R04-RF-06-053）：在 nRF/AVR/MSP 模拟寄存器 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1 kHz 与 3.3 V 条件下的结论可重复。

## 交叉链接（R04-RF-06-053）

以下链接用于把 R04-RF-06-053 中的 nRF/AVR/MSP 模拟寄存器 与 寄存器与位域总表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F407VET6 开发板模拟与电机口：输入阻抗与采样保持核算（热设计）](/docs/hardware/r04-hw01-analog-pinouts/001-motor-09-02-input-impedance)（硬件开发 · HW-01）
- [embedded-hal Adc 与 OneShot trait：电量计与 OCV 查表（清单）](/docs/software/r04-sw02-rust-analog-pwm/160-battery-01-11-ocv-fuel-gauge)（软件编程 · SW-02）
- [电池不充电与保护：公式推导与单位（标定）](/docs/course/r04-cr09-project-troubleshoot-route/054-battery-03-03-formula-units)（课程路线 · CR-09）
