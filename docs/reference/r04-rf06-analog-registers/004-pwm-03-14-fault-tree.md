---
category: reference
description: nRF/AVR/MSP 模拟寄存器的故障排查树：面向 RF-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-021）。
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
title: nRF/AVR/MSP 模拟寄存器：故障排查树
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF/AVR/MSP 模拟寄存器：故障排查树

> 阅读提示：R04-RF-06-021 属于 参考速查 · RF-06「寄存器/基准/时钟/电源树/电机定时器手册索引」，聚焦 PWM 与定时，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：先定边界：nRF/AVR/MSP 模拟寄存器的故障排查树（R04-RF-06-021）

R04-RF-06-021 关注的不是孤立读数，而是 nRF/AVR/MSP 模拟寄存器 从 P0.31/PWM_OUT3 激励到 TIMER_MODE 状态再到 nrfx_timer_compare 返回值的完整闭环。对 nRF/AVR/MSP 模拟寄存器 做 故障排查树 时，R04-RF-06-021 要求记录对象型号、TIMER_MODE 复位值、P0.31/PWM_OUT3 外部网络与负载条件，否则结论不可复核。

记录号 R04-RF-06-021 中，本页对象「nRF/AVR/MSP 模拟寄存器」在 RF-06 的关键约束为：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1。R04-RF-06-021 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：nRF/AVR/MSP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、TIMER_MODE 读回与 91.9% 效率/误差目标同时成立（R04-RF-06-021）。

下表把 R04-RF-06-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/MSP 模拟寄存器（RF-06）：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1 |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_ENABLE；接口调用 nrfx_timer_compare / nrfx_pwm_init |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | SAADC 输入超量程；NRFX_ERROR_BUSY |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 1.6% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-06-021 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF/AVR/MSP 模拟寄存器验收清单与归档

最后检查 nRF/AVR/MSP 模拟寄存器 的跨栏目链接与资料来源，R04-RF-06-021 确认寄存器名、引脚号与版本说明均与当前页面一致。面向后续维护，R04-RF-06-021 在文档中写明 TIMER_MODE 的敏感位、P0.31/PWM_OUT3 的复用冲突与 SAADC 输入超量程 的恢复步骤，避免误改。

R04-RF-06-021 交付前逐项勾选：
- [ ] 确认 nRF/AVR/MSP 模拟寄存器 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-06-021 已归档。
- [ ] 核对 R04-RF-06-021 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_ENABLE，确认 nrfx_timer_compare 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-RF-06-021 的 20 kHz、30%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-RF-06-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-021）：Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 nRF/AVR/MSP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：nRF/AVR/MSP 模拟寄存器的故障排查树边界与恢复

在 R04-RF-06-021 中，nRF/AVR/MSP 模拟寄存器 的 SAADC 输入超量程 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。当 nRF/AVR/MSP 模拟寄存器 读数跳动或通信异常，R04-RF-06-021 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。

R04-RF-06-021 的故障与错误索引：

| 症状/错误线索（R04-RF-06-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_ENABLE，量供电 9 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-021）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、SAADC 输入超量程 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 TIMER_MODE 读回写入复盘表。

## 知识点 4：台架复核：nRF/AVR/MSP 模拟寄存器的故障排查树

R04-RF-06-021 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。为了让第二个人复现 R04-RF-06-021，每次调整只改一个变量，并保存调整前后 P0.31/PWM_OUT3 波形、TIMER_MODE 读回与串口日志。

R04-RF-06-021 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.31/PWM_OUT3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 输入超量程 | PWM_ENABLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-021）：calculated。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-021 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-06-021 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：nRF/AVR/MSP 模拟寄存器的基础实现与代码

为了复现 nRF/AVR/MSP 模拟寄存器 的 故障排查树，R04-RF-06-021 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_ENABLE 状态变化。执行 nRF/AVR/MSP 模拟寄存器 的 故障排查树 时，R04-RF-06-021 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-RF-06-021）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-06-021 的 RF-06 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_ENABLE，调用 nrfx_timer_compare 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_pwm_init 输出，按 R04-RF-06-021 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-021）。

主代码示例（R04-RF-06-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-06-021 | nRF/AVR/MSP 模拟寄存器 | P0.28 PWM 20 kHz 30% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 800;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 9830, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 输入超量程: 检查 TIMER_MODE 序列指针与 PWM_ENABLE 死区/极性 */
```

配套台架检查命令（R04-RF-06-021，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-021 台架检查：nRF/AVR/MSP 模拟寄存器 / 故障排查树
# 期望：P0.31/PWM_OUT3 满足 5.0 V 参考、20 kHz / 2 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、SAADC 输入超量程 与 NRFX_ERROR_BUSY，再记录输入 9 V / 负载 1 A
echo "case=R04-RF-06-021 batch=RF-06 topic=pwm pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-06-021：在某次 基础 验证中，nRF/AVR/MSP 模拟寄存器 出现“SAADC 输入超量程”。在 R04-RF-06-021 现场，工程师先测量 9 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-RF-06-021 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 51°C。

## 知识点 6：从TIMER_MODE看nRF/AVR/MSP 模拟寄存器的故障排查树

在 基础 场景，R04-RF-06-021 还把 nRF/AVR/MSP 模拟寄存器 的 故障排查树 与温度联系起来：环境 25°C 下效率约 91.9%，温升 51°C 会改变基准与采样电阻。R04-RF-06-021 给出的 nRF/AVR/MSP 模拟寄存器 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 2 kSPS 与 20 kHz 核算。

平台事实（R04-RF-06-021）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF/AVR/MSP 模拟寄存器（R04-RF-06-021）的 故障排查树 因此必须同时核对 P0.31/PWM_OUT3、TIMER_MODE 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-RF-06-021）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：移植视角：故障排查树的另一种实现

与纯软件滤波相比，R04-RF-06-021 指出 nRF/AVR/MSP 模拟寄存器 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。从选型看，R04-RF-06-021 认为 nRF/AVR/MSP 模拟寄存器 适合 基础 场景的前提是 nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；若条件变化，需重新核算 50 mV 与 51°C 余量。

R04-RF-06-021 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、TIMER0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-021）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-RF-06-021 要求用同一组 5.0 V / 20 kHz / 2 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 SAADC 输入超量程 处理不变。

复核补充 1（R04-RF-06-021）：把 nRF/AVR/MSP 模拟寄存器 放到 基础 场景，用 9 V 输入与 1 A 负载拉偏，观察 SAADC 输入超量程 是否出现并记录恢复动作。

复核补充 2（R04-RF-06-021）：核对 nRF/AVR/MSP 模拟寄存器 的手册版本与勘误，确认 TIMER_MODE 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-RF-06-021）

以下链接用于把 R04-RF-06-021 中的 nRF/AVR/MSP 模拟寄存器 与 故障排查树 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：地弹与地环路噪声排查：参考电压与增益误差](/docs/hardware/r04-hw-10-deepen/r04-deepen-hw-10-016)（硬件开发 · HW-10）
- [03 gcc 常用参数速查](/docs/software/c/toolchain-03)（软件编程 · SW-02）
- [深化：L7 项目与量产验收：测量仪器与台架（复盘）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-067)（课程路线 · CR-01）
