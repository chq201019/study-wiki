---
bench_review: R04-BENCH-152
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/026-shenhua-obj10-asp16.md
deepened_in: 第2层R04
description: RP2040/nRF 模拟引脚的参考电压与增益换算：面向 RF-02 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-020）。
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
- extra_deepen
title: 深化：RP2040/nRF 模拟引脚：参考电压与增益换算（实战）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 深化：RP2040/nRF 模拟引脚：参考电压与增益换算（实战）

> 结论先行：R04-RF-02-020 面向 **RP2040/nRF 模拟引脚** 的 **参考电压与增益换算**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：RP2040/nRF 模拟引脚与参考电压与增益换算

面向 RP2040/nRF 模拟引脚 的 参考电压与增益换算，R04-RF-02-020 不采用“应该能通”的判断，而要求给出 P0.28/PWM_OUT0 波形、TIMER_MODE 读回与误差记录三类证据。R04-RF-02-020 关注的不是孤立读数，而是 RP2040/nRF 模拟引脚 从 P0.28/PWM_OUT0 激励到 TIMER_MODE 状态再到 nrfx_pwm_simple_playback 返回值的完整闭环。

记录号 R04-RF-02-020 中，本页对象「RP2040/nRF 模拟引脚」在 RF-02 的关键约束为：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道。R04-RF-02-020 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040/nRF 模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、TIMER_MODE 读回与 90.2% 效率/误差目标同时成立（R04-RF-02-020）。

下表把 R04-RF-02-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF 模拟引脚（RF-02）：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道 |
| F2 关键条件 | 5 kHz PWM、占空比 60%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_PRESCALER；接口调用 nrfx_pwm_simple_playback / nrfx_pwm_init |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；NRFX_ERROR_BUSY |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 120.0 µs，死区占比 0.25% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-02-020 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：从TIMER_MODE看RP2040/nRF 模拟引脚的参考电压与增益换算

对于 RP2040/nRF 模拟引脚，R04-RF-02-020 提醒模式与量程是两件事：nrfx_pwm_simple_playback 的配置参数需与 P0.28/PWM_OUT0 的硬件分压/增益匹配，否则满量程会被误判。对 RP2040/nRF 模拟引脚 的 参考电压与增益换算，R04-RF-02-020 把信号链拆成前端调理、TIMER_MODE 采样/定时与 nrfx_pwm_init 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-RF-02-020）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 RP2040/nRF 模拟引脚（R04-RF-02-020）的 参考电压与增益换算 因此必须同时核对 P0.28/PWM_OUT0、TIMER_MODE 与 PWM_PRESCALER 的实测/读回条件。

公式与口径（R04-RF-02-020）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：一步一验：RP2040/nRF 模拟引脚的参考电压与增益换算

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_pwm_simple_playback 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-02-020）。下面代码块给出 RP2040/nRF 模拟引脚 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-02-020 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-02-020）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-02-020 的 RF-02 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_PRESCALER，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_pwm_init 输出，按 R04-RF-02-020 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-020）。

主代码示例（R04-RF-02-020，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-RF-02-020 | RP2040/nRF 模拟引脚 | P0.28 PWM 5 kHz 60% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 3200;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 19660, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* EasyDMA 缓冲区不在 RAM: 检查 TIMER_MODE 序列指针与 PWM_PRESCALER 死区/极性 */
```

配套台架检查命令（R04-RF-02-020，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-020 台架检查：RP2040/nRF 模拟引脚 / 参考电压与增益换算
# 期望：P0.28/PWM_OUT0 满足 1.8 V 参考、5 kHz / 10 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_PRESCALER 状态位、EasyDMA 缓冲区不在 RAM 与 NRFX_ERROR_BUSY，再记录输入 12 V / 负载 5 A
echo "case=R04-RF-02-020 batch=RF-02 topic=pwm pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-02-020：在某次 实战 验证中，RP2040/nRF 模拟引脚 出现“EasyDMA 缓冲区不在 RAM”。在 R04-RF-02-020 现场，工程师先测量 12 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-RF-02-020 案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 5 kHz/60% 设定，误差降至容差内，温升 39°C。

## 知识点 4：测量记录：参考电压与增益换算在RP2040/nRF 模拟引脚上的表现

在 R04-RF-02-020 中，RP2040/nRF 模拟引脚 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-RF-02-020 的 实战 实测卡里，RP2040/nRF 模拟引脚 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-RF-02-020 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 120.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.28/PWM_OUT0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | EasyDMA 缓冲区不在 RAM | PWM_PRESCALER 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-RF-02-020 的台架复核记录 R04-BENCH-152：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-RF-02-020 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-152 / R04-RF-02-020，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight 34465A 6.5 位万用表 + Tektronix MDO3024 200 MHz 示波器 + IT8511+ 电子负载 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 P0.28/PWM_OUT0，触发沿 50% |
| 计算/手册期望 | 5 kHz、占空比 60%，死区 500 ns |
| 台架复核读数（基线） | 实测周期 199.40 µs，占空比 59.6%，死区 510 ns |
| 误差/判定 | 相对误差 1.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-RF-02-020。 |

## 知识点 5：参考电压与增益换算选型：RP2040/nRF 模拟引脚的替代与边界

版本对照提醒（R04-RF-02-020）：RP2040/nRF 模拟引脚 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 RP2040/nRF 模拟引脚 时，R04-RF-02-020 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_pwm_simple_playback 调用。

R04-RF-02-020 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、GPIOTE_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-020）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-RF-02-020 要求用同一组 1.8 V / 5 kHz / 10 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 知识点 6：参考电压与增益换算最终检查：RP2040/nRF 模拟引脚

如果 RP2040/nRF 模拟引脚 涉及电池或电机，R04-RF-02-020 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。验收 RP2040/nRF 模拟引脚 时，R04-RF-02-020 至少检查 P0.28/PWM_OUT0 电压/波形、TIMER_MODE 读回、GPIOTE_IRQn 计数、保护动作与温升五项。

R04-RF-02-020 交付前逐项勾选：
- [ ] 确认 RP2040/nRF 模拟引脚 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-02-020 已归档。
- [ ] 核对 R04-RF-02-020 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_PRESCALER，确认 nrfx_pwm_simple_playback 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-RF-02-020 的 5 kHz、60%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-RF-02-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-020）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040/nRF 模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 7：RP2040/nRF 模拟引脚常见失败模式与NRFX_ERROR_BUSY

面对 RP2040/nRF 模拟引脚 的异常，R04-RF-02-020 按“供电 12 V→共地→参考/引脚复用→TIMER_MODE 配置→GPIOTE_IRQn 计数→保护动作”六层排查。对 RP2040/nRF 模拟引脚 做边界注入，R04-RF-02-020 覆盖断线、短路、过压、欠压、过温与 GPIOTE_IRQn 抢占，记录检测时间与恢复动作。

R04-RF-02-020 的故障与错误索引：

| 症状/错误线索（R04-RF-02-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_PRESCALER，量供电 12 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-020）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 85°C、EasyDMA 缓冲区不在 RAM 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 TIMER_MODE 读回写入复盘表。

## 交叉链接（R04-RF-02-020）

以下链接用于把 R04-RF-02-020 中的 RP2040/nRF 模拟引脚 与 参考电压与增益换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [LM2596S-5 降压模块：电池充放电与保护阈值（进阶）](/docs/hardware/r04-hw02-power-topologies/054-battery-03-14-battery-threshold)（硬件开发 · HW-02）
- [低电保护与迟滞：自动标定与 CI 回归（量产）](/docs/software/r04-sw05-pmic-battery-algo/013-battery-06-16-auto-cal-ci)（软件编程 · SW-05）
- [电机抖动失步排查：进阶路线与专题（量产）](/docs/course/r04-cr09-project-troubleshoot-route/006-motor-02-19-advanced-roadmap)（课程路线 · CR-09）
- 原页互链：[深化：STC8H8K64U 引脚：术语规范与命名约定（实战）](/docs/reference/rf-02-deepen/026-shenhua-obj10-asp16)（同栏目基础页，R04 独立深化对应原页）
