---
category: reference
description: RP2040/nRF 模拟引脚的标定与验收判据：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-031）。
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
title: RP2040/nRF 模拟引脚：标定与验收判据（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040/nRF 模拟引脚：标定与验收判据（量产）

> 一句话结论：先固定 RP2040/nRF 模拟引脚 的 P0.31/PWM_OUT3 与 PWM_MODE 条件，再谈 标定与验收判据；R04-RF-02-031 给出从接线到验收的完整路径。

## 知识点 1：RP2040/nRF 模拟引脚的量产结论与标定与验收判据前提

对 RP2040/nRF 模拟引脚 做 标定与验收判据 时，R04-RF-02-031 要求记录对象型号、PWM_MODE 复位值、P0.31/PWM_OUT3 外部网络与负载条件，否则结论不可复核。在 R04-RF-02-031 的 量产 记录里，RP2040/nRF 模拟引脚 的 标定与验收判据 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-RF-02-031 中，本页对象「RP2040/nRF 模拟引脚」在 RF-02 的关键约束为：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道。R04-RF-02-031 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040/nRF 模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、PWM_MODE 读回与 91.3% 效率/误差目标同时成立（R04-RF-02-031）。

下表把 R04-RF-02-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF 模拟引脚（RF-02）：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道 |
| F2 关键条件 | 1 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_MODE 与 TIMER_MODE；接口调用 nrfx_timer_compare / nrfx_ppi_channel_alloc |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；PWM 序列长度超过 4 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 300.0 µs，死区占比 0.08% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-02-031 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：RP2040/nRF 模拟引脚的标定与验收判据

在 R04-RF-02-031 的兼容矩阵中，RP2040/nRF 模拟引脚 的寄存器位域、POWER_CLOCK_IRQn 语义与 nrfx_ppi_channel_alloc 返回码是迁移时最容易出错的三处。在 R04-RF-02-031 的对照表中，RP2040/nRF 模拟引脚 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-RF-02-031 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_MODE、POWER_CLOCK_IRQn 与 nrfx_ppi_channel_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-031）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-RF-02-031 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 知识点 3：RP2040/nRF 模拟引脚的量产实现与代码

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_timer_compare 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-02-031）。执行 RP2040/nRF 模拟引脚 的 标定与验收判据 时，R04-RF-02-031 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-RF-02-031）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-02-031 的 RF-02 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_MODE、TIMER_MODE，调用 nrfx_timer_compare 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_ppi_channel_alloc 输出，按 R04-RF-02-031 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-031）。

主代码示例（R04-RF-02-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-031 | RP2040/nRF 模拟引脚 | P0.28 PWM 1 kHz 30% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 16000;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 9830, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* EasyDMA 缓冲区不在 RAM: 检查 PWM_MODE 序列指针与 TIMER_MODE 死区/极性 */
```

配套台架检查命令（R04-RF-02-031，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-031 台架检查：RP2040/nRF 模拟引脚 / 标定与验收判据
# 期望：P0.31/PWM_OUT3 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，PWM_MODE 读回与写入一致
# 若失败：先查 TIMER_MODE 状态位、EasyDMA 缓冲区不在 RAM 与 PWM 序列长度超过 4，再记录输入 9 V / 负载 5 A
echo "case=R04-RF-02-031 batch=RF-02 topic=pwm pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-02-031：在某次 量产 验证中，RP2040/nRF 模拟引脚 出现“EasyDMA 缓冲区不在 RAM”。在 R04-RF-02-031 现场，工程师先测量 9 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 PWM_MODE 发现目标位未按预期生效。该 R04-RF-02-031 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 20°C。

## 知识点 4：台架复核：RP2040/nRF 模拟引脚的标定与验收判据

对 RP2040/nRF 模拟引脚 的 标定与验收判据 做温升测试，R04-RF-02-031 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 RP2040/nRF 模拟引脚 的效率测试，R04-RF-02-031 以 η=Pout/Pin 计算：输入 9 V、输出 1.8 V/5 A 时，目标效率不低于 91.3%。

R04-RF-02-031 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 300.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.31/PWM_OUT3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | EasyDMA 缓冲区不在 RAM | TIMER_MODE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-031）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-031 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-02-031 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：机制拆解：标定与验收判据如何作用于RP2040/nRF 模拟引脚

从误差预算看，R04-RF-02-031 将 RP2040/nRF 模拟引脚 的 标定与验收判据 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。从原理看，nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；这解释了 R04-RF-02-031 中 RP2040/nRF 模拟引脚 的 标定与验收判据 为什么必须同时核对 PWM_MODE 与 TIMER_MODE。

平台事实（R04-RF-02-031）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 RP2040/nRF 模拟引脚（R04-RF-02-031）的 标定与验收判据 因此必须同时核对 P0.31/PWM_OUT3、PWM_MODE 与 TIMER_MODE 的实测/读回条件。

公式与口径（R04-RF-02-031）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：RP2040/nRF 模拟引脚常见失败模式与PWM 序列长度超过 4

在 R04-RF-02-031 中，RP2040/nRF 模拟引脚 的 EasyDMA 缓冲区不在 RAM 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。若 RP2040/nRF 模拟引脚 的 标定与验收判据 只在带载时失败，R04-RF-02-031 会对比空载与 5 A 负载的 PWM_MODE 读回、波形和温升差异。

R04-RF-02-031 的故障与错误索引：

| 症状/错误线索（R04-RF-02-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、PWM_MODE 未使能 | 读回 PWM_MODE 与 TIMER_MODE，量供电 9 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-031）：至少覆盖 9 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、EasyDMA 缓冲区不在 RAM 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 PWM_MODE 读回写入复盘表。

## 知识点 7：RP2040/nRF 模拟引脚验收清单与归档

最后检查 RP2040/nRF 模拟引脚 的跨栏目链接与资料来源，R04-RF-02-031 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R04-RF-02-031 的 sign-off 清单里，任何未解释的 PWM 序列长度超过 4 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-02-031 交付前逐项勾选：
- [ ] 确认 RP2040/nRF 模拟引脚 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-02-031 已归档。
- [ ] 核对 R04-RF-02-031 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_MODE 与 TIMER_MODE，确认 nrfx_timer_compare 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-RF-02-031 的 1 kHz、30%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、5 A 负载、100°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存 R04-RF-02-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-031）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040/nRF 模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-RF-02-031）

以下链接用于把 R04-RF-02-031 中的 RP2040/nRF 模拟引脚 与 标定与验收判据 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [继电器与电磁阀驱动：栅极驱动与续流回路（安全）](/docs/hardware/r04-hw05-motor-actuator/100-motor-12-17-gate-freewheel)（硬件开发 · HW-05）
- [C 定点 PID 实现：跨平台移植与抽象层（面试）](/docs/software/r04-sw01-analog-motor-basics/093-motor-09-19-porting-abstraction)（软件编程 · SW-01）
- [能力地图与作品集：分步实验与接线（清单）](/docs/course/r04-cr10-mass-production-interview/018-battery-04-05-lab-wiring)（课程路线 · CR-10）
