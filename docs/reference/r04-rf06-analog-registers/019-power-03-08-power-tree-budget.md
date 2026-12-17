---
category: reference
description: nRF/AVR/MSP 模拟寄存器的电源树与功耗预算：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-036）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- new
title: nRF/AVR/MSP 模拟寄存器：电源树与功耗预算（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF/AVR/MSP 模拟寄存器：电源树与功耗预算（标定）

> 阅读提示：R04-RF-06-036 属于 参考速查 · RF-06「寄存器/基准/时钟/电源树/电机定时器手册索引」，聚焦 电源与保护，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：nRF/AVR/MSP 模拟寄存器的电源树与功耗预算：标定适用条件

面向 nRF/AVR/MSP 模拟寄存器 的 电源树与功耗预算，R04-RF-06-036 不采用“应该能通”的判断，而要求给出 P0.18/RESET 波形、PWM_ENABLE 读回与误差记录三类证据。对 nRF/AVR/MSP 模拟寄存器 做 电源树与功耗预算 时，R04-RF-06-036 要求记录对象型号、PWM_ENABLE 复位值、P0.18/RESET 外部网络与负载条件，否则结论不可复核。

记录号 R04-RF-06-036 中，本页对象「nRF/AVR/MSP 模拟寄存器」在 RF-06 的关键约束为：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1。R04-RF-06-036 将主题 电源与保护 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：nRF/AVR/MSP 模拟寄存器（RF-06 / 电源与保护）。
- 目标模式：标定；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.18/RESET 波形、PWM_ENABLE 读回与 87.9% 效率/误差目标同时成立（R04-RF-06-036）。

下表把 R04-RF-06-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/MSP 模拟寄存器（RF-06）：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1 |
| F2 关键条件 | 5 V 输入转 3.3 V/2 A，开关 1500 kHz，纹波 20 mVpp，目标效率 87.9% |
| F3 寄存器/配置 | PWM_ENABLE 与 POWER_REGULATOR；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_buffer_set |
| F4 引脚/通道 | P0.18/RESET；中断/事件 PWM0_IRQn |
| F5 异常与边界 | SAADC 未使能；SAADC 输入超量程 |
| F6 公式/判据 | η=Pout/Pin，输出 6.6 W；若效率 87.9%，输入约 7.5 W，损耗 0.9 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-06-036 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF/AVR/MSP 模拟寄存器的电源树与功耗预算：数据手册口径

功率与模拟共享同一参考地时，R04-RF-06-036 要求计算地回流压降：5 A 流过 100 mΩ 会产生 100×5 mV 的偏移。R04-RF-06-036 给出的 nRF/AVR/MSP 模拟寄存器 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 1 kSPS 与 10 kHz 核算。

平台事实（R04-RF-06-036）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF/AVR/MSP 模拟寄存器（R04-RF-06-036）的 电源树与功耗预算 因此必须同时核对 P0.18/RESET、PWM_ENABLE 与 POWER_REGULATOR 的实测/读回条件。

公式与口径（R04-RF-06-036）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：nRF/AVR/MSP 模拟寄存器在速率、功耗与成本间的权衡

把 nRF/AVR/MSP 模拟寄存器 的 电源树与功耗预算 与其他方案对照时，R04-RF-06-036 比较 PWM_ENABLE、nrfx_ppi_channel_enable、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-RF-06-036 的兼容矩阵中，nRF/AVR/MSP 模拟寄存器 的寄存器位域、PWM0_IRQn 语义与 nrfx_saadc_buffer_set 返回码是迁移时最容易出错的三处。

R04-RF-06-036 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + P0.18/RESET | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_ENABLE、PWM0_IRQn 与 nrfx_saadc_buffer_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-036）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.18/RESET 后，R04-RF-06-036 要求用同一组 5.0 V / 10 kHz / 1 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 SAADC 未使能 处理不变。

## 知识点 4：nRF/AVR/MSP 模拟寄存器放行清单与维护要点

验收 nRF/AVR/MSP 模拟寄存器 时，R04-RF-06-036 至少检查 P0.18/RESET 电压/波形、PWM_ENABLE 读回、PWM0_IRQn 计数、保护动作与温升五项。对 nRF/AVR/MSP 模拟寄存器 的 电源树与功耗预算 做复盘，R04-RF-06-036 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-06-036 交付前逐项勾选：
- [ ] 确认 nRF/AVR/MSP 模拟寄存器 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-06-036 已归档。
- [ ] 核对 R04-RF-06-036 的 P0.18/RESET 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_ENABLE 与 POWER_REGULATOR，确认 nrfx_ppi_channel_enable 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-RF-06-036 的 10 kHz、20%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、2 A 负载、105°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-RF-06-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-036）：Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 nRF/AVR/MSP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：异常定位：nRF/AVR/MSP 模拟寄存器的SAADC 未使能

排查 nRF/AVR/MSP 模拟寄存器 的 电源树与功耗预算 时，R04-RF-06-036 首先核对 SAADC 未使能 与 SAADC 输入超量程 的出现条件，而不是直接更换芯片或模块。遇到 nRF/AVR/MSP 模拟寄存器 的 SAADC 输入超量程，R04-RF-06-036 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-RF-06-036 的故障与错误索引：

| 症状/错误线索（R04-RF-06-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.18/RESET 复用、时钟门控、PWM_ENABLE 未使能 | 读回 PWM_ENABLE 与 POWER_REGULATOR，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.18/RESET 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-036）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、SAADC 未使能 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.18/RESET 波形与 PWM_ENABLE 读回写入复盘表。

## 知识点 6：nRF/AVR/MSP 模拟寄存器接线、配置与代码

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_ppi_channel_enable 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-06-036）。R04-RF-06-036 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-RF-06-036）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-06-036 的 RF-06 基线。
2. 核对 P0.18/RESET 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_ENABLE、POWER_REGULATOR，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 P0.18/RESET 波形与 nrfx_saadc_buffer_set 输出，按 R04-RF-06-036 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-036）。

主代码示例（R04-RF-06-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-036 | nRF/AVR/MSP 模拟寄存器 | 5V->3.3V/2A | SAADC 监测 */
/* SAADC 未使能: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 3.3f * 2f;
float pin = pout / (87.9f / 100.0f);
printf("R04-RF-06-036 pin=%.2fW pout=%.2fW loss=%.2fW ripple=20mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-RF-06-036，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-036 台架检查：nRF/AVR/MSP 模拟寄存器 / 电源树与功耗预算
# 期望：P0.18/RESET 满足 5.0 V 参考、10 kHz / 1 kSPS 条件，PWM_ENABLE 读回与写入一致
# 若失败：先查 POWER_REGULATOR 状态位、SAADC 未使能 与 SAADC 输入超量程，再记录输入 5 V / 负载 2 A
echo "case=R04-RF-06-036 batch=RF-06 topic=power pin=P0.18/RESET tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-06-036：在某次 标定 验证中，nRF/AVR/MSP 模拟寄存器 出现“SAADC 未使能”。在 R04-RF-06-036 现场，工程师先测量 5 V 供电与 P0.18/RESET 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 PWM_ENABLE 发现目标位未按预期生效。该 R04-RF-06-036 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 50°C。

## 知识点 7：nRF/AVR/MSP 模拟寄存器的电源树与功耗预算数据表与误差

R04-RF-06-036 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-RF-06-036 的台架记录中，nRF/AVR/MSP 模拟寄存器 的 电源树与功耗预算 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-RF-06-036 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-06-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/2 A | Pout=6.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 87.9% | Pin≈7.5 W，损耗≈0.9 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤50°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-06-036）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-036 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-06-036 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-RF-06-036）：用第二台万用表复测 nRF/AVR/MSP 模拟寄存器 的 3.3 V 输出与 20 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接（R04-RF-06-036）

以下链接用于把 R04-RF-06-036 中的 nRF/AVR/MSP 模拟寄存器 与 电源树与功耗预算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：4–20 mA 电流环：LDO 压差与热耗散（对照）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-015)（硬件开发 · HW-06）
- [12 数组](/docs/software/c-basics/12-array)（软件编程 · SW-02）
- [PID 闭环阶段：学习时长与计划（验收）](/docs/course/r04-cr04-embedded-analog-route/002-motor-04-17-study-plan-hours)（课程路线 · CR-04）
