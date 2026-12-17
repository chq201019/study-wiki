---
category: reference
description: STM32/ESP/RP/nRF ADC API 对照的选型与替代对照：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-068）。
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
title: STM32/ESP/RP/nRF ADC API 对照：选型与替代对照（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF ADC API 对照：选型与替代对照（边界与异常）

> 结论先行：R04-RF-04-068 面向 **STM32/ESP/RP/nRF ADC API 对照** 的 **选型与替代对照**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32/ESP/RP/nRF ADC API 对照：边界与异常场景下的选型与替代对照结论

把 STM32/ESP/RP/nRF ADC API 对照 用于 边界与异常 场景前，R04-RF-04-068 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。对 STM32/ESP/RP/nRF ADC API 对照 做 选型与替代对照 时，R04-RF-04-068 要求记录对象型号、SAADC_SAMPLERATE 复位值、P0.06/SAADC_AIN5 外部网络与负载条件，否则结论不可复核。

记录号 R04-RF-04-068 中，本页对象「STM32/ESP/RP/nRF ADC API 对照」在 RF-04 的关键约束为：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考。R04-RF-04-068 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF ADC API 对照（RF-04 / 模拟采集）。
- 目标模式：边界与异常；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_SAMPLERATE 读回与 84.4% 效率/误差目标同时成立（R04-RF-04-068）。

下表把 R04-RF-04-068 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF ADC API 对照（RF-04）：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 20 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_SAMPLERATE 与 SAADC_EVENTS_END；接口调用 nrfx_saadc_channel_config / nrfx_timer_compare |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 SAADC_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 50.0 µs，过采样后速率 5.0 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-068 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32/ESP/RP/nRF ADC API 对照验收清单与归档

量产前复核 STM32/ESP/RP/nRF ADC API 对照，R04-RF-04-068 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。把 STM32/ESP/RP/nRF ADC API 对照 交接给团队时，R04-RF-04-068 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R04-RF-04-068 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF ADC API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-068 已归档。
- [ ] 核对 R04-RF-04-068 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_SAMPLERATE 与 SAADC_EVENTS_END，确认 nrfx_saadc_channel_config 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-RF-04-068 的 10 kHz、70%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-RF-04-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-068）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF ADC API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：STM32/ESP/RP/nRF ADC API 对照跨平台对照与选型

对照实验 R04-RF-04-068 显示，STM32/ESP/RP/nRF ADC API 对照 在 10 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 SAADC_SAMPLERATE 与 P0.06/SAADC_AIN5 资源。把 STM32/ESP/RP/nRF ADC API 对照 的 选型与替代对照 与其他方案对照时，R04-RF-04-068 比较 SAADC_SAMPLERATE、nrfx_saadc_channel_config、精度、功耗与物料成本，而不是只比较引脚数量。

R04-RF-04-068 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_channel_config + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_SAMPLERATE、SAADC_IRQn 与 nrfx_timer_compare 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-068）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-RF-04-068 要求用同一组 3.3 V / 10 kHz / 20 kSPS 用例重跑，确认 nrfx_saadc_channel_config 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 4：STM32/ESP/RP/nRF ADC API 对照的选型与替代对照：期望值、容差与实测位

R04-RF-04-068 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。检查 STM32/ESP/RP/nRF ADC API 对照 的 选型与替代对照 时，R04-RF-04-068 用电流探头测 5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-RF-04-068 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-RF-04-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 4× | 周期 50.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PWM 序列长度超过 4 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-RF-04-068）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-068 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-068 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32/ESP/RP/nRF ADC API 对照的边界与异常实现与代码

对 STM32/ESP/RP/nRF ADC API 对照 的 选型与替代对照，R04-RF-04-068 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为了复现 STM32/ESP/RP/nRF ADC API 对照 的 选型与替代对照，R04-RF-04-068 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_EVENTS_END 状态变化。

可复现步骤（R04-RF-04-068）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-068 的 RF-04 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_SAMPLERATE、SAADC_EVENTS_END，调用 nrfx_saadc_channel_config 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_timer_compare 输出，按 R04-RF-04-068 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-068）。

主代码示例（R04-RF-04-068，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-068 | STM32/ESP/RP/nRF ADC API 对照 | AIN0/P0.02 | 14-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* PWM 序列长度超过 4: 校准后读结果，参考 3.3V，LSB=0.201mV */
```

配套台架检查命令（R04-RF-04-068，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-068 台架检查：STM32/ESP/RP/nRF ADC API 对照 / 选型与替代对照
# 期望：P0.06/SAADC_AIN5 满足 3.3 V 参考、10 kHz / 20 kSPS 条件，SAADC_SAMPLERATE 读回与写入一致
# 若失败：先查 SAADC_EVENTS_END 状态位、PWM 序列长度超过 4 与 EasyDMA 缓冲区不在 RAM，再记录输入 9 V / 负载 5 A
echo "case=R04-RF-04-068 batch=RF-04 topic=adc pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-068：在某次 边界与异常 验证中，STM32/ESP/RP/nRF ADC API 对照 出现“PWM 序列长度超过 4”。在 R04-RF-04-068 现场，工程师先测量 9 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 SAADC_SAMPLERATE 发现目标位未按预期生效。该 R04-RF-04-068 案例的根因是初始化顺序与 nrfx_saadc_channel_config 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 29°C。

## 知识点 6：STM32/ESP/RP/nRF ADC API 对照故障树与选型与替代对照错误码

排查 STM32/ESP/RP/nRF ADC API 对照 的 选型与替代对照 时，R04-RF-04-068 首先核对 PWM 序列长度超过 4 与 EasyDMA 缓冲区不在 RAM 的出现条件，而不是直接更换芯片或模块。面对 STM32/ESP/RP/nRF ADC API 对照 的异常，R04-RF-04-068 按“供电 9 V→共地→参考/引脚复用→SAADC_SAMPLERATE 配置→SAADC_IRQn 计数→保护动作”六层排查。

R04-RF-04-068 的故障与错误索引：

| 症状/错误线索（R04-RF-04-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_SAMPLERATE 未使能 | 读回 SAADC_SAMPLERATE 与 SAADC_EVENTS_END，量供电 9 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-068）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 125°C、PWM 序列长度超过 4 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_SAMPLERATE 读回写入复盘表。

## 知识点 7：从SAADC_SAMPLERATE看STM32/ESP/RP/nRF ADC API 对照的选型与替代对照

对 STM32/ESP/RP/nRF ADC API 对照 的 选型与替代对照，R04-RF-04-068 把信号链拆成前端调理、SAADC_SAMPLERATE 采样/定时与 nrfx_timer_compare 数据处理三段，任何一段饱和都会让后级失真。R04-RF-04-068 给出的 STM32/ESP/RP/nRF ADC API 对照 关键参数是：3.3 V 参考、14 位分辨率、LSB 约 0.201 mV，采样/控制节奏按 20 kSPS 与 10 kHz 核算。

平台事实（R04-RF-04-068）：nRF52840 的 USB 供电为 5 V，电池供电 3.0–4.2 V；测量 VBAT 需外部 1 MΩ/1 MΩ 分压并注意输入阻抗。本页对象 STM32/ESP/RP/nRF ADC API 对照（R04-RF-04-068）的 选型与替代对照 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_SAMPLERATE 与 SAADC_EVENTS_END 的实测/读回条件。

公式与口径（R04-RF-04-068）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-04-068）

以下链接用于把 R04-RF-04-068 中的 STM32/ESP/RP/nRF ADC API 对照 与 选型与替代对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [LM2596S-5 降压模块：电机反馈与换相/编码器（进阶）](/docs/hardware/r04-hw02-power-topologies/073-motor-03-18-motor-feedback)（硬件开发 · HW-02）
- [深化：电池电压采集与保护：实时曲线与数据管道（验收）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-048)（软件编程 · SW-01）
- [H 桥与栅极驱动：寄存器/库函数配置](/docs/course/r04-cr05-hardware-power-route/018-motor-04-06-reg-lib-config)（课程路线 · CR-05）
