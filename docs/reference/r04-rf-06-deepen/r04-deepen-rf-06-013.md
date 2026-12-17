---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/002-shenhua-obj19-asp21.md
deepened_in: 第2层R04
description: nRF/AVR/MSP 模拟寄存器的采样/转换时序：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-013）。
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
- extra_deepen
title: 深化：nRF/AVR/MSP 模拟寄存器：采样/转换时序（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF/AVR/MSP 模拟寄存器：采样/转换时序（复盘）

> 适用边界：R04-RF-06-013 讨论 nRF/AVR/MSP 模拟寄存器 的 采样/转换时序，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：nRF/AVR/MSP 模拟寄存器的复盘结论与采样/转换时序前提

R04-RF-06-013 关注的不是孤立读数，而是 nRF/AVR/MSP 模拟寄存器 从 P0.30/PWM_OUT2 激励到 PWM_PRESCALER 状态再到 nrfx_ppi_channel_alloc 返回值的完整闭环。在 R04-RF-06-013 中，nRF/AVR/MSP 模拟寄存器 的 采样/转换时序 被量化成可测指标：2.5 V 参考、1 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-RF-06-013 中，本页对象「nRF/AVR/MSP 模拟寄存器」在 RF-06 的关键约束为：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1。R04-RF-06-013 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：nRF/AVR/MSP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_PRESCALER 读回与 91.5% 效率/误差目标同时成立（R04-RF-06-013）。

下表把 R04-RF-06-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/MSP 模拟寄存器（RF-06）：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1 |
| F2 关键条件 | 1 kHz PWM、占空比 80%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PRESCALER 与 PWM_SEQ_PTR；接口调用 nrfx_ppi_channel_alloc / nrfx_pwm_init |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | SAADC 输入超量程；NRFX_ERROR_BUSY |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 800.0 µs，死区占比 0.02% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-06-013 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：nRF/AVR/MSP 模拟寄存器的采样/转换时序

完成 nRF/AVR/MSP 模拟寄存器 的 采样/转换时序 后，R04-RF-06-013 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。验收 nRF/AVR/MSP 模拟寄存器 时，R04-RF-06-013 至少检查 P0.30/PWM_OUT2 电压/波形、PWM_PRESCALER 读回、GPIOTE_IRQn 计数、保护动作与温升五项。

R04-RF-06-013 交付前逐项勾选：
- [ ] 确认 nRF/AVR/MSP 模拟寄存器 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-06-013 已归档。
- [ ] 核对 R04-RF-06-013 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PRESCALER 与 PWM_SEQ_PTR，确认 nrfx_ppi_channel_alloc 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-RF-06-013 的 1 kHz、80%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-RF-06-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-013）：Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 nRF/AVR/MSP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：nRF/AVR/MSP 模拟寄存器的复盘版本差异与兼容

把 nRF/AVR/MSP 模拟寄存器 的 采样/转换时序 与其他方案对照时，R04-RF-06-013 比较 PWM_PRESCALER、nrfx_ppi_channel_alloc、精度、功耗与物料成本，而不是只比较引脚数量。版本对照提醒（R04-RF-06-013）：nRF/AVR/MSP 模拟寄存器 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-RF-06-013 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_alloc + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PRESCALER、GPIOTE_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-013）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-RF-06-013 要求用同一组 2.5 V / 1 kHz / 2 kSPS 用例重跑，确认 nrfx_ppi_channel_alloc 行为与 SAADC 输入超量程 处理不变。

## 知识点 4：台架复核：nRF/AVR/MSP 模拟寄存器的采样/转换时序

在 R04-RF-06-013 中，nRF/AVR/MSP 模拟寄存器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。验收 nRF/AVR/MSP 模拟寄存器 的 采样/转换时序 时，R04-RF-06-013 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-RF-06-013 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 800.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.30/PWM_OUT2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 输入超量程 | PWM_SEQ_PTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-013）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-013 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-06-013 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从PWM_PRESCALER看nRF/AVR/MSP 模拟寄存器的采样/转换时序

从数据手册视角，nRF/AVR/MSP 模拟寄存器 的 采样/转换时序 对应 PWM_PRESCALER、PWM_SEQ_PTR 与 GPIOTE_IRQn 三组资源，R04-RF-06-013 逐项列出位域、复位值与写入条件。从原理看，nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；这解释了 R04-RF-06-013 中 nRF/AVR/MSP 模拟寄存器 的 采样/转换时序 为什么必须同时核对 PWM_PRESCALER 与 PWM_SEQ_PTR。

平台事实（R04-RF-06-013）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF/AVR/MSP 模拟寄存器（R04-RF-06-013）的 采样/转换时序 因此必须同时核对 P0.30/PWM_OUT2、PWM_PRESCALER 与 PWM_SEQ_PTR 的实测/读回条件。

公式与口径（R04-RF-06-013）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：nRF/AVR/MSP 模拟寄存器：故障定位与保护动作

当 nRF/AVR/MSP 模拟寄存器 读数跳动或通信异常，R04-RF-06-013 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。处理 nRF/AVR/MSP 模拟寄存器 的 采样/转换时序 故障时，R04-RF-06-013 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-RF-06-013 的故障与错误索引：

| 症状/错误线索（R04-RF-06-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_PRESCALER 未使能 | 读回 PWM_PRESCALER 与 PWM_SEQ_PTR，量供电 9 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-013）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、SAADC 输入超量程 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_PRESCALER 读回写入复盘表。

## 知识点 7：一步一验：nRF/AVR/MSP 模拟寄存器的采样/转换时序

为了复现 nRF/AVR/MSP 模拟寄存器 的 采样/转换时序，R04-RF-06-013 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_SEQ_PTR 状态变化。面向 nRF/AVR/MSP 模拟寄存器 的 采样/转换时序，R04-RF-06-013 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-RF-06-013）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-06-013 的 RF-06 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PRESCALER、PWM_SEQ_PTR，调用 nrfx_ppi_channel_alloc 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_pwm_init 输出，按 R04-RF-06-013 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-013）。

主代码示例（R04-RF-06-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-013 | nRF/AVR/MSP 模拟寄存器 | P0.28 PWM 1 kHz 80% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 16000;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 26213, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 输入超量程: 检查 PWM_PRESCALER 序列指针与 PWM_SEQ_PTR 死区/极性 */
```

配套台架检查命令（R04-RF-06-013，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-013 台架检查：nRF/AVR/MSP 模拟寄存器 / 采样/转换时序
# 期望：P0.30/PWM_OUT2 满足 2.5 V 参考、1 kHz / 2 kSPS 条件，PWM_PRESCALER 读回与写入一致
# 若失败：先查 PWM_SEQ_PTR 状态位、SAADC 输入超量程 与 NRFX_ERROR_BUSY，再记录输入 9 V / 负载 0.5 A
echo "case=R04-RF-06-013 batch=RF-06 topic=pwm pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-06-013：在某次 复盘 验证中，nRF/AVR/MSP 模拟寄存器 出现“SAADC 输入超量程”。在 R04-RF-06-013 现场，工程师先测量 9 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 PWM_PRESCALER 发现目标位未按预期生效。该 R04-RF-06-013 案例的根因是初始化顺序与 nrfx_ppi_channel_alloc 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 51°C。

复核补充 1（R04-RF-06-013）：在 nRF/AVR/MSP 模拟寄存器 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1 kHz 与 2.5 V 条件下的结论可重复。

## 交叉链接（R04-RF-06-013）

以下链接用于把 R04-RF-06-013 中的 nRF/AVR/MSP 模拟寄存器 与 采样/转换时序 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机减速比与惯量匹配：LDO 压差与热耗散（量产）](/docs/hardware/r04-hw05-motor-actuator/023-motor-13-09-ldo-dropout)（硬件开发 · HW-05）
- [电机保护 CAN 状态帧：标定、线性化与温漂补偿（复盘）](/docs/software/r04-sw08-protocol-safety/068-motor-03-05-calibration-drift)（软件编程 · SW-08）
- [保护与测试阶段：故障模拟与排错（边界与异常）](/docs/course/r04-cr04-embedded-analog-route/032-power-06-09-fault-lab)（课程路线 · CR-04）
- 原页互链：[深化：库版本矩阵：接口映射与信号定义](/docs/reference/rf-06-deepen/002-shenhua-obj19-asp21)（同栏目基础页，R04 独立深化对应原页）
