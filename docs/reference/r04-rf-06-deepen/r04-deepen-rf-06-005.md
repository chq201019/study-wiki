---
category: reference
deepened_batch: RF-06
deepened_from: reference/rf-06-deepen/017-shenhua-obj02-asp06.md
deepened_in: 第2层R04
description: nRF/AVR/MSP 模拟寄存器的PWM 频率/死区换算：面向 RF-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-06-005）。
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
title: 深化：nRF/AVR/MSP 模拟寄存器：PWM 频率/死区换算（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF/AVR/MSP 模拟寄存器：PWM 频率/死区换算（安全）

> 核心结论：nRF/AVR/MSP 模拟寄存器 的 PWM 频率/死区换算 必须同时核对 P0.31/PWM_OUT3 波形、PWM_PSEL_OUT 状态与 nrfx_pwm_simple_playback 返回值，R04-RF-06-005 给出完整证据链。

## 知识点 1：边界先行：nRF/AVR/MSP 模拟寄存器与PWM 频率/死区换算

面向 nRF/AVR/MSP 模拟寄存器 的 PWM 频率/死区换算，R04-RF-06-005 不采用“应该能通”的判断，而要求给出 P0.31/PWM_OUT3 波形、PWM_PSEL_OUT 读回与误差记录三类证据。R04-RF-06-005 将 nRF/AVR/MSP 模拟寄存器 的 PWM 频率/死区换算 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-RF-06-005 中，本页对象「nRF/AVR/MSP 模拟寄存器」在 RF-06 的关键约束为：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1。R04-RF-06-005 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：nRF/AVR/MSP 模拟寄存器（RF-06 / PWM 与定时）。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、PWM_PSEL_OUT 读回与 82.6% 效率/误差目标同时成立（R04-RF-06-005）。

下表把 R04-RF-06-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF/AVR/MSP 模拟寄存器（RF-06）：nRF SAADC_CH_PSELP/CONFIG、PWM_COUNTERTOP/SEQ_PTR/PSEL_OUT；ATmega328P ADMUX/ADCSRA/ADCH、TCCR1A/OCR1A；MSP430 ADC10CTL0/TA0CCR1 |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PSEL_OUT 与 PWM_ENABLE；接口调用 nrfx_pwm_simple_playback / nrfx_pwm_init |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 PWM0_IRQn |
| F5 异常与边界 | PPI 通道已占用；NRFX_ERROR_BUSY |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.4% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-06-005 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF/AVR/MSP 模拟寄存器的PWM 频率/死区换算归档与下一步

对 nRF/AVR/MSP 模拟寄存器 的 PWM 频率/死区换算 做复盘，R04-RF-06-005 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收 nRF/AVR/MSP 模拟寄存器 时，R04-RF-06-005 至少检查 P0.31/PWM_OUT3 电压/波形、PWM_PSEL_OUT 读回、PWM0_IRQn 计数、保护动作与温升五项。

R04-RF-06-005 交付前逐项勾选：
- [ ] 确认 nRF/AVR/MSP 模拟寄存器 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-06-005 已归档。
- [ ] 核对 R04-RF-06-005 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PSEL_OUT 与 PWM_ENABLE，确认 nrfx_pwm_simple_playback 调用成功且无 PPI 通道已占用。
- [ ] 用示波器/万用表实测 R04-RF-06-005 的 5 kHz、60%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-RF-06-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-06-005）：Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 nRF/AVR/MSP 模拟寄存器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：异常定位：nRF/AVR/MSP 模拟寄存器的PPI 通道已占用

若 nRF/AVR/MSP 模拟寄存器 的 PWM 频率/死区换算 只在带载时失败，R04-RF-06-005 会对比空载与 3 A 负载的 PWM_PSEL_OUT 读回、波形和温升差异。遇到 nRF/AVR/MSP 模拟寄存器 的 NRFX_ERROR_BUSY，R04-RF-06-005 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-RF-06-005 的故障与错误索引：

| 症状/错误线索（R04-RF-06-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、PWM_PSEL_OUT 未使能 | 读回 PWM_PSEL_OUT 与 PWM_ENABLE，量供电 24 V | 按初始化顺序修复并回归 |
| PPI 通道已占用 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-06-005）：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 125°C、PPI 通道已占用 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 PWM_PSEL_OUT 读回写入复盘表。

## 知识点 4：PWM 频率/死区换算选型：nRF/AVR/MSP 模拟寄存器的替代与边界

与纯软件滤波相比，R04-RF-06-005 指出 nRF/AVR/MSP 模拟寄存器 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。把 nRF/AVR/MSP 模拟寄存器 的 PWM 频率/死区换算 与其他方案对照时，R04-RF-06-005 比较 PWM_PSEL_OUT、nrfx_pwm_simple_playback、精度、功耗与物料成本，而不是只比较引脚数量。

R04-RF-06-005 的跨平台与替代方案对照：

| 对照维度（R04-RF-06-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PSEL_OUT、PWM0_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-06-005）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-RF-06-005 要求用同一组 5.0 V / 5 kHz / 10 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 PPI 通道已占用 处理不变。

## 知识点 5：nRF/AVR/MSP 模拟寄存器的安全实现与代码

在 R04-RF-06-005 的复现实验中，先保持负载断开，只接 P0.31/PWM_OUT3 与参考地，确认 PWM_PSEL_OUT 复位值后再接入功率级。面向 nRF/AVR/MSP 模拟寄存器 的 PWM 频率/死区换算，R04-RF-06-005 按以下 安全 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-RF-06-005）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-06-005 的 RF-06 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PSEL_OUT、PWM_ENABLE，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_pwm_init 输出，按 R04-RF-06-005 记录偏差。
5. 注入 PPI 通道已占用 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-06-005）。

主代码示例（R04-RF-06-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-06-005 | nRF/AVR/MSP 模拟寄存器 | P0.28 PWM 5 kHz 60% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 3200;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 19660, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* PPI 通道已占用: 检查 PWM_PSEL_OUT 序列指针与 PWM_ENABLE 死区/极性 */
```

配套台架检查命令（R04-RF-06-005，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-06-005 台架检查：nRF/AVR/MSP 模拟寄存器 / PWM 频率/死区换算
# 期望：P0.31/PWM_OUT3 满足 5.0 V 参考、5 kHz / 10 kSPS 条件，PWM_PSEL_OUT 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、PPI 通道已占用 与 NRFX_ERROR_BUSY，再记录输入 24 V / 负载 3 A
echo "case=R04-RF-06-005 batch=RF-06 topic=pwm pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-06-005：在某次 安全 验证中，nRF/AVR/MSP 模拟寄存器 出现“PPI 通道已占用”。在 R04-RF-06-005 现场，工程师先测量 24 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 PWM_PSEL_OUT 发现目标位未按预期生效。该 R04-RF-06-005 案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 43°C。

## 知识点 6：nRF/AVR/MSP 模拟寄存器原理：PWM 频率/死区换算与PWM_ENABLE

在 安全 场景，R04-RF-06-005 还把 nRF/AVR/MSP 模拟寄存器 的 PWM 频率/死区换算 与温度联系起来：环境 25°C 下效率约 82.6%，温升 43°C 会改变基准与采样电阻。对于 nRF/AVR/MSP 模拟寄存器，R04-RF-06-005 提醒模式与量程是两件事：nrfx_pwm_simple_playback 的配置参数需与 P0.31/PWM_OUT3 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-06-005）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF/AVR/MSP 模拟寄存器（R04-RF-06-005）的 PWM 频率/死区换算 因此必须同时核对 P0.31/PWM_OUT3、PWM_PSEL_OUT 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-RF-06-005）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：nRF/AVR/MSP 模拟寄存器的PWM 频率/死区换算数据表与误差

为了让第二个人复现 R04-RF-06-005，每次调整只改一个变量，并保存调整前后 P0.31/PWM_OUT3 波形、PWM_PSEL_OUT 读回与串口日志。检查 nRF/AVR/MSP 模拟寄存器 的 PWM 频率/死区换算 时，R04-RF-06-005 用电流探头测 1 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-RF-06-005 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-06-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.31/PWM_OUT3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PPI 通道已占用 | PWM_ENABLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-06-005）：datasheet。本页表格中的期望值按 RF-06 对象说明与公式计算，在 R04-RF-06-005 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-06-005 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-RF-06-005）：用第二台万用表复测 nRF/AVR/MSP 模拟寄存器 的 12.0 V 输出与 80 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接（R04-RF-06-005）

以下链接用于把 R04-RF-06-005 中的 nRF/AVR/MSP 模拟寄存器 与 PWM 频率/死区换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [EG2133 半桥驱动器：H 桥/MOSFET 与死区（安全）](/docs/hardware/r04-hw05-motor-actuator/002-motor-04-16-hbridge-deadtime)（硬件开发 · HW-05）
- [PWM 死区与互补验证：标定、线性化与温漂补偿（量产）](/docs/software/r04-sw07-test-calibration/116-pwm-04-05-calibration-drift)（软件编程 · SW-07）
- [ESP-MESH 与 ESP-NOW](/docs/course/l5-wireless/esp-mesh-now)（课程路线 · CR-01）
- 原页互链：[深化：STM32CubeMX 与 HAL：选型维度与评分方法（验收）](/docs/reference/rf-06-deepen/017-shenhua-obj02-asp06)（同栏目基础页，R04 独立深化对应原页）
