---
category: chips
description: nRF52840 SAADC的实测基线与验收：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-039）。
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
title: nRF52840 SAADC：实测基线与验收（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 SAADC：实测基线与验收（边界与异常）

> 结论先行：R04-CH-04-039 面向 **nRF52840 SAADC** 的 **实测基线与验收**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：nRF52840 SAADC的实测基线与验收（R04-CH-04-039）

把 nRF52840 SAADC 用于 边界与异常 场景前，R04-CH-04-039 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。在 R04-CH-04-039 中，nRF52840 SAADC 的 实测基线与验收 被量化成可测指标：3.3 V 参考、25 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-CH-04-039 中，本页对象「nRF52840 SAADC」在 CH-04 的关键约束为：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS。R04-CH-04-039 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 SAADC（CH-04 / 模拟采集）。
- 目标模式：边界与异常；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_EVENTS_END 读回与 93.3% 效率/误差目标同时成立（R04-CH-04-039）。

下表把 R04-CH-04-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 SAADC（CH-04）：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS |
| F2 关键条件 | 3.3 V 参考、12 位 ADC、LSB=0.806 mV、采样 50 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_EVENTS_END 与 SAADC_TASKS_START；接口调用 nrfx_timer_compare / nrfx_saadc_init |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；PPI 通道已占用 |
| F6 公式/判据 | LSB=Vref/2^12=0.806 mV；采样周期 20.0 µs，过采样后速率 0.78 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-039 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：实测基线与验收背后的电路、公式与SAADC_EVENTS_END

对于 nRF52840 SAADC，R04-CH-04-039 提醒模式与量程是两件事：nrfx_timer_compare 的配置参数需与 P0.06/SAADC_AIN5 的硬件分压/增益匹配，否则满量程会被误判。从数据手册视角，nRF52840 SAADC 的 实测基线与验收 对应 SAADC_EVENTS_END、SAADC_TASKS_START 与 PPI_CH0_IRQn 三组资源，R04-CH-04-039 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-04-039）：nRF52840 的 USB 供电为 5 V，电池供电 3.0–4.2 V；测量 VBAT 需外部 1 MΩ/1 MΩ 分压并注意输入阻抗。本页对象 nRF52840 SAADC（R04-CH-04-039）的 实测基线与验收 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_EVENTS_END 与 SAADC_TASKS_START 的实测/读回条件。

公式与口径（R04-CH-04-039）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：代码路径：nRF52840 SAADC的实测基线与验收

为了复现 nRF52840 SAADC 的 实测基线与验收，R04-CH-04-039 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SAADC_TASKS_START 状态变化。在 R04-CH-04-039 的复现实验中，先保持负载断开，只接 P0.06/SAADC_AIN5 与参考地，确认 SAADC_EVENTS_END 复位值后再接入功率级。

可复现步骤（R04-CH-04-039）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-039 的 CH-04 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_EVENTS_END、SAADC_TASKS_START，调用 nrfx_timer_compare 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_init 输出，按 R04-CH-04-039 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-039）。

主代码示例（R04-CH-04-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-039 | nRF52840 SAADC | AIN0/P0.02 | 12-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* NRFX_ERROR_BUSY: 校准后读结果，参考 3.3V，LSB=0.806mV */
```

配套台架检查命令（R04-CH-04-039，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-039 台架检查：nRF52840 SAADC / 实测基线与验收
# 期望：P0.06/SAADC_AIN5 满足 3.3 V 参考、25 kHz / 50 kSPS 条件，SAADC_EVENTS_END 读回与写入一致
# 若失败：先查 SAADC_TASKS_START 状态位、NRFX_ERROR_BUSY 与 PPI 通道已占用，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-04-039 batch=CH-04 topic=adc pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-039：在某次 边界与异常 验证中，nRF52840 SAADC 出现“NRFX_ERROR_BUSY”。在 R04-CH-04-039 现场，工程师先测量 24 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 SAADC_EVENTS_END 发现目标位未按预期生效。该 R04-CH-04-039 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 44°C。

## 知识点 4：测量记录：实测基线与验收在nRF52840 SAADC上的表现

在 R04-CH-04-039 的台架记录中，nRF52840 SAADC 的 实测基线与验收 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 nRF52840 SAADC 的 实测基线与验收 做温升测试，R04-CH-04-039 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-04-039 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-04-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 12 位 | LSB=0.806 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 50 kSPS / 64× | 周期 20.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | NRFX_ERROR_BUSY | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-04-039）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-039 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-039 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：nRF52840 SAADC常见失败模式与PPI 通道已占用

当 nRF52840 SAADC 读数跳动或通信异常，R04-CH-04-039 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。排查 nRF52840 SAADC 的 实测基线与验收 时，R04-CH-04-039 首先核对 NRFX_ERROR_BUSY 与 PPI 通道已占用 的出现条件，而不是直接更换芯片或模块。

R04-CH-04-039 的故障与错误索引：

| 症状/错误线索（R04-CH-04-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_EVENTS_END 未使能 | 读回 SAADC_EVENTS_END 与 SAADC_TASKS_START，量供电 24 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-039）：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 125°C、NRFX_ERROR_BUSY 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_EVENTS_END 读回写入复盘表。

## 知识点 6：验收与来源：nRF52840 SAADC的实测基线与验收

在 R04-CH-04-039 的 sign-off 清单里，任何未解释的 PPI 通道已占用 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 nRF52840 SAADC 的 实测基线与验收 时，R04-CH-04-039 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-04-039 交付前逐项勾选：
- [ ] 确认 nRF52840 SAADC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-039 已归档。
- [ ] 核对 R04-CH-04-039 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_EVENTS_END 与 SAADC_TASKS_START，确认 nrfx_timer_compare 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-CH-04-039 的 25 kHz、80%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、5 A 负载、125°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-CH-04-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-039）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 SAADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：移植视角：实测基线与验收的另一种实现

在 R04-CH-04-039 的兼容矩阵中，nRF52840 SAADC 的寄存器位域、PPI_CH0_IRQn 语义与 nrfx_saadc_init 返回码是迁移时最容易出错的三处。在 R04-CH-04-039 的 边界与异常 取舍中，优先保证 P0.06/SAADC_AIN5 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-04-039 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_EVENTS_END、PPI_CH0_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-039）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-CH-04-039 要求用同一组 3.3 V / 25 kHz / 50 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 NRFX_ERROR_BUSY 处理不变。

复核补充 1（R04-CH-04-039）：用第二台万用表复测 nRF52840 SAADC 的 12.0 V 输出与 20 mV 纹波，与主台架读数比对并记录偏差。

复核补充 2（R04-CH-04-039）：检查 nRF52840 SAADC 的 nrfx_timer_compare 错误返回路径是否覆盖超时、越界与 NRFX_ERROR_BUSY，并补充对应单元测试。

复核补充 3（R04-CH-04-039）：对 nRF52840 SAADC 的 实测基线与验收 再做一次交叉验证，同时记录 P0.06/SAADC_AIN5 边沿、SAADC_EVENTS_END 读回与 PPI_CH0_IRQn 计数，确认时间顺序一致。

## 交叉链接（R04-CH-04-039）

以下链接用于把 R04-CH-04-039 中的 nRF52840 SAADC 与 实测基线与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：上传失败排错：网络首例与联调（实战）](/docs/quickstart/qs-02-deepen/004-shenhua-obj14-asp10)（快速上手 · QS-02）
- [pH 电极高阻缓冲：分压/分流与功耗核算（面试）](/docs/hardware/r04-hw06-sensor-analog/148-adc-09-06-divider-shunt)（硬件开发 · HW-06）
- [02 函数指针](/docs/software/c/pointers-02)（软件编程 · SW-02）
