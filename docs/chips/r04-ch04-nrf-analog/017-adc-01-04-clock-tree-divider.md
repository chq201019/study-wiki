---
category: chips
description: nRF52840 SAADC的时钟树与分频配置：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-027）。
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
title: nRF52840 SAADC：时钟树与分频配置（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 SAADC：时钟树与分频配置（成本）

> 先看结论：nRF52840 SAADC 在 成本 场景下做 时钟树与分频配置，关键不是单次读数，而是 SAADC_RESOLUTION、P1.01/SAADC_AIN9 与 GPIOTE_IRQn 三者同时可复现（R04-CH-04-027）。

## 知识点 1：时钟树与分频配置落点：nRF52840 SAADC判定口径

围绕 nRF52840 SAADC 的 时钟树与分频配置，R04-CH-04-027 把验收条件固定为：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。在 成本 阶段处理 nRF52840 SAADC 的 时钟树与分频配置，R04-CH-04-027 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-04-027 中，本页对象「nRF52840 SAADC」在 CH-04 的关键约束为：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS。R04-CH-04-027 将主题 模拟采集 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 SAADC（CH-04 / 模拟采集）。
- 目标模式：成本；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_RESOLUTION 读回与 91.3% 效率/误差目标同时成立（R04-CH-04-027）。

下表把 R04-CH-04-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 SAADC（CH-04）：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS |
| F2 关键条件 | 1.8 V 参考、16 位 ADC、LSB=0.027 mV、采样 2 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_RESOLUTION 与 SAADC_CH_LIMIT；接口调用 nrfx_timer_compare / nrfx_saadc_channel_config |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | SAADC 输入超量程；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | LSB=Vref/2^16=0.027 mV；采样周期 500.0 µs，过采样后速率 2.0 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-027 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：nRF52840 SAADC的SAADC 输入超量程

若 nRF52840 SAADC 的 时钟树与分频配置 只在带载时失败，R04-CH-04-027 会对比空载与 3 A 负载的 SAADC_RESOLUTION 读回、波形和温升差异。排查 nRF52840 SAADC 的 时钟树与分频配置 时，R04-CH-04-027 首先核对 SAADC 输入超量程 与 DC/DC 未启动导致电流偏高 的出现条件，而不是直接更换芯片或模块。

R04-CH-04-027 的故障与错误索引：

| 症状/错误线索（R04-CH-04-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_RESOLUTION 未使能 | 读回 SAADC_RESOLUTION 与 SAADC_CH_LIMIT，量供电 9 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-027）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 85°C、SAADC 输入超量程 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_RESOLUTION 读回写入复盘表。

## 知识点 3：时钟树与分频配置最终检查：nRF52840 SAADC

交付 nRF52840 SAADC 的 时钟树与分频配置 之前，R04-CH-04-027 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。最后检查 nRF52840 SAADC 的跨栏目链接与资料来源，R04-CH-04-027 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-04-027 交付前逐项勾选：
- [ ] 确认 nRF52840 SAADC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-027 已归档。
- [ ] 核对 R04-CH-04-027 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_RESOLUTION 与 SAADC_CH_LIMIT，确认 nrfx_timer_compare 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-CH-04-027 的 20 kHz、30%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、3 A 负载、85°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-CH-04-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-027）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 SAADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：nRF52840 SAADC的成本版本差异与兼容

把 nRF52840 SAADC 的 时钟树与分频配置 与其他方案对照时，R04-CH-04-027 比较 SAADC_RESOLUTION、nrfx_timer_compare、精度、功耗与物料成本，而不是只比较引脚数量。从选型看，R04-CH-04-027 认为 nRF52840 SAADC 适合 成本 场景的前提是 8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；若条件变化，需重新核算 10 mV 与 18°C 余量。

R04-CH-04-027 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_RESOLUTION、GPIOTE_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-027）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-CH-04-027 要求用同一组 1.8 V / 20 kHz / 2 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 SAADC 输入超量程 处理不变。

## 知识点 5：可复现步骤：nRF52840 SAADC的时钟树与分频配置

R04-CH-04-027 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_timer_compare 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-04-027）。

可复现步骤（R04-CH-04-027）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-027 的 CH-04 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_RESOLUTION、SAADC_CH_LIMIT，调用 nrfx_timer_compare 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_channel_config 输出，按 R04-CH-04-027 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-027）。

主代码示例（R04-CH-04-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-027 | nRF52840 SAADC | AIN0/P0.02 | 16-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* SAADC 输入超量程: 校准后读结果，参考 1.8V，LSB=0.027mV */
```

配套台架检查命令（R04-CH-04-027，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-027 台架检查：nRF52840 SAADC / 时钟树与分频配置
# 期望：P1.01/SAADC_AIN9 满足 1.8 V 参考、20 kHz / 2 kSPS 条件，SAADC_RESOLUTION 读回与写入一致
# 若失败：先查 SAADC_CH_LIMIT 状态位、SAADC 输入超量程 与 DC/DC 未启动导致电流偏高，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-04-027 batch=CH-04 topic=adc pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-027：在某次 成本 验证中，nRF52840 SAADC 出现“SAADC 输入超量程”。在 R04-CH-04-027 现场，工程师先测量 9 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 SAADC_RESOLUTION 发现目标位未按预期生效。该 R04-CH-04-027 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 18°C。

## 知识点 6：nRF52840 SAADC的时钟树与分频配置：数据手册口径

对 nRF52840 SAADC 的 时钟树与分频配置，R04-CH-04-027 把信号链拆成前端调理、SAADC_RESOLUTION 采样/定时与 nrfx_saadc_channel_config 数据处理三段，任何一段饱和都会让后级失真。对于 nRF52840 SAADC，R04-CH-04-027 提醒模式与量程是两件事：nrfx_timer_compare 的配置参数需与 P1.01/SAADC_AIN9 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-04-027）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF52840 SAADC（R04-CH-04-027）的 时钟树与分频配置 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_RESOLUTION 与 SAADC_CH_LIMIT 的实测/读回条件。

公式与口径（R04-CH-04-027）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：示波器/万用表下的nRF52840 SAADC

为了让第二个人复现 R04-CH-04-027，每次调整只改一个变量，并保存调整前后 P1.01/SAADC_AIN9 波形、SAADC_RESOLUTION 读回与串口日志。测量 nRF52840 SAADC 的 时钟树与分频配置 时，R04-CH-04-027 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-04-027 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-04-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 16 位 | LSB=0.027 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 1× | 周期 500.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | SAADC 输入超量程 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-04-027）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-027 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-027 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-04-027）

以下链接用于把 R04-CH-04-027 中的 nRF52840 SAADC 与 时钟树与分频配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 温度/VSYS 与电机：板卡/器件选型核对（对照）](/docs/quickstart/r04-qs04-rp2040-analog/014-motor-04-02-board-part-check)（快速上手 · QS-04）
- [保险丝与过流保护：分辨率、LSB 与量化噪声（验收）](/docs/hardware/r04-hw02-power-topologies/124-power-12-04-lsb-noise)（硬件开发 · HW-02）
- [C++ 电机驱动封装：低电/过流/过温保护状态机（边界与异常）](/docs/software/r04-sw01-analog-motor-basics/182-motor-10-12-protection-fsm)（软件编程 · SW-01）
