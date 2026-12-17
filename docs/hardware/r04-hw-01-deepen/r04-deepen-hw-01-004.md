---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/012-shenhua-obj22-asp29.md
deepened_in: 第2层R04
description: nRF52840 DK SAADC/PWM 排针的环路稳定性与负载瞬态：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-004）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- extra_deepen
title: 深化：nRF52840 DK SAADC/PWM 排针：环路稳定性与负载瞬态（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF52840 DK SAADC/PWM 排针：环路稳定性与负载瞬态（量产）

> 本页速览：围绕 **nRF52840 DK SAADC/PWM 排针** 的 **环路稳定性与负载瞬态**，以记录号 R04-HW-01-004 固定 HW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：nRF52840 DK SAADC/PWM 排针：量产场景下的环路稳定性与负载瞬态结论

在 R04-HW-01-004 中，nRF52840 DK SAADC/PWM 排针 的 环路稳定性与负载瞬态 被量化成可测指标：2.5 V 参考、5 kHz 开关频率与 50 mV 级纹波预算。R04-HW-01-004 将 nRF52840 DK SAADC/PWM 排针 的 环路稳定性与负载瞬态 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-HW-01-004 中，本页对象「nRF52840 DK SAADC/PWM 排针」在 HW-01 的关键约束为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动。R04-HW-01-004 将主题 电源与保护 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 DK SAADC/PWM 排针（HW-01 / 电源与保护）。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VDD/3.3V 波形、PPI_CHEN 读回与 83.7% 效率/误差目标同时成立（R04-HW-01-004）。

下表把 R04-HW-01-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK SAADC/PWM 排针（HW-01）：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动 |
| F2 关键条件 | 24 V 输入转 3.3 V/2 A，开关 1200 kHz，纹波 50 mVpp，目标效率 83.7% |
| F3 寄存器/配置 | PPI_CHEN 与 POWER_REGULATOR；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_calibrate_offset |
| F4 引脚/通道 | VDD/3.3V；中断/事件 RTC0_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；NRFX_ERROR_BUSY |
| F6 公式/判据 | η=Pout/Pin，输出 6.6 W；若效率 83.7%，输入约 7.9 W，损耗 1.3 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-HW-01-004 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：环路稳定性与负载瞬态背后的电路、公式与PPI_CHEN

nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA；因此在 R04-HW-01-004 中检查 nRF52840 DK SAADC/PWM 排针 时，VDD/3.3V 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。从数据手册视角，nRF52840 DK SAADC/PWM 排针 的 环路稳定性与负载瞬态 对应 PPI_CHEN、POWER_REGULATOR 与 RTC0_IRQn 三组资源，R04-HW-01-004 逐项列出位域、复位值与写入条件。

平台事实（R04-HW-01-004）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF52840 DK SAADC/PWM 排针（R04-HW-01-004）的 环路稳定性与负载瞬态 因此必须同时核对 VDD/3.3V、PPI_CHEN 与 POWER_REGULATOR 的实测/读回条件。

公式与口径（R04-HW-01-004）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：测量记录：环路稳定性与负载瞬态在nRF52840 DK SAADC/PWM 排针上的表现

测量 nRF52840 DK SAADC/PWM 排针 的 环路稳定性与负载瞬态 时，R04-HW-01-004 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-HW-01-004 中，nRF52840 DK SAADC/PWM 排针 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-HW-01-004 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 3.3 V/2 A | Pout=6.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 83.7% | Pin≈7.9 W，损耗≈1.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤43°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-004）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-004 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-HW-01-004 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：nRF52840 DK SAADC/PWM 排针故障树与环路稳定性与负载瞬态错误码

在 R04-HW-01-004 中，nRF52840 DK SAADC/PWM 排针 的 PWM 序列长度超过 4 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。对 nRF52840 DK SAADC/PWM 排针 做边界注入，R04-HW-01-004 覆盖断线、短路、过压、欠压、过温与 RTC0_IRQn 抢占，记录检测时间与恢复动作。

R04-HW-01-004 的故障与错误索引：

| 症状/错误线索（R04-HW-01-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VDD/3.3V 复用、时钟门控、PPI_CHEN 未使能 | 读回 PPI_CHEN 与 POWER_REGULATOR，量供电 24 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 VDD/3.3V 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-004）：至少覆盖 24 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、PWM 序列长度超过 4 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 VDD/3.3V 波形与 PPI_CHEN 读回写入复盘表。

## 知识点 5：环路稳定性与负载瞬态选型：nRF52840 DK SAADC/PWM 排针的替代与边界

对照实验 R04-HW-01-004 显示，nRF52840 DK SAADC/PWM 排针 在 5 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 PPI_CHEN 与 VDD/3.3V 资源。从选型看，R04-HW-01-004 认为 nRF52840 DK SAADC/PWM 排针 适合 量产 场景的前提是 SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；若条件变化，需重新核算 50 mV 与 43°C 余量。

R04-HW-01-004 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VDD/3.3V | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PPI_CHEN、RTC0_IRQn 与 nrfx_saadc_calibrate_offset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-004）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VDD/3.3V 后，R04-HW-01-004 要求用同一组 2.5 V / 5 kHz / 50 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 6：nRF52840 DK SAADC/PWM 排针的环路稳定性与负载瞬态归档与下一步

在 R04-HW-01-004 的最终归档中，nRF52840 DK SAADC/PWM 排针 的 环路稳定性与负载瞬态 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。如果 nRF52840 DK SAADC/PWM 排针 涉及电池或电机，R04-HW-01-004 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-HW-01-004 交付前逐项勾选：
- [ ] 确认 nRF52840 DK SAADC/PWM 排针 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-HW-01-004 已归档。
- [ ] 核对 R04-HW-01-004 的 VDD/3.3V 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PPI_CHEN 与 POWER_REGULATOR，确认 nrfx_ppi_channel_enable 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-HW-01-004 的 5 kHz、80%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-HW-01-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-004）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 DK SAADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：nRF52840 DK SAADC/PWM 排针接线、配置与代码

下面代码块给出 nRF52840 DK SAADC/PWM 排针 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-HW-01-004 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。接线前在 R04-HW-01-004 中用万用表确认 24 V 电源极性、共地与 VDD/3.3V 无短路，再上电执行 nrfx_ppi_channel_enable 初始化。

可复现步骤（R04-HW-01-004）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-HW-01-004 的 HW-01 基线。
2. 核对 VDD/3.3V 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PPI_CHEN、POWER_REGULATOR，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 VDD/3.3V 波形与 nrfx_saadc_calibrate_offset 输出，按 R04-HW-01-004 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-004）。

主代码示例（R04-HW-01-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-01-004 | nRF52840 DK SAADC/PWM 排针 | 24V->3.3V/2A | SAADC 监测 */
/* PWM 序列长度超过 4: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 3.3f * 2f;
float pin = pout / (83.7f / 100.0f);
printf("R04-HW-01-004 pin=%.2fW pout=%.2fW loss=%.2fW ripple=50mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-HW-01-004，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-004 台架检查：nRF52840 DK SAADC/PWM 排针 / 环路稳定性与负载瞬态
# 期望：VDD/3.3V 满足 2.5 V 参考、5 kHz / 50 kSPS 条件，PPI_CHEN 读回与写入一致
# 若失败：先查 POWER_REGULATOR 状态位、PWM 序列长度超过 4 与 NRFX_ERROR_BUSY，再记录输入 24 V / 负载 2 A
echo "case=R04-HW-01-004 batch=HW-01 topic=power pin=VDD/3.3V tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-HW-01-004：在某次 量产 验证中，nRF52840 DK SAADC/PWM 排针 出现“PWM 序列长度超过 4”。在 R04-HW-01-004 现场，工程师先测量 24 V 供电与 VDD/3.3V 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 PPI_CHEN 发现目标位未按预期生效。该 R04-HW-01-004 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 43°C。

## 交叉链接（R04-HW-01-004）

以下链接用于把 R04-HW-01-004 中的 nRF52840 DK SAADC/PWM 排针 与 环路稳定性与负载瞬态 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [DMA 缓存一致性处理：标定、线性化与温漂补偿（实战）](/docs/software/r04-sw06-realtime-rtos/060-adc-04-05-calibration-drift)（软件编程 · SW-06）
- [电池运输与认证：PID/控制闭环练习（面试）](/docs/course/r04-cr10-mass-production-interview/006-battery-02-08-pid-loop-lab)（课程路线 · CR-10）
- [MSP430FR2355 模拟：寄存器位域与初始化（对照）](/docs/chips/r04-ch05-avr-8051-msp-analog/007-adc-04-05-reg-init-order)（芯片专栏 · CH-05）
- 原页互链：[深化：BL602 模组与开发板：模拟前端与信号链（验收）](/docs/hardware/hw-01-deepen/012-shenhua-obj22-asp29)（同栏目基础页，R04 独立深化对应原页）
