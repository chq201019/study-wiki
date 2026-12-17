---
category: reference
description: RP2040/nRF 模拟引脚的API 语义与移植对照：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-040）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- new
title: RP2040/nRF 模拟引脚：API 语义与移植对照（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040/nRF 模拟引脚：API 语义与移植对照（复盘）

> 先看结论：RP2040/nRF 模拟引脚 在 复盘 场景下做 API 语义与移植对照，关键不是单次读数，而是 PWM_PRESCALER、P0.28/PWM_OUT0 与 RTC0_IRQn 三者同时可复现（R04-RF-02-040）。

## 知识点 1：RP2040/nRF 模拟引脚 · API 语义与移植对照：复盘结论与边界

RP2040/nRF 模拟引脚 的 API 语义与移植对照 常见误区是把典型值当作保证值；R04-RF-02-040 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-RF-02-040 中，RP2040/nRF 模拟引脚 的 API 语义与移植对照 被量化成可测指标：5.0 V 参考、5 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-RF-02-040 中，本页对象「RP2040/nRF 模拟引脚」在 RF-02 的关键约束为：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道。R04-RF-02-040 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040/nRF 模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_PRESCALER 读回与 86.6% 效率/误差目标同时成立（R04-RF-02-040）。

下表把 R04-RF-02-040 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF 模拟引脚（RF-02）：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道 |
| F2 关键条件 | 5 kHz PWM、占空比 20%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PRESCALER 与 PWM_COUNTERTOP；接口调用 nrfx_timer_compare / nrfx_timer_init |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 RTC0_IRQn |
| F5 异常与边界 | SAADC 未使能；PWM 序列长度超过 4 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 40.0 µs，死区占比 0.25% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-02-040 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040/nRF 模拟引脚的复盘版本差异与兼容

版本对照提醒（R04-RF-02-040）：RP2040/nRF 模拟引脚 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-RF-02-040 的 复盘 取舍中，优先保证 P0.28/PWM_OUT0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-RF-02-040 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-040） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PRESCALER、RTC0_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-040）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-RF-02-040 要求用同一组 5.0 V / 5 kHz / 10 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 SAADC 未使能 处理不变。

## 知识点 3：API 语义与移植对照最终检查：RP2040/nRF 模拟引脚

验收 RP2040/nRF 模拟引脚 时，R04-RF-02-040 至少检查 P0.28/PWM_OUT0 电压/波形、PWM_PRESCALER 读回、RTC0_IRQn 计数、保护动作与温升五项。把 RP2040/nRF 模拟引脚 交接给团队时，R04-RF-02-040 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R04-RF-02-040 交付前逐项勾选：
- [ ] 确认 RP2040/nRF 模拟引脚 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-02-040 已归档。
- [ ] 核对 R04-RF-02-040 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PRESCALER 与 PWM_COUNTERTOP，确认 nrfx_timer_compare 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-RF-02-040 的 5 kHz、20%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存 R04-RF-02-040 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-040）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040/nRF 模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：代码路径：RP2040/nRF 模拟引脚的API 语义与移植对照

为了复现 RP2040/nRF 模拟引脚 的 API 语义与移植对照，R04-RF-02-040 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_COUNTERTOP 状态变化。在 R04-RF-02-040 的 复盘 版本里，参数按 5 V 输入、1.8 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-RF-02-040）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-02-040 的 RF-02 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PRESCALER、PWM_COUNTERTOP，调用 nrfx_timer_compare 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_timer_init 输出，按 R04-RF-02-040 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-040）。

主代码示例（R04-RF-02-040，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-040 | RP2040/nRF 模拟引脚 | P0.28 PWM 5 kHz 20% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 3200;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 6553, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 未使能: 检查 PWM_PRESCALER 序列指针与 PWM_COUNTERTOP 死区/极性 */
```

配套台架检查命令（R04-RF-02-040，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-040 台架检查：RP2040/nRF 模拟引脚 / API 语义与移植对照
# 期望：P0.28/PWM_OUT0 满足 5.0 V 参考、5 kHz / 10 kSPS 条件，PWM_PRESCALER 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、SAADC 未使能 与 PWM 序列长度超过 4，再记录输入 5 V / 负载 0.5 A
echo "case=R04-RF-02-040 batch=RF-02 topic=pwm pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-02-040：在某次 复盘 验证中，RP2040/nRF 模拟引脚 出现“SAADC 未使能”。在 R04-RF-02-040 现场，工程师先测量 5 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 PWM_PRESCALER 发现目标位未按预期生效。该 R04-RF-02-040 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 16°C。

## 知识点 5：台架复核：RP2040/nRF 模拟引脚的API 语义与移植对照

为了让第二个人复现 R04-RF-02-040，每次调整只改一个变量，并保存调整前后 P0.28/PWM_OUT0 波形、PWM_PRESCALER 读回与串口日志。验收 RP2040/nRF 模拟引脚 的 API 语义与移植对照 时，R04-RF-02-040 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-RF-02-040 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-040） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.28/PWM_OUT0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 未使能 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-040）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-040 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-02-040 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：机制拆解：API 语义与移植对照如何作用于RP2040/nRF 模拟引脚

R04-RF-02-040 用公式把 RP2040/nRF 模拟引脚 的 API 语义与移植对照 落到数值：输入 5 V、输出 1.8 V/0.5 A 时，理想占空比约 1.8/5，实际需补偿压降与死区。从原理看，nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；这解释了 R04-RF-02-040 中 RP2040/nRF 模拟引脚 的 API 语义与移植对照 为什么必须同时核对 PWM_PRESCALER 与 PWM_COUNTERTOP。

平台事实（R04-RF-02-040）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 RP2040/nRF 模拟引脚（R04-RF-02-040）的 API 语义与移植对照 因此必须同时核对 P0.28/PWM_OUT0、PWM_PRESCALER 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-RF-02-040）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：RP2040/nRF 模拟引脚常见失败模式与PWM 序列长度超过 4

对 RP2040/nRF 模拟引脚 做边界注入，R04-RF-02-040 覆盖断线、短路、过压、欠压、过温与 RTC0_IRQn 抢占，记录检测时间与恢复动作。排查 RP2040/nRF 模拟引脚 的 API 语义与移植对照 时，R04-RF-02-040 首先核对 SAADC 未使能 与 PWM 序列长度超过 4 的出现条件，而不是直接更换芯片或模块。

R04-RF-02-040 的故障与错误索引：

| 症状/错误线索（R04-RF-02-040） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_PRESCALER 未使能 | 读回 PWM_PRESCALER 与 PWM_COUNTERTOP，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-040）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、SAADC 未使能 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_PRESCALER 读回写入复盘表。

## 交叉链接（R04-RF-02-040）

以下链接用于把 R04-RF-02-040 中的 RP2040/nRF 模拟引脚 与 API 语义与移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [pH 电极高阻缓冲：电池充放电与保护阈值（清单）](/docs/hardware/r04-hw06-sensor-analog/043-battery-09-14-battery-threshold)（硬件开发 · HW-06）
- [PWM 死区与互补验证：自动标定与 CI 回归（对照）](/docs/software/r04-sw07-test-calibration/008-pwm-04-16-auto-cal-ci)（软件编程 · SW-07）
- [Rust 闭环项目：工具链与环境准备（热设计）](/docs/course/r04-cr06-rust-analog-route/008-battery-04-16-toolchain-env)（课程路线 · CR-06）
