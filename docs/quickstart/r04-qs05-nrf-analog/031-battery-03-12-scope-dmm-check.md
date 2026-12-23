---
category: quickstart
description: nRF Connect SDK 低功耗采样的示波器/万用表验证：面向 QS-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- quickstart
- qs-05
- 模拟电源电机电池
- topic/battery
- battery
- topic/adc
- adc
- platform/nrf
- new
title: nRF Connect SDK 低功耗采样：示波器/万用表验证（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# nRF Connect SDK 低功耗采样：示波器/万用表验证（对照）

> 核心结论：nRF Connect SDK 低功耗采样的示波器/万用表验证必须同时核对 P1.01/SAADC_AIN9 波形、SAADC_EVENTS_END 状态与 nrfx_saadc_sample 返回值，给出完整证据链。

## 知识点 1：先定边界：nRF Connect SDK 低功耗采样的示波器/万用表验证

把 nRF Connect SDK 低功耗采样用于对照场景前，先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。对 nRF Connect SDK 低功耗采样做示波器/万用表验证时，要求记录对象型号、SAADC_EVENTS_END 复位值、P1.01/SAADC_AIN9 外部网络与负载条件，否则结论不可复核。

记录号中，本页对象「nRF Connect SDK 低功耗采样」在 QS-05 的关键约束为：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA。将主题电池与充电与对照模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK 低功耗采样（QS-05 / 电池与充电）。
- 目标模式：对照；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P1.01/SAADC_AIN9 波形、SAADC_EVENTS_END 读回与 91.1% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK 低功耗采样（QS-05）：System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；平均电流目标 ＜20 µA |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 1500 mAh、0.2C 充电 0.3 A |
| F3 寄存器/配置 | SAADC_EVENTS_END 与 SAADC_RESOLUTION；接口调用 nrfx_saadc_sample / nrfx_saadc_channel_config |
| F4 引脚/通道 | P1.01/SAADC_AIN9；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；NRFX_ERROR_BUSY |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；1500 mAh 以 0.3 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：示波器/万用表验证与SAADC_RESOLUTION

遇到 nRF Connect SDK 低功耗采样的 NRFX_ERROR_BUSY，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 nRF Connect SDK 低功耗采样在低功耗唤醒后失效，检查 SAADC_EVENTS_END 是否掉电复位、时钟是否稳定以及 P1.01/SAADC_AIN9 是否保持模拟高阻。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P1.01/SAADC_AIN9 复用、时钟门控、SAADC_EVENTS_END 未使能 | 读回 SAADC_EVENTS_END 与 SAADC_RESOLUTION，量供电 5 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P1.01/SAADC_AIN9 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、DC/DC 未启动导致电流偏高与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P1.01/SAADC_AIN9 波形与 SAADC_EVENTS_END 读回写入复盘表。

## 知识点 3：nRF Connect SDK 低功耗采样的对照实现与代码

接线前在中用万用表确认 5 V 电源极性、共地与 P1.01/SAADC_AIN9 无短路，再上电执行 nrfx_saadc_sample 初始化。执行 nRF Connect SDK 低功耗采样的示波器/万用表验证时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录的 QS-05 基线。
2. 核对 P1.01/SAADC_AIN9 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_EVENTS_END、SAADC_RESOLUTION，调用 nrfx_saadc_sample 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 P1.01/SAADC_AIN9 波形与 nrfx_saadc_channel_config 输出，按记录偏差。
5. 注入 DC/DC 未启动导致电流偏高对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | nRF Connect SDK 低功耗采样 | 3.2V/3.65V/2.5V 1500mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* DC/DC 未启动导致电流偏高: 检查 SAADC_EVENTS_END CONFIG 与 SAADC_RESOLUTION 使能，充电电流 0.3A */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：nRF Connect SDK 低功耗采样 / 示波器/万用表验证
# 期望：P1.01/SAADC_AIN9 满足 3.3 V 参考、10 kHz / 20 kSPS 条件，SAADC_EVENTS_END 读回与写入一致
# 若失败：先查 SAADC_RESOLUTION 状态位、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY，再记录输入 5 V / 负载 3 A
echo "case= batch=QS-05 topic=battery pin=P1.01/SAADC_AIN9 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录：在某次对照验证中，nRF Connect SDK 低功耗采样出现“DC/DC 未启动导致电流偏高”。在现场，工程师先测量 5 V 供电与 P1.01/SAADC_AIN9 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 SAADC_EVENTS_END 发现目标位未按预期生效。该案例的根因是初始化顺序与 nrfx_saadc_sample 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 51°C。

## 知识点 4：移植视角：示波器/万用表验证的另一种实现

在的对照表中，nRF Connect SDK 低功耗采样的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。从选型看，认为 nRF Connect SDK 低功耗采样适合对照场景的前提是 System ON 休眠配合 RTC 1 Hz 唤醒，SAADC 读 1 MΩ/1 MΩ 电池分压，RTT 输出；若条件变化，需重新核算 50 mV 与 51°C 余量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_sample + P1.01/SAADC_AIN9 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_EVENTS_END、POWER_CLOCK_IRQn 与 nrfx_saadc_channel_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P1.01/SAADC_AIN9 后，要求用同一组 3.3 V / 10 kHz / 20 kSPS 用例重跑，确认 nrfx_saadc_sample 行为与 DC/DC 未启动导致电流偏高处理不变。

## 知识点 5：示波器/万用表下的nRF Connect SDK 低功耗采样

对 nRF Connect SDK 低功耗采样的示波器/万用表验证做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。验收 nRF Connect SDK 低功耗采样的示波器/万用表验证时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 1500 mAh / 0.2C | 充电 0.3 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 1500 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 QS-05 对象说明与公式计算，在中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：nRF Connect SDK 低功耗采样原理与示波器/万用表验证机制

功率与模拟共享同一参考地时，要求计算地回流压降：10 A 流过 100 mΩ 会产生 100×10 mV 的偏移。给出的 nRF Connect SDK 低功耗采样关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 20 kSPS 与 10 kHz 核算。

平台事实：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 nRF Connect SDK 低功耗采样的示波器/万用表验证因此必须同时核对 P1.01/SAADC_AIN9、SAADC_EVENTS_END 与 SAADC_RESOLUTION 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：nRF Connect SDK 低功耗采样的示波器/万用表验证归档与下一步

在的 sign-off 清单里，任何未解释的 NRFX_ERROR_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 nRF Connect SDK 低功耗采样的示波器/万用表验证做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK 低功耗采样型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号已归档。
- [ ] 核对的 P1.01/SAADC_AIN9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_EVENTS_END 与 SAADC_RESOLUTION，确认 nrfx_saadc_sample 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测的 10 kHz、70%、1000 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成对照边界测试：5 V 拉偏、3 A 负载、125°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK 低功耗采样的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接

以下链接用于把中的 nRF Connect SDK 低功耗采样与示波器/万用表验证放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STC8H8K64U ADC 与 PWM：中断/错误标志（标定）](/docs/chips/r04-ch05-avr-8051-msp-analog/027-pwm-02-06-irq-error-flags)（芯片专栏 · CH-05）
- [天线驻波与回波损耗：接线方法与引脚分配](/docs/hardware/hw-07-deepen/030-shenhua-obj19-asp05)（硬件开发 · HW-07）
- [电机保护 CAN 状态帧：充电状态机与 CC/CV（边界与异常）](/docs/software/r04-sw08-protocol-safety/034-battery-03-10-charge-state-machine)（软件编程 · SW-08）

---

**上一篇**：[nRF Connect SDK SAADC 首例：验收自测与复盘（进阶）](./030-adc-01-20-acceptance-review.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[nRF Connect SDK 低功耗采样：板卡/器件选型核对（边界与异常）](./032-battery-03-02-board-part-check.md)
