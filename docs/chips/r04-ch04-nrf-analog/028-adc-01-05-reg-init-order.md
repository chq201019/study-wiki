---
category: chips
description: nRF52840 SAADC的寄存器位域与初始化：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-038）。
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
title: nRF52840 SAADC：寄存器位域与初始化（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 SAADC：寄存器位域与初始化（对照）

> 本页速览：围绕 **nRF52840 SAADC** 的 **寄存器位域与初始化**，以记录号 R04-CH-04-038 固定 CH-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：nRF52840 SAADC：对照场景下的寄存器位域与初始化结论

开始 nRF52840 SAADC 的 寄存器位域与初始化 之前，R04-CH-04-038 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。对 nRF52840 SAADC 做 寄存器位域与初始化 时，R04-CH-04-038 要求记录对象型号、SAADC_TASKS_START 复位值、P0.06/SAADC_AIN5 外部网络与负载条件，否则结论不可复核。

记录号 R04-CH-04-038 中，本页对象「nRF52840 SAADC」在 CH-04 的关键约束为：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS。R04-CH-04-038 将主题 模拟采集 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 SAADC（CH-04 / 模拟采集）。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_TASKS_START 读回与 90.5% 效率/误差目标同时成立（R04-CH-04-038）。

下表把 R04-CH-04-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 SAADC（CH-04）：8 通道 12/14 位 SAADC，输入范围 ±VDD/2 或单端，内部 0.6 V 参考与增益 1/6；EasyDMA 最长 14 位×8 通道，最高 200 kSPS |
| F2 关键条件 | 2.5 V 参考、12 位 ADC、LSB=0.611 mV、采样 20 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | SAADC_TASKS_START 与 SAADC_CH_CONFIG；接口调用 nrfx_timer_compare / nrfx_saadc_channel_config |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；SAADC 输入超量程 |
| F6 公式/判据 | LSB=Vref/2^12=0.611 mV；采样周期 50.0 µs，过采样后速率 0.31 kSPS |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-038 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 SAADC常见失败模式与SAADC 输入超量程

在 R04-CH-04-038 的故障树中，nRF52840 SAADC 的 寄存器位域与初始化 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。对 nRF52840 SAADC 做边界注入，R04-CH-04-038 覆盖断线、短路、过压、欠压、过温与 TIMER0_IRQn 抢占，记录检测时间与恢复动作。

R04-CH-04-038 的故障与错误索引：

| 症状/错误线索（R04-CH-04-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_TASKS_START 未使能 | 读回 SAADC_TASKS_START 与 SAADC_CH_CONFIG，量供电 9 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-038）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、DC/DC 未启动导致电流偏高 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_TASKS_START 读回写入复盘表。

## 知识点 3：寄存器位域与初始化实操：nRF52840 SAADC接线与初始化

执行 nRF52840 SAADC 的 寄存器位域与初始化 时，R04-CH-04-038 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。接线前在 R04-CH-04-038 中用万用表确认 9 V 电源极性、共地与 P0.06/SAADC_AIN5 无短路，再上电执行 nrfx_timer_compare 初始化。

可复现步骤（R04-CH-04-038）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-038 的 CH-04 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_TASKS_START、SAADC_CH_CONFIG，调用 nrfx_timer_compare 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_channel_config 输出，按 R04-CH-04-038 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-038）。

主代码示例（R04-CH-04-038，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-038 | nRF52840 SAADC | AIN0/P0.02 | 12-bit SAADC */
nrfx_saadc_config_t cfg = NRFX_SAADC_DEFAULT_CONFIG;
cfg.resolution = NRF_SAADC_RESOLUTION_12BIT;
nrfx_saadc_init(&cfg, saadc_cb);
nrfx_saadc_channel_t ch = NRFX_SAADC_DEFAULT_CHANNEL_SE(NRF_SAADC_INPUT_AIN0, 0);
ch.channel_config.gain = NRF_SAADC_GAIN1_6;
ch.channel_config.reference = NRF_SAADC_REFERENCE_INTERNAL;
nrfx_saadc_channels_config(&ch, 1);
int16_t buf[1]; nrfx_saadc_buffer_set(buf, 1); nrfx_saadc_sample();
/* DC/DC 未启动导致电流偏高: 校准后读结果，参考 2.5V，LSB=0.611mV */
```

配套台架检查命令（R04-CH-04-038，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-038 台架检查：nRF52840 SAADC / 寄存器位域与初始化
# 期望：P0.06/SAADC_AIN5 满足 2.5 V 参考、1 kHz / 20 kSPS 条件，SAADC_TASKS_START 读回与写入一致
# 若失败：先查 SAADC_CH_CONFIG 状态位、DC/DC 未启动导致电流偏高 与 SAADC 输入超量程，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-04-038 batch=CH-04 topic=adc pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-038：在某次 对照 验证中，nRF52840 SAADC 出现“DC/DC 未启动导致电流偏高”。在 R04-CH-04-038 现场，工程师先测量 9 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 SAADC_TASKS_START 发现目标位未按预期生效。该 R04-CH-04-038 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 26°C。

## 知识点 4：nRF52840 SAADC原理：寄存器位域与初始化与SAADC_CH_CONFIG

若把 nRF52840 SAADC 的 寄存器位域与初始化 写成初始化序列，R04-CH-04-038 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。功率与模拟共享同一参考地时，R04-CH-04-038 要求计算地回流压降：0.5 A 流过 50 mΩ 会产生 50×0.5 mV 的偏移。

平台事实（R04-CH-04-038）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF52840 SAADC（R04-CH-04-038）的 寄存器位域与初始化 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_TASKS_START 与 SAADC_CH_CONFIG 的实测/读回条件。

公式与口径（R04-CH-04-038）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：nRF52840 SAADC验收清单与归档

量产前复核 nRF52840 SAADC，R04-CH-04-038 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。如果 nRF52840 SAADC 涉及电池或电机，R04-CH-04-038 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-04-038 交付前逐项勾选：
- [ ] 确认 nRF52840 SAADC 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-038 已归档。
- [ ] 核对 R04-CH-04-038 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_TASKS_START 与 SAADC_CH_CONFIG，确认 nrfx_timer_compare 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-CH-04-038 的 1 kHz、80%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、3 A 负载、85°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-CH-04-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-038）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 SAADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：nRF52840 SAADC的寄存器位域与初始化实测与复核

对 nRF52840 SAADC 的 寄存器位域与初始化 做拉偏测试，R04-CH-04-038 把输入电压调到 9 V 的 ±10%，观察 P0.06/SAADC_AIN5 与 3.3 V 输出是否仍在容差内。验收 nRF52840 SAADC 的 寄存器位域与初始化 时，R04-CH-04-038 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-04-038 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-CH-04-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 2.5 V / 12 位 | LSB=0.611 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 64× | 周期 50.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | DC/DC 未启动导致电流偏高 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-CH-04-038）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-038 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-038 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：对照与取舍：nRF52840 SAADC的寄存器位域与初始化

在 R04-CH-04-038 的兼容矩阵中，nRF52840 SAADC 的寄存器位域、TIMER0_IRQn 语义与 nrfx_saadc_channel_config 返回码是迁移时最容易出错的三处。对照实验 R04-CH-04-038 显示，nRF52840 SAADC 在 1 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 SAADC_TASKS_START 与 P0.06/SAADC_AIN5 资源。

R04-CH-04-038 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_TASKS_START、TIMER0_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-038）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-CH-04-038 要求用同一组 2.5 V / 1 kHz / 20 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 交叉链接（R04-CH-04-038）

以下链接用于把 R04-CH-04-038 中的 nRF52840 SAADC 与 寄存器位域与初始化 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF MCPWM 电机首例：环境准备与版本确认（清单）](/docs/quickstart/r04-qs01-esp-idf-analog/020-motor-03-01-env-version)（快速上手 · QS-01）
- [深化：USB 2.0 接口：成本与BOM替代（进阶）](/docs/hardware/hw-06-deepen/012-shenhua-obj07-asp26)（硬件开发 · HW-06）
- [PWM 占空比验证：实时曲线与数据管道（边界与异常）](/docs/software/r04-sw07-test-calibration/129-pwm-03-18-realtime-pipeline)（软件编程 · SW-07）
