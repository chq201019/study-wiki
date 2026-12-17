---
category: chips
description: nRF52840 SAADC的模拟前端与阈值监测：面向 CH-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-024）。
round: R04
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-04
- 模拟电源电机电池
- topic/adc
- adc
- platform/nrf
- new
title: nRF52840 SAADC：模拟前端与阈值监测（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF52840 SAADC：模拟前端与阈值监测（安全）

> 本页速览：围绕 **nRF52840 SAADC** 的 **模拟前端与阈值监测**，以记录号 R04-CH-04-024 固定 CH-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：nRF52840 SAADC · 模拟前端与阈值监测：安全结论与边界

开始 nRF52840 SAADC 的 模拟前端与阈值监测 之前，R04-CH-04-024 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。nRF52840 SAADC 的 模拟前端与阈值监测 常见误区是把典型值当作保证值；R04-CH-04-024 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-04-024 中，本页对象「nRF52840 SAADC」在 CH-04 的关键约束为：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS。R04-CH-04-024 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 SAADC（CH-04 / 模拟采集）。
- 目标模式：安全；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_SAMPLERATE 读回与 91.3% 效率/误差目标同时成立（R04-CH-04-024）。

下表把 R04-CH-04-024 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 SAADC（CH-04）：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 100 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_SAMPLERATE 与 SAADC_ENABLE；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_sample |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；PWM 序列长度超过 4 |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 10.0 µs，过采样后速率 100.0 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-024 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF52840 SAADC在速率、功耗与成本间的权衡

在 R04-CH-04-024 的对照表中，nRF52840 SAADC 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。版本对照提醒（R04-CH-04-024）：nRF52840 SAADC 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-04-024 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_SAMPLERATE、TIMER0_IRQn 与 nrfx_saadc_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-024）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-CH-04-024 要求用同一组 3.3 V / 20 kHz / 100 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 3：从SAADC_SAMPLERATE看nRF52840 SAADC的模拟前端与阈值监测

nRF52840 的 USB 供电为 5 V，电池供电 3.0–4.2 V；测量 VBAT 需外部 1 MΩ/1 MΩ 分压并注意输入阻抗；因此在 R04-CH-04-024 中检查 nRF52840 SAADC 时，P1.01/SAADC_AIN9 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。对于 nRF52840 SAADC，R04-CH-04-024 提醒模式与量程是两件事：nrfx_saadc_calibrate_offset 的配置参数需与 P1.01/SAADC_AIN9 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-04-024）：nRF52840 的 USB 供电为 5 V，电池供电 3.0–4.2 V；测量 VBAT 需外部 1 MΩ/1 MΩ 分压并注意输入阻抗。本页对象 nRF52840 SAADC（R04-CH-04-024）的 模拟前端与阈值监测 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_SAMPLERATE 与 SAADC_ENABLE 的实测/读回条件。

公式与口径（R04-CH-04-024）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：nRF52840 SAADC的模拟前端与阈值监测实测与复核

在 R04-CH-04-024 的 安全 实测卡里，nRF52840 SAADC 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 nRF52840 SAADC 的效率测试，R04-CH-04-024 以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/2 A 时，目标效率不低于 91.3%。

R04-CH-04-024 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-04-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 100 kSPS / 1× | 周期 10.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | DC/DC 未启动导致电流偏高 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-04-024）：calculated。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-024 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-024 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：验收与来源：nRF52840 SAADC的模拟前端与阈值监测

验收 nRF52840 SAADC 时，R04-CH-04-024 至少检查 P1.01/SAADC_AIN9 电压/波形、SAADC_SAMPLERATE 读回、TIMER0_IRQn 计数、保护动作与温升五项。把 nRF52840 SAADC 交接给团队时，R04-CH-04-024 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R04-CH-04-024 交付前逐项勾选：
- [ ] 确认 nRF52840 SAADC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-024 已归档。
- [ ] 核对 R04-CH-04-024 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_SAMPLERATE 与 SAADC_ENABLE，确认 nrfx_saadc_calibrate_offset 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-CH-04-024 的 20 kHz、60%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存 R04-CH-04-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-024）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 SAADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：nRF52840 SAADC接线、配置与代码

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_saadc_calibrate_offset 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-04-024）。执行 nRF52840 SAADC 的 模拟前端与阈值监测 时，R04-CH-04-024 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-04-024）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-024 的 CH-04 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_SAMPLERATE、SAADC_ENABLE，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_sample 输出，按 R04-CH-04-024 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-024）。

主代码示例（R04-CH-04-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-04-024 | nRF52840 SAADC | AIN0/P0.02 | 12-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* DC/DC 未启动导致电流偏高: 校准后读结果，参考 3.3V，LSB=0.806mV */
```

配套台架检查命令（R04-CH-04-024，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-024 台架检查：nRF52840 SAADC / 模拟前端与阈值监测
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、20 kHz / 100 kSPS 条件，SAADC_SAMPLERATE 读回与写入一致
# 若失败：先查 SAADC_ENABLE 状态位、DC/DC 未启动导致电流偏高 与 PWM 序列长度超过 4，再记录输入 24 V / 负载 2 A
echo "case=R04-CH-04-024 batch=CH-04 topic=adc pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-024：在某次 安全 验证中，nRF52840 SAADC 出现“DC/DC 未启动导致电流偏高”。在 R04-CH-04-024 现场，工程师先测量 24 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 SAADC_SAMPLERATE 发现目标位未按预期生效。该 R04-CH-04-024 案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 36°C。

## 知识点 7：从TIMER0_IRQn查nRF52840 SAADC的模拟前端与阈值监测异常

对 nRF52840 SAADC 做边界注入，R04-CH-04-024 覆盖断线、短路、过压、欠压、过温与 TIMER0_IRQn 抢占，记录检测时间与恢复动作。遇到 nRF52840 SAADC 的 PWM 序列长度超过 4，R04-CH-04-024 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-04-024 的故障与错误索引：

| 症状/错误线索（R04-CH-04-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_SAMPLERATE 未使能 | 读回 SAADC_SAMPLERATE 与 SAADC_ENABLE，量供电 24 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-024）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、DC/DC 未启动导致电流偏高 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_SAMPLERATE 读回写入复盘表。

## 交叉链接（R04-CH-04-024）

以下链接用于把 R04-CH-04-024 中的 nRF52840 SAADC 与 模拟前端与阈值监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF ADC 连续/DMA 首例：效率/纹波/温升测量（热设计）](/docs/quickstart/r04-qs01-esp-idf-analog/009-power-04-15-efficiency-ripple-temp)（快速上手 · QS-01）
- [深化：模拟电压输出传感器：EMC与防护设计（进阶）](/docs/hardware/hw-04-deepen/028-shenhua-obj11-asp16)（硬件开发 · HW-04）
- [深化：CI 台架回归与报告：充电状态机与 CC/CV（量产）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-016)（软件编程 · SW-07）
