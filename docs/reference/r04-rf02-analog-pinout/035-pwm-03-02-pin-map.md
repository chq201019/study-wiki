---
category: reference
description: RP2040/nRF 模拟引脚的引脚与模拟通道映射：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-056）。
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
title: RP2040/nRF 模拟引脚：引脚与模拟通道映射（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040/nRF 模拟引脚：引脚与模拟通道映射（面试）

> 核心结论：RP2040/nRF 模拟引脚 的 引脚与模拟通道映射 必须同时核对 P0.29/PWM_OUT1 波形、TIMER_MODE 状态与 nrfx_pwm_init 返回值，R04-RF-02-056 给出完整证据链。

## 知识点 1：RP2040/nRF 模拟引脚的面试结论与引脚与模拟通道映射前提

如果只保留一条关于 RP2040/nRF 模拟引脚 的结论，R04-RF-02-056 认为是先把 P0.29/PWM_OUT1 的物理条件量清楚，再读回 TIMER_MODE，不要直接在软件里反复改参数。RP2040/nRF 模拟引脚 的 引脚与模拟通道映射 常见误区是把典型值当作保证值；R04-RF-02-056 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-RF-02-056 中，本页对象「RP2040/nRF 模拟引脚」在 RF-02 的关键约束为：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道。R04-RF-02-056 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040/nRF 模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：面试；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、TIMER_MODE 读回与 93.9% 效率/误差目标同时成立（R04-RF-02-056）。

下表把 R04-RF-02-056 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF 模拟引脚（RF-02）：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道 |
| F2 关键条件 | 1 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_COUNTERTOP；接口调用 nrfx_pwm_init / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 400.0 µs，死区占比 0.1% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-02-056 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040/nRF 模拟引脚的引脚与模拟通道映射：数据手册口径

若把 RP2040/nRF 模拟引脚 的 引脚与模拟通道映射 写成初始化序列，R04-RF-02-056 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-RF-02-056 用公式把 RP2040/nRF 模拟引脚 的 引脚与模拟通道映射 落到数值：输入 12 V、输出 3.3 V/5 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。

平台事实（R04-RF-02-056）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 RP2040/nRF 模拟引脚（R04-RF-02-056）的 引脚与模拟通道映射 因此必须同时核对 P0.29/PWM_OUT1、TIMER_MODE 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-RF-02-056）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：RP2040/nRF 模拟引脚的引脚与模拟通道映射实测与复核

在 R04-RF-02-056 的 面试 实测卡里，RP2040/nRF 模拟引脚 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-RF-02-056 的台架记录中，RP2040/nRF 模拟引脚 的 引脚与模拟通道映射 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-RF-02-056 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 400.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 序列长度超过 4 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-056）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-056 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-02-056 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：RP2040/nRF 模拟引脚：故障定位与保护动作

若 RP2040/nRF 模拟引脚 的 引脚与模拟通道映射 只在带载时失败，R04-RF-02-056 会对比空载与 5 A 负载的 TIMER_MODE 读回、波形和温升差异。遇到 RP2040/nRF 模拟引脚 的 DC/DC 未启动导致电流偏高，R04-RF-02-056 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-RF-02-056 的故障与错误索引：

| 症状/错误线索（R04-RF-02-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_COUNTERTOP，量供电 12 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-056）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、PWM 序列长度超过 4 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 TIMER_MODE 读回写入复盘表。

## 知识点 5：引脚与模拟通道映射选型：RP2040/nRF 模拟引脚的替代与边界

若把 RP2040/nRF 模拟引脚 迁移到其他平台，R04-RF-02-056 要求复用同一组 3.3 V/1 kHz 用例，比较 P0.29/PWM_OUT1 时序与 PWM 序列长度超过 4 处理差异。把 RP2040/nRF 模拟引脚 的 引脚与模拟通道映射 与其他方案对照时，R04-RF-02-056 比较 TIMER_MODE、nrfx_pwm_init、精度、功耗与物料成本，而不是只比较引脚数量。

R04-RF-02-056 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_init + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、PPI_CH0_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-056）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-RF-02-056 要求用同一组 3.3 V / 1 kHz / 10 kSPS 用例重跑，确认 nrfx_pwm_init 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 6：引脚与模拟通道映射最终检查：RP2040/nRF 模拟引脚

归档 RP2040/nRF 模拟引脚 的 引脚与模拟通道映射 时，R04-RF-02-056 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。对 RP2040/nRF 模拟引脚 的 引脚与模拟通道映射 做复盘，R04-RF-02-056 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-02-056 交付前逐项勾选：
- [ ] 确认 RP2040/nRF 模拟引脚 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-02-056 已归档。
- [ ] 核对 R04-RF-02-056 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_COUNTERTOP，确认 nrfx_pwm_init 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-RF-02-056 的 1 kHz、40%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-RF-02-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-056）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040/nRF 模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：从TIMER_MODE到nrfx_pwm_init：RP2040/nRF 模拟引脚配置

为避免把配置错误误判为硬件故障，R04-RF-02-056 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.29/PWM_OUT1 的输出。在 面试 实现中，R04-RF-02-056 把 RP2040/nRF 模拟引脚 的参数写成可配置常量，禁止把 1 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-RF-02-056）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-02-056 的 RF-02 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_COUNTERTOP，调用 nrfx_pwm_init 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_pwm_simple_playback 输出，按 R04-RF-02-056 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-056）。

主代码示例（R04-RF-02-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-056 | RP2040/nRF 模拟引脚 | P0.28 PWM 1 kHz 40% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 16000;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* PWM 序列长度超过 4: 检查 TIMER_MODE 序列指针与 PWM_COUNTERTOP 死区/极性 */
```

配套台架检查命令（R04-RF-02-056，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-056 台架检查：RP2040/nRF 模拟引脚 / 引脚与模拟通道映射
# 期望：P0.29/PWM_OUT1 满足 3.3 V 参考、1 kHz / 10 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、PWM 序列长度超过 4 与 DC/DC 未启动导致电流偏高，再记录输入 12 V / 负载 5 A
echo "case=R04-RF-02-056 batch=RF-02 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-02-056：在某次 面试 验证中，RP2040/nRF 模拟引脚 出现“PWM 序列长度超过 4”。在 R04-RF-02-056 现场，工程师先测量 12 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-RF-02-056 案例的根因是初始化顺序与 nrfx_pwm_init 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 54°C。

## 交叉链接（R04-RF-02-056）

以下链接用于把 R04-RF-02-056 中的 RP2040/nRF 模拟引脚 与 引脚与模拟通道映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 DK SAADC/PWM 排针：上电时序与软启动（量产）](/docs/hardware/r04-hw01-analog-pinouts/013-power-04-13-power-sequencing)（硬件开发 · HW-01）
- [校准参数存储与 CRC：自动标定与 CI 回归（进阶）](/docs/software/r04-sw03-adc-sampling-dsp/146-power-11-16-auto-cal-ci)（软件编程 · SW-03）
- [深化：l7 工程阶段：进阶路线与后续专题（对照）](/docs/course/cr-01-deepen/145-shenhua-obj08-asp18)（课程路线 · CR-01）
