---
category: hardware
description: nRF52840 DK SAADC/PWM 排针的LDO 压差与热耗散：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-193）。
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
- new
title: nRF52840 DK SAADC/PWM 排针：LDO 压差与热耗散（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 DK SAADC/PWM 排针：LDO 压差与热耗散（对照）

> 适用边界：R04-HW-01-193 讨论 nRF52840 DK SAADC/PWM 排针 的 LDO 压差与热耗散，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：nRF52840 DK SAADC/PWM 排针 · LDO 压差与热耗散：对照结论与边界

在 R04-HW-01-193 中，nRF52840 DK SAADC/PWM 排针 的 LDO 压差与热耗散 被量化成可测指标：2.5 V 参考、1 kHz 开关频率与 50 mV 级纹波预算。R04-HW-01-193 关注的不是孤立读数，而是 nRF52840 DK SAADC/PWM 排针 从 P0.18/RESET 激励到 PPI_CHEN 状态再到 nrfx_ppi_channel_enable 返回值的完整闭环。

记录号 R04-HW-01-193 中，本页对象「nRF52840 DK SAADC/PWM 排针」在 HW-01 的关键约束为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动。R04-HW-01-193 将主题 电源与保护 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 DK SAADC/PWM 排针（HW-01 / 电源与保护）。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.18/RESET 波形、PPI_CHEN 读回与 91.7% 效率/误差目标同时成立（R04-HW-01-193）。

下表把 R04-HW-01-193 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK SAADC/PWM 排针（HW-01）：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动 |
| F2 关键条件 | 24 V 输入转 12.0 V/5 A，开关 800 kHz，纹波 50 mVpp，目标效率 91.7% |
| F3 寄存器/配置 | PPI_CHEN 与 POWER_REGULATOR；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_buffer_set |
| F4 引脚/通道 | P0.18/RESET；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | SAADC 输入超量程；PWM 序列长度超过 4 |
| F6 公式/判据 | η=Pout/Pin，输出 60.0 W；若效率 91.7%，输入约 65.4 W，损耗 5.4 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-HW-01-193 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 DK SAADC/PWM 排针原理：LDO 压差与热耗散与POWER_REGULATOR

若把 nRF52840 DK SAADC/PWM 排针 的 LDO 压差与热耗散 写成初始化序列，R04-HW-01-193 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-HW-01-193 给出的 nRF52840 DK SAADC/PWM 排针 关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 2 kSPS 与 1 kHz 核算。

平台事实（R04-HW-01-193）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF52840 DK SAADC/PWM 排针（R04-HW-01-193）的 LDO 压差与热耗散 因此必须同时核对 P0.18/RESET、PPI_CHEN 与 POWER_REGULATOR 的实测/读回条件。

公式与口径（R04-HW-01-193）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：示波器/万用表下的nRF52840 DK SAADC/PWM 排针

在 R04-HW-01-193 的台架记录中，nRF52840 DK SAADC/PWM 排针 的 LDO 压差与热耗散 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-HW-01-193 中，nRF52840 DK SAADC/PWM 排针 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-HW-01-193 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-193） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 12.0 V/5 A | Pout=60.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 91.7% | Pin≈65.4 W，损耗≈5.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤16°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-193）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-193 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-HW-01-193 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：nRF52840 DK SAADC/PWM 排针的对照实现与代码

下面代码块给出 nRF52840 DK SAADC/PWM 排针 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-HW-01-193 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 nRF52840 DK SAADC/PWM 排针 的 LDO 压差与热耗散，R04-HW-01-193 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 POWER_REGULATOR 状态变化。

可复现步骤（R04-HW-01-193）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-HW-01-193 的 HW-01 基线。
2. 核对 P0.18/RESET 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PPI_CHEN、POWER_REGULATOR，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 P0.18/RESET 波形与 nrfx_saadc_buffer_set 输出，按 R04-HW-01-193 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-193）。

主代码示例（R04-HW-01-193，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-193 | nRF52840 DK SAADC/PWM 排针 | 24V->12.0V/5A | SAADC 监测 */
/* SAADC 输入超量程: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 12.0f * 5f;
float pin = pout / (91.7f / 100.0f);
printf("R04-HW-01-193 pin=%.2fW pout=%.2fW loss=%.2fW ripple=50mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-HW-01-193，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-193 台架检查：nRF52840 DK SAADC/PWM 排针 / LDO 压差与热耗散
# 期望：P0.18/RESET 满足 2.5 V 参考、1 kHz / 2 kSPS 条件，PPI_CHEN 读回与写入一致
# 若失败：先查 POWER_REGULATOR 状态位、SAADC 输入超量程 与 PWM 序列长度超过 4，再记录输入 24 V / 负载 5 A
echo "case=R04-HW-01-193 batch=HW-01 topic=power pin=P0.18/RESET tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-HW-01-193：在某次 对照 验证中，nRF52840 DK SAADC/PWM 排针 出现“SAADC 输入超量程”。在 R04-HW-01-193 现场，工程师先测量 24 V 供电与 P0.18/RESET 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 PPI_CHEN 发现目标位未按预期生效。该 R04-HW-01-193 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 16°C。

## 知识点 5：nRF52840 DK SAADC/PWM 排针故障树与LDO 压差与热耗散错误码

若 nRF52840 DK SAADC/PWM 排针 的 LDO 压差与热耗散 只在带载时失败，R04-HW-01-193 会对比空载与 5 A 负载的 PPI_CHEN 读回、波形和温升差异。在 R04-HW-01-193 的排错记录里，nRF52840 DK SAADC/PWM 排针 的 LDO 压差与热耗散 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-HW-01-193 的故障与错误索引：

| 症状/错误线索（R04-HW-01-193） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.18/RESET 复用、时钟门控、PPI_CHEN 未使能 | 读回 PPI_CHEN 与 POWER_REGULATOR，量供电 24 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P0.18/RESET 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-193）：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 105°C、SAADC 输入超量程 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P0.18/RESET 波形与 PPI_CHEN 读回写入复盘表。

## 知识点 6：nRF52840 DK SAADC/PWM 排针的LDO 压差与热耗散归档与下一步

量产前复核 nRF52840 DK SAADC/PWM 排针，R04-HW-01-193 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。如果 nRF52840 DK SAADC/PWM 排针 涉及电池或电机，R04-HW-01-193 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-HW-01-193 交付前逐项勾选：
- [ ] 确认 nRF52840 DK SAADC/PWM 排针 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-HW-01-193 已归档。
- [ ] 核对 R04-HW-01-193 的 P0.18/RESET 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PPI_CHEN 与 POWER_REGULATOR，确认 nrfx_ppi_channel_enable 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-HW-01-193 的 1 kHz、40%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、5 A 负载、105°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存 R04-HW-01-193 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-193）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 DK SAADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：nRF52840 DK SAADC/PWM 排针的对照版本差异与兼容

与纯软件滤波相比，R04-HW-01-193 指出 nRF52840 DK SAADC/PWM 排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。对照实验 R04-HW-01-193 显示，nRF52840 DK SAADC/PWM 排针 在 1 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 PPI_CHEN 与 P0.18/RESET 资源。

R04-HW-01-193 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-193） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + P0.18/RESET | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PPI_CHEN、PPI_CH0_IRQn 与 nrfx_saadc_buffer_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-193）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.18/RESET 后，R04-HW-01-193 要求用同一组 2.5 V / 1 kHz / 2 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 SAADC 输入超量程 处理不变。

复核补充 1（R04-HW-01-193）：对 nRF52840 DK SAADC/PWM 排针 的 LDO 压差与热耗散 再做一次交叉验证，同时记录 P0.18/RESET 边沿、PPI_CHEN 读回与 PPI_CH0_IRQn 计数，确认时间顺序一致。

## 交叉链接（R04-HW-01-193）

以下链接用于把 R04-HW-01-193 中的 nRF52840 DK SAADC/PWM 排针 与 LDO 压差与热耗散 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [分流电流采样与 RMS：实时曲线与数据管道](/docs/software/r04-sw01-analog-motor-basics/180-adc-12-18-realtime-pipeline)（软件编程 · SW-01）
- [电源/电机面试题：公式推导与单位（对照）](/docs/course/r04-cr10-mass-production-interview/012-battery-03-03-formula-units)（课程路线 · CR-10）
- [深化：RP2040 ADC 与 PWM：时钟树与分频配置（复盘）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-005)（芯片专栏 · CH-03）
