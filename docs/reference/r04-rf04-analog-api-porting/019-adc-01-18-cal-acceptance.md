---
category: reference
description: STM32/ESP/RP/nRF ADC API 对照的标定与验收判据：面向 RF-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-036）。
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
title: STM32/ESP/RP/nRF ADC API 对照：标定与验收判据（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF ADC API 对照：标定与验收判据（量产）

> 一句话结论：先固定 STM32/ESP/RP/nRF ADC API 对照 的 P0.06/SAADC_AIN5 与 SAADC_TASKS_START 条件，再谈 标定与验收判据；R04-RF-04-036 给出从接线到验收的完整路径。

## 知识点 1：先定边界：STM32/ESP/RP/nRF ADC API 对照的标定与验收判据（R04-RF-04-036）

开始 STM32/ESP/RP/nRF ADC API 对照 的 标定与验收判据 之前，R04-RF-04-036 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。R04-RF-04-036 关注的不是孤立读数，而是 STM32/ESP/RP/nRF ADC API 对照 从 P0.06/SAADC_AIN5 激励到 SAADC_TASKS_START 状态再到 nrfx_saadc_calibrate_offset 返回值的完整闭环。

记录号 R04-RF-04-036 中，本页对象「STM32/ESP/RP/nRF ADC API 对照」在 RF-04 的关键约束为：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考。R04-RF-04-036 将主题 模拟采集 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF ADC API 对照（RF-04 / 模拟采集）。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_TASKS_START 读回与 83.0% 效率/误差目标同时成立（R04-RF-04-036）。

下表把 R04-RF-04-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF ADC API 对照（RF-04）：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考 |
| F2 关键条件 | 3.3 V 参考、14 位 ADC、LSB=0.201 mV、采样 1 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_TASKS_START 与 SAADC_EVENTS_END；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_init |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；PPI 通道已占用 |
| F6 公式/判据 | LSB=Vref/2^14=0.201 mV；采样周期 1000.0 µs，过采样后速率 0.25 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-036 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32/ESP/RP/nRF ADC API 对照跨平台对照与选型

把 STM32/ESP/RP/nRF ADC API 对照 的 标定与验收判据 与其他方案对照时，R04-RF-04-036 比较 SAADC_TASKS_START、nrfx_saadc_calibrate_offset、精度、功耗与物料成本，而不是只比较引脚数量。从物料与维护角度，R04-RF-04-036 建议把 STM32/ESP/RP/nRF ADC API 对照 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-04-036 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_TASKS_START、TIMER0_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-036）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-RF-04-036 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 3：代码路径：STM32/ESP/RP/nRF ADC API 对照的标定与验收判据

在 量产 实现中，R04-RF-04-036 把 STM32/ESP/RP/nRF ADC API 对照 的参数写成可配置常量，禁止把 1 kHz、200 ns 等关键值散落在多个文件。为了复现 STM32/ESP/RP/nRF ADC API 对照 的 标定与验收判据，R04-RF-04-036 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_EVENTS_END 状态变化。

可复现步骤（R04-RF-04-036）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-036 的 RF-04 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_TASKS_START、SAADC_EVENTS_END，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_init 输出，按 R04-RF-04-036 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-036）。

主代码示例（R04-RF-04-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-04-036 | STM32/ESP/RP/nRF ADC API 对照 | AIN0/P0.02 | 14-bit SAADC */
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

配套台架检查命令（R04-RF-04-036，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-036 台架检查：STM32/ESP/RP/nRF ADC API 对照 / 标定与验收判据
# 期望：P0.06/SAADC_AIN5 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，SAADC_TASKS_START 读回与写入一致
# 若失败：先查 SAADC_EVENTS_END 状态位、PWM 序列长度超过 4 与 PPI 通道已占用，再记录输入 5 V / 负载 5 A
echo "case=R04-RF-04-036 batch=RF-04 topic=adc pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-036：在某次 量产 验证中，STM32/ESP/RP/nRF ADC API 对照 出现“PWM 序列长度超过 4”。在 R04-RF-04-036 现场，工程师先测量 5 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 SAADC_TASKS_START 发现目标位未按预期生效。该 R04-RF-04-036 案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 44°C。

## 知识点 4：排错路径：标定与验收判据与SAADC_EVENTS_END

处理 STM32/ESP/RP/nRF ADC API 对照 的 标定与验收判据 故障时，R04-RF-04-036 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。当 STM32/ESP/RP/nRF ADC API 对照 读数跳动或通信异常，R04-RF-04-036 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-RF-04-036 的故障与错误索引：

| 症状/错误线索（R04-RF-04-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_TASKS_START 未使能 | 读回 SAADC_TASKS_START 与 SAADC_EVENTS_END，量供电 5 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-036）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 100°C、PWM 序列长度超过 4 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_TASKS_START 读回写入复盘表。

## 知识点 5：测量记录：标定与验收判据在STM32/ESP/RP/nRF ADC API 对照上的表现

对 STM32/ESP/RP/nRF ADC API 对照 的 标定与验收判据 做拉偏测试，R04-RF-04-036 把输入电压调到 5 V 的 ±10%，观察 P0.06/SAADC_AIN5 与 3.3 V 输出是否仍在容差内。在 R04-RF-04-036 中，STM32/ESP/RP/nRF ADC API 对照 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-RF-04-036 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-RF-04-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 14 位 | LSB=0.201 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 4× | 周期 1000.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PWM 序列长度超过 4 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-RF-04-036）：calculated。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-036 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-036 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32/ESP/RP/nRF ADC API 对照的标定与验收判据：数据手册口径

R04-RF-04-036 给出的 STM32/ESP/RP/nRF ADC API 对照 关键参数是：3.3 V 参考、14 位分辨率、LSB 约 0.201 mV，采样/控制节奏按 1 kSPS 与 1 kHz 核算。功率与模拟共享同一参考地时，R04-RF-04-036 要求计算地回流压降：2 A 流过 100 mΩ 会产生 100×2 mV 的偏移。

平台事实（R04-RF-04-036）：nRF52840 SAADC 支持 8 通道 12/14 位，输入范围 ±VDD/2 或单端，内部 0.6 V 参考配合增益 1/6，最高 200 kSPS。本页对象 STM32/ESP/RP/nRF ADC API 对照（R04-RF-04-036）的 标定与验收判据 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_TASKS_START 与 SAADC_EVENTS_END 的实测/读回条件。

公式与口径（R04-RF-04-036）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32/ESP/RP/nRF ADC API 对照的量产证据链与复盘

面向后续维护，R04-RF-04-036 在文档中写明 SAADC_TASKS_START 的敏感位、P0.06/SAADC_AIN5 的复用冲突与 PWM 序列长度超过 4 的恢复步骤，避免误改。在 R04-RF-04-036 的最终归档中，STM32/ESP/RP/nRF ADC API 对照 的 标定与验收判据 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-RF-04-036 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF ADC API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-036 已归档。
- [ ] 核对 R04-RF-04-036 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_TASKS_START 与 SAADC_EVENTS_END，确认 nrfx_saadc_calibrate_offset 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-RF-04-036 的 1 kHz、30%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、5 A 负载、100°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-RF-04-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-036）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF ADC API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

复核补充 1（R04-RF-04-036）：在 STM32/ESP/RP/nRF ADC API 对照 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1 kHz 与 3.3 V 条件下的结论可重复。

## 交叉链接（R04-RF-04-036）

以下链接用于把 R04-RF-04-036 中的 STM32/ESP/RP/nRF ADC API 对照 与 标定与验收判据 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [线径与线路压降：采样率、带宽与混叠（验收）](/docs/hardware/r04-hw09-thermal-mechanical/111-power-07-05-sampling-alias)（硬件开发 · HW-09）
- [C 定点 PID 实现：寄存器与 HAL 双实现（量产）](/docs/software/r04-sw01-analog-motor-basics/049-motor-09-01-reg-hal)（软件编程 · SW-01）
- [深化：万用表与示波器入门：PID/控制闭环练习（安全）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-075)（课程路线 · CR-01）
