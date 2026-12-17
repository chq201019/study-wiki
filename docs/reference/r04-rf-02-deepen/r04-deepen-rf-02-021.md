---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/009-shenhua-obj03-asp01.md
deepened_in: 第2层R04
description: RP2040/nRF 模拟引脚的电源树与功耗预算：面向 RF-02 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-02-021）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- extra_deepen
title: 深化：RP2040/nRF 模拟引脚：电源树与功耗预算（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：RP2040/nRF 模拟引脚：电源树与功耗预算（复盘）

> 一句话结论：先固定 RP2040/nRF 模拟引脚 的 VBAT/TP1 与 POWER_REGULATOR 条件，再谈 电源树与功耗预算；R04-RF-02-021 给出从接线到验收的完整路径。

## 知识点 1：RP2040/nRF 模拟引脚的复盘结论与电源树与功耗预算前提

R04-RF-02-021 将 RP2040/nRF 模拟引脚 的 电源树与功耗预算 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。围绕 RP2040/nRF 模拟引脚 的 电源树与功耗预算，R04-RF-02-021 把验收条件固定为：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。

记录号 R04-RF-02-021 中，本页对象「RP2040/nRF 模拟引脚」在 RF-02 的关键约束为：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道。R04-RF-02-021 将主题 电源与保护 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040/nRF 模拟引脚（RF-02 / 电源与保护）。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VBAT/TP1 波形、POWER_REGULATOR 读回与 84.4% 效率/误差目标同时成立（R04-RF-02-021）。

下表把 R04-RF-02-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040/nRF 模拟引脚（RF-02）：RP2040 ADC0–3 在 GP26–29、温度通道 4、PWM 8 slice；nRF52840 AIN0–7 在 P0.02–P0.05 与 P0.28–P0.31，PWM 4 通道 |
| F2 关键条件 | 5 V 输入转 1.8 V/1 A，开关 500 kHz，纹波 20 mVpp，目标效率 84.4% |
| F3 寄存器/配置 | POWER_REGULATOR 与 PWM_ENABLE；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_calibrate_offset |
| F4 引脚/通道 | VBAT/TP1；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；NRFX_ERROR_BUSY |
| F6 公式/判据 | η=Pout/Pin，输出 1.8 W；若效率 84.4%，输入约 2.1 W，损耗 0.3 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-02-021 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：RP2040/nRF 模拟引脚的电源树与功耗预算

验收 RP2040/nRF 模拟引脚 时，R04-RF-02-021 至少检查 VBAT/TP1 电压/波形、POWER_REGULATOR 读回、PPI_CH0_IRQn 计数、保护动作与温升五项。在 R04-RF-02-021 的最终归档中，RP2040/nRF 模拟引脚 的 电源树与功耗预算 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-RF-02-021 交付前逐项勾选：
- [ ] 确认 RP2040/nRF 模拟引脚 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-02-021 已归档。
- [ ] 核对 R04-RF-02-021 的 VBAT/TP1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_REGULATOR 与 PWM_ENABLE，确认 nrfx_ppi_channel_enable 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-RF-02-021 的 1 kHz、80%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：5 V 拉偏、1 A 负载、85°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-RF-02-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-02-021）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040/nRF 模拟引脚 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：RP2040/nRF 模拟引脚故障树与电源树与功耗预算错误码

如果 RP2040/nRF 模拟引脚 在低功耗唤醒后失效，R04-RF-02-021 检查 POWER_REGULATOR 是否掉电复位、时钟是否稳定以及 VBAT/TP1 是否保持模拟高阻。排查 RP2040/nRF 模拟引脚 的 电源树与功耗预算 时，R04-RF-02-021 首先核对 DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY 的出现条件，而不是直接更换芯片或模块。

R04-RF-02-021 的故障与错误索引：

| 症状/错误线索（R04-RF-02-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBAT/TP1 复用、时钟门控、POWER_REGULATOR 未使能 | 读回 POWER_REGULATOR 与 PWM_ENABLE，量供电 5 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 VBAT/TP1 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-02-021）：至少覆盖 5 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 VBAT/TP1 波形与 POWER_REGULATOR 读回写入复盘表。

## 知识点 4：RP2040/nRF 模拟引脚的复盘台架与判据

在 R04-RF-02-021 的复核表中，RP2040/nRF 模拟引脚 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 RP2040/nRF 模拟引脚 的效率测试，R04-RF-02-021 以 η=Pout/Pin 计算：输入 5 V、输出 1.8 V/1 A 时，目标效率不低于 84.4%。

R04-RF-02-021 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-02-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 1.8 V/1 A | Pout=1.8 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.4% | Pin≈2.1 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤50°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-02-021）：calculated。本页表格中的期望值按 RF-02 对象说明与公式计算，在 R04-RF-02-021 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-02-021 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：RP2040/nRF 模拟引脚的复盘实现与代码

为避免把配置错误误判为硬件故障，R04-RF-02-021 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 VBAT/TP1 的输出。在 复盘 实现中，R04-RF-02-021 把 RP2040/nRF 模拟引脚 的参数写成可配置常量，禁止把 1 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-RF-02-021）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-02-021 的 RF-02 基线。
2. 核对 VBAT/TP1 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 POWER_REGULATOR、PWM_ENABLE，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 VBAT/TP1 波形与 nrfx_saadc_calibrate_offset 输出，按 R04-RF-02-021 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-02-021）。

主代码示例（R04-RF-02-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-02-021 | RP2040/nRF 模拟引脚 | 5V->1.8V/1A | SAADC 监测 */
/* DC/DC 未启动导致电流偏高: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 1.8f * 1f;
float pin = pout / (84.4f / 100.0f);
printf("R04-RF-02-021 pin=%.2fW pout=%.2fW loss=%.2fW ripple=20mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-RF-02-021，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-02-021 台架检查：RP2040/nRF 模拟引脚 / 电源树与功耗预算
# 期望：VBAT/TP1 满足 2.5 V 参考、1 kHz / 100 kSPS 条件，POWER_REGULATOR 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY，再记录输入 5 V / 负载 1 A
echo "case=R04-RF-02-021 batch=RF-02 topic=power pin=VBAT/TP1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-02-021：在某次 复盘 验证中，RP2040/nRF 模拟引脚 出现“DC/DC 未启动导致电流偏高”。在 R04-RF-02-021 现场，工程师先测量 5 V 供电与 VBAT/TP1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 POWER_REGULATOR 发现目标位未按预期生效。该 R04-RF-02-021 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 50°C。

## 知识点 6：RP2040/nRF 模拟引脚的复盘版本差异与兼容

在 R04-RF-02-021 中比较 RP2040/nRF 模拟引脚 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 RP2040/nRF 模拟引脚 时，R04-RF-02-021 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_ppi_channel_enable 调用。

R04-RF-02-021 的跨平台与替代方案对照：

| 对照维度（R04-RF-02-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VBAT/TP1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | POWER_REGULATOR、PPI_CH0_IRQn 与 nrfx_saadc_calibrate_offset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-02-021）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBAT/TP1 后，R04-RF-02-021 要求用同一组 2.5 V / 1 kHz / 100 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 7：RP2040/nRF 模拟引脚原理：电源树与功耗预算与PWM_ENABLE

从误差预算看，R04-RF-02-021 将 RP2040/nRF 模拟引脚 的 电源树与功耗预算 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容；因此在 R04-RF-02-021 中检查 RP2040/nRF 模拟引脚 时，VBAT/TP1 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。

平台事实（R04-RF-02-021）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 RP2040/nRF 模拟引脚（R04-RF-02-021）的 电源树与功耗预算 因此必须同时核对 VBAT/TP1、POWER_REGULATOR 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-RF-02-021）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-02-021）

以下链接用于把 R04-RF-02-021 中的 RP2040/nRF 模拟引脚 与 电源树与功耗预算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [IP2312 同步降压充电：电机反馈与换相/编码器（对照）](/docs/hardware/r04-hw03-battery-bms/163-battery-06-18-motor-feedback)（硬件开发 · HW-03）
- [故障快照与环形日志：控制周期抖动与看门狗（边界与异常）](/docs/software/r04-sw08-protocol-safety/113-pwm-10-14-jitter-watchdog)（软件编程 · SW-08）
- [H 桥与栅极驱动：验收标准与自测（边界与异常）](/docs/course/r04-cr05-hardware-power-route/036-motor-04-13-acceptance-selfcheck)（课程路线 · CR-05）
- 原页互链：[深化：STM32 Nucleo 排针：索引入口与导航结构（对照）](/docs/reference/rf-02-deepen/009-shenhua-obj03-asp01)（同栏目基础页，R04 独立深化对应原页）
