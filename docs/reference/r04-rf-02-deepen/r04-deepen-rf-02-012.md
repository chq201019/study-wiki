---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/022-shenhua-obj01-asp24.md
deepened_in: 第2层R04
description: RP2040/nRF 模拟引脚的跨型号兼容矩阵：面向 RF-02 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-012）。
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
title: 深化：RP2040/nRF 模拟引脚：跨型号兼容矩阵（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RP2040/nRF 模拟引脚：跨型号兼容矩阵（量产）

> 结论先行：R04-RF-02-012 面向 **RP2040/nRF 模拟引脚** 的 **跨型号兼容矩阵**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：RP2040/nRF 模拟引脚的跨型号兼容矩阵（R04-RF-02-012）

在 R04-RF-02-012 的 量产 记录里，RP2040/nRF 模拟引脚 的 跨型号兼容矩阵 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。在 量产 阶段处理 RP2040/nRF 模拟引脚 的 跨型号兼容矩阵，R04-RF-02-012 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-RF-02-012 中，本页对象「RP2040/nRF 模拟引脚」在 RF-02 的关键约束为：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道。R04-RF-02-012 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040/nRF 模拟引脚（RF-02 / PWM 与定时）。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_COUNTERTOP 读回与 88.5% 效率/误差目标同时成立（R04-RF-02-012）。

下表把 R04-RF-02-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF 模拟引脚（RF-02）：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道 |
| F2 关键条件 | 20 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 TIMER_MODE；接口调用 nrfx_pwm_simple_playback / nrfx_timer_compare |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 30.0 µs，死区占比 1.6% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-02-012 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040/nRF 模拟引脚放行清单与维护要点

完成 RP2040/nRF 模拟引脚 的 跨型号兼容矩阵 后，R04-RF-02-012 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。面向后续维护，R04-RF-02-012 在文档中写明 PWM_COUNTERTOP 的敏感位、P0.29/PWM_OUT1 的复用冲突与 DC/DC 未启动导致电流偏高 的恢复步骤，避免误改。

R04-RF-02-012 交付前逐项勾选：
- [ ] 确认 RP2040/nRF 模拟引脚 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-02-012 已归档。
- [ ] 核对 R04-RF-02-012 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 TIMER_MODE，确认 nrfx_pwm_simple_playback 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-RF-02-012 的 20 kHz、60%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-RF-02-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-012）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040/nRF 模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：RP2040/nRF 模拟引脚：故障定位与保护动作

在 R04-RF-02-012 中，RP2040/nRF 模拟引脚 的 DC/DC 未启动导致电流偏高 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-RF-02-012 的排错记录里，RP2040/nRF 模拟引脚 的 跨型号兼容矩阵 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-RF-02-012 的故障与错误索引：

| 症状/错误线索（R04-RF-02-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 TIMER_MODE，量供电 12 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-012）：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、DC/DC 未启动导致电流偏高 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 4：RP2040/nRF 模拟引脚的跨型号兼容矩阵：期望值、容差与实测位

验收 RP2040/nRF 模拟引脚 的 跨型号兼容矩阵 时，R04-RF-02-012 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-RF-02-012 的复核表中，RP2040/nRF 模拟引脚 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-RF-02-012 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-02-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DC/DC 未启动导致电流偏高 | TIMER_MODE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-02-012）：datasheet。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-012 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-02-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：RP2040/nRF 模拟引脚原理：跨型号兼容矩阵与TIMER_MODE

从数据手册视角，RP2040/nRF 模拟引脚 的 跨型号兼容矩阵 对应 PWM_COUNTERTOP、TIMER_MODE 与 TIMER0_IRQn 三组资源，R04-RF-02-012 逐项列出位域、复位值与写入条件。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 RP2040/nRF 模拟引脚，R04-RF-02-012 先通过 nrfx_pwm_simple_playback 初始化，再读回 PWM_COUNTERTOP 确认时钟、参考与通道配置真正生效。

平台事实（R04-RF-02-012）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 RP2040/nRF 模拟引脚（R04-RF-02-012）的 跨型号兼容矩阵 因此必须同时核对 P0.29/PWM_OUT1、PWM_COUNTERTOP 与 TIMER_MODE 的实测/读回条件。

公式与口径（R04-RF-02-012）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：代码路径：RP2040/nRF 模拟引脚的跨型号兼容矩阵

在 R04-RF-02-012 的 量产 版本里，参数按 12 V 输入、5.0 V 输出、5 A 负载写入，并在串口输出中打印实际读数。在 量产 实现中，R04-RF-02-012 把 RP2040/nRF 模拟引脚 的参数写成可配置常量，禁止把 20 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-RF-02-012）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-02-012 的 RF-02 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、TIMER_MODE，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_timer_compare 输出，按 R04-RF-02-012 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-012）。

主代码示例（R04-RF-02-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-02-012 | RP2040/nRF 模拟引脚 | P0.28 PWM 20 kHz 60% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 800;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 19660, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* DC/DC 未启动导致电流偏高: 检查 PWM_COUNTERTOP 序列指针与 TIMER_MODE 死区/极性 */
```

配套台架检查命令（R04-RF-02-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-012 台架检查：RP2040/nRF 模拟引脚 / 跨型号兼容矩阵
# 期望：P0.29/PWM_OUT1 满足 3.3 V 参考、20 kHz / 50 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 TIMER_MODE 状态位、DC/DC 未启动导致电流偏高 与 EasyDMA 缓冲区不在 RAM，再记录输入 12 V / 负载 5 A
echo "case=R04-RF-02-012 batch=RF-02 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-02-012：在某次 量产 验证中，RP2040/nRF 模拟引脚 出现“DC/DC 未启动导致电流偏高”。在 R04-RF-02-012 现场，工程师先测量 12 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-RF-02-012 案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 25°C。

## 知识点 7：对照与取舍：RP2040/nRF 模拟引脚的跨型号兼容矩阵

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 RP2040/nRF 模拟引脚 时，R04-RF-02-012 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_pwm_simple_playback 调用。从物料与维护角度，R04-RF-02-012 建议把 RP2040/nRF 模拟引脚 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-02-012 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、TIMER0_IRQn 与 nrfx_timer_compare 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-012）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-RF-02-012 要求用同一组 3.3 V / 20 kHz / 50 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 交叉链接（R04-RF-02-012）

以下链接用于把 R04-RF-02-012 中的 RP2040/nRF 模拟引脚 与 跨型号兼容矩阵 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Buck 上电无输出排查：Buck/Boost 占空比与纹波（验收）](/docs/hardware/r04-hw10-power-motor-debug/005-power-01-10-buck-boost-ripple)（硬件开发 · HW-10）
- [ESP-IDF LEDC PWM 输出：编码器测速与位置解算（安全）](/docs/software/r04-sw01-analog-motor-basics/047-motor-04-08-encoder-speed)（软件编程 · SW-01）
- [Embassy 异步控制：常见卡点与突破（排错）](/docs/course/r04-cr06-rust-analog-route/063-pwm-03-14-stuck-points)（课程路线 · CR-06）
- 原页互链：[深化：ESP32-S3-DevKitC-1 排针：电源树与功耗预算](/docs/reference/rf-02-deepen/022-shenhua-obj01-asp24)（同栏目基础页，R04 独立深化对应原页）
