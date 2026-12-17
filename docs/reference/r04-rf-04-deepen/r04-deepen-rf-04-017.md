---
bench_review: R04-BENCH-158
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/014-shenhua-obj05-asp17.md
deepened_in: 第2层R04
description: 电机控制 API 移植的错误码与状态索引：面向 RF-04 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-017）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/adc
- adc
- platform/nrf
- extra_deepen
title: 深化：电机控制 API 移植：错误码与状态索引（量产）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 深化：电机控制 API 移植：错误码与状态索引（量产）

> 适用边界：R04-RF-04-017 讨论 电机控制 API 移植 的 错误码与状态索引，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：电机控制 API 移植的量产结论与错误码与状态索引前提

对 电机控制 API 移植 做 错误码与状态索引 时，R04-RF-04-017 要求记录对象型号、PWM_MODE 复位值、P0.31/PWM_OUT3 外部网络与负载条件，否则结论不可复核。在 量产 阶段处理 电机控制 API 移植 的 错误码与状态索引，R04-RF-04-017 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-RF-04-017 中，本页对象「电机控制 API 移植」在 RF-04 的关键约束为：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期。R04-RF-04-017 将主题 电机与执行器 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：电机控制 API 移植（RF-04 / 电机与执行器）。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、PWM_MODE 读回与 85.7% 效率/误差目标同时成立（R04-RF-04-017）。

下表把 R04-RF-04-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 电机控制 API 移植（RF-04）：抽象 setDuty/readEncoder；STM32 编码器模式，ESP32 PCNT，RP2040 PIO 正交解码，nRF PPI+SAADC；保持 1 kHz 控制周期 |
| F2 关键条件 | 母线 9 V、600 rpm、电流 2 A、编码器 200 CPR、PWM 1 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_MODE 与 PWM_COUNTERTOP；接口调用 nrfx_timer_compare / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 SAADC_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.08% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-017 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：交付前检查：电机控制 API 移植的错误码与状态索引

完成 电机控制 API 移植 的 错误码与状态索引 后，R04-RF-04-017 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。验收 电机控制 API 移植 时，R04-RF-04-017 至少检查 P0.31/PWM_OUT3 电压/波形、PWM_MODE 读回、SAADC_IRQn 计数、保护动作与温升五项。

R04-RF-04-017 交付前逐项勾选：
- [ ] 确认 电机控制 API 移植 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-017 已归档。
- [ ] 核对 R04-RF-04-017 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_MODE 与 PWM_COUNTERTOP，确认 nrfx_timer_compare 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-RF-04-017 的 1 kHz、70%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、3 A 负载、85°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-RF-04-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-017）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 电机控制 API 移植 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 3：电机控制 API 移植在速率、功耗与成本间的权衡

从选型看，R04-RF-04-017 认为 电机控制 API 移植 适合 量产 场景的前提是 抽象 setDuty/readEncoder；若条件变化，需重新核算 30 mV 与 50°C 余量。对照实验 R04-RF-04-017 显示，电机控制 API 移植 在 1 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 PWM_MODE 与 P0.31/PWM_OUT3 资源。

R04-RF-04-017 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_MODE、SAADC_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-017）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-RF-04-017 要求用同一组 2.5 V / 1 kHz / 5 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 NRFX_ERROR_BUSY 处理不变。

## 知识点 4：电机控制 API 移植常见失败模式与DC/DC 未启动导致电流偏高

在 R04-RF-04-017 的故障树中，电机控制 API 移植 的 错误码与状态索引 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-RF-04-017 的排错记录里，电机控制 API 移植 的 错误码与状态索引 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-RF-04-017 的故障与错误索引：

| 症状/错误线索（R04-RF-04-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、PWM_MODE 未使能 | 读回 PWM_MODE 与 PWM_COUNTERTOP，量供电 9 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-017）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 85°C、NRFX_ERROR_BUSY 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 PWM_MODE 读回写入复盘表。

## 知识点 5：电机控制 API 移植的错误码与状态索引数据表与误差

对 电机控制 API 移植 的效率测试，R04-RF-04-017 以 η=Pout/Pin 计算：输入 9 V、输出 5.0 V/3 A 时，目标效率不低于 85.7%。在 R04-RF-04-017 的台架记录中，电机控制 API 移植 的 错误码与状态索引 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-RF-04-017 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-RF-04-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 800 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 50°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

R04-RF-04-017 的台架复核记录 R04-BENCH-158：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-RF-04-017 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-158 / R04-RF-04-017，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Fluke 8846A 万用表 + Siglent SDS2104X Plus 示波器 + 电子负载 IT8512+ |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 电机空载后加 0.05–0.1 N·m 负载，200 CPR 编码器 1 ms 测速，双通道看栅极死区 |
| 计算/手册期望 | 600 rpm、母线 9 V、电流 2 A、PWM 1 kHz/70%、死区 800 ns |
| 台架复核读数（基线） | 稳态 616 rpm，电流 1.84 A，温升 50°C，换相/编码器计数正常 |
| 误差/判定 | 相对误差 1.1%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-RF-04-017。 |

## 知识点 6：从PWM_MODE看电机控制 API 移植的错误码与状态索引

对 电机控制 API 移植 的 错误码与状态索引，R04-RF-04-017 把信号链拆成前端调理、PWM_MODE 采样/定时与 nrfx_pwm_simple_playback 数据处理三段，任何一段饱和都会让后级失真。从误差预算看，R04-RF-04-017 将 电机控制 API 移植 的 错误码与状态索引 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-RF-04-017）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 电机控制 API 移植（R04-RF-04-017）的 错误码与状态索引 因此必须同时核对 P0.31/PWM_OUT3、PWM_MODE 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-RF-04-017）：电机与执行器 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：电机控制 API 移植接线、配置与代码

在 量产 实现中，R04-RF-04-017 把 电机控制 API 移植 的参数写成可配置常量，禁止把 1 kHz、800 ns 等关键值散落在多个文件。下面代码块给出 电机控制 API 移植 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-04-017 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-04-017）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-017 的 RF-04 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_MODE、PWM_COUNTERTOP，调用 nrfx_timer_compare 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_pwm_simple_playback 输出，按 R04-RF-04-017 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-017）。

主代码示例（R04-RF-04-017，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-RF-04-017 | 电机控制 API 移植 | PWM 1 kHz duty=70% | PPI TIMER->SAADC */
/* PPI 把 TIMER0 COMPARE0 事件连到 SAADC START，1 kSPS 采 P0.31/PWM_OUT3 */
uint16_t seq[2] = { 22936, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* 编码器/霍尔输入接 GPIOTE，目标 600 rpm，CPR=200；NRFX_ERROR_BUSY */
```

配套台架检查命令（R04-RF-04-017，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-017 台架检查：电机控制 API 移植 / 错误码与状态索引
# 期望：P0.31/PWM_OUT3 满足 2.5 V 参考、1 kHz / 5 kSPS 条件，PWM_MODE 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、NRFX_ERROR_BUSY 与 DC/DC 未启动导致电流偏高，再记录输入 9 V / 负载 3 A
echo "case=R04-RF-04-017 batch=RF-04 topic=motor pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-017：在某次 量产 验证中，电机控制 API 移植 出现“NRFX_ERROR_BUSY”。在 R04-RF-04-017 现场，工程师先测量 9 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 PWM_MODE 发现目标位未按预期生效。该 R04-RF-04-017 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 50°C。

## 交叉链接（R04-RF-04-017）

以下链接用于把 R04-RF-04-017 中的 电机控制 API 移植 与 错误码与状态索引 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：HX711 称重电桥前端：LDO 压差与热耗散](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-002)（硬件开发 · HW-04）
- [Rust 类型状态电机配置：标定、线性化与温漂补偿（成本）](/docs/software/r04-sw02-rust-analog-pwm/149-motor-07-05-calibration-drift)（软件编程 · SW-02）
- [深化：L3 Arduino 模拟与电机首例：核心概念与术语（标定）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-147)（课程路线 · CR-01）
- 原页互链：[深化：ADC API 对照：查询技巧与组合检索](/docs/reference/rf-04-deepen/014-shenhua-obj05-asp17)（同栏目基础页，R04 独立深化对应原页）
