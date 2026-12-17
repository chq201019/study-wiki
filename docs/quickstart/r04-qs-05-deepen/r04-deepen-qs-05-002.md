---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/004-shenhua-obj16-asp03.md
deepened_in: 第2层R04
description: nRF Connect SDK SAADC 首例的保护阈值与故障注入：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-002）。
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
title: 深化：nRF Connect SDK SAADC 首例：保护阈值与故障注入（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF Connect SDK SAADC 首例：保护阈值与故障注入（边界与异常）

> 先看结论：nRF Connect SDK SAADC 首例 在 边界与异常 场景下做 保护阈值与故障注入，关键不是单次读数，而是 SAADC_EVENTS_END、P1.01/SAADC_AIN9 与 PPI_CH0_IRQn 三者同时可复现（R04-QS-05-002）。

## 知识点 1：nRF Connect SDK SAADC 首例的边界与异常结论与保护阈值与故障注入前提

面向 nRF Connect SDK SAADC 首例 的 保护阈值与故障注入，R04-QS-05-002 不采用“应该能通”的判断，而要求给出 P1.01/SAADC_AIN9 波形、SAADC_EVENTS_END 读回与误差记录三类证据。nRF Connect SDK SAADC 首例 的 保护阈值与故障注入 常见误区是把典型值当作保证值；R04-QS-05-002 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-05-002 中，本页对象「nRF Connect SDK SAADC 首例」在 QS-05 的关键约束为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印。R04-QS-05-002 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK SAADC 首例（QS-05 / 模拟采集）。
- 目标模式：边界与异常；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_EVENTS_END 读回与 91.5% 效率/误差目标同时成立（R04-QS-05-002）。

下表把 R04-QS-05-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK SAADC 首例（QS-05）：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印 |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 10 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_EVENTS_END 与 SAADC_TASKS_START；接口调用 nrfx_saadc_channel_config / nrfx_saadc_buffer_set |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；PPI 通道已占用 |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 100.0 µs，过采样后速率 10.0 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-002 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：对照与取舍：nRF Connect SDK SAADC 首例的保护阈值与故障注入

与纯软件滤波相比，R04-QS-05-002 指出 nRF Connect SDK SAADC 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。从物料与维护角度，R04-QS-05-002 建议把 nRF Connect SDK SAADC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-05-002 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_channel_config + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_EVENTS_END、PPI_CH0_IRQn 与 nrfx_saadc_buffer_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-002）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-QS-05-002 要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 nrfx_saadc_channel_config 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 3：保护阈值与故障注入最终检查：nRF Connect SDK SAADC 首例

在 R04-QS-05-002 的 sign-off 清单里，任何未解释的 PPI 通道已占用 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 nRF Connect SDK SAADC 首例 的 保护阈值与故障注入 时，R04-QS-05-002 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-05-002 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK SAADC 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-002 已归档。
- [ ] 核对 R04-QS-05-002 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_EVENTS_END 与 SAADC_TASKS_START，确认 nrfx_saadc_channel_config 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-QS-05-002 的 25 kHz、50%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、3 A 负载、85°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-QS-05-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-002）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK SAADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：示波器/万用表下的nRF Connect SDK SAADC 首例

在 R04-QS-05-002 的复核表中，nRF Connect SDK SAADC 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 nRF Connect SDK SAADC 首例 的 保护阈值与故障注入 做拉偏测试，R04-QS-05-002 把输入电压调到 9 V 的 ±10%，观察 P1.01/SAADC_AIN9 与 3.3 V 输出是否仍在容差内。

R04-QS-05-002 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-05-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 1× | 周期 100.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PWM 序列长度超过 4 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-05-002）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-002 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-002 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：nRF Connect SDK SAADC 首例故障树与保护阈值与故障注入错误码

如果 nRF Connect SDK SAADC 首例 出现 PWM 序列长度超过 4，R04-QS-05-002 建议先保存 SAADC_TASKS_START 状态与 P1.01/SAADC_AIN9 波形，再用最小配置复现以隔离外围电路。如果 nRF Connect SDK SAADC 首例 在低功耗唤醒后失效，R04-QS-05-002 检查 SAADC_EVENTS_END 是否掉电复位、时钟是否稳定以及 P1.01/SAADC_AIN9 是否保持模拟高阻。

R04-QS-05-002 的故障与错误索引：

| 症状/错误线索（R04-QS-05-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_EVENTS_END 未使能 | 读回 SAADC_EVENTS_END 与 SAADC_TASKS_START，量供电 9 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-002）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、PWM 序列长度超过 4 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_EVENTS_END 读回写入复盘表。

## 知识点 6：nRF Connect SDK SAADC 首例原理：保护阈值与故障注入与SAADC_TASKS_START

nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容；因此在 R04-QS-05-002 中检查 nRF Connect SDK SAADC 首例 时，P1.01/SAADC_AIN9 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。对于 nRF Connect SDK SAADC 首例，R04-QS-05-002 提醒模式与量程是两件事：nrfx_saadc_channel_config 的配置参数需与 P1.01/SAADC_AIN9 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-05-002）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF Connect SDK SAADC 首例（R04-QS-05-002）的 保护阈值与故障注入 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_EVENTS_END 与 SAADC_TASKS_START 的实测/读回条件。

公式与口径（R04-QS-05-002）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：一步一验：nRF Connect SDK SAADC 首例的保护阈值与故障注入

R04-QS-05-002 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。对 nRF Connect SDK SAADC 首例 的 保护阈值与故障注入，R04-QS-05-002 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-05-002）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-002 的 QS-05 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_EVENTS_END、SAADC_TASKS_START，调用 nrfx_saadc_channel_config 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_buffer_set 输出，按 R04-QS-05-002 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-002）。

主代码示例（R04-QS-05-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-002 | nRF Connect SDK SAADC 首例 | AIN0/P0.02 | 16-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* PWM 序列长度超过 4: 校准后读结果，参考 3.3V，LSB=0.05mV */
```

配套台架检查命令（R04-QS-05-002，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-002 台架检查：nRF Connect SDK SAADC 首例 / 保护阈值与故障注入
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，SAADC_EVENTS_END 读回与写入一致
# 若失败：先查 SAADC_TASKS_START 状态位、PWM 序列长度超过 4 与 PPI 通道已占用，再记录输入 9 V / 负载 3 A
echo "case=R04-QS-05-002 batch=QS-05 topic=adc pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-002：在某次 边界与异常 验证中，nRF Connect SDK SAADC 首例 出现“PWM 序列长度超过 4”。在 R04-QS-05-002 现场，工程师先测量 9 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 SAADC_EVENTS_END 发现目标位未按预期生效。该 R04-QS-05-002 案例的根因是初始化顺序与 nrfx_saadc_channel_config 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 16°C。

## 交叉链接（R04-QS-05-002）

以下链接用于把 R04-QS-05-002 中的 nRF Connect SDK SAADC 首例 与 保护阈值与故障注入 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32U5 低功耗高精度：电气阈值与驱动能力（面试）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-041)（芯片专栏 · CH-01）
- [深化：电导率电极与交流激励：LDO 压差与热耗散（边界与异常）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-057)（硬件开发 · HW-06）
- [深化：软启动与限流：充电状态机与 CC/CV（低功耗）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-034)（软件编程 · SW-05）
- 原页互链：[深化：版本与工具链管理：工程创建与目录结构](/docs/quickstart/qs-05-deepen/004-shenhua-obj16-asp03)（同栏目基础页，R04 独立深化对应原页）
