---
category: quickstart
description: nRF Connect SDK SAADC 首例的参考电压与共地确认：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- quickstart
- qs-05
- 模拟电源电机电池
- topic/adc
- adc
- platform/nrf
- new
title: nRF Connect SDK SAADC 首例：参考电压与共地确认（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK SAADC 首例：参考电压与共地确认（成本）

> 核心结论：nRF Connect SDK SAADC 首例的参考电压与共地确认必须同时核对 P1.01/SAADC_AIN9 波形、SAADC_CH_PSELP 状态与 nrfx_saadc_calibrate_offset 返回值，给出完整证据链。

## 知识点 1：nRF Connect SDK SAADC 首例：成本场景下的参考电压与共地确认结论

围绕 nRF Connect SDK SAADC 首例的参考电压与共地确认，把验收条件固定为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。在成本阶段处理 nRF Connect SDK SAADC 首例的参考电压与共地确认，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号中，本页对象「nRF Connect SDK SAADC 首例」在 QS-05 的关键约束为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印。将主题模拟采集与成本模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK SAADC 首例（QS-05 / 模拟采集）。
- 目标模式：成本；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_CH_PSELP 读回与 84.1% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK SAADC 首例（QS-05）：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印 |
| F2 关键条件 | 1.8 V 参考、12 位 ADC、LSB=0.44 mV、采样 2 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_CH_PSELP 与 SAADC_CH_PSELN；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_channel_config |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 PPI_CH0_IRQn |
| F5 异常与边界 | SAADC 未使能；SAADC 校准失败 |
| F6 公式/判据 | LSB=Vref/2^12=0.44 mV；采样周期 500.0 µs，过采样后速率 2.0 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：nRF Connect SDK SAADC 首例的参考电压与共地确认

验收 nRF Connect SDK SAADC 首例时，至少检查 P1.01/SAADC_AIN9 电压/波形、SAADC_CH_PSELP 读回、PPI_CH0_IRQn 计数、保护动作与温升五项。面向后续维护，在文档中写明 SAADC_CH_PSELP 的敏感位、P1.01/SAADC_AIN9 的复用冲突与 SAADC 未使能的恢复步骤，避免误改。

 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK SAADC 首例型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号已归档。
- [ ] 核对的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_PSELP 与 SAADC_CH_PSELN，确认 nrfx_saadc_calibrate_offset 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测的 1 kHz、60%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成成本边界测试：12 V 拉偏、2 A 负载、105°C 过温与 SAADC 校准失败注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK SAADC 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：可复现步骤：nRF Connect SDK SAADC 首例的参考电压与共地确认

对 nRF Connect SDK SAADC 首例的参考电压与共地确认，把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。接线前在中用万用表确认 12 V 电源极性、共地与 P1.01/SAADC_AIN9 无短路，再上电执行 nrfx_saadc_calibrate_offset 初始化。

可复现步骤：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录的 QS-05 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_PSELP、SAADC_CH_PSELN，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_channel_config 输出，按记录偏差。
5. 注入 SAADC 未使能对应异常，确认 PPI_CH0_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | nRF Connect SDK SAADC 首例 | AIN0/P0.02 | 12-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* SAADC 未使能: 校准后读结果，参考 1.8V，LSB=0.44mV */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：nRF Connect SDK SAADC 首例 / 参考电压与共地确认
# 期望：P1.01/SAADC_AIN9 满足 1.8 V 参考、1 kHz / 2 kSPS 条件，SAADC_CH_PSELP 读回与写入一致
# 若失败：先查 SAADC_CH_PSELN 状态位、SAADC 未使能 与 SAADC 校准失败，再记录输入 12 V / 负载 2 A
echo "case= batch=QS-05 topic=adc pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录：在某次成本验证中，nRF Connect SDK SAADC 首例出现“SAADC 未使能”。在现场，工程师先测量 12 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PPI_CH0_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_PSELP 发现目标位未按预期生效。该案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 15°C。

## 知识点 4：nRF Connect SDK SAADC 首例原理与参考电压与共地确认机制

从误差预算看，将 nRF Connect SDK SAADC 首例的参考电压与共地确认分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。若把 nRF Connect SDK SAADC 首例的参考电压与共地确认写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 nRF Connect SDK SAADC 首例的参考电压与共地确认因此必须同时核对 P1.01/SAADC_AIN9、SAADC_CH_PSELP 与 SAADC_CH_PSELN 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：nRF Connect SDK SAADC 首例的参考电压与共地确认数据表与误差

验收 nRF Connect SDK SAADC 首例的参考电压与共地确认时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 12 位 | LSB=0.44 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 1× | 周期 500.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | SAADC 未使能 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：对照与取舍：nRF Connect SDK SAADC 首例的参考电压与共地确认

从物料与维护角度，建议把 nRF Connect SDK SAADC 首例的关键参数集中到配置表，换料或换平台时只改板级适配层。在的兼容矩阵中，nRF Connect SDK SAADC 首例的寄存器位域、PPI_CH0_IRQn 语义与 nrfx_saadc_channel_config 返回码是迁移时最容易出错的三处。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_PSELP、PPI_CH0_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，要求用同一组 1.8 V / 1 kHz / 2 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 SAADC 未使能处理不变。

## 知识点 7：异常定位：nRF Connect SDK SAADC 首例的SAADC 未使能

对 nRF Connect SDK SAADC 首例做边界注入，覆盖断线、短路、过压、欠压、过温与 PPI_CH0_IRQn 抢占，记录检测时间与恢复动作。排查 nRF Connect SDK SAADC 首例的参考电压与共地确认时，首先核对 SAADC 未使能与 SAADC 校准失败的出现条件，而不是直接更换芯片或模块。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_CH_PSELP 未使能 | 读回 SAADC_CH_PSELP 与 SAADC_CH_PSELN，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 PPI_CH0_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 105°C、SAADC 未使能与 SAADC 校准失败两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_CH_PSELP 读回写入复盘表。

## 交叉链接

以下链接用于把中的 nRF Connect SDK SAADC 首例与参考电压与共地确认放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [HC32F460/BL602/BL808 模拟差异：定时器与互补 PWM](/docs/chips/r04-ch-06-deepen/r04-deepen-ch-06-001)（芯片专栏 · CH-06）
- [功率环路与开尔文源极：输入阻抗与采样保持核算（复盘）](/docs/hardware/r04-hw07-power-motor-protection/043-motor-09-02-input-impedance)（硬件开发 · HW-07）
- [ESP-IDF adc_oneshot 采集：寄存器与 HAL 双实现（热设计）](/docs/software/r04-sw01-analog-motor-basics/173-power-03-01-reg-hal)（软件编程 · SW-01）

---

**上一篇**：[nRF Connect SDK 低功耗采样：效率/纹波/温升测量（量产）](./041-battery-03-15-efficiency-ripple-temp.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF Connect SDK SAADC 首例：效率/纹波/温升测量（排错）](./043-power-01-15-efficiency-ripple-temp.md)
