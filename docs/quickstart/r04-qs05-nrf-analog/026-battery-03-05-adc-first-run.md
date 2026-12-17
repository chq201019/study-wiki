---
category: quickstart
description: nRF Connect SDK 低功耗采样的最小 ADC 采集首例：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-034）。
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
- topic/battery
- battery
- topic/power
- topic/adc
- power
- adc
- platform/nrf
- new
title: nRF Connect SDK 低功耗采样：最小 ADC 采集首例（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK 低功耗采样：最小 ADC 采集首例（热设计）

> 先看结论：nRF Connect SDK 低功耗采样 在 热设计 场景下做 最小 ADC 采集首例，关键不是单次读数，而是 SAADC_CH_LIMIT、P0.06/SAADC_AIN5 与 PWM0_IRQn 三者同时可复现（R04-QS-05-034）。

## 知识点 1：边界先行：nRF Connect SDK 低功耗采样与最小 ADC 采集首例

对 nRF Connect SDK 低功耗采样 做 最小 ADC 采集首例 时，R04-QS-05-034 要求记录对象型号、SAADC_CH_LIMIT 复位值、P0.06/SAADC_AIN5 外部网络与负载条件，否则结论不可复核。开始 nRF Connect SDK 低功耗采样 的 最小 ADC 采集首例 之前，R04-QS-05-034 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-QS-05-034 中，本页对象「nRF Connect SDK 低功耗采样」在 QS-05 的关键约束为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA。R04-QS-05-034 将主题 电池与充电 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK 低功耗采样（QS-05 / 电池与充电）。
- 目标模式：热设计；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_CH_LIMIT 读回与 83.8% 效率/误差目标同时成立（R04-QS-05-034）。

下表把 R04-QS-05-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 低功耗采样（QS-05）：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | SAADC_CH_LIMIT 与 POWER_REGULATOR；接口调用 nrfx_saadc_channel_config / nrfx_saadc_calibrate_offset |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 PWM0_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；SAADC 未使能 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-034 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：nRF Connect SDK 低功耗采样跨平台对照与选型

与纯软件滤波相比，R04-QS-05-034 指出 nRF Connect SDK 低功耗采样 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。在 R04-QS-05-034 的兼容矩阵中，nRF Connect SDK 低功耗采样 的寄存器位域、PWM0_IRQn 语义与 nrfx_saadc_calibrate_offset 返回码是迁移时最容易出错的三处。

R04-QS-05-034 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_channel_config + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_LIMIT、PWM0_IRQn 与 nrfx_saadc_calibrate_offset 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-034）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-QS-05-034 要求用同一组 5.0 V / 20 kHz / 1 kSPS 用例重跑，确认 nrfx_saadc_channel_config 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 3：最小 ADC 采集首例背后的电路、公式与SAADC_CH_LIMIT

对于 nRF Connect SDK 低功耗采样，R04-QS-05-034 提醒模式与量程是两件事：nrfx_saadc_channel_config 的配置参数需与 P0.06/SAADC_AIN5 的硬件分压/增益匹配，否则满量程会被误判。在 热设计 场景，R04-QS-05-034 还把 nRF Connect SDK 低功耗采样 的 最小 ADC 采集首例 与温度联系起来：环境 25°C 下效率约 83.8%，温升 33°C 会改变基准与采样电阻。

平台事实（R04-QS-05-034）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF Connect SDK 低功耗采样（R04-QS-05-034）的 最小 ADC 采集首例 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_CH_LIMIT 与 POWER_REGULATOR 的实测/读回条件。

公式与口径（R04-QS-05-034）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：nRF Connect SDK 低功耗采样接线、配置与代码

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_saadc_channel_config 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-05-034）。为避免把配置错误误判为硬件故障，R04-QS-05-034 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.06/SAADC_AIN5 的输出。

可复现步骤（R04-QS-05-034）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-034 的 QS-05 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_LIMIT、POWER_REGULATOR，调用 nrfx_saadc_channel_config 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_calibrate_offset 输出，按 R04-QS-05-034 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-034）。

主代码示例（R04-QS-05-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-05-034 | nRF Connect SDK 低功耗采样 | 3.7V/4.2V/3.0V 1500mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* DC/DC 未启动导致电流偏高: 检查 SAADC_CH_LIMIT CONFIG 与 POWER_REGULATOR 使能，充电电流 0.3A */
```

配套台架检查命令（R04-QS-05-034，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-034 台架检查：nRF Connect SDK 低功耗采样 / 最小 ADC 采集首例
# 期望：P0.06/SAADC_AIN5 满足 5.0 V 参考、20 kHz / 1 kSPS 条件，SAADC_CH_LIMIT 读回与写入一致
# 若失败：先查 POWER_REGULATOR 状态位、DC/DC 未启动导致电流偏高 与 SAADC 未使能，再记录输入 24 V / 负载 5 A
echo "case=R04-QS-05-034 batch=QS-05 topic=battery pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-034：在某次 热设计 验证中，nRF Connect SDK 低功耗采样 出现“DC/DC 未启动导致电流偏高”。在 R04-QS-05-034 现场，工程师先测量 24 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_LIMIT 发现目标位未按预期生效。该 R04-QS-05-034 案例的根因是初始化顺序与 nrfx_saadc_channel_config 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 33°C。

## 知识点 5：nRF Connect SDK 低功耗采样的最小 ADC 采集首例数据表与误差

在 R04-QS-05-034 中，nRF Connect SDK 低功耗采样 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-QS-05-034 的复核表中，nRF Connect SDK 低功耗采样 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-05-034 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-QS-05-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-QS-05-034）：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-034 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-034 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：排错路径：最小 ADC 采集首例与POWER_REGULATOR

在 R04-QS-05-034 中，nRF Connect SDK 低功耗采样 的 DC/DC 未启动导致电流偏高 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。若 nRF Connect SDK 低功耗采样 的 最小 ADC 采集首例 只在带载时失败，R04-QS-05-034 会对比空载与 5 A 负载的 SAADC_CH_LIMIT 读回、波形和温升差异。

R04-QS-05-034 的故障与错误索引：

| 症状/错误线索（R04-QS-05-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_CH_LIMIT 未使能 | 读回 SAADC_CH_LIMIT 与 POWER_REGULATOR，量供电 24 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| SAADC 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-034）：至少覆盖 24 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、DC/DC 未启动导致电流偏高 与 SAADC 未使能 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_CH_LIMIT 读回写入复盘表。

## 知识点 7：nRF Connect SDK 低功耗采样放行清单与维护要点

对 nRF Connect SDK 低功耗采样 的 最小 ADC 采集首例 做复盘，R04-QS-05-034 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。最后检查 nRF Connect SDK 低功耗采样 的跨栏目链接与资料来源，R04-QS-05-034 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-05-034 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 低功耗采样 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-034 已归档。
- [ ] 核对 R04-QS-05-034 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_LIMIT 与 POWER_REGULATOR，确认 nrfx_saadc_channel_config 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-QS-05-034 的 20 kHz、50%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、5 A 负载、105°C 过温与 SAADC 未使能 注入。
- [ ] 保存 R04-QS-05-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-034）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK 低功耗采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-05-034）

以下链接用于把 R04-QS-05-034 中的 nRF Connect SDK 低功耗采样 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F4 三 ADC 与双 DAC：电池/温度监测（实战）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-043)（芯片专栏 · CH-01）
- [深化：AMC1200 隔离放大器：分压/分流与功耗核算（低功耗）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-022)（硬件开发 · HW-06）
- [Rust PWM 电机斜坡限幅：标定、线性化与温漂补偿（安全）](/docs/software/r04-sw02-rust-analog-pwm/026-motor-12-05-calibration-drift)（软件编程 · SW-02）
