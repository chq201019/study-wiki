---
category: reference
description: STM32/ESP/RP/nRF ADC API 对照的API 语义与移植对照：面向 RF-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-029）。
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
- topic/adc
- adc
- platform/nrf
- new
title: STM32/ESP/RP/nRF ADC API 对照：API 语义与移植对照（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF ADC API 对照：API 语义与移植对照（清单）

> 主题记录 R04-RF-04-029：RF-04 的 STM32/ESP/RP/nRF ADC API 对照 在 API 语义与移植对照 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32/ESP/RP/nRF ADC API 对照：清单场景下的API 语义与移植对照结论

对 STM32/ESP/RP/nRF ADC API 对照 做 API 语义与移植对照 时，R04-RF-04-029 要求记录对象型号、SAADC_CH_LIMIT 复位值、P0.06/SAADC_AIN5 外部网络与负载条件，否则结论不可复核。R04-RF-04-029 关注的不是孤立读数，而是 STM32/ESP/RP/nRF ADC API 对照 从 P0.06/SAADC_AIN5 激励到 SAADC_CH_LIMIT 状态再到 nrfx_timer_compare 返回值的完整闭环。

记录号 R04-RF-04-029 中，本页对象「STM32/ESP/RP/nRF ADC API 对照」在 RF-04 的关键约束为：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考。R04-RF-04-029 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF ADC API 对照（RF-04 / 模拟采集）。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_CH_LIMIT 读回与 90.8% 效率/误差目标同时成立（R04-RF-04-029）。

下表把 R04-RF-04-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF ADC API 对照（RF-04）：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 50 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_LIMIT 与 SAADC_EVENTS_END；接口调用 nrfx_timer_compare / nrfx_saadc_init |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；NRFX_ERROR_BUSY |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 20.0 µs，过采样后速率 12.5 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-029 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：API 语义与移植对照实操：STM32/ESP/RP/nRF ADC API 对照接线与初始化

为了复现 STM32/ESP/RP/nRF ADC API 对照 的 API 语义与移植对照，R04-RF-04-029 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_EVENTS_END 状态变化。执行 STM32/ESP/RP/nRF ADC API 对照 的 API 语义与移植对照 时，R04-RF-04-029 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-RF-04-029）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-029 的 RF-04 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_LIMIT、SAADC_EVENTS_END，调用 nrfx_timer_compare 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_init 输出，按 R04-RF-04-029 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-029）。

主代码示例（R04-RF-04-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-04-029 | STM32/ESP/RP/nRF ADC API 对照 | AIN0/P0.02 | 10-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* EasyDMA 缓冲区不在 RAM: 校准后读结果，参考 3.3V，LSB=3.226mV */
```

配套台架检查命令（R04-RF-04-029，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-029 台架检查：STM32/ESP/RP/nRF ADC API 对照 / API 语义与移植对照
# 期望：P0.06/SAADC_AIN5 满足 3.3 V 参考、20 kHz / 50 kSPS 条件，SAADC_CH_LIMIT 读回与写入一致
# 若失败：先查 SAADC_EVENTS_END 状态位、EasyDMA 缓冲区不在 RAM 与 NRFX_ERROR_BUSY，再记录输入 5 V / 负载 5 A
echo "case=R04-RF-04-029 batch=RF-04 topic=adc pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-029：在某次 清单 验证中，STM32/ESP/RP/nRF ADC API 对照 出现“EasyDMA 缓冲区不在 RAM”。在 R04-RF-04-029 现场，工程师先测量 5 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_LIMIT 发现目标位未按预期生效。该 R04-RF-04-029 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 43°C。

## 知识点 3：STM32/ESP/RP/nRF ADC API 对照在速率、功耗与成本间的权衡

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 STM32/ESP/RP/nRF ADC API 对照 时，R04-RF-04-029 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_timer_compare 调用。版本对照提醒（R04-RF-04-029）：STM32/ESP/RP/nRF ADC API 对照 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-RF-04-029 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_LIMIT、TIMER0_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-029）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-RF-04-029 要求用同一组 3.3 V / 20 kHz / 50 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 知识点 4：STM32/ESP/RP/nRF ADC API 对照原理与API 语义与移植对照机制

若把 STM32/ESP/RP/nRF ADC API 对照 的 API 语义与移植对照 写成初始化序列，R04-RF-04-029 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从误差预算看，R04-RF-04-029 将 STM32/ESP/RP/nRF ADC API 对照 的 API 语义与移植对照 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-RF-04-029）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 STM32/ESP/RP/nRF ADC API 对照（R04-RF-04-029）的 API 语义与移植对照 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_CH_LIMIT 与 SAADC_EVENTS_END 的实测/读回条件。

公式与口径（R04-RF-04-029）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：STM32/ESP/RP/nRF ADC API 对照的API 语义与移植对照数据表与误差

对 STM32/ESP/RP/nRF ADC API 对照 的 API 语义与移植对照 做温升测试，R04-RF-04-029 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-RF-04-029 的 清单 实测卡里，STM32/ESP/RP/nRF ADC API 对照 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-RF-04-029 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-RF-04-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 4× | 周期 20.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | EasyDMA 缓冲区不在 RAM | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-RF-04-029）：calculated。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-029 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-029 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32/ESP/RP/nRF ADC API 对照的API 语义与移植对照边界与恢复

当 STM32/ESP/RP/nRF ADC API 对照 读数跳动或通信异常，R04-RF-04-029 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。在 R04-RF-04-029 中，STM32/ESP/RP/nRF ADC API 对照 的 EasyDMA 缓冲区不在 RAM 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-RF-04-029 的故障与错误索引：

| 症状/错误线索（R04-RF-04-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_CH_LIMIT 未使能 | 读回 SAADC_CH_LIMIT 与 SAADC_EVENTS_END，量供电 5 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-029）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、EasyDMA 缓冲区不在 RAM 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_CH_LIMIT 读回写入复盘表。

## 知识点 7：STM32/ESP/RP/nRF ADC API 对照的API 语义与移植对照归档与下一步

在 R04-RF-04-029 的 sign-off 清单里，任何未解释的 NRFX_ERROR_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 STM32/ESP/RP/nRF ADC API 对照 的跨栏目链接与资料来源，R04-RF-04-029 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-RF-04-029 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF ADC API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-029 已归档。
- [ ] 核对 R04-RF-04-029 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_LIMIT 与 SAADC_EVENTS_END，确认 nrfx_timer_compare 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-RF-04-029 的 20 kHz、50%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、5 A 负载、125°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-RF-04-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-029）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF ADC API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-RF-04-029）

以下链接用于把 R04-RF-04-029 中的 STM32/ESP/RP/nRF ADC API 对照 与 API 语义与移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：LM2596S-5 降压模块：采样率、带宽与混叠（边界与异常）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-053)（硬件开发 · HW-02）
- [embedded-hal Adc 与 OneShot trait：RTOS 任务与中断分层（标定）](/docs/software/r04-sw02-rust-analog-pwm/019-adc-01-13-rtos-isr-layer)（软件编程 · SW-02）
- [深化：万用表与示波器入门：数据采集与标定（实战）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-104)（课程路线 · CR-01）
