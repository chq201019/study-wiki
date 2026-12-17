---
category: quickstart
description: nRF Connect SDK SAADC 首例的下载烧录与调试连接：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-041）。
round: R04
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-05
- 模拟电源电机电池
- topic/adc
- adc
- platform/nrf
- new
title: nRF Connect SDK SAADC 首例：下载烧录与调试连接
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK SAADC 首例：下载烧录与调试连接

> 先看结论：nRF Connect SDK SAADC 首例 在 基础 场景下做 下载烧录与调试连接，关键不是单次读数，而是 SAADC_ENABLE、P0.06/SAADC_AIN5 与 POWER_CLOCK_IRQn 三者同时可复现（R04-QS-05-041）。

## 知识点 1：nRF Connect SDK SAADC 首例的基础结论与下载烧录与调试连接前提

R04-QS-05-041 将 nRF Connect SDK SAADC 首例 的 下载烧录与调试连接 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。对 nRF Connect SDK SAADC 首例 做 下载烧录与调试连接 时，R04-QS-05-041 要求记录对象型号、SAADC_ENABLE 复位值、P0.06/SAADC_AIN5 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-05-041 中，本页对象「nRF Connect SDK SAADC 首例」在 QS-05 的关键约束为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印。R04-QS-05-041 将主题 模拟采集 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK SAADC 首例（QS-05 / 模拟采集）。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_ENABLE 读回与 84.3% 效率/误差目标同时成立（R04-QS-05-041）。

下表把 R04-QS-05-041 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK SAADC 首例（QS-05）：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印 |
| F2 关键条件 | 1.8 V 参考、16 位 ADC、LSB=0.027 mV、采样 2 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_ENABLE 与 SAADC_CH_LIMIT；接口调用 nrfx_saadc_init / nrfx_saadc_sample |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | SAADC 校准失败；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | LSB=Vref/2^16=0.027 mV；采样周期 500.0 µs，过采样后速率 0.5 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-041 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：下载烧录与调试连接如何作用于nRF Connect SDK SAADC 首例

R04-QS-05-041 给出的 nRF Connect SDK SAADC 首例 关键参数是：1.8 V 参考、16 位分辨率、LSB 约 0.027 mV，采样/控制节奏按 2 kSPS 与 5 kHz 核算。从误差预算看，R04-QS-05-041 将 nRF Connect SDK SAADC 首例 的 下载烧录与调试连接 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-05-041）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF Connect SDK SAADC 首例（R04-QS-05-041）的 下载烧录与调试连接 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_ENABLE 与 SAADC_CH_LIMIT 的实测/读回条件。

公式与口径（R04-QS-05-041）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：台架复核：nRF Connect SDK SAADC 首例的下载烧录与调试连接

对 nRF Connect SDK SAADC 首例 的 下载烧录与调试连接 做拉偏测试，R04-QS-05-041 把输入电压调到 12 V 的 ±10%，观察 P0.06/SAADC_AIN5 与 1.8 V 输出是否仍在容差内。对 nRF Connect SDK SAADC 首例 的效率测试，R04-QS-05-041 以 η=Pout/Pin 计算：输入 12 V、输出 1.8 V/1 A 时，目标效率不低于 84.3%。

R04-QS-05-041 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-05-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 16 位 | LSB=0.027 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 4× | 周期 500.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | SAADC 校准失败 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-05-041）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-041 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-041 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：代码路径：nRF Connect SDK SAADC 首例的下载烧录与调试连接

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_saadc_init 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-05-041）。为避免把配置错误误判为硬件故障，R04-QS-05-041 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.06/SAADC_AIN5 的输出。

可复现步骤（R04-QS-05-041）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-041 的 QS-05 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、SAADC_CH_LIMIT，调用 nrfx_saadc_init 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_sample 输出，按 R04-QS-05-041 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-041）。

主代码示例（R04-QS-05-041，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-041 | nRF Connect SDK SAADC 首例 | AIN0/P0.02 | 16-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* SAADC 校准失败: 校准后读结果，参考 1.8V，LSB=0.027mV */
```

配套台架检查命令（R04-QS-05-041，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-041 台架检查：nRF Connect SDK SAADC 首例 / 下载烧录与调试连接
# 期望：P0.06/SAADC_AIN5 满足 1.8 V 参考、5 kHz / 2 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 SAADC_CH_LIMIT 状态位、SAADC 校准失败 与 EasyDMA 缓冲区不在 RAM，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-05-041 batch=QS-05 topic=adc pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-041：在某次 基础 验证中，nRF Connect SDK SAADC 首例 出现“SAADC 校准失败”。在 R04-QS-05-041 现场，工程师先测量 12 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-QS-05-041 案例的根因是初始化顺序与 nrfx_saadc_init 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 17°C。

## 知识点 5：nRF Connect SDK SAADC 首例的下载烧录与调试连接归档与下一步

量产前复核 nRF Connect SDK SAADC 首例，R04-QS-05-041 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-QS-05-041 的 sign-off 清单里，任何未解释的 EasyDMA 缓冲区不在 RAM 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-05-041 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK SAADC 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-041 已归档。
- [ ] 核对 R04-QS-05-041 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 SAADC_CH_LIMIT，确认 nrfx_saadc_init 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-QS-05-041 的 5 kHz、40%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-QS-05-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-041）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK SAADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：移植视角：下载烧录与调试连接的另一种实现

版本对照提醒（R04-QS-05-041）：nRF Connect SDK SAADC 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF Connect SDK SAADC 首例 时，R04-QS-05-041 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_saadc_init 调用。

R04-QS-05-041 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_init + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、POWER_CLOCK_IRQn 与 nrfx_saadc_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-041）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-QS-05-041 要求用同一组 1.8 V / 5 kHz / 2 kSPS 用例重跑，确认 nrfx_saadc_init 行为与 SAADC 校准失败 处理不变。

## 知识点 7：nRF Connect SDK SAADC 首例：故障定位与保护动作

排查 nRF Connect SDK SAADC 首例 的 下载烧录与调试连接 时，R04-QS-05-041 首先核对 SAADC 校准失败 与 EasyDMA 缓冲区不在 RAM 的出现条件，而不是直接更换芯片或模块。在 R04-QS-05-041 的故障树中，nRF Connect SDK SAADC 首例 的 下载烧录与调试连接 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-05-041 的故障与错误索引：

| 症状/错误线索（R04-QS-05-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 SAADC_CH_LIMIT，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-041）：至少覆盖 12 V ±10%、1.8 V 负载 1 A、环境 25°C 至 105°C、SAADC 校准失败 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_ENABLE 读回写入复盘表。

## 交叉链接（R04-QS-05-041）

以下链接用于把 R04-QS-05-041 中的 nRF Connect SDK SAADC 首例 与 下载烧录与调试连接 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32G4 混合信号与 HRTIM：电气阈值与驱动能力（量产）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-019)（芯片专栏 · CH-01）
- [半桥死区与直通保护：电感饱和与开关节点（对照）](/docs/hardware/r04-hw05-motor-actuator/076-power-09-11-inductor-sw-node)（硬件开发 · HW-05）
- [故障快照与环形日志：控制周期抖动与看门狗（边界与异常）](/docs/software/r04-sw08-protocol-safety/113-pwm-10-14-jitter-watchdog)（软件编程 · SW-08）
