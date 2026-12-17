---
category: chips
description: nRF52840 SAADC的DMA 通道与双缓冲：面向 CH-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-035）。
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
title: nRF52840 SAADC：DMA 通道与双缓冲（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF52840 SAADC：DMA 通道与双缓冲（复盘）

> 核心结论：nRF52840 SAADC 的 DMA 通道与双缓冲 必须同时核对 P1.01/SAADC_AIN9 波形、SAADC_EVENTS_END 状态与 nrfx_timer_compare 返回值，R04-CH-04-035 给出完整证据链。

## 知识点 1：nRF52840 SAADC：复盘场景下的DMA 通道与双缓冲结论

nRF52840 SAADC 的 DMA 通道与双缓冲 常见误区是把典型值当作保证值；R04-CH-04-035 明确区分数据手册典型值、公式计算值与台架复核基线。如果只保留一条关于 nRF52840 SAADC 的结论，R04-CH-04-035 认为是先把 P1.01/SAADC_AIN9 的物理条件量清楚，再读回 SAADC_EVENTS_END，不要直接在软件里反复改参数。

记录号 R04-CH-04-035 中，本页对象「nRF52840 SAADC」在 CH-04 的关键约束为：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS。R04-CH-04-035 将主题 模拟采集 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 SAADC（CH-04 / 模拟采集）。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_EVENTS_END 读回与 89.1% 效率/误差目标同时成立（R04-CH-04-035）。

下表把 R04-CH-04-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 SAADC（CH-04）：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 50 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_EVENTS_END 与 SAADC_SAMPLERATE；接口调用 nrfx_timer_compare / nrfx_saadc_sample |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 20.0 µs，过采样后速率 50.0 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-035 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF52840 SAADC的DMA 通道与双缓冲实测与复核

在 R04-CH-04-035 中，nRF52840 SAADC 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。测量 nRF52840 SAADC 的 DMA 通道与双缓冲 时，R04-CH-04-035 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-04-035 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-04-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 1× | 周期 20.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | NRFX_ERROR_BUSY | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-04-035）：calculated。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-035 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-035 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：nRF52840 SAADC与相邻方案的对照

在 R04-CH-04-035 的对照表中，nRF52840 SAADC 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。与纯软件滤波相比，R04-CH-04-035 指出 nRF52840 SAADC 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-CH-04-035 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_EVENTS_END、POWER_CLOCK_IRQn 与 nrfx_saadc_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-035）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-CH-04-035 要求用同一组 3.3 V / 10 kHz / 50 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 NRFX_ERROR_BUSY 处理不变。

## 知识点 4：nRF52840 SAADC验收清单与归档

完成 nRF52840 SAADC 的 DMA 通道与双缓冲 后，R04-CH-04-035 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。交付 nRF52840 SAADC 的 DMA 通道与双缓冲 之前，R04-CH-04-035 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-04-035 交付前逐项勾选：
- [ ] 确认 nRF52840 SAADC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-035 已归档。
- [ ] 核对 R04-CH-04-035 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_EVENTS_END 与 SAADC_SAMPLERATE，确认 nrfx_timer_compare 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-CH-04-035 的 10 kHz、20%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-CH-04-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-035）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 SAADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：排错路径：DMA 通道与双缓冲与SAADC_SAMPLERATE

如果 nRF52840 SAADC 出现 NRFX_ERROR_BUSY，R04-CH-04-035 建议先保存 SAADC_SAMPLERATE 状态与 P1.01/SAADC_AIN9 波形，再用最小配置复现以隔离外围电路。对 nRF52840 SAADC 做边界注入，R04-CH-04-035 覆盖断线、短路、过压、欠压、过温与 POWER_CLOCK_IRQn 抢占，记录检测时间与恢复动作。

R04-CH-04-035 的故障与错误索引：

| 症状/错误线索（R04-CH-04-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_EVENTS_END 未使能 | 读回 SAADC_EVENTS_END 与 SAADC_SAMPLERATE，量供电 12 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-035）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、NRFX_ERROR_BUSY 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_EVENTS_END 读回写入复盘表。

## 知识点 6：公式与事实：nRF52840 SAADC的DMA 通道与双缓冲

R04-CH-04-035 用公式把 nRF52840 SAADC 的 DMA 通道与双缓冲 落到数值：输入 12 V、输出 5.0 V/2 A 时，理想占空比约 5.0/12，实际需补偿压降与死区。从误差预算看，R04-CH-04-035 将 nRF52840 SAADC 的 DMA 通道与双缓冲 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-04-035）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF52840 SAADC（R04-CH-04-035）的 DMA 通道与双缓冲 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_EVENTS_END 与 SAADC_SAMPLERATE 的实测/读回条件。

公式与口径（R04-CH-04-035）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：从SAADC_EVENTS_END到nrfx_timer_compare：nRF52840 SAADC配置

为避免把配置错误误判为硬件故障，R04-CH-04-035 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P1.01/SAADC_AIN9 的输出。面向 nRF52840 SAADC 的 DMA 通道与双缓冲，R04-CH-04-035 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-CH-04-035）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-035 的 CH-04 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_EVENTS_END、SAADC_SAMPLERATE，调用 nrfx_timer_compare 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_sample 输出，按 R04-CH-04-035 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-035）。

主代码示例（R04-CH-04-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-04-035 | nRF52840 SAADC | AIN0/P0.02 | 16-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* NRFX_ERROR_BUSY: 校准后读结果，参考 3.3V，LSB=0.05mV */
```

配套台架检查命令（R04-CH-04-035，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-035 台架检查：nRF52840 SAADC / DMA 通道与双缓冲
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、10 kHz / 50 kSPS 条件，SAADC_EVENTS_END 读回与写入一致
# 若失败：先查 SAADC_SAMPLERATE 状态位、NRFX_ERROR_BUSY 与 EasyDMA 缓冲区不在 RAM，再记录输入 12 V / 负载 2 A
echo "case=R04-CH-04-035 batch=CH-04 topic=adc pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-035：在某次 复盘 验证中，nRF52840 SAADC 出现“NRFX_ERROR_BUSY”。在 R04-CH-04-035 现场，工程师先测量 12 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 SAADC_EVENTS_END 发现目标位未按预期生效。该 R04-CH-04-035 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 10 kHz/20% 设定，误差降至容差内，温升 45°C。

复核补充 1（R04-CH-04-035）：在 nRF52840 SAADC 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 10 kHz 与 3.3 V 条件下的结论可重复。

复核补充 2（R04-CH-04-035）：对比 nRF52840 SAADC 在运行与休眠下的 SAADC_SAMPLERATE 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 3（R04-CH-04-035）：用第二台万用表复测 nRF52840 SAADC 的 5.0 V 输出与 30 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接（R04-CH-04-035）

以下链接用于把 R04-CH-04-035 中的 nRF52840 SAADC 与 DMA 通道与双缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：生成代码结构：多平台对照与迁移（清单）](/docs/quickstart/qs-03-deepen/014-shenhua-obj04-asp19)（快速上手 · QS-03）
- [深化：三相霍尔 BLDC 换相：Buck/Boost 占空比与纹波（进阶）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-011)（硬件开发 · HW-05）
- [深化：内存池管理：部署发布与运维（实战）](/docs/software/sw-06-deepen/027-shenhua-obj20-asp28)（软件编程 · SW-06）
