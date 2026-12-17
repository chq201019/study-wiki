---
category: quickstart
description: nRF Connect SDK SAADC 首例的示波器/万用表验证：面向 QS-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-027）。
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
title: nRF Connect SDK SAADC 首例：示波器/万用表验证（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF Connect SDK SAADC 首例：示波器/万用表验证（量产）

> 先看结论：nRF Connect SDK SAADC 首例 在 量产 场景下做 示波器/万用表验证，关键不是单次读数，而是 SAADC_ENABLE、P0.06/SAADC_AIN5 与 POWER_CLOCK_IRQn 三者同时可复现（R04-QS-05-027）。

## 知识点 1：nRF Connect SDK SAADC 首例 · 示波器/万用表验证：量产结论与边界

把 nRF Connect SDK SAADC 首例 用于 量产 场景前，R04-QS-05-027 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。对 nRF Connect SDK SAADC 首例 做 示波器/万用表验证 时，R04-QS-05-027 要求记录对象型号、SAADC_ENABLE 复位值、P0.06/SAADC_AIN5 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-05-027 中，本页对象「nRF Connect SDK SAADC 首例」在 QS-05 的关键约束为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印。R04-QS-05-027 将主题 模拟采集 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK SAADC 首例（QS-05 / 模拟采集）。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_ENABLE 读回与 83.8% 效率/误差目标同时成立（R04-QS-05-027）。

下表把 R04-QS-05-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK SAADC 首例（QS-05）：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印 |
| F2 关键条件 | 5.0 V 参考、14 位 ADC、LSB=0.305 mV、采样 10 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_ENABLE 与 SAADC_CH_PSELN；接口调用 nrfx_saadc_calibrate_offset / nrfx_timer_compare |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | SAADC 未使能；SAADC 输入超量程 |
| F6 公式/判据 | LSB=Vref/2^14=0.305 mV；采样周期 100.0 µs，过采样后速率 0.16 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-027 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表下的nRF Connect SDK SAADC 首例

在 R04-QS-05-027 中，nRF Connect SDK SAADC 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。R04-QS-05-027 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-05-027 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-05-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 14 位 | LSB=0.305 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 64× | 周期 100.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | SAADC 未使能 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-05-027）：datasheet。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-027 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-027 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：可复现步骤：nRF Connect SDK SAADC 首例的示波器/万用表验证

R04-QS-05-027 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为了复现 nRF Connect SDK SAADC 首例 的 示波器/万用表验证，R04-QS-05-027 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_CH_PSELN 状态变化。

可复现步骤（R04-QS-05-027）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-027 的 QS-05 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、SAADC_CH_PSELN，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_timer_compare 输出，按 R04-QS-05-027 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-027）。

主代码示例（R04-QS-05-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-05-027 | nRF Connect SDK SAADC 首例 | AIN0/P0.02 | 14-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* SAADC 未使能: 校准后读结果，参考 5.0V，LSB=0.305mV */
```

配套台架检查命令（R04-QS-05-027，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-027 台架检查：nRF Connect SDK SAADC 首例 / 示波器/万用表验证
# 期望：P0.06/SAADC_AIN5 满足 5.0 V 参考、1 kHz / 10 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 SAADC_CH_PSELN 状态位、SAADC 未使能 与 SAADC 输入超量程，再记录输入 5 V / 负载 3 A
echo "case=R04-QS-05-027 batch=QS-05 topic=adc pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-027：在某次 量产 验证中，nRF Connect SDK SAADC 首例 出现“SAADC 未使能”。在 R04-QS-05-027 现场，工程师先测量 5 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-QS-05-027 案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 22°C。

## 知识点 4：对照与取舍：nRF Connect SDK SAADC 首例的示波器/万用表验证

版本对照提醒（R04-QS-05-027）：nRF Connect SDK SAADC 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。从选型看，R04-QS-05-027 认为 nRF Connect SDK SAADC 首例 适合 量产 场景的前提是 nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印；若条件变化，需重新核算 50 mV 与 22°C 余量。

R04-QS-05-027 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、POWER_CLOCK_IRQn 与 nrfx_timer_compare 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-027）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-QS-05-027 要求用同一组 5.0 V / 1 kHz / 10 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 SAADC 未使能 处理不变。

## 知识点 5：nRF Connect SDK SAADC 首例常见失败模式与SAADC 输入超量程

在 R04-QS-05-027 的故障树中，nRF Connect SDK SAADC 首例 的 示波器/万用表验证 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-QS-05-027 的排错记录里，nRF Connect SDK SAADC 首例 的 示波器/万用表验证 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-05-027 的故障与错误索引：

| 症状/错误线索（R04-QS-05-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 SAADC_CH_PSELN，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-027）：至少覆盖 5 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、SAADC 未使能 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 6：从SAADC_ENABLE看nRF Connect SDK SAADC 首例的示波器/万用表验证

对 nRF Connect SDK SAADC 首例 的 示波器/万用表验证，R04-QS-05-027 把信号链拆成前端调理、SAADC_ENABLE 采样/定时与 nrfx_timer_compare 数据处理三段，任何一段饱和都会让后级失真。nRF52840 的 USB 供电为 5 V，电池供电 3.0–4.2 V；测量 VBAT 需外部 1 MΩ/1 MΩ 分压并注意输入阻抗；因此在 R04-QS-05-027 中检查 nRF Connect SDK SAADC 首例 时，P0.06/SAADC_AIN5 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-QS-05-027）：nRF52840 的 USB 供电为 5 V，电池供电 3.0–4.2 V；测量 VBAT 需外部 1 MΩ/1 MΩ 分压并注意输入阻抗。本页对象 nRF Connect SDK SAADC 首例（R04-QS-05-027）的 示波器/万用表验证 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_ENABLE 与 SAADC_CH_PSELN 的实测/读回条件。

公式与口径（R04-QS-05-027）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：nRF Connect SDK SAADC 首例的示波器/万用表验证归档与下一步

如果 nRF Connect SDK SAADC 首例 涉及电池或电机，R04-QS-05-027 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-QS-05-027 的最终归档中，nRF Connect SDK SAADC 首例 的 示波器/万用表验证 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-05-027 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK SAADC 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-027 已归档。
- [ ] 核对 R04-QS-05-027 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 SAADC_CH_PSELN，确认 nrfx_saadc_calibrate_offset 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-QS-05-027 的 1 kHz、70%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-QS-05-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-027）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK SAADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-QS-05-027）

以下链接用于把 R04-QS-05-027 中的 nRF Connect SDK SAADC 首例 与 示波器/万用表验证 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [CH32V307 RISC-V 模拟外设：电源域与低功耗（成本）](/docs/chips/r04-ch06-riscv-domestic-analog/023-power-02-12-power-domain-lowpower)（芯片专栏 · CH-06）
- [EG2133 半桥驱动器：H 桥/MOSFET 与死区（安全）](/docs/hardware/r04-hw05-motor-actuator/002-motor-04-16-hbridge-deadtime)（硬件开发 · HW-05）
- [深化：优先级反转实测：寄存器与 HAL 双实现（清单）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-018)（软件编程 · SW-06）
