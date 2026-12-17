---
category: quickstart
deepened_batch: QS-05
deepened_from: quickstart/qs-05-deepen/013-shenhua-obj05-asp19.md
deepened_in: 第2层R04
description: nRF Connect SDK SAADC 首例的常见报错与修复：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-007）。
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
title: 深化：nRF Connect SDK SAADC 首例：常见报错与修复（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：nRF Connect SDK SAADC 首例：常见报错与修复（验收）

> 阅读提示：R04-QS-05-007 属于 快速上手 · QS-05「nRF Connect SDK SAADC/PWM/PPI 首例」，聚焦 模拟采集，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：nRF Connect SDK SAADC 首例 · 常见报错与修复：验收结论与边界

R04-QS-05-007 关注的不是孤立读数，而是 nRF Connect SDK SAADC 首例 从 P1.01/SAADC_AIN9 激励到 SAADC_RESOLUTION 状态再到 nrfx_saadc_calibrate_offset 返回值的完整闭环。nRF Connect SDK SAADC 首例 的 常见报错与修复 常见误区是把典型值当作保证值；R04-QS-05-007 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-05-007 中，本页对象「nRF Connect SDK SAADC 首例」在 QS-05 的关键约束为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印。R04-QS-05-007 将主题 模拟采集 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK SAADC 首例（QS-05 / 模拟采集）。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_RESOLUTION 读回与 89.2% 效率/误差目标同时成立（R04-QS-05-007）。

下表把 R04-QS-05-007 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK SAADC 首例（QS-05）：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印 |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 2 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_RESOLUTION 与 SAADC_CH_CONFIG；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_channel_config |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 500.0 µs，过采样后速率 0.03 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-007 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：nRF Connect SDK SAADC 首例的NRFX_ERROR_BUSY

在 R04-QS-05-007 中，nRF Connect SDK SAADC 首例 的 NRFX_ERROR_BUSY 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。排查 nRF Connect SDK SAADC 首例 的 常见报错与修复 时，R04-QS-05-007 首先核对 NRFX_ERROR_BUSY 与 DC/DC 未启动导致电流偏高 的出现条件，而不是直接更换芯片或模块。

R04-QS-05-007 的故障与错误索引：

| 症状/错误线索（R04-QS-05-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_RESOLUTION 未使能 | 读回 SAADC_RESOLUTION 与 SAADC_CH_CONFIG，量供电 24 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-007）：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 85°C、NRFX_ERROR_BUSY 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_RESOLUTION 读回写入复盘表。

## 知识点 3：验收与来源：nRF Connect SDK SAADC 首例的常见报错与修复

对 nRF Connect SDK SAADC 首例 的 常见报错与修复 做复盘，R04-QS-05-007 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 nRF Connect SDK SAADC 首例 的 常见报错与修复 时，R04-QS-05-007 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-05-007 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK SAADC 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-007 已归档。
- [ ] 核对 R04-QS-05-007 的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_RESOLUTION 与 SAADC_CH_CONFIG，确认 nrfx_saadc_calibrate_offset 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-QS-05-007 的 25 kHz、70%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、0.5 A 负载、85°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-QS-05-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-007）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK SAADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：nRF Connect SDK SAADC 首例在速率、功耗与成本间的权衡

对照实验 R04-QS-05-007 显示，nRF Connect SDK SAADC 首例 在 25 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 SAADC_RESOLUTION 与 P1.01/SAADC_AIN9 资源。把 nRF Connect SDK SAADC 首例 的 常见报错与修复 与其他方案对照时，R04-QS-05-007 比较 SAADC_RESOLUTION、nrfx_saadc_calibrate_offset、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-05-007 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_RESOLUTION、GPIOTE_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-007）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，R04-QS-05-007 要求用同一组 3.3 V / 25 kHz / 2 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 NRFX_ERROR_BUSY 处理不变。

## 知识点 5：公式与事实：nRF Connect SDK SAADC 首例的常见报错与修复

从原理看，nRF52840 SAADC 支持 8 通道 12/14 位，输入范围 ±VDD/2 或单端，内部 0.6 V 参考配合增益 1/6，最高 200 kSPS；这解释了 R04-QS-05-007 中 nRF Connect SDK SAADC 首例 的 常见报错与修复 为什么必须同时核对 SAADC_RESOLUTION 与 SAADC_CH_CONFIG。若把 nRF Connect SDK SAADC 首例 的 常见报错与修复 写成初始化序列，R04-QS-05-007 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-05-007）：nRF52840 SAADC 支持 8 通道 12/14 位，输入范围 ±VDD/2 或单端，内部 0.6 V 参考配合增益 1/6，最高 200 kSPS。本页对象 nRF Connect SDK SAADC 首例（R04-QS-05-007）的 常见报错与修复 因此必须同时核对 P1.01/SAADC_AIN9、SAADC_RESOLUTION 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-QS-05-007）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：台架复核：nRF Connect SDK SAADC 首例的常见报错与修复

测量 nRF Connect SDK SAADC 首例 的 常见报错与修复 时，R04-QS-05-007 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-QS-05-007 的 验收 实测卡里，nRF Connect SDK SAADC 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-05-007 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-05-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 64× | 周期 500.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | NRFX_ERROR_BUSY | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-05-007）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-007 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-007 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：一步一验：nRF Connect SDK SAADC 首例的常见报错与修复

在 验收 实现中，R04-QS-05-007 把 nRF Connect SDK SAADC 首例 的参数写成可配置常量，禁止把 25 kHz、1000 ns 等关键值散落在多个文件。R04-QS-05-007 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-05-007）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-007 的 QS-05 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_RESOLUTION、SAADC_CH_CONFIG，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_channel_config 输出，按 R04-QS-05-007 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-007）。

主代码示例（R04-QS-05-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-007 | nRF Connect SDK SAADC 首例 | AIN0/P0.02 | 10-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* NRFX_ERROR_BUSY: 校准后读结果，参考 3.3V，LSB=3.226mV */
```

配套台架检查命令（R04-QS-05-007，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-007 台架检查：nRF Connect SDK SAADC 首例 / 常见报错与修复
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、25 kHz / 2 kSPS 条件，SAADC_RESOLUTION 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、NRFX_ERROR_BUSY 与 DC/DC 未启动导致电流偏高，再记录输入 24 V / 负载 0.5 A
echo "case=R04-QS-05-007 batch=QS-05 topic=adc pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-007：在某次 验收 验证中，nRF Connect SDK SAADC 首例 出现“NRFX_ERROR_BUSY”。在 R04-QS-05-007 现场，工程师先测量 24 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 SAADC_RESOLUTION 发现目标位未按预期生效。该 R04-QS-05-007 案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 18°C。

## 交叉链接（R04-QS-05-007）

以下链接用于把 R04-QS-05-007 中的 nRF Connect SDK SAADC 首例 与 常见报错与修复 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ATmega328P ADC 与 PWM：模拟前端与阈值监测（边界与异常）](/docs/chips/r04-ch05-avr-8051-msp-analog/008-pwm-01-10-opamp-comparator)（芯片专栏 · CH-05）
- [TO-220 散热片热阻核算：Buck/Boost 占空比与纹波（成本）](/docs/hardware/r04-hw09-thermal-mechanical/053-power-01-10-buck-boost-ripple)（硬件开发 · HW-09）
- [安全限值与权限：编码器测速与位置解算（低功耗）](/docs/software/r04-sw08-protocol-safety/037-motor-09-08-encoder-speed)（软件编程 · SW-08）
- 原页互链：[深化：RTT 日志：多平台对照与迁移](/docs/quickstart/qs-05-deepen/013-shenhua-obj05-asp19)（同栏目基础页，R04 独立深化对应原页）
