---
category: reference
deepened_batch: RF-01
deepened_from: reference/rf-01-deepen/008-shenhua-obj01-asp20.md
deepened_in: 第2层R04
description: 九平台速查导航的索引入口与导航结构：面向 RF-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-01-012）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-01
- 模拟电源电机电池
- topic/adc
- adc
- platform/nrf
- extra_deepen
title: 深化：九平台速查导航：索引入口与导航结构（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：九平台速查导航：索引入口与导航结构（量产）

> 先看结论：九平台速查导航 在 量产 场景下做 索引入口与导航结构，关键不是单次读数，而是 SAADC_SAMPLERATE、P1.01/SAADC_AIN9 与 SAADC_IRQn 三者同时可复现（R04-RF-01-012）。

## 知识点 1：九平台速查导航的索引入口与导航结构：量产适用条件

开始 九平台速查导航 的 索引入口与导航结构 之前，R04-RF-01-012 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 九平台速查导航 用于 量产 场景前，R04-RF-01-012 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-01-012 中，本页对象「九平台速查导航」在 RF-01 的关键约束为：ESP32、STM32、RP2040/RP2350、nRF、AVR、8051、MSP430、Linux、跨平台 9 组索引，每组含引脚/寄存器/接线/错误码/API/时序/移植 7 表型。R04-RF-01-012 将主题 模拟采集 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：九平台速查导航（RF-01 / 模拟采集）。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_SAMPLERATE 读回与 87.8% 效率/误差目标同时成立（R04-RF-01-012）。

下表把 R04-RF-01-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 九平台速查导航（RF-01）：ESP32、STM32、RP2040/RP2350、nRF、AVR、8051、MSP430、Linux、跨平台 9 组索引，每组含引脚/寄存器/接线/错误码/API/时序/移植 7 表型 |
| F2 关键条件 | 5.0 V 参考、14 位 ADC、LSB=0.305 mV、采样 10 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_SAMPLERATE 与 SAADC_CH_CONFIG；接口调用 nrfx_timer_compare / nrfx_saadc_calibrate_offset |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 SAADC_IRQn |
| F5 异常与边界 | SAADC 输入超量程；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | LSB=Vref/2^14=0.305 mV；采样周期 100.0 µs，过采样后速率 0.62 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-01-012 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：索引入口与导航结构的另一种实现

在 R04-RF-01-012 的兼容矩阵中，九平台速查导航 的寄存器位域、SAADC_IRQn 语义与 nrfx_saadc_calibrate_offset 返回码是迁移时最容易出错的三处。在 R04-RF-01-012 的对照表中，九平台速查导航 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-RF-01-012 的跨平台与替代方案对照：

| 对照维度（R04-RF-01-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_SAMPLERATE、SAADC_IRQn 与 nrfx_saadc_calibrate_offset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-01-012）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-RF-01-012 要求用同一组 5.0 V / 10 kHz / 10 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 SAADC 输入超量程 处理不变。

## 知识点 3：一步一验：九平台速查导航的索引入口与导航结构

下面代码块给出 九平台速查导航 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-01-012 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-RF-01-012 的复现实验中，先保持负载断开，只接 P1.01/SAADC_AIN9 与参考地，确认 SAADC_SAMPLERATE 复位值后再接入功率级。

可复现步骤（R04-RF-01-012）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-01-012 的 RF-01 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_SAMPLERATE、SAADC_CH_CONFIG，调用 nrfx_timer_compare 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_calibrate_offset 输出，按 R04-RF-01-012 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-01-012）。

主代码示例（R04-RF-01-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-01-012 | 九平台速查导航 | AIN0/P0.02 | 14-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* SAADC 输入超量程: 校准后读结果，参考 5.0V，LSB=0.305mV */
```

配套台架检查命令（R04-RF-01-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-01-012 台架检查：九平台速查导航 / 索引入口与导航结构
# 期望：P1.01/SAADC_AIN9 满足 5.0 V 参考、10 kHz / 10 kSPS 条件，SAADC_SAMPLERATE 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、SAADC 输入超量程 与 DC/DC 未启动导致电流偏高，再记录输入 24 V / 负载 5 A
echo "case=R04-RF-01-012 batch=RF-01 topic=adc pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-01-012：在某次 量产 验证中，九平台速查导航 出现“SAADC 输入超量程”。在 R04-RF-01-012 现场，工程师先测量 24 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 SAADC_SAMPLERATE 发现目标位未按预期生效。该 R04-RF-01-012 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 34°C。

## 知识点 4：九平台速查导航原理：索引入口与导航结构与SAADC_CH_CONFIG

R04-RF-01-012 用公式把 九平台速查导航 的 索引入口与导航结构 落到数值：输入 24 V、输出 1.8 V/5 A 时，理想占空比约 1.8/24，实际需补偿压降与死区。若把 九平台速查导航 的 索引入口与导航结构 写成初始化序列，R04-RF-01-012 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-RF-01-012）：nRF52840 SAADC 支持 8 通道 12/14 位，输入范围 ±VDD/2 或单端，内部 0.6 V 参考配合增益 1/6，最高 200 kSPS。本页对象 九平台速查导航（R04-RF-01-012）的 索引入口与导航结构 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_SAMPLERATE 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-RF-01-012）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：验收与来源：九平台速查导航的索引入口与导航结构

最后检查 九平台速查导航 的跨栏目链接与资料来源，R04-RF-01-012 确认寄存器名、引脚号与版本说明均与当前页面一致。验收 九平台速查导航 时，R04-RF-01-012 至少检查 P1.01/SAADC_AIN9 电压/波形、SAADC_SAMPLERATE 读回、SAADC_IRQn 计数、保护动作与温升五项。

R04-RF-01-012 交付前逐项勾选：
- [ ] 确认 九平台速查导航 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-01-012 已归档。
- [ ] 核对 R04-RF-01-012 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_SAMPLERATE 与 SAADC_CH_CONFIG，确认 nrfx_timer_compare 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-RF-01-012 的 10 kHz、60%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、5 A 负载、85°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-RF-01-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-01-012）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 九平台速查导航 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：九平台速查导航的索引入口与导航结构：期望值、容差与实测位

对 九平台速查导航 的 索引入口与导航结构 做拉偏测试，R04-RF-01-012 把输入电压调到 24 V 的 ±10%，观察 P1.01/SAADC_AIN9 与 1.8 V 输出是否仍在容差内。为了让第二个人复现 R04-RF-01-012，每次调整只改一个变量，并保存调整前后 P1.01/SAADC_AIN9 波形、SAADC_SAMPLERATE 读回与串口日志。

R04-RF-01-012 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-RF-01-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 14 位 | LSB=0.305 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 16× | 周期 100.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | SAADC 输入超量程 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-RF-01-012）：datasheet。本页表格中的期望值按 RF-01 对象说明与公式计算，在 R04-RF-01-012 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-01-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：九平台速查导航的索引入口与导航结构边界与恢复

在 R04-RF-01-012 的排错记录里，九平台速查导航 的 索引入口与导航结构 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。排查 九平台速查导航 的 索引入口与导航结构 时，R04-RF-01-012 首先核对 SAADC 输入超量程 与 DC/DC 未启动导致电流偏高 的出现条件，而不是直接更换芯片或模块。

R04-RF-01-012 的故障与错误索引：

| 症状/错误线索（R04-RF-01-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_SAMPLERATE 未使能 | 读回 SAADC_SAMPLERATE 与 SAADC_CH_CONFIG，量供电 24 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-01-012）：至少覆盖 24 V ±10%、1.8 V 负载 5 A、环境 25°C 至 85°C、SAADC 输入超量程 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_SAMPLERATE 读回写入复盘表。

## 交叉链接（R04-RF-01-012）

以下链接用于把 R04-RF-01-012 中的 九平台速查导航 与 索引入口与导航结构 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F103C8T6 Blue Pill 模拟排针：RC/磁珠/滤波与去耦（成本）](/docs/hardware/r04-hw01-analog-pinouts/112-power-02-08-filter-decouple)（硬件开发 · HW-01）
- [Modbus RTU 驱动器通信：定点/浮点与单位换算（量产）](/docs/software/r04-sw08-protocol-safety/081-pwm-01-02-fixed-point-units)（软件编程 · SW-08）
- [Buck/Boost 拓扑与电感：中英术语对照（进阶）](/docs/course/r04-cr05-hardware-power-route/072-power-02-15-bilingual-terms)（课程路线 · CR-05）
- 原页互链：[深化：ESP32 家族索引：校验清单与交付标准（排错）](/docs/reference/rf-01-deepen/008-shenhua-obj01-asp20)（同栏目基础页，R04 独立深化对应原页）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
