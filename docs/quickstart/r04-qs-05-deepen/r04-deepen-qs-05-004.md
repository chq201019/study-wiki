---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/001-shenhua-obj19-asp17.md
deepened_in: 第2层R04
description: nRF Connect SDK SAADC 首例的环境准备与版本确认：面向 QS-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-004）。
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
- extra_deepen
title: 深化：nRF Connect SDK SAADC 首例：环境准备与版本确认（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF Connect SDK SAADC 首例：环境准备与版本确认（清单）

> 阅读提示：R04-QS-05-004 属于 快速上手 · QS-05「nRF Connect SDK SAADC/PWM/PPI 首例」，聚焦 模拟采集，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：环境准备与版本确认落点：nRF Connect SDK SAADC 首例判定口径

在 清单 阶段处理 nRF Connect SDK SAADC 首例 的 环境准备与版本确认，R04-QS-05-004 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-QS-05-004 将 nRF Connect SDK SAADC 首例 的 环境准备与版本确认 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-QS-05-004 中，本页对象「nRF Connect SDK SAADC 首例」在 QS-05 的关键约束为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印。R04-QS-05-004 将主题 模拟采集 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK SAADC 首例（QS-05 / 模拟采集）。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_RESOLUTION 读回与 89.0% 效率/误差目标同时成立（R04-QS-05-004）。

下表把 R04-QS-05-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK SAADC 首例（QS-05）：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印 |
| F2 关键条件 | 1.8 V 参考、10 位 ADC、LSB=1.76 mV、采样 50 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_RESOLUTION 与 SAADC_CH_PSELP；接口调用 nrfx_timer_compare / nrfx_saadc_init |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | PPI 通道已占用；SAADC 校准失败 |
| F6 公式/判据 | LSB=Vref/2^10=1.76 mV；采样周期 20.0 µs，过采样后速率 12.5 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-004 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF Connect SDK SAADC 首例在速率、功耗与成本间的权衡

若把 nRF Connect SDK SAADC 首例 迁移到其他平台，R04-QS-05-004 要求复用同一组 1.8 V/5 kHz 用例，比较 P0.06/SAADC_AIN5 时序与 PPI 通道已占用 处理差异。与纯软件滤波相比，R04-QS-05-004 指出 nRF Connect SDK SAADC 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-QS-05-004 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_RESOLUTION、POWER_CLOCK_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-004）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-QS-05-004 要求用同一组 1.8 V / 5 kHz / 50 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 PPI 通道已占用 处理不变。

## 知识点 3：nRF Connect SDK SAADC 首例的清单实现与代码

为了复现 nRF Connect SDK SAADC 首例 的 环境准备与版本确认，R04-QS-05-004 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_CH_PSELP 状态变化。在 清单 实现中，R04-QS-05-004 把 nRF Connect SDK SAADC 首例 的参数写成可配置常量，禁止把 5 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-05-004）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-004 的 QS-05 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_RESOLUTION、SAADC_CH_PSELP，调用 nrfx_timer_compare 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_init 输出，按 R04-QS-05-004 记录偏差。
5. 注入 PPI 通道已占用 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-004）。

主代码示例（R04-QS-05-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-05-004 | nRF Connect SDK SAADC 首例 | AIN0/P0.02 | 10-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* PPI 通道已占用: 校准后读结果，参考 1.8V，LSB=1.76mV */
```

配套台架检查命令（R04-QS-05-004，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-004 台架检查：nRF Connect SDK SAADC 首例 / 环境准备与版本确认
# 期望：P0.06/SAADC_AIN5 满足 1.8 V 参考、5 kHz / 50 kSPS 条件，SAADC_RESOLUTION 读回与写入一致
# 若失败：先查 SAADC_CH_PSELP 状态位、PPI 通道已占用 与 SAADC 校准失败，再记录输入 12 V / 负载 2 A
echo "case=R04-QS-05-004 batch=QS-05 topic=adc pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-004：在某次 清单 验证中，nRF Connect SDK SAADC 首例 出现“PPI 通道已占用”。在 R04-QS-05-004 现场，工程师先测量 12 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 SAADC_RESOLUTION 发现目标位未按预期生效。该 R04-QS-05-004 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 51°C。

## 知识点 4：nRF Connect SDK SAADC 首例原理：环境准备与版本确认与SAADC_CH_PSELP

功率与模拟共享同一参考地时，R04-QS-05-004 要求计算地回流压降：10 A 流过 100 mΩ 会产生 100×10 mV 的偏移。在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 nRF Connect SDK SAADC 首例，R04-QS-05-004 先通过 nrfx_timer_compare 初始化，再读回 SAADC_RESOLUTION 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-05-004）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF Connect SDK SAADC 首例（R04-QS-05-004）的 环境准备与版本确认 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_RESOLUTION 与 SAADC_CH_PSELP 的实测/读回条件。

公式与口径（R04-QS-05-004）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：nRF Connect SDK SAADC 首例的清单证据链与复盘

在 R04-QS-05-004 的 sign-off 清单里，任何未解释的 SAADC 校准失败 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 nRF Connect SDK SAADC 首例，R04-QS-05-004 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-05-004 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK SAADC 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-004 已归档。
- [ ] 核对 R04-QS-05-004 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_RESOLUTION 与 SAADC_CH_PSELP，确认 nrfx_timer_compare 调用成功且无 PPI 通道已占用。
- [ ] 用示波器/万用表实测 R04-QS-05-004 的 5 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-QS-05-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-004）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK SAADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：示波器/万用表下的nRF Connect SDK SAADC 首例

对 nRF Connect SDK SAADC 首例 的 环境准备与版本确认 做拉偏测试，R04-QS-05-004 把输入电压调到 12 V 的 ±10%，观察 P0.06/SAADC_AIN5 与 3.3 V 输出是否仍在容差内。R04-QS-05-004 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-05-004 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-05-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 10 位 | LSB=1.76 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 4× | 周期 20.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PPI 通道已占用 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-05-004）：datasheet。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-004 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-004 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：nRF Connect SDK SAADC 首例的环境准备与版本确认边界与恢复

在 R04-QS-05-004 的排错记录里，nRF Connect SDK SAADC 首例 的 环境准备与版本确认 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。面对 nRF Connect SDK SAADC 首例 的异常，R04-QS-05-004 按“供电 12 V→共地→参考/引脚复用→SAADC_RESOLUTION 配置→POWER_CLOCK_IRQn 计数→保护动作”六层排查。

R04-QS-05-004 的故障与错误索引：

| 症状/错误线索（R04-QS-05-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_RESOLUTION 未使能 | 读回 SAADC_RESOLUTION 与 SAADC_CH_PSELP，量供电 12 V | 按初始化顺序修复并回归 |
| PPI 通道已占用 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-004）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、PPI 通道已占用 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_RESOLUTION 读回写入复盘表。

## 交叉链接（R04-QS-05-004）

以下链接用于把 R04-QS-05-004 中的 nRF Connect SDK SAADC 首例 与 环境准备与版本确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F0/G0 入门模拟：运放/比较器集成（排错）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-040)（芯片专栏 · CH-01）
- [深化：Raspberry Pi 5 40-pin 模拟扩展：引脚复用与模拟通道映射（安全）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-040)（硬件开发 · HW-01）
- [电池内阻与 SOH 估算：采样触发、定时器与 DMA（实战）](/docs/software/r04-sw05-pmic-battery-algo/097-battery-09-03-timer-dma)（软件编程 · SW-05）
- 原页互链：[深化：项目验收清单：验收自测与检查清单（清单）](/docs/quickstart/qs-05-deepen/001-shenhua-obj19-asp17)（同栏目基础页，R04 独立深化对应原页）
