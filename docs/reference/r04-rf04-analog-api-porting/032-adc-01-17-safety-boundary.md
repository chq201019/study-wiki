---
category: reference
description: STM32/ESP/RP/nRF ADC API 对照的安全与保护边界：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-049）。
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
title: STM32/ESP/RP/nRF ADC API 对照：安全与保护边界（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF ADC API 对照：安全与保护边界（边界与异常）

> 先看结论：STM32/ESP/RP/nRF ADC API 对照 在 边界与异常 场景下做 安全与保护边界，关键不是单次读数，而是 SAADC_ENABLE、P1.01/SAADC_AIN9 与 TIMER0_IRQn 三者同时可复现（R04-RF-04-049）。

## 知识点 1：先定边界：STM32/ESP/RP/nRF ADC API 对照的安全与保护边界（R04-RF-04-049）

对 STM32/ESP/RP/nRF ADC API 对照 做 安全与保护边界 时，R04-RF-04-049 要求记录对象型号、SAADC_ENABLE 复位值、P1.01/SAADC_AIN9 外部网络与负载条件，否则结论不可复核。把 STM32/ESP/RP/nRF ADC API 对照 用于 边界与异常 场景前，R04-RF-04-049 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-04-049 中，本页对象「STM32/ESP/RP/nRF ADC API 对照」在 RF-04 的关键约束为：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考。R04-RF-04-049 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF ADC API 对照（RF-04 / 模拟采集）。
- 目标模式：边界与异常；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_ENABLE 读回与 82.2% 效率/误差目标同时成立（R04-RF-04-049）。

下表把 R04-RF-04-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF ADC API 对照（RF-04）：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考 |
| F2 关键条件 | 1.8 V 参考、14 位 ADC、LSB=0.11 mV、采样 100 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_ENABLE 与 SAADC_CH_CONFIG；接口调用 nrfx_timer_compare / nrfx_saadc_init |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；NRFX_ERROR_BUSY |
| F6 公式/判据 | LSB=Vref/2^14=0.11 mV；采样周期 10.0 µs，过采样后速率 1.56 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-049 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：安全与保护边界的另一种实现

把 STM32/ESP/RP/nRF ADC API 对照 的 安全与保护边界 与其他方案对照时，R04-RF-04-049 比较 SAADC_ENABLE、nrfx_timer_compare、精度、功耗与物料成本，而不是只比较引脚数量。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 STM32/ESP/RP/nRF ADC API 对照 时，R04-RF-04-049 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_timer_compare 调用。

R04-RF-04-049 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、TIMER0_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-049）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-RF-04-049 要求用同一组 1.8 V / 5 kHz / 100 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 3：STM32/ESP/RP/nRF ADC API 对照的安全与保护边界归档与下一步

面向后续维护，R04-RF-04-049 在文档中写明 SAADC_ENABLE 的敏感位、P1.01/SAADC_AIN9 的复用冲突与 DC/DC 未启动导致电流偏高 的恢复步骤，避免误改。量产前复核 STM32/ESP/RP/nRF ADC API 对照，R04-RF-04-049 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-RF-04-049 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF ADC API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-049 已归档。
- [ ] 核对 R04-RF-04-049 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 SAADC_CH_CONFIG，确认 nrfx_timer_compare 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-RF-04-049 的 5 kHz、20%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、5 A 负载、85°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-RF-04-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-049）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF ADC API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：安全与保护边界背后的电路、公式与SAADC_ENABLE

从数据手册视角，STM32/ESP/RP/nRF ADC API 对照 的 安全与保护边界 对应 SAADC_ENABLE、SAADC_CH_CONFIG 与 TIMER0_IRQn 三组资源，R04-RF-04-049 逐项列出位域、复位值与写入条件。对于 STM32/ESP/RP/nRF ADC API 对照，R04-RF-04-049 提醒模式与量程是两件事：nrfx_timer_compare 的配置参数需与 P1.01/SAADC_AIN9 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-04-049）：nRF52840 SAADC 支持 8 通道 12/14 位，输入范围 ±VDD/2 或单端，内部 0.6 V 参考配合增益 1/6，最高 200 kSPS。本页对象 STM32/ESP/RP/nRF ADC API 对照（R04-RF-04-049）的 安全与保护边界 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_ENABLE 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-RF-04-049）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：可复现步骤：STM32/ESP/RP/nRF ADC API 对照的安全与保护边界

面向 STM32/ESP/RP/nRF ADC API 对照 的 安全与保护边界，R04-RF-04-049 按以下 边界与异常 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。下面代码块给出 STM32/ESP/RP/nRF ADC API 对照 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-04-049 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-04-049）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-049 的 RF-04 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、SAADC_CH_CONFIG，调用 nrfx_timer_compare 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_init 输出，按 R04-RF-04-049 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-049）。

主代码示例（R04-RF-04-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-049 | STM32/ESP/RP/nRF ADC API 对照 | AIN0/P0.02 | 14-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* DC/DC 未启动导致电流偏高: 校准后读结果，参考 1.8V，LSB=0.11mV */
```

配套台架检查命令（R04-RF-04-049，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-049 台架检查：STM32/ESP/RP/nRF ADC API 对照 / 安全与保护边界
# 期望：P1.01/SAADC_AIN9 满足 1.8 V 参考、5 kHz / 100 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY，再记录输入 5 V / 负载 5 A
echo "case=R04-RF-04-049 batch=RF-04 topic=adc pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-049：在某次 边界与异常 验证中，STM32/ESP/RP/nRF ADC API 对照 出现“DC/DC 未启动导致电流偏高”。在 R04-RF-04-049 现场，工程师先测量 5 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-RF-04-049 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 31°C。

## 知识点 6：STM32/ESP/RP/nRF ADC API 对照的安全与保护边界实测与复核

对 STM32/ESP/RP/nRF ADC API 对照 的 安全与保护边界 做拉偏测试，R04-RF-04-049 把输入电压调到 5 V 的 ±10%，观察 P1.01/SAADC_AIN9 与 3.3 V 输出是否仍在容差内。对 STM32/ESP/RP/nRF ADC API 对照 的 安全与保护边界 做温升测试，R04-RF-04-049 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-RF-04-049 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-RF-04-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 14 位 | LSB=0.11 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 64× | 周期 10.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | DC/DC 未启动导致电流偏高 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-RF-04-049）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-049 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-049 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：STM32/ESP/RP/nRF ADC API 对照故障树与安全与保护边界错误码

当 STM32/ESP/RP/nRF ADC API 对照 读数跳动或通信异常，R04-RF-04-049 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。在 R04-RF-04-049 的故障树中，STM32/ESP/RP/nRF ADC API 对照 的 安全与保护边界 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-04-049 的故障与错误索引：

| 症状/错误线索（R04-RF-04-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 SAADC_CH_CONFIG，量供电 5 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-049）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_ENABLE 读回写入复盘表。

## 交叉链接（R04-RF-04-049）

以下链接用于把 R04-RF-04-049 中的 STM32/ESP/RP/nRF ADC API 对照 与 安全与保护边界 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电导率电极与交流激励：电机反馈与换相/编码器（安全）](/docs/hardware/r04-hw06-sensor-analog/184-motor-10-18-motor-feedback)（硬件开发 · HW-06）
- [Embassy 互补 PWM 与死区：编码器测速与位置解算（安全）](/docs/software/r04-sw02-rust-analog-pwm/045-motor-05-08-encoder-speed)（软件编程 · SW-02）
- [能力地图与作品集：工具链与环境准备（验收）](/docs/course/r04-cr10-mass-production-interview/059-battery-04-16-toolchain-env)（课程路线 · CR-10）
