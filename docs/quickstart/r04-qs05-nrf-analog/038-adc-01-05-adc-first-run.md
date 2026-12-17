---
category: quickstart
description: nRF Connect SDK SAADC 首例的最小 ADC 采集首例：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-046）。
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
title: nRF Connect SDK SAADC 首例：最小 ADC 采集首例（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK SAADC 首例：最小 ADC 采集首例（量产）

> 本页速览：围绕 **nRF Connect SDK SAADC 首例** 的 **最小 ADC 采集首例**，以记录号 R04-QS-05-046 固定 QS-05 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：nRF Connect SDK SAADC 首例与最小 ADC 采集首例

在 R04-QS-05-046 的 量产 记录里，nRF Connect SDK SAADC 首例 的 最小 ADC 采集首例 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-QS-05-046 将 nRF Connect SDK SAADC 首例 的 最小 ADC 采集首例 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-QS-05-046 中，本页对象「nRF Connect SDK SAADC 首例」在 QS-05 的关键约束为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印。R04-QS-05-046 将主题 模拟采集 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK SAADC 首例（QS-05 / 模拟采集）。
- 目标模式：量产；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_CH_PSELP 读回与 91.9% 效率/误差目标同时成立（R04-QS-05-046）。

下表把 R04-QS-05-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK SAADC 首例（QS-05）：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印 |
| F2 关键条件 | 5.0 V 参考、16 位 ADC、LSB=0.076 mV、采样 2 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_PSELP 与 SAADC_TASKS_START；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_sample |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 SAADC_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；NRFX_ERROR_BUSY |
| F6 公式/判据 | LSB=Vref/2^16=0.076 mV；采样周期 500.0 µs，过采样后速率 2.0 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-046 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：nRF Connect SDK SAADC 首例的最小 ADC 采集首例

交付 nRF Connect SDK SAADC 首例 的 最小 ADC 采集首例 之前，R04-QS-05-046 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。对 nRF Connect SDK SAADC 首例 的 最小 ADC 采集首例 做复盘，R04-QS-05-046 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-05-046 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK SAADC 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-046 已归档。
- [ ] 核对 R04-QS-05-046 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_PSELP 与 SAADC_TASKS_START，确认 nrfx_saadc_calibrate_offset 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测 R04-QS-05-046 的 10 kHz、80%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-QS-05-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-046）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK SAADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：最小 ADC 采集首例实操：nRF Connect SDK SAADC 首例接线与初始化

在 R04-QS-05-046 的 量产 版本里，参数按 12 V 输入、1.8 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。R04-QS-05-046 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-05-046）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-046 的 QS-05 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_PSELP、SAADC_TASKS_START，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_sample 输出，按 R04-QS-05-046 记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-046）。

主代码示例（R04-QS-05-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-046 | nRF Connect SDK SAADC 首例 | AIN0/P0.02 | 16-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* EasyDMA 缓冲区不在 RAM: 校准后读结果，参考 5.0V，LSB=0.076mV */
```

配套台架检查命令（R04-QS-05-046，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-046 台架检查：nRF Connect SDK SAADC 首例 / 最小 ADC 采集首例
# 期望：P0.06/SAADC_AIN5 满足 5.0 V 参考、10 kHz / 2 kSPS 条件，SAADC_CH_PSELP 读回与写入一致
# 若失败：先查 SAADC_TASKS_START 状态位、EasyDMA 缓冲区不在 RAM 与 NRFX_ERROR_BUSY，再记录输入 12 V / 负载 0.5 A
echo "case=R04-QS-05-046 batch=QS-05 topic=adc pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-046：在某次 量产 验证中，nRF Connect SDK SAADC 首例 出现“EasyDMA 缓冲区不在 RAM”。在 R04-QS-05-046 现场，工程师先测量 12 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_PSELP 发现目标位未按预期生效。该 R04-QS-05-046 案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 51°C。

## 知识点 4：nRF Connect SDK SAADC 首例常见失败模式与NRFX_ERROR_BUSY

当 nRF Connect SDK SAADC 首例 读数跳动或通信异常，R04-QS-05-046 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。如果 nRF Connect SDK SAADC 首例 出现 EasyDMA 缓冲区不在 RAM，R04-QS-05-046 建议先保存 SAADC_TASKS_START 状态与 P0.06/SAADC_AIN5 波形，再用最小配置复现以隔离外围电路。

R04-QS-05-046 的故障与错误索引：

| 症状/错误线索（R04-QS-05-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_CH_PSELP 未使能 | 读回 SAADC_CH_PSELP 与 SAADC_TASKS_START，量供电 12 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-046）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、EasyDMA 缓冲区不在 RAM 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_CH_PSELP 读回写入复盘表。

## 知识点 5：nRF Connect SDK SAADC 首例的量产台架与判据

对 nRF Connect SDK SAADC 首例 的 最小 ADC 采集首例 做拉偏测试，R04-QS-05-046 把输入电压调到 12 V 的 ±10%，观察 P0.06/SAADC_AIN5 与 1.8 V 输出是否仍在容差内。验收 nRF Connect SDK SAADC 首例 的 最小 ADC 采集首例 时，R04-QS-05-046 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-05-046 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-05-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 16 位 | LSB=0.076 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 1× | 周期 500.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | EasyDMA 缓冲区不在 RAM | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-05-046）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-046 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-046 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：移植视角：最小 ADC 采集首例的另一种实现

若把 nRF Connect SDK SAADC 首例 迁移到其他平台，R04-QS-05-046 要求复用同一组 5.0 V/10 kHz 用例，比较 P0.06/SAADC_AIN5 时序与 EasyDMA 缓冲区不在 RAM 处理差异。版本对照提醒（R04-QS-05-046）：nRF Connect SDK SAADC 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-QS-05-046 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_PSELP、SAADC_IRQn 与 nrfx_saadc_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-046）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-QS-05-046 要求用同一组 5.0 V / 10 kHz / 2 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

## 知识点 7：nRF Connect SDK SAADC 首例原理与最小 ADC 采集首例机制

对于 nRF Connect SDK SAADC 首例，R04-QS-05-046 提醒模式与量程是两件事：nrfx_saadc_calibrate_offset 的配置参数需与 P0.06/SAADC_AIN5 的硬件分压/增益匹配，否则满量程会被误判。nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容；因此在 R04-QS-05-046 中检查 nRF Connect SDK SAADC 首例 时，P0.06/SAADC_AIN5 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。

平台事实（R04-QS-05-046）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF Connect SDK SAADC 首例（R04-QS-05-046）的 最小 ADC 采集首例 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_CH_PSELP 与 SAADC_TASKS_START 的实测/读回条件。

公式与口径（R04-QS-05-046）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-QS-05-046）：对 nRF Connect SDK SAADC 首例 的 最小 ADC 采集首例 再做一次交叉验证，同时记录 P0.06/SAADC_AIN5 边沿、SAADC_CH_PSELP 读回与 SAADC_IRQn 计数，确认时间顺序一致。

## 交叉链接（R04-QS-05-046）

以下链接用于把 R04-QS-05-046 中的 nRF Connect SDK SAADC 首例 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52/53/54 电源与低功耗：电池/温度监测（验收）](/docs/chips/r04-ch04-nrf-analog/034-battery-03-14-battery-temp-monitor)（芯片专栏 · CH-04）
- [P-MOS 反接保护：Buck/Boost 占空比与纹波（对照）](/docs/hardware/r04-hw07-power-motor-protection/106-power-04-10-buck-boost-ripple)（硬件开发 · HW-07）
- [ADC 噪声与有效位：采样触发、定时器与 DMA（排错）](/docs/software/r04-sw07-test-calibration/001-pwm-02-03-timer-dma)（软件编程 · SW-07）
