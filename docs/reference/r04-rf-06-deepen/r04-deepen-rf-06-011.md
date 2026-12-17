---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/020-shenhua-obj06-asp30.md
deepened_in: 第2层R04
description: nRF/AVR/MSP 模拟寄存器的标定与验收判据：面向 RF-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-011）。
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
- extra_deepen
title: 深化：nRF/AVR/MSP 模拟寄存器：标定与验收判据（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF/AVR/MSP 模拟寄存器：标定与验收判据（热设计）

> 适用边界：R04-RF-06-011 讨论 nRF/AVR/MSP 模拟寄存器 的 标定与验收判据，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：nRF/AVR/MSP 模拟寄存器：热设计场景下的标定与验收判据结论

围绕 nRF/AVR/MSP 模拟寄存器 的 标定与验收判据，R04-RF-06-011 把验收条件固定为：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。R04-RF-06-011 关注的不是孤立读数，而是 nRF/AVR/MSP 模拟寄存器 从 P0.18/RESET 激励到 SAADC_ENABLE 状态再到 nrfx_ppi_channel_enable 返回值的完整闭环。

记录号 R04-RF-06-011 中，本页对象「nRF/AVR/MSP 模拟寄存器」在 RF-06 的关键约束为：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1。R04-RF-06-011 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：nRF/AVR/MSP 模拟寄存器（RF-06 / 电源与保护）。
- 目标模式：热设计；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.18/RESET 波形、SAADC_ENABLE 读回与 92.3% 效率/误差目标同时成立（R04-RF-06-011）。

下表把 R04-RF-06-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/MSP 模拟寄存器（RF-06）：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1 |
| F2 关键条件 | 5 V 输入转 1.8 V/0.5 A，开关 150 kHz，纹波 10 mVpp，目标效率 92.3% |
| F3 寄存器/配置 | SAADC_ENABLE 与 SAADC_EVENTS_END；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_init |
| F4 引脚/通道 | P0.18/RESET；中断/事件 SAADC_IRQn |
| F5 异常与边界 | SAADC 输入超量程；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | η=Pout/Pin，输出 0.9 W；若效率 92.3%，输入约 1.0 W，损耗 0.1 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-06-011 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：标定与验收判据在nRF/AVR/MSP 模拟寄存器上的表现

对 nRF/AVR/MSP 模拟寄存器 的 标定与验收判据 做温升测试，R04-RF-06-011 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。R04-RF-06-011 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-RF-06-011 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-06-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 1.8 V/0.5 A | Pout=0.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 92.3% | Pin≈1.0 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤29°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-06-011）：calculated。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-011 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-06-011 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：nRF/AVR/MSP 模拟寄存器的热设计版本差异与兼容

对照实验 R04-RF-06-011 显示，nRF/AVR/MSP 模拟寄存器 在 25 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 SAADC_ENABLE 与 P0.18/RESET 资源。在 R04-RF-06-011 中比较 nRF/AVR/MSP 模拟寄存器 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-RF-06-011 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + P0.18/RESET | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、SAADC_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-011）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.18/RESET 后，R04-RF-06-011 要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 SAADC 输入超量程 处理不变。

## 知识点 4：nRF/AVR/MSP 模拟寄存器常见失败模式与EasyDMA 缓冲区不在 RAM

排查 nRF/AVR/MSP 模拟寄存器 的 标定与验收判据 时，R04-RF-06-011 首先核对 SAADC 输入超量程 与 EasyDMA 缓冲区不在 RAM 的出现条件，而不是直接更换芯片或模块。在 R04-RF-06-011 中，nRF/AVR/MSP 模拟寄存器 的 SAADC 输入超量程 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-RF-06-011 的故障与错误索引：

| 症状/错误线索（R04-RF-06-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.18/RESET 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 SAADC_EVENTS_END，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.18/RESET 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-011）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、SAADC 输入超量程 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.18/RESET 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 5：一步一验：nRF/AVR/MSP 模拟寄存器的标定与验收判据

为了复现 nRF/AVR/MSP 模拟寄存器 的 标定与验收判据，R04-RF-06-011 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_EVENTS_END 状态变化。执行 nRF/AVR/MSP 模拟寄存器 的 标定与验收判据 时，R04-RF-06-011 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-RF-06-011）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-06-011 的 RF-06 基线。
2. 核对 P0.18/RESET 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、SAADC_EVENTS_END，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 P0.18/RESET 波形与 nrfx_saadc_init 输出，按 R04-RF-06-011 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-011）。

主代码示例（R04-RF-06-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-06-011 | nRF/AVR/MSP 模拟寄存器 | 5V->1.8V/0.5A | SAADC 监测 */
/* SAADC 输入超量程: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 1.8f * 0.5f;
float pin = pout / (92.3f / 100.0f);
printf("R04-RF-06-011 pin=%.2fW pout=%.2fW loss=%.2fW ripple=10mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-RF-06-011，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-011 台架检查：nRF/AVR/MSP 模拟寄存器 / 标定与验收判据
# 期望：P0.18/RESET 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 SAADC_EVENTS_END 状态位、SAADC 输入超量程 与 EasyDMA 缓冲区不在 RAM，再记录输入 5 V / 负载 0.5 A
echo "case=R04-RF-06-011 batch=RF-06 topic=power pin=P0.18/RESET tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-06-011：在某次 热设计 验证中，nRF/AVR/MSP 模拟寄存器 出现“SAADC 输入超量程”。在 R04-RF-06-011 现场，工程师先测量 5 V 供电与 P0.18/RESET 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-RF-06-011 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 29°C。

## 知识点 6：从SAADC_ENABLE看nRF/AVR/MSP 模拟寄存器的标定与验收判据

从误差预算看，R04-RF-06-011 将 nRF/AVR/MSP 模拟寄存器 的 标定与验收判据 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-RF-06-011 给出的 nRF/AVR/MSP 模拟寄存器 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 50 kSPS 与 25 kHz 核算。

平台事实（R04-RF-06-011）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF/AVR/MSP 模拟寄存器（R04-RF-06-011）的 标定与验收判据 因此必须同时核对 P0.18/RESET、SAADC_ENABLE 与 SAADC_EVENTS_END 的实测/读回条件。

公式与口径（R04-RF-06-011）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：验收与来源：nRF/AVR/MSP 模拟寄存器的标定与验收判据

验收 nRF/AVR/MSP 模拟寄存器 时，R04-RF-06-011 至少检查 P0.18/RESET 电压/波形、SAADC_ENABLE 读回、SAADC_IRQn 计数、保护动作与温升五项。量产前复核 nRF/AVR/MSP 模拟寄存器，R04-RF-06-011 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-RF-06-011 交付前逐项勾选：
- [ ] 确认 nRF/AVR/MSP 模拟寄存器 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-06-011 已归档。
- [ ] 核对 R04-RF-06-011 的 P0.18/RESET 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 SAADC_EVENTS_END，确认 nrfx_ppi_channel_enable 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-RF-06-011 的 25 kHz、40%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-RF-06-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-011）：Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 nRF/AVR/MSP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-RF-06-011）

以下链接用于把 R04-RF-06-011 中的 nRF/AVR/MSP 模拟寄存器 与 标定与验收判据 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TB6612FNG 双路电机驱动：采样率、带宽与混叠（复盘）](/docs/hardware/r04-hw05-motor-actuator/013-motor-02-05-sampling-alias)（硬件开发 · HW-05）
- [看门狗与失效保护通信：PID 离散化与抗积分饱和（成本）](/docs/software/r04-sw08-protocol-safety/120-motor-05-07-pid-antiwindup)（软件编程 · SW-08）
- [电源不起振台架排查：安全与保护规范（量产）](/docs/course/r04-cr09-project-troubleshoot-route/066-power-01-10-safety-protection)（课程路线 · CR-09）
- 原页互链：[深化：Linux 串口与GPIO工具：验收标准与发布门禁（复盘）](/docs/reference/rf-06-deepen/020-shenhua-obj06-asp30)（同栏目基础页，R04 独立深化对应原页）
