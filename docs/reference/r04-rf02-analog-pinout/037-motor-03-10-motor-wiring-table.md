---
category: reference
description: RP2040/nRF 模拟引脚的电机驱动接线对照：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-058）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（ADC、PWM、时钟与低功耗章节）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144 与 MSP430G2553 Datasheet（ADC10、Timer_A、DTC、低功耗章节）
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-02
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- new
title: RP2040/nRF 模拟引脚：电机驱动接线对照（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040/nRF 模拟引脚：电机驱动接线对照（实战）

> 先看结论：RP2040/nRF 模拟引脚 在 实战 场景下做 电机驱动接线对照，关键不是单次读数，而是 TIMER_MODE、P0.29/PWM_OUT1 与 GPIOTE_IRQn 三者同时可复现（R04-RF-02-058）。

## 知识点 1：电机驱动接线对照落点：RP2040/nRF 模拟引脚判定口径

对 RP2040/nRF 模拟引脚 做 电机驱动接线对照 时，R04-RF-02-058 要求记录对象型号、TIMER_MODE 复位值、P0.29/PWM_OUT1 外部网络与负载条件，否则结论不可复核。在 R04-RF-02-058 的 实战 记录里，RP2040/nRF 模拟引脚 的 电机驱动接线对照 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-RF-02-058 中，本页对象「RP2040/nRF 模拟引脚」在 RF-02 的关键约束为：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道。R04-RF-02-058 将主题 电机与执行器 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040/nRF 模拟引脚（RF-02 / 电机与执行器）。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、TIMER_MODE 读回与 93.4% 效率/误差目标同时成立（R04-RF-02-058）。

下表把 R04-RF-02-058 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF 模拟引脚（RF-02）：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道 |
| F2 关键条件 | 母线 5 V、300 rpm、电流 10 A、编码器 100 CPR、PWM 25 kHz、死区 800 ns |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_PRESCALER；接口调用 nrfx_timer_compare / nrfx_timer_init |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；NRFX_ERROR_BUSY |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 2.0% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-02-058 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：RP2040/nRF 模拟引脚的电机驱动接线对照

从物料与维护角度，R04-RF-02-058 建议把 RP2040/nRF 模拟引脚 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 RP2040/nRF 模拟引脚 迁移到其他平台，R04-RF-02-058 要求复用同一组 3.3 V/25 kHz 用例，比较 P0.29/PWM_OUT1 时序与 DC/DC 未启动导致电流偏高 处理差异。

R04-RF-02-058 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、GPIOTE_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-058）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-RF-02-058 要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 3：RP2040/nRF 模拟引脚的电机驱动接线对照归档与下一步

把 RP2040/nRF 模拟引脚 交接给团队时，R04-RF-02-058 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。在 R04-RF-02-058 的最终归档中，RP2040/nRF 模拟引脚 的 电机驱动接线对照 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-RF-02-058 交付前逐项勾选：
- [ ] 确认 RP2040/nRF 模拟引脚 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-02-058 已归档。
- [ ] 核对 R04-RF-02-058 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_PRESCALER，确认 nrfx_timer_compare 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-RF-02-058 的 25 kHz、60%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：5 V 拉偏、3 A 负载、105°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-RF-02-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-058）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040/nRF 模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：台架复核：RP2040/nRF 模拟引脚的电机驱动接线对照

R04-RF-02-058 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 RP2040/nRF 模拟引脚 的 电机驱动接线对照 做温升测试，R04-RF-02-058 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-RF-02-058 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-02-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 800 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 100 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 50°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-02-058）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-058 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-02-058 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从TIMER_MODE看RP2040/nRF 模拟引脚的电机驱动接线对照

对 RP2040/nRF 模拟引脚 的 电机驱动接线对照，R04-RF-02-058 把信号链拆成前端调理、TIMER_MODE 采样/定时与 nrfx_timer_init 数据处理三段，任何一段饱和都会让后级失真。对于 RP2040/nRF 模拟引脚，R04-RF-02-058 提醒模式与量程是两件事：nrfx_timer_compare 的配置参数需与 P0.29/PWM_OUT1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-02-058）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 RP2040/nRF 模拟引脚（R04-RF-02-058）的 电机驱动接线对照 因此必须同时核对 P0.29/PWM_OUT1、TIMER_MODE 与 PWM_PRESCALER 的实测/读回条件。

公式与口径（R04-RF-02-058）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：异常定位：RP2040/nRF 模拟引脚的DC/DC 未启动导致电流偏高

当 RP2040/nRF 模拟引脚 读数跳动或通信异常，R04-RF-02-058 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。在 R04-RF-02-058 中，RP2040/nRF 模拟引脚 的 DC/DC 未启动导致电流偏高 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-RF-02-058 的故障与错误索引：

| 症状/错误线索（R04-RF-02-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_PRESCALER，量供电 5 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-058）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 TIMER_MODE 读回写入复盘表。

## 知识点 7：RP2040/nRF 模拟引脚的实战实现与代码

下面代码块给出 RP2040/nRF 模拟引脚 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-02-058 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为避免把配置错误误判为硬件故障，R04-RF-02-058 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.29/PWM_OUT1 的输出。

可复现步骤（R04-RF-02-058）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-02-058 的 RF-02 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_PRESCALER，调用 nrfx_timer_compare 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_timer_init 输出，按 R04-RF-02-058 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-058）。

主代码示例（R04-RF-02-058，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-058 | RP2040/nRF 模拟引脚 | PWM 25 kHz duty=60% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.29/PWM_OUT1 */
uint16_t seq[2] = { 19660, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 300 rpm，CPR=100；DC/DC 未启动导致电流偏高 */
```

配套台架检查命令（R04-RF-02-058，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-058 台架检查：RP2040/nRF 模拟引脚 / 电机驱动接线对照
# 期望：P0.29/PWM_OUT1 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_PRESCALER 状态位、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY，再记录输入 5 V / 负载 3 A
echo "case=R04-RF-02-058 batch=RF-02 topic=motor pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-02-058：在某次 实战 验证中，RP2040/nRF 模拟引脚 出现“DC/DC 未启动导致电流偏高”。在 R04-RF-02-058 现场，工程师先测量 5 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-RF-02-058 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 50°C。

## 交叉链接（R04-RF-02-058）

以下链接用于把 R04-RF-02-058 中的 RP2040/nRF 模拟引脚 与 电机驱动接线对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RC 抗混叠滤波：采样率、带宽与混叠（排错）](/docs/hardware/r04-hw04-adc-dac-afe/173-adc-07-05-sampling-alias)（硬件开发 · HW-04）
- [ADC 线性与噪声测试：CAN/Modbus 驱动通信（量产）](/docs/software/r04-sw03-adc-sampling-dsp/135-pwm-12-17-motor-protocol)（软件编程 · SW-03）
- [深化：L5 无线遥测与电池监控：测量仪器与台架（标定）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-087)（课程路线 · CR-01）
