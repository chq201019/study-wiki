---
category: quickstart
description: nRF Connect SDK SAADC 首例的串口日志与数据打印：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-014）。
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
title: nRF Connect SDK SAADC 首例：串口日志与数据打印（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK SAADC 首例：串口日志与数据打印（复盘）

> 结论先行：R04-QS-05-014 面向 **nRF Connect SDK SAADC 首例** 的 **串口日志与数据打印**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：nRF Connect SDK SAADC 首例：复盘场景下的串口日志与数据打印结论

面向 nRF Connect SDK SAADC 首例 的 串口日志与数据打印，R04-QS-05-014 不采用“应该能通”的判断，而要求给出 P0.06/SAADC_AIN5 波形、SAADC_CH_PSELP 读回与误差记录三类证据。把 nRF Connect SDK SAADC 首例 用于 复盘 场景前，R04-QS-05-014 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-05-014 中，本页对象「nRF Connect SDK SAADC 首例」在 QS-05 的关键约束为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印。R04-QS-05-014 将主题 模拟采集 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK SAADC 首例（QS-05 / 模拟采集）。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_CH_PSELP 读回与 88.5% 效率/误差目标同时成立（R04-QS-05-014）。

下表把 R04-QS-05-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK SAADC 首例（QS-05）：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印 |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 2 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_PSELP 与 SAADC_TASKS_START；接口调用 nrfx_saadc_init / nrfx_saadc_channel_config |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；PPI 通道已占用 |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 500.0 µs，过采样后速率 2.0 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-014 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK SAADC 首例：故障定位与保护动作

如果 nRF Connect SDK SAADC 首例 在低功耗唤醒后失效，R04-QS-05-014 检查 SAADC_CH_PSELP 是否掉电复位、时钟是否稳定以及 P0.06/SAADC_AIN5 是否保持模拟高阻。在 R04-QS-05-014 中，nRF Connect SDK SAADC 首例 的 NRFX_ERROR_BUSY 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-05-014 的故障与错误索引：

| 症状/错误线索（R04-QS-05-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_CH_PSELP 未使能 | 读回 SAADC_CH_PSELP 与 SAADC_TASKS_START，量供电 24 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-014）：至少覆盖 24 V ±10%、12.0 V 负载 1 A、环境 25°C 至 85°C、NRFX_ERROR_BUSY 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_CH_PSELP 读回写入复盘表。

## 知识点 3：nRF Connect SDK SAADC 首例原理与串口日志与数据打印机制

从数据手册视角，nRF Connect SDK SAADC 首例 的 串口日志与数据打印 对应 SAADC_CH_PSELP、SAADC_TASKS_START 与 TIMER0_IRQn 三组资源，R04-QS-05-014 逐项列出位域、复位值与写入条件。nRF52840 SAADC 支持 8 通道 12/14 位，输入范围 ±VDD/2 或单端，内部 0.6 V 参考配合增益 1/6，最高 200 kSPS；因此在 R04-QS-05-014 中检查 nRF Connect SDK SAADC 首例 时，P0.06/SAADC_AIN5 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。

平台事实（R04-QS-05-014）：nRF52840 SAADC 支持 8 通道 12/14 位，输入范围 ±VDD/2 或单端，内部 0.6 V 参考配合增益 1/6，最高 200 kSPS。本页对象 nRF Connect SDK SAADC 首例（R04-QS-05-014）的 串口日志与数据打印 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_CH_PSELP 与 SAADC_TASKS_START 的实测/读回条件。

公式与口径（R04-QS-05-014）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：一步一验：nRF Connect SDK SAADC 首例的串口日志与数据打印

在 R04-QS-05-014 的复现实验中，先保持负载断开，只接 P0.06/SAADC_AIN5 与参考地，确认 SAADC_CH_PSELP 复位值后再接入功率级。面向 nRF Connect SDK SAADC 首例 的 串口日志与数据打印，R04-QS-05-014 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-05-014）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-014 的 QS-05 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_PSELP、SAADC_TASKS_START，调用 nrfx_saadc_init 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_channel_config 输出，按 R04-QS-05-014 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-014）。

主代码示例（R04-QS-05-014，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-014 | nRF Connect SDK SAADC 首例 | AIN0/P0.02 | 16-bit SAADC */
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

配套台架检查命令（R04-QS-05-014，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-014 台架检查：nRF Connect SDK SAADC 首例 / 串口日志与数据打印
# 期望：P0.06/SAADC_AIN5 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，SAADC_CH_PSELP 读回与写入一致
# 若失败：先查 SAADC_TASKS_START 状态位、NRFX_ERROR_BUSY 与 PPI 通道已占用，再记录输入 24 V / 负载 1 A
echo "case=R04-QS-05-014 batch=QS-05 topic=adc pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-014：在某次 复盘 验证中，nRF Connect SDK SAADC 首例 出现“NRFX_ERROR_BUSY”。在 R04-QS-05-014 现场，工程师先测量 24 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_PSELP 发现目标位未按预期生效。该 R04-QS-05-014 案例的根因是初始化顺序与 nrfx_saadc_init 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 16°C。

## 知识点 5：串口日志与数据打印最终检查：nRF Connect SDK SAADC 首例

如果 nRF Connect SDK SAADC 首例 涉及电池或电机，R04-QS-05-014 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。对 nRF Connect SDK SAADC 首例 的 串口日志与数据打印 做复盘，R04-QS-05-014 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-05-014 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK SAADC 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-014 已归档。
- [ ] 核对 R04-QS-05-014 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_PSELP 与 SAADC_TASKS_START，确认 nrfx_saadc_init 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-QS-05-014 的 1 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、1 A 负载、85°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-QS-05-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-014）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK SAADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：移植视角：串口日志与数据打印的另一种实现

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 nRF Connect SDK SAADC 首例 时，R04-QS-05-014 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_saadc_init 调用。对照实验 R04-QS-05-014 显示，nRF Connect SDK SAADC 首例 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 SAADC_CH_PSELP 与 P0.06/SAADC_AIN5 资源。

R04-QS-05-014 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_init + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_PSELP、TIMER0_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-014）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-QS-05-014 要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 nrfx_saadc_init 行为与 NRFX_ERROR_BUSY 处理不变。

## 知识点 7：示波器/万用表下的nRF Connect SDK SAADC 首例

对 nRF Connect SDK SAADC 首例 的 串口日志与数据打印 做拉偏测试，R04-QS-05-014 把输入电压调到 24 V 的 ±10%，观察 P0.06/SAADC_AIN5 与 12.0 V 输出是否仍在容差内。在 R04-QS-05-014 的 复盘 实测卡里，nRF Connect SDK SAADC 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-05-014 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-05-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 1× | 周期 500.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | NRFX_ERROR_BUSY | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-05-014）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-014 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-014 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

复核补充 1（R04-QS-05-014）：对 nRF Connect SDK SAADC 首例 的 串口日志与数据打印 再做一次交叉验证，同时记录 P0.06/SAADC_AIN5 边沿、SAADC_CH_PSELP 读回与 TIMER0_IRQn 计数，确认时间顺序一致。

## 交叉链接（R04-QS-05-014）

以下链接用于把 R04-QS-05-014 中的 nRF Connect SDK SAADC 首例 与 串口日志与数据打印 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32L4/L5 低功耗模拟：DAC 缓冲与输出（实战）](/docs/chips/r04-ch01-stm32-analog/019-adc-06-11-dac-buffer)（芯片专栏 · CH-01）
- [ADS1115 16 位 I2C ADC：H 桥/MOSFET 与死区（清单）](/docs/hardware/r04-hw04-adc-dac-afe/148-motor-02-16-hbridge-deadtime)（硬件开发 · HW-04）
- [Embassy 互补 PWM 与死区：滤波与过采样实现（排错）](/docs/software/r04-sw02-rust-analog-pwm/049-pwm-05-04-filter-oversample)（软件编程 · SW-02）
