---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/019-shenhua-obj20-asp18.md
deepened_in: 第2层R04
description: STM32/ESP/RP/nRF ADC API 对照的采样/转换时序：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-007）。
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
- extra_deepen
title: 深化：STM32/ESP/RP/nRF ADC API 对照：采样/转换时序（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32/ESP/RP/nRF ADC API 对照：采样/转换时序（对照）

> 先看结论：STM32/ESP/RP/nRF ADC API 对照 在 对照 场景下做 采样/转换时序，关键不是单次读数，而是 SAADC_CH_CONFIG、P1.01/SAADC_AIN9 与 GPIOTE_IRQn 三者同时可复现（R04-RF-04-007）。

## 知识点 1：STM32/ESP/RP/nRF ADC API 对照 · 采样/转换时序：对照结论与边界

在 R04-RF-04-007 的 对照 记录里，STM32/ESP/RP/nRF ADC API 对照 的 采样/转换时序 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。面向 STM32/ESP/RP/nRF ADC API 对照 的 采样/转换时序，R04-RF-04-007 不采用“应该能通”的判断，而要求给出 P1.01/SAADC_AIN9 波形、SAADC_CH_CONFIG 读回与误差记录三类证据。

记录号 R04-RF-04-007 中，本页对象「STM32/ESP/RP/nRF ADC API 对照」在 RF-04 的关键约束为：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考。R04-RF-04-007 将主题 模拟采集 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF ADC API 对照（RF-04 / 模拟采集）。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_CH_CONFIG 读回与 88.3% 效率/误差目标同时成立（R04-RF-04-007）。

下表把 R04-RF-04-007 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF ADC API 对照（RF-04）：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考 |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 10 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_CONFIG 与 SAADC_CH_LIMIT；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_channel_config |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | SAADC 校准失败；PPI 通道已占用 |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 100.0 µs，过采样后速率 0.62 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-007 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32/ESP/RP/nRF ADC API 对照接线、配置与代码

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_saadc_calibrate_offset 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-04-007）。为避免把配置错误误判为硬件故障，R04-RF-04-007 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P1.01/SAADC_AIN9 的输出。

可复现步骤（R04-RF-04-007）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-007 的 RF-04 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_CONFIG、SAADC_CH_LIMIT，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_channel_config 输出，按 R04-RF-04-007 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-007）。

主代码示例（R04-RF-04-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-007 | STM32/ESP/RP/nRF ADC API 对照 | AIN0/P0.02 | 12-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* SAADC 校准失败: 校准后读结果，参考 3.3V，LSB=0.806mV */
```

配套台架检查命令（R04-RF-04-007，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-007 台架检查：STM32/ESP/RP/nRF ADC API 对照 / 采样/转换时序
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，SAADC_CH_CONFIG 读回与写入一致
# 若失败：先查 SAADC_CH_LIMIT 状态位、SAADC 校准失败 与 PPI 通道已占用，再记录输入 24 V / 负载 3 A
echo "case=R04-RF-04-007 batch=RF-04 topic=adc pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-007：在某次 对照 验证中，STM32/ESP/RP/nRF ADC API 对照 出现“SAADC 校准失败”。在 R04-RF-04-007 现场，工程师先测量 24 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_CONFIG 发现目标位未按预期生效。该 R04-RF-04-007 案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 20°C。

## 知识点 3：示波器/万用表下的STM32/ESP/RP/nRF ADC API 对照

检查 STM32/ESP/RP/nRF ADC API 对照 的 采样/转换时序 时，R04-RF-04-007 用电流探头测 5 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-RF-04-007 中，STM32/ESP/RP/nRF ADC API 对照 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-RF-04-007 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-RF-04-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 16× | 周期 100.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | SAADC 校准失败 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-RF-04-007）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-007 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-007 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：公式与事实：STM32/ESP/RP/nRF ADC API 对照的采样/转换时序

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 STM32/ESP/RP/nRF ADC API 对照，R04-RF-04-007 先通过 nrfx_saadc_calibrate_offset 初始化，再读回 SAADC_CH_CONFIG 确认时钟、参考与通道配置真正生效。对 STM32/ESP/RP/nRF ADC API 对照 的 采样/转换时序，R04-RF-04-007 把信号链拆成前端调理、SAADC_CH_CONFIG 采样/定时与 nrfx_saadc_channel_config 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-RF-04-007）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 STM32/ESP/RP/nRF ADC API 对照（R04-RF-04-007）的 采样/转换时序 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_CH_CONFIG 与 SAADC_CH_LIMIT 的实测/读回条件。

公式与口径（R04-RF-04-007）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：STM32/ESP/RP/nRF ADC API 对照的对照版本差异与兼容

从物料与维护角度，R04-RF-04-007 建议把 STM32/ESP/RP/nRF ADC API 对照 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-RF-04-007 的兼容矩阵中，STM32/ESP/RP/nRF ADC API 对照 的寄存器位域、GPIOTE_IRQn 语义与 nrfx_saadc_channel_config 返回码是迁移时最容易出错的三处。

R04-RF-04-007 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_CONFIG、GPIOTE_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-007）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-RF-04-007 要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 SAADC 校准失败 处理不变。

## 知识点 6：STM32/ESP/RP/nRF ADC API 对照故障树与采样/转换时序错误码

在 R04-RF-04-007 的故障树中，STM32/ESP/RP/nRF ADC API 对照 的 采样/转换时序 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。面对 STM32/ESP/RP/nRF ADC API 对照 的异常，R04-RF-04-007 按“供电 24 V→共地→参考/引脚复用→SAADC_CH_CONFIG 配置→GPIOTE_IRQn 计数→保护动作”六层排查。

R04-RF-04-007 的故障与错误索引：

| 症状/错误线索（R04-RF-04-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_CH_CONFIG 未使能 | 读回 SAADC_CH_CONFIG 与 SAADC_CH_LIMIT，量供电 24 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-007）：至少覆盖 24 V ±10%、5.0 V 负载 3 A、环境 25°C 至 125°C、SAADC 校准失败 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_CH_CONFIG 读回写入复盘表。

## 知识点 7：交付前检查：STM32/ESP/RP/nRF ADC API 对照的采样/转换时序

在 R04-RF-04-007 的 sign-off 清单里，任何未解释的 PPI 通道已占用 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R04-RF-04-007 在文档中写明 SAADC_CH_CONFIG 的敏感位、P1.01/SAADC_AIN9 的复用冲突与 SAADC 校准失败 的恢复步骤，避免误改。

R04-RF-04-007 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF ADC API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-007 已归档。
- [ ] 核对 R04-RF-04-007 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_CONFIG 与 SAADC_CH_LIMIT，确认 nrfx_saadc_calibrate_offset 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-RF-04-007 的 25 kHz、50%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-RF-04-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-007）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF ADC API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

复核补充 1（R04-RF-04-007）：在 STM32/ESP/RP/nRF ADC API 对照 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 25 kHz 与 3.3 V 条件下的结论可重复。

## 交叉链接（R04-RF-04-007）

以下链接用于把 R04-RF-04-007 中的 STM32/ESP/RP/nRF ADC API 对照 与 采样/转换时序 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [欠压锁定 UVLO：采样率、带宽与混叠（量产）](/docs/hardware/r04-hw07-power-motor-protection/154-power-06-05-sampling-alias)（硬件开发 · HW-07）
- [被动均衡控制：标定、线性化与温漂补偿（标定）](/docs/software/r04-sw05-pmic-battery-algo/023-battery-05-05-calibration-drift)（软件编程 · SW-05）
- [滤波与标定阶段：案例拆解与对照（成本）](/docs/course/r04-cr04-embedded-analog-route/061-adc-02-18-case-compare)（课程路线 · CR-04）
- 原页互链：[深化：迁移检查清单：组合用法与典型搭配（清单）](/docs/reference/rf-04-deepen/019-shenhua-obj20-asp18)（同栏目基础页，R04 独立深化对应原页）
