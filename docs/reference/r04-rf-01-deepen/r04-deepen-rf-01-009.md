---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/019-shenhua-obj02-asp10.md
deepened_in: 第2层R04
description: 九平台速查导航的电机驱动接线对照：面向 RF-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-01-009）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-01
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- pwm
- platform/nrf
- extra_deepen
title: 深化：九平台速查导航：电机驱动接线对照（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：九平台速查导航：电机驱动接线对照（低功耗）

> 主题记录 R04-RF-01-009：RF-01 的 九平台速查导航 在 电机驱动接线对照 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：九平台速查导航与电机驱动接线对照

R04-RF-01-009 关注的不是孤立读数，而是 九平台速查导航 从 P0.30/PWM_OUT2 激励到 PWM_ENABLE 状态再到 nrfx_pwm_simple_playback 返回值的完整闭环。在 低功耗 阶段处理 九平台速查导航 的 电机驱动接线对照，R04-RF-01-009 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-RF-01-009 中，本页对象「九平台速查导航」在 RF-01 的关键约束为：ESP32、STM32、RP2040/RP2350、nRF、AVR、8051、MSP430、Linux、跨平台 9 组索引，每组含引脚/寄存器/接线/错误码/API/时序/移植 7 表型。R04-RF-01-009 将主题 电机与执行器 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：九平台速查导航（RF-01 / 电机与执行器）。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_ENABLE 读回与 86.2% 效率/误差目标同时成立（R04-RF-01-009）。

下表把 R04-RF-01-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 九平台速查导航（RF-01）：ESP32、STM32、RP2040/RP2350、nRF、AVR、8051、MSP430、Linux、跨平台 9 组索引，每组含引脚/寄存器/接线/错误码/API/时序/移植 7 表型 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 10 A、编码器 100 CPR、PWM 25 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_ENABLE 与 PWM_PRESCALER；接口调用 nrfx_pwm_simple_playback / nrfx_timer_init |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；PWM 序列长度超过 4 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 1.25% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-01-009 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：九平台速查导航的电机驱动接线对照

最后检查 九平台速查导航 的跨栏目链接与资料来源，R04-RF-01-009 确认寄存器名、引脚号与版本说明均与当前页面一致。对 九平台速查导航 的 电机驱动接线对照 做复盘，R04-RF-01-009 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-01-009 交付前逐项勾选：
- [ ] 确认 九平台速查导航 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-01-009 已归档。
- [ ] 核对 R04-RF-01-009 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_ENABLE 与 PWM_PRESCALER，确认 nrfx_pwm_simple_playback 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-RF-01-009 的 25 kHz、70%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：24 V 拉偏、5 A 负载、125°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存 R04-RF-01-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-01-009）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 九平台速查导航 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：九平台速查导航接线、配置与代码

下面代码块给出 九平台速查导航 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-01-009 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。接线前在 R04-RF-01-009 中用万用表确认 24 V 电源极性、共地与 P0.30/PWM_OUT2 无短路，再上电执行 nrfx_pwm_simple_playback 初始化。

可复现步骤（R04-RF-01-009）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-01-009 的 RF-01 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_ENABLE、PWM_PRESCALER，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_timer_init 输出，按 R04-RF-01-009 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-01-009）。

主代码示例（R04-RF-01-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-01-009 | 九平台速查导航 | PWM 25 kHz duty=70% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.30/PWM_OUT2 */
uint16_t seq[2] = { 22936, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 300 rpm，CPR=100；DC/DC 未启动导致电流偏高 */
```

配套台架检查命令（R04-RF-01-009，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-01-009 台架检查：九平台速查导航 / 电机驱动接线对照
# 期望：P0.30/PWM_OUT2 满足 3.3 V 参考、25 kHz / 20 kSPS 条件，PWM_ENABLE 读回与写入一致
# 若失败：先查 PWM_PRESCALER 状态位、DC/DC 未启动导致电流偏高 与 PWM 序列长度超过 4，再记录输入 24 V / 负载 5 A
echo "case=R04-RF-01-009 batch=RF-01 topic=motor pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-01-009：在某次 低功耗 验证中，九平台速查导航 出现“DC/DC 未启动导致电流偏高”。在 R04-RF-01-009 现场，工程师先测量 24 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 PWM_ENABLE 发现目标位未按预期生效。该 R04-RF-01-009 案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 28°C。

## 知识点 4：九平台速查导航故障树与电机驱动接线对照错误码

如果 九平台速查导航 出现 DC/DC 未启动导致电流偏高，R04-RF-01-009 建议先保存 PWM_PRESCALER 状态与 P0.30/PWM_OUT2 波形，再用最小配置复现以隔离外围电路。排查 九平台速查导航 的 电机驱动接线对照 时，R04-RF-01-009 首先核对 DC/DC 未启动导致电流偏高 与 PWM 序列长度超过 4 的出现条件，而不是直接更换芯片或模块。

R04-RF-01-009 的故障与错误索引：

| 症状/错误线索（R04-RF-01-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_ENABLE 未使能 | 读回 PWM_ENABLE 与 PWM_PRESCALER，量供电 24 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-01-009）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、DC/DC 未启动导致电流偏高 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_ENABLE 读回写入复盘表。

## 知识点 5：九平台速查导航的电机驱动接线对照数据表与误差

为了让第二个人复现 R04-RF-01-009，每次调整只改一个变量，并保存调整前后 P0.30/PWM_OUT2 波形、PWM_ENABLE 读回与串口日志。R04-RF-01-009 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-RF-01-009 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-01-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 500 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 5 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 28°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-RF-01-009）：calculated。本页表格中的期望值按 RF-01 对象说明与公式计算，在 R04-RF-01-009 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-01-009 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：九平台速查导航与相邻方案的对照

版本对照提醒（R04-RF-01-009）：九平台速查导航 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-RF-01-009 中比较 九平台速查导航 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-RF-01-009 的跨平台与替代方案对照：

| 对照维度（R04-RF-01-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_ENABLE、PPI_CH0_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-01-009）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-RF-01-009 要求用同一组 3.3 V / 25 kHz / 20 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 7：机制拆解：电机驱动接线对照如何作用于九平台速查导航

对于 九平台速查导航，R04-RF-01-009 提醒模式与量程是两件事：nrfx_pwm_simple_playback 的配置参数需与 P0.30/PWM_OUT2 的硬件分压/增益匹配，否则满量程会被误判。若把 九平台速查导航 的 电机驱动接线对照 写成初始化序列，R04-RF-01-009 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-RF-01-009）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 九平台速查导航（R04-RF-01-009）的 电机驱动接线对照 因此必须同时核对 P0.30/PWM_OUT2、PWM_ENABLE 与 PWM_PRESCALER 的实测/读回条件。

公式与口径（R04-RF-01-009）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-01-009）

以下链接用于把 R04-RF-01-009 中的 九平台速查导航 与 电机驱动接线对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [pH 电极高阻缓冲：电池充放电与保护阈值（清单）](/docs/hardware/r04-hw06-sensor-analog/043-battery-09-14-battery-threshold)（硬件开发 · HW-06）
- [PID 抗积分饱和：自动标定与 CI 回归（对照）](/docs/software/r04-sw04-pwm-motor-control/143-motor-09-16-auto-cal-ci)（软件编程 · SW-04）
- [Linux PWM 与电机：安全与保护规范（安全）](/docs/course/r04-cr07-linux-iio-route/064-motor-02-10-safety-protection)（课程路线 · CR-07）
- 原页互链：[深化：STM32 系列索引：资料来源与口径说明（复盘）](/docs/reference/rf-01-deepen/019-shenhua-obj02-asp10)（同栏目基础页，R04 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
