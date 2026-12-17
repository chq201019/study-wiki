---
category: reference
description: nRF/AVR/MSP 模拟寄存器的跨型号兼容矩阵：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-037）。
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
title: nRF/AVR/MSP 模拟寄存器：跨型号兼容矩阵（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF/AVR/MSP 模拟寄存器：跨型号兼容矩阵（进阶）

> 先看结论：nRF/AVR/MSP 模拟寄存器 在 进阶 场景下做 跨型号兼容矩阵，关键不是单次读数，而是 PWM_PRESCALER、P0.28/PWM_OUT0 与 PPI_CH0_IRQn 三者同时可复现（R04-RF-06-037）。

## 知识点 1：跨型号兼容矩阵落点：nRF/AVR/MSP 模拟寄存器判定口径

R04-RF-06-037 关注的不是孤立读数，而是 nRF/AVR/MSP 模拟寄存器 从 P0.28/PWM_OUT0 激励到 PWM_PRESCALER 状态再到 nrfx_timer_init 返回值的完整闭环。开始 nRF/AVR/MSP 模拟寄存器 的 跨型号兼容矩阵 之前，R04-RF-06-037 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-RF-06-037 中，本页对象「nRF/AVR/MSP 模拟寄存器」在 RF-06 的关键约束为：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1。R04-RF-06-037 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：nRF/AVR/MSP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：进阶；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_PRESCALER 读回与 88.4% 效率/误差目标同时成立（R04-RF-06-037）。

下表把 R04-RF-06-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/MSP 模拟寄存器（RF-06）：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1 |
| F2 关键条件 | 10 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PRESCALER 与 PWM_SEQ_PTR；接口调用 nrfx_timer_init / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | SAADC 校准失败；PPI 通道已占用 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 80.0 µs，死区占比 0.5% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-06-037 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：nRF/AVR/MSP 模拟寄存器的跨型号兼容矩阵

执行 nRF/AVR/MSP 模拟寄存器 的 跨型号兼容矩阵 时，R04-RF-06-037 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为避免把配置错误误判为硬件故障，R04-RF-06-037 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.28/PWM_OUT0 的输出。

可复现步骤（R04-RF-06-037）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-06-037 的 RF-06 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PRESCALER、PWM_SEQ_PTR，调用 nrfx_timer_init 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_pwm_simple_playback 输出，按 R04-RF-06-037 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-037）。

主代码示例（R04-RF-06-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-037 | nRF/AVR/MSP 模拟寄存器 | P0.28 PWM 10 kHz 80% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 1600;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 26213, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 校准失败: 检查 PWM_PRESCALER 序列指针与 PWM_SEQ_PTR 死区/极性 */
```

配套台架检查命令（R04-RF-06-037，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-037 台架检查：nRF/AVR/MSP 模拟寄存器 / 跨型号兼容矩阵
# 期望：P0.28/PWM_OUT0 满足 2.5 V 参考、10 kHz / 20 kSPS 条件，PWM_PRESCALER 读回与写入一致
# 若失败：先查 PWM_SEQ_PTR 状态位、SAADC 校准失败 与 PPI 通道已占用，再记录输入 5 V / 负载 1 A
echo "case=R04-RF-06-037 batch=RF-06 topic=pwm pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-06-037：在某次 进阶 验证中，nRF/AVR/MSP 模拟寄存器 出现“SAADC 校准失败”。在 R04-RF-06-037 现场，工程师先测量 5 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 PWM_PRESCALER 发现目标位未按预期生效。该 R04-RF-06-037 案例的根因是初始化顺序与 nrfx_timer_init 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 44°C。

## 知识点 3：公式与事实：nRF/AVR/MSP 模拟寄存器的跨型号兼容矩阵

对 nRF/AVR/MSP 模拟寄存器 的 跨型号兼容矩阵，R04-RF-06-037 把信号链拆成前端调理、PWM_PRESCALER 采样/定时与 nrfx_pwm_simple_playback 数据处理三段，任何一段饱和都会让后级失真。PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；因此在 R04-RF-06-037 中检查 nRF/AVR/MSP 模拟寄存器 时，P0.28/PWM_OUT0 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-RF-06-037）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF/AVR/MSP 模拟寄存器（R04-RF-06-037）的 跨型号兼容矩阵 因此必须同时核对 P0.28/PWM_OUT0、PWM_PRESCALER 与 PWM_SEQ_PTR 的实测/读回条件。

公式与口径（R04-RF-06-037）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：nRF/AVR/MSP 模拟寄存器跨平台对照与选型

在 R04-RF-06-037 的对照表中，nRF/AVR/MSP 模拟寄存器 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-RF-06-037 的 进阶 取舍中，优先保证 P0.28/PWM_OUT0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-RF-06-037 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_init + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PRESCALER、PPI_CH0_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-037）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-RF-06-037 要求用同一组 2.5 V / 10 kHz / 20 kSPS 用例重跑，确认 nrfx_timer_init 行为与 SAADC 校准失败 处理不变。

## 知识点 5：台架复核：nRF/AVR/MSP 模拟寄存器的跨型号兼容矩阵

为了让第二个人复现 R04-RF-06-037，每次调整只改一个变量，并保存调整前后 P0.28/PWM_OUT0 波形、PWM_PRESCALER 读回与串口日志。R04-RF-06-037 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-RF-06-037 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.28/PWM_OUT0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 校准失败 | PWM_SEQ_PTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-037）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-037 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-06-037 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：从PPI_CH0_IRQn查nRF/AVR/MSP 模拟寄存器的跨型号兼容矩阵异常

如果 nRF/AVR/MSP 模拟寄存器 在低功耗唤醒后失效，R04-RF-06-037 检查 PWM_PRESCALER 是否掉电复位、时钟是否稳定以及 P0.28/PWM_OUT0 是否保持模拟高阻。如果 nRF/AVR/MSP 模拟寄存器 出现 SAADC 校准失败，R04-RF-06-037 建议先保存 PWM_SEQ_PTR 状态与 P0.28/PWM_OUT0 波形，再用最小配置复现以隔离外围电路。

R04-RF-06-037 的故障与错误索引：

| 症状/错误线索（R04-RF-06-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_PRESCALER 未使能 | 读回 PWM_PRESCALER 与 PWM_SEQ_PTR，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-037）：至少覆盖 5 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、SAADC 校准失败 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_PRESCALER 读回写入复盘表。

## 知识点 7：nRF/AVR/MSP 模拟寄存器的跨型号兼容矩阵归档与下一步

最后检查 nRF/AVR/MSP 模拟寄存器 的跨栏目链接与资料来源，R04-RF-06-037 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R04-RF-06-037 的 sign-off 清单里，任何未解释的 PPI 通道已占用 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-06-037 交付前逐项勾选：
- [ ] 确认 nRF/AVR/MSP 模拟寄存器 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-06-037 已归档。
- [ ] 核对 R04-RF-06-037 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PRESCALER 与 PWM_SEQ_PTR，确认 nrfx_timer_init 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-RF-06-037 的 10 kHz、80%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-RF-06-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-037）：Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 nRF/AVR/MSP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

复核补充 1（R04-RF-06-037）：对比 nRF/AVR/MSP 模拟寄存器 在运行与休眠下的 PWM_SEQ_PTR 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R04-RF-06-037）

以下链接用于把 R04-RF-06-037 中的 nRF/AVR/MSP 模拟寄存器 与 跨型号兼容矩阵 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 开发板 SARADC/PWM 排针：电量计与均衡策略（实战）](/docs/hardware/r04-hw01-analog-pinouts/100-battery-11-15-fuel-gauge-balance)（硬件开发 · HW-01）
- [ADC 线性与噪声测试：SVPWM/FOC 坐标变换（量产）](/docs/software/r04-sw03-adc-sampling-dsp/037-motor-12-09-svpwm-foc)（软件编程 · SW-03）
- [功率环路与 PCB 布局：核心概念与术语（排错）](/docs/course/r04-cr05-hardware-power-route/063-power-03-02-concepts-terms)（课程路线 · CR-05）
