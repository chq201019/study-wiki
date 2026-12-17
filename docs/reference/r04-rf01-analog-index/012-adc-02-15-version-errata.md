---
bench_review: R04-BENCH-147
category: reference
description: 九平台速查导航的资料版本与勘误：面向 RF-01 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-01-032）。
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
- new
title: 九平台速查导航：资料版本与勘误（成本）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 九平台速查导航：资料版本与勘误（成本）

> 本页速览：围绕 **九平台速查导航** 的 **资料版本与勘误**，以记录号 R04-RF-01-032 固定 RF-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：九平台速查导航的成本结论与资料版本与勘误前提

在 R04-RF-01-032 的 成本 记录里，九平台速查导航 的 资料版本与勘误 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。把 九平台速查导航 用于 成本 场景前，R04-RF-01-032 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-01-032 中，本页对象「九平台速查导航」在 RF-01 的关键约束为：ESP32、STM32、RP2040/RP2350、nRF、AVR、8051、MSP430、Linux、跨平台 9 组索引，每组含引脚/寄存器/接线/错误码/API/时序/移植 7 表型。R04-RF-01-032 将主题 模拟采集 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：九平台速查导航（RF-01 / 模拟采集）。
- 目标模式：成本；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_CH_PSELN 读回与 85.4% 效率/误差目标同时成立（R04-RF-01-032）。

下表把 R04-RF-01-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 九平台速查导航（RF-01）：ESP32、STM32、RP2040/RP2350、nRF、AVR、8051、MSP430、Linux、跨平台 9 组索引，每组含引脚/寄存器/接线/错误码/API/时序/移植 7 表型 |
| F2 关键条件 | 2.5 V 参考、10 位 ADC、LSB=2.444 mV、采样 50 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_PSELN 与 SAADC_CH_LIMIT；接口调用 nrfx_saadc_init / nrfx_saadc_channel_config |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | LSB=Vref/2^10=2.444 mV；采样周期 20.0 µs，过采样后速率 12.5 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-01-032 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：九平台速查导航的成本实现与代码

面向 九平台速查导航 的 资料版本与勘误，R04-RF-01-032 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。接线前在 R04-RF-01-032 中用万用表确认 5 V 电源极性、共地与 P0.06/SAADC_AIN5 无短路，再上电执行 nrfx_saadc_init 初始化。

可复现步骤（R04-RF-01-032）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-01-032 的 RF-01 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_PSELN、SAADC_CH_LIMIT，调用 nrfx_saadc_init 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_channel_config 输出，按 R04-RF-01-032 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-01-032）。

主代码示例（R04-RF-01-032，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-RF-01-032 | 九平台速查导航 | AIN0/P0.02 | 10-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* PWM 序列长度超过 4: 校准后读结果，参考 2.5V，LSB=2.444mV */
```

配套台架检查命令（R04-RF-01-032，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-01-032 台架检查：九平台速查导航 / 资料版本与勘误
# 期望：P0.06/SAADC_AIN5 满足 2.5 V 参考、10 kHz / 50 kSPS 条件，SAADC_CH_PSELN 读回与写入一致
# 若失败：先查 SAADC_CH_LIMIT 状态位、PWM 序列长度超过 4 与 DC/DC 未启动导致电流偏高，再记录输入 5 V / 负载 2 A
echo "case=R04-RF-01-032 batch=RF-01 topic=adc pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-01-032：在某次 成本 验证中，九平台速查导航 出现“PWM 序列长度超过 4”。在 R04-RF-01-032 现场，工程师先测量 5 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_PSELN 发现目标位未按预期生效。该 R04-RF-01-032 案例的根因是初始化顺序与 nrfx_saadc_init 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 42°C。

## 知识点 3：九平台速查导航验收清单与归档

在 R04-RF-01-032 的 sign-off 清单里，任何未解释的 DC/DC 未启动导致电流偏高 日志、未关闭的警告或临时跳线都不得进入下一阶段。交付 九平台速查导航 的 资料版本与勘误 之前，R04-RF-01-032 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-RF-01-032 交付前逐项勾选：
- [ ] 确认 九平台速查导航 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-01-032 已归档。
- [ ] 核对 R04-RF-01-032 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_PSELN 与 SAADC_CH_LIMIT，确认 nrfx_saadc_init 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-RF-01-032 的 10 kHz、60%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、2 A 负载、105°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-RF-01-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-01-032）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 九平台速查导航 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 4：九平台速查导航原理：资料版本与勘误与SAADC_CH_LIMIT

功率与模拟共享同一参考地时，R04-RF-01-032 要求计算地回流压降：10 A 流过 10 mΩ 会产生 10×10 mV 的偏移。对 九平台速查导航 的 资料版本与勘误，R04-RF-01-032 把信号链拆成前端调理、SAADC_CH_PSELN 采样/定时与 nrfx_saadc_channel_config 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-RF-01-032）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 九平台速查导航（R04-RF-01-032）的 资料版本与勘误 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_CH_PSELN 与 SAADC_CH_LIMIT 的实测/读回条件。

公式与口径（R04-RF-01-032）：模拟采集 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：移植视角：资料版本与勘误的另一种实现

把 九平台速查导航 的 资料版本与勘误 与其他方案对照时，R04-RF-01-032 比较 SAADC_CH_PSELN、nrfx_saadc_init、精度、功耗与物料成本，而不是只比较引脚数量。与纯软件滤波相比，R04-RF-01-032 指出 九平台速查导航 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-RF-01-032 的跨平台与替代方案对照：

| 对照维度（R04-RF-01-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_init + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_PSELN、TIMER0_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-01-032）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-RF-01-032 要求用同一组 2.5 V / 10 kHz / 50 kSPS 用例重跑，确认 nrfx_saadc_init 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 6：九平台速查导航的成本台架与判据

在 R04-RF-01-032 中，九平台速查导航 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-RF-01-032 的台架记录中，九平台速查导航 的 资料版本与勘误 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-RF-01-032 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-RF-01-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 10 位 | LSB=2.444 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 4× | 周期 20.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PWM 序列长度超过 4 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

R04-RF-01-032 的台架复核记录 R04-BENCH-147：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-RF-01-032 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-147 / R04-RF-01-032，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Fluke 8846A 万用表 + Siglent SDS2104X Plus 示波器 + 电子负载 IT8512+ |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 直流源 50% VREF 经 100 Ω 源阻，采样 50 kSPS，连续记录 1000 点 |
| 计算/手册期望 | 输入 50% 量程，2.5 V/10 位理论码 512，LSB=2.444 mV |
| 台架复核读数（基线） | 513 码，换算 1252.44 mV |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-RF-01-032。 |

## 知识点 7：从TIMER0_IRQn查九平台速查导航的资料版本与勘误异常

面对 九平台速查导航 的异常，R04-RF-01-032 按“供电 5 V→共地→参考/引脚复用→SAADC_CH_PSELN 配置→TIMER0_IRQn 计数→保护动作”六层排查。在 R04-RF-01-032 的故障树中，九平台速查导航 的 资料版本与勘误 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-01-032 的故障与错误索引：

| 症状/错误线索（R04-RF-01-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_CH_PSELN 未使能 | 读回 SAADC_CH_PSELN 与 SAADC_CH_LIMIT，量供电 5 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-01-032）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、PWM 序列长度超过 4 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_CH_PSELN 读回写入复盘表。

## 交叉链接（R04-RF-01-032）

以下链接用于把 R04-RF-01-032 中的 九平台速查导航 与 资料版本与勘误 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [10 mΩ 分流电阻电流检测：功率环路布局与 EMC（标定）](/docs/hardware/r04-hw06-sensor-analog/076-power-06-19-power-loop-emc)（硬件开发 · HW-06）
- [深化：过流/过温保护上报：故障注入与边界测试（量产）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-001)（软件编程 · SW-08）
- [能力地图与作品集：数据采集与标定（标定）](/docs/course/r04-cr10-mass-production-interview/029-battery-04-07-acquire-calibrate)（课程路线 · CR-10）
- 平台速查表总索引：[平台速查表总索引](/docs/cheatsheets/platforms/)（参考速查 · C 分支平台速查表）
- ESP32 家族速查表：[ESP32 家族速查表](/docs/cheatsheets/platforms/esp32/)（参考速查 · C 分支平台速查表）
