---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/019-shenhua-obj05-asp29.md
deepened_in: 第2层R04
description: RP2040/nRF 模拟引脚的故障排查树：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-011）。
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
title: 深化：RP2040/nRF 模拟引脚：故障排查树（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RP2040/nRF 模拟引脚：故障排查树（验收）

> 适用边界：R04-RF-02-011 讨论 RP2040/nRF 模拟引脚 的 故障排查树，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：RP2040/nRF 模拟引脚 · 故障排查树：验收结论与边界

R04-RF-02-011 关注的不是孤立读数，而是 RP2040/nRF 模拟引脚 从 P0.29/PWM_OUT1 激励到 PWM_SEQ_PTR 状态再到 nrfx_pwm_init 返回值的完整闭环。开始 RP2040/nRF 模拟引脚 的 故障排查树 之前，R04-RF-02-011 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-RF-02-011 中，本页对象「RP2040/nRF 模拟引脚」在 RF-02 的关键约束为：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道。R04-RF-02-011 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040/nRF 模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_SEQ_PTR 读回与 89.5% 效率/误差目标同时成立（R04-RF-02-011）。

下表把 R04-RF-02-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF 模拟引脚（RF-02）：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道 |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_SEQ_PTR 与 PWM_PSEL_OUT；接口调用 nrfx_pwm_init / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 PWM0_IRQn |
| F5 异常与边界 | SAADC 输入超量程；SAADC 校准失败 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 1.6% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-02-011 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040/nRF 模拟引脚原理：故障排查树与PWM_PSEL_OUT

R04-RF-02-011 给出的 RP2040/nRF 模拟引脚 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 10 kSPS 与 20 kHz 核算。nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；因此在 R04-RF-02-011 中检查 RP2040/nRF 模拟引脚 时，P0.29/PWM_OUT1 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-RF-02-011）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 RP2040/nRF 模拟引脚（R04-RF-02-011）的 故障排查树 因此必须同时核对 P0.29/PWM_OUT1、PWM_SEQ_PTR 与 PWM_PSEL_OUT 的实测/读回条件。

公式与口径（R04-RF-02-011）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：故障排查树最终检查：RP2040/nRF 模拟引脚

对 RP2040/nRF 模拟引脚 的 故障排查树 做复盘，R04-RF-02-011 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 RP2040/nRF 模拟引脚 的 故障排查树 时，R04-RF-02-011 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-RF-02-011 交付前逐项勾选：
- [ ] 确认 RP2040/nRF 模拟引脚 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-02-011 已归档。
- [ ] 核对 R04-RF-02-011 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_SEQ_PTR 与 PWM_PSEL_OUT，确认 nrfx_pwm_init 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-RF-02-011 的 20 kHz、40%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：12 V 拉偏、2 A 负载、85°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-RF-02-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-011）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040/nRF 模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：移植视角：故障排查树的另一种实现

在 R04-RF-02-011 的兼容矩阵中，RP2040/nRF 模拟引脚 的寄存器位域、PWM0_IRQn 语义与 nrfx_pwm_simple_playback 返回码是迁移时最容易出错的三处。版本对照提醒（R04-RF-02-011）：RP2040/nRF 模拟引脚 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-RF-02-011 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_init + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_SEQ_PTR、PWM0_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-011）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-RF-02-011 要求用同一组 2.5 V / 20 kHz / 10 kSPS 用例重跑，确认 nrfx_pwm_init 行为与 SAADC 输入超量程 处理不变。

## 知识点 5：示波器/万用表下的RP2040/nRF 模拟引脚

在 R04-RF-02-011 的复核表中，RP2040/nRF 模拟引脚 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。检查 RP2040/nRF 模拟引脚 的 故障排查树 时，R04-RF-02-011 用电流探头测 0.5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-RF-02-011 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 输入超量程 | PWM_PSEL_OUT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-011）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-011 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-02-011 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：RP2040/nRF 模拟引脚的验收实现与代码

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_pwm_init 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-02-011）。面向 RP2040/nRF 模拟引脚 的 故障排查树，R04-RF-02-011 按以下 验收 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-RF-02-011）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-02-011 的 RF-02 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_SEQ_PTR、PWM_PSEL_OUT，调用 nrfx_pwm_init 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_pwm_simple_playback 输出，按 R04-RF-02-011 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-011）。

主代码示例（R04-RF-02-011，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-011 | RP2040/nRF 模拟引脚 | P0.28 PWM 20 kHz 40% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 800;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 输入超量程: 检查 PWM_SEQ_PTR 序列指针与 PWM_PSEL_OUT 死区/极性 */
```

配套台架检查命令（R04-RF-02-011，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-011 台架检查：RP2040/nRF 模拟引脚 / 故障排查树
# 期望：P0.29/PWM_OUT1 满足 2.5 V 参考、20 kHz / 10 kSPS 条件，PWM_SEQ_PTR 读回与写入一致
# 若失败：先查 PWM_PSEL_OUT 状态位、SAADC 输入超量程 与 SAADC 校准失败，再记录输入 12 V / 负载 2 A
echo "case=R04-RF-02-011 batch=RF-02 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-02-011：在某次 验收 验证中，RP2040/nRF 模拟引脚 出现“SAADC 输入超量程”。在 R04-RF-02-011 现场，工程师先测量 12 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 PWM_SEQ_PTR 发现目标位未按预期生效。该 R04-RF-02-011 案例的根因是初始化顺序与 nrfx_pwm_init 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 15°C。

## 知识点 7：异常定位：RP2040/nRF 模拟引脚的SAADC 输入超量程

若 RP2040/nRF 模拟引脚 的 故障排查树 只在带载时失败，R04-RF-02-011 会对比空载与 2 A 负载的 PWM_SEQ_PTR 读回、波形和温升差异。遇到 RP2040/nRF 模拟引脚 的 SAADC 校准失败，R04-RF-02-011 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-RF-02-011 的故障与错误索引：

| 症状/错误线索（R04-RF-02-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_SEQ_PTR 未使能 | 读回 PWM_SEQ_PTR 与 PWM_PSEL_OUT，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-011）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、SAADC 输入超量程 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_SEQ_PTR 读回写入复盘表。

## 交叉链接（R04-RF-02-011）

以下链接用于把 R04-RF-02-011 中的 RP2040/nRF 模拟引脚 与 故障排查树 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F103C8T6 Blue Pill 模拟排针：分压/分流与功耗核算（成本）](/docs/hardware/r04-hw01-analog-pinouts/134-pwm-02-06-divider-shunt)（硬件开发 · HW-01）
- [深化：定时器触发 ADC 与 PID：功耗预算与验收清单（实战）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-046)（软件编程 · SW-06）
- [电池管理阶段：面试题与工程复盘](/docs/course/r04-cr04-embedded-analog-route/074-battery-05-20-interview-review)（课程路线 · CR-04）
- 原页互链：[深化：RP2040 Pico 排针：供应链与替代型号](/docs/reference/rf-02-deepen/019-shenhua-obj05-asp29)（同栏目基础页，R04 独立深化对应原页）
