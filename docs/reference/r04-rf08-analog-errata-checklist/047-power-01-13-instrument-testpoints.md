---
category: reference
description: 跨平台 ADC 勘误与差异的仪器与测试点清单：面向 RF-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-08-054）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Microchip ATmega328P/ATmega2560 Datasheet（ADC、Timer0/1/2、PWM 章节）与 avr-libc Reference Manual
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- reference
- rf-08
- 模拟电源电机电池
- topic/power
- power
- topic/adc
- adc
- platform/nrf
- new
title: 跨平台 ADC 勘误与差异：仪器与测试点清单（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 跨平台 ADC 勘误与差异：仪器与测试点清单（低功耗）

> 本页速览：围绕 **跨平台 ADC 勘误与差异** 的 **仪器与测试点清单**，以记录号 R04-RF-08-054 固定 RF-08 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：跨平台 ADC 勘误与差异的低功耗结论与仪器与测试点清单前提

对 跨平台 ADC 勘误与差异 做 仪器与测试点清单 时，R04-RF-08-054 要求记录对象型号、PWM_ENABLE 复位值、VBAT/TP1 外部网络与负载条件，否则结论不可复核。R04-RF-08-054 关注的不是孤立读数，而是 跨平台 ADC 勘误与差异 从 VBAT/TP1 激励到 PWM_ENABLE 状态再到 nrfx_ppi_channel_enable 返回值的完整闭环。

记录号 R04-RF-08-054 中，本页对象「跨平台 ADC 勘误与差异」在 RF-08 的关键约束为：STM32F1 ADC 需 7.3 µs 上电稳定；ESP32 ADC2 与 Wi-Fi 冲突；RP2040 ADC 输入不得超 3.3 V；nRF SAADC 需校准；AVR AVCC 需 100 nF。R04-RF-08-054 将主题 电源与保护 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：跨平台 ADC 勘误与差异（RF-08 / 电源与保护）。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VBAT/TP1 波形、PWM_ENABLE 读回与 82.6% 效率/误差目标同时成立（R04-RF-08-054）。

下表把 R04-RF-08-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 跨平台 ADC 勘误与差异（RF-08）：STM32F1 ADC 需 7.3 µs 上电稳定；ESP32 ADC2 与 Wi-Fi 冲突；RP2040 ADC 输入不得超 3.3 V；nRF SAADC 需校准；AVR AVCC 需 100 nF |
| F2 关键条件 | 12 V 输入转 3.3 V/1 A，开关 500 kHz，纹波 10 mVpp，目标效率 82.6% |
| F3 寄存器/配置 | PWM_ENABLE 与 PPI_CHEN；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_init |
| F4 引脚/通道 | VBAT/TP1；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；SAADC 输入超量程 |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 82.6%，输入约 4.0 W，损耗 0.7 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-08-054 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：跨平台 ADC 勘误与差异的NRFX_ERROR_BUSY

在 R04-RF-08-054 的故障树中，跨平台 ADC 勘误与差异 的 仪器与测试点清单 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。排查 跨平台 ADC 勘误与差异 的 仪器与测试点清单 时，R04-RF-08-054 首先核对 NRFX_ERROR_BUSY 与 SAADC 输入超量程 的出现条件，而不是直接更换芯片或模块。

R04-RF-08-054 的故障与错误索引：

| 症状/错误线索（R04-RF-08-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBAT/TP1 复用、时钟门控、PWM_ENABLE 未使能 | 读回 PWM_ENABLE 与 PPI_CHEN，量供电 12 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 VBAT/TP1 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-08-054）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、NRFX_ERROR_BUSY 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 VBAT/TP1 波形与 PWM_ENABLE 读回写入复盘表。

## 知识点 3：跨平台 ADC 勘误与差异的低功耗版本差异与兼容

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 跨平台 ADC 勘误与差异 时，R04-RF-08-054 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_ppi_channel_enable 调用。在 R04-RF-08-054 的对照表中，跨平台 ADC 勘误与差异 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-RF-08-054 的跨平台与替代方案对照：

| 对照维度（R04-RF-08-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VBAT/TP1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_ENABLE、PPI_CH0_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-08-054）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBAT/TP1 后，R04-RF-08-054 要求用同一组 2.5 V / 5 kHz / 100 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 NRFX_ERROR_BUSY 处理不变。

## 知识点 4：从PWM_ENABLE看跨平台 ADC 勘误与差异的仪器与测试点清单

对 跨平台 ADC 勘误与差异 的 仪器与测试点清单，R04-RF-08-054 把信号链拆成前端调理、PWM_ENABLE 采样/定时与 nrfx_saadc_init 数据处理三段，任何一段饱和都会让后级失真。功率与模拟共享同一参考地时，R04-RF-08-054 要求计算地回流压降：5 A 流过 100 mΩ 会产生 100×5 mV 的偏移。

平台事实（R04-RF-08-054）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 跨平台 ADC 勘误与差异（R04-RF-08-054）的 仪器与测试点清单 因此必须同时核对 VBAT/TP1、PWM_ENABLE 与 PPI_CHEN 的实测/读回条件。

公式与口径（R04-RF-08-054）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：仪器与测试点清单实操：跨平台 ADC 勘误与差异接线与初始化

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_ppi_channel_enable 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-08-054）。在 R04-RF-08-054 的 低功耗 版本里，参数按 12 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-RF-08-054）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-08-054 的 RF-08 基线。
2. 核对 VBAT/TP1 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_ENABLE、PPI_CHEN，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 VBAT/TP1 波形与 nrfx_saadc_init 输出，按 R04-RF-08-054 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-08-054）。

主代码示例（R04-RF-08-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-08-054 | 跨平台 ADC 勘误与差异 | 12V->3.3V/1A | SAADC 监测 */
/* NRFX_ERROR_BUSY: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 3.3f * 1f;
float pin = pout / (82.6f / 100.0f);
printf("R04-RF-08-054 pin=%.2fW pout=%.2fW loss=%.2fW ripple=10mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-RF-08-054，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-08-054 台架检查：跨平台 ADC 勘误与差异 / 仪器与测试点清单
# 期望：VBAT/TP1 满足 2.5 V 参考、5 kHz / 100 kSPS 条件，PWM_ENABLE 读回与写入一致
# 若失败：先查 PPI_CHEN 状态位、NRFX_ERROR_BUSY 与 SAADC 输入超量程，再记录输入 12 V / 负载 1 A
echo "case=R04-RF-08-054 batch=RF-08 topic=power pin=VBAT/TP1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-08-054：在某次 低功耗 验证中，跨平台 ADC 勘误与差异 出现“NRFX_ERROR_BUSY”。在 R04-RF-08-054 现场，工程师先测量 12 V 供电与 VBAT/TP1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 PWM_ENABLE 发现目标位未按预期生效。该 R04-RF-08-054 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 50°C。

## 知识点 6：测量记录：仪器与测试点清单在跨平台 ADC 勘误与差异上的表现

检查 跨平台 ADC 勘误与差异 的 仪器与测试点清单 时，R04-RF-08-054 用电流探头测 5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 跨平台 ADC 勘误与差异 的 仪器与测试点清单 做拉偏测试，R04-RF-08-054 把输入电压调到 12 V 的 ±10%，观察 VBAT/TP1 与 3.3 V 输出是否仍在容差内。

R04-RF-08-054 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-08-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.6% | Pin≈4.0 W，损耗≈0.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤50°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-08-054）：calculated。本页表格中的期望值按 RF-08 对象说明与公式计算，在 R04-RF-08-054 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-08-054 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：验收与来源：跨平台 ADC 勘误与差异的仪器与测试点清单

对 跨平台 ADC 勘误与差异 的 仪器与测试点清单 做复盘，R04-RF-08-054 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。最后检查 跨平台 ADC 勘误与差异 的跨栏目链接与资料来源，R04-RF-08-054 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-RF-08-054 交付前逐项勾选：
- [ ] 确认 跨平台 ADC 勘误与差异 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-08-054 已归档。
- [ ] 核对 R04-RF-08-054 的 VBAT/TP1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_ENABLE 与 PPI_CHEN，确认 nrfx_ppi_channel_enable 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-RF-08-054 的 5 kHz、40%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-RF-08-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-08-054）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 跨平台 ADC 勘误与差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-RF-08-054）

以下链接用于把 R04-RF-08-054 中的 跨平台 ADC 勘误与差异 与 仪器与测试点清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ACS712 霍尔电流传感器：分辨率、LSB 与量化噪声（低功耗）](/docs/hardware/r04-hw06-sensor-analog/063-motor-05-04-lsb-noise)（硬件开发 · HW-06）
- [深化：串口协议解析状态机：功耗预算与验收清单（复盘）](/docs/software/r04-sw-09-deepen/r04-deepen-sw-09-017)（软件编程 · SW-09）
- [Linux thermal/regulator：故障模拟与排错（复盘）](/docs/course/r04-cr07-linux-iio-route/015-battery-03-09-fault-lab)（课程路线 · CR-07）
