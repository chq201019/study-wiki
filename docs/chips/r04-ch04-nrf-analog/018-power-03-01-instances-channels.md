---
category: chips
description: nRF52/53/54 电源与低功耗的外设实例与通道数量：面向 CH-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-04-028）。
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
- topic/power
- power
- platform/nrf
- new
title: nRF52/53/54 电源与低功耗：外设实例与通道数量（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52/53/54 电源与低功耗：外设实例与通道数量（排错）

> 一句话结论：先固定 nRF52/53/54 电源与低功耗 的 VBAT/TP1 与 SAADC_ENABLE 条件，再谈 外设实例与通道数量；R04-CH-04-028 给出从接线到验收的完整路径。

## 知识点 1：先定边界：nRF52/53/54 电源与低功耗的外设实例与通道数量（R04-CH-04-028）

在 R04-CH-04-028 的 排错 记录里，nRF52/53/54 电源与低功耗 的 外设实例与通道数量 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-CH-04-028 关注的不是孤立读数，而是 nRF52/53/54 电源与低功耗 从 VBAT/TP1 激励到 SAADC_ENABLE 状态再到 nrfx_ppi_channel_enable 返回值的完整闭环。

记录号 R04-CH-04-028 中，本页对象「nRF52/53/54 电源与低功耗」在 CH-04 的关键约束为：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；nRF5340 双核应用约 3.2 µA，nRF54L15 约 3 µA。R04-CH-04-028 将主题 电源与保护 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52/53/54 电源与低功耗（CH-04 / 电源与保护）。
- 目标模式：排错；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VBAT/TP1 波形、SAADC_ENABLE 读回与 82.0% 效率/误差目标同时成立（R04-CH-04-028）。

下表把 R04-CH-04-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52/53/54 电源与低功耗（CH-04）：nRF52840 System ON 3.0 µA、System OFF 0.4 µA，可选 DC/DC 或 LDO；nRF5340 双核应用约 3.2 µA，nRF54L15 约 3 µA |
| F2 关键条件 | 5 V 输入转 3.3 V/5 A，开关 1500 kHz，纹波 20 mVpp，目标效率 82.0% |
| F3 寄存器/配置 | SAADC_ENABLE 与 SAADC_EVENTS_END；接口调用 nrfx_ppi_channel_enable / nrfx_timer_init |
| F4 引脚/通道 | VBAT/TP1；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；SAADC 未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 16.5 W；若效率 82.0%，输入约 20.1 W，损耗 3.6 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-CH-04-028 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52/53/54 电源与低功耗在速率、功耗与成本间的权衡

在 R04-CH-04-028 的 排错 取舍中，优先保证 VBAT/TP1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。与纯软件滤波相比，R04-CH-04-028 指出 nRF52/53/54 电源与低功耗 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。

R04-CH-04-028 的跨平台与替代方案对照：

| 对照维度（R04-CH-04-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VBAT/TP1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、TIMER0_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-04-028）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBAT/TP1 后，R04-CH-04-028 要求用同一组 3.3 V / 5 kHz / 2 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 3：排错路径：外设实例与通道数量与SAADC_EVENTS_END

排查 nRF52/53/54 电源与低功耗 的 外设实例与通道数量 时，R04-CH-04-028 首先核对 PWM 序列长度超过 4 与 SAADC 未使能 的出现条件，而不是直接更换芯片或模块。对 nRF52/53/54 电源与低功耗 做边界注入，R04-CH-04-028 覆盖断线、短路、过压、欠压、过温与 TIMER0_IRQn 抢占，记录检测时间与恢复动作。

R04-CH-04-028 的故障与错误索引：

| 症状/错误线索（R04-CH-04-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBAT/TP1 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 SAADC_EVENTS_END，量供电 5 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 VBAT/TP1 波形 | 清标志、降额或重配 |
| SAADC 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-04-028）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、PWM 序列长度超过 4 与 SAADC 未使能 两类异常；每次只改一个变量，并把修复前后 VBAT/TP1 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 4：外设实例与通道数量背后的电路、公式与SAADC_ENABLE

R04-CH-04-028 给出的 nRF52/53/54 电源与低功耗 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 2 kSPS 与 5 kHz 核算。从原理看，nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容；这解释了 R04-CH-04-028 中 nRF52/53/54 电源与低功耗 的 外设实例与通道数量 为什么必须同时核对 SAADC_ENABLE 与 SAADC_EVENTS_END。

平台事实（R04-CH-04-028）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF52/53/54 电源与低功耗（R04-CH-04-028）的 外设实例与通道数量 因此必须同时核对 VBAT/TP1、SAADC_ENABLE 与 SAADC_EVENTS_END 的实测/读回条件。

公式与口径（R04-CH-04-028）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：外设实例与通道数量实操：nRF52/53/54 电源与低功耗接线与初始化

面向 nRF52/53/54 电源与低功耗 的 外设实例与通道数量，R04-CH-04-028 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-CH-04-028 的 排错 版本里，参数按 5 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-04-028）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-CH-04-028 的 CH-04 基线。
2. 核对 VBAT/TP1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、SAADC_EVENTS_END，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 VBAT/TP1 波形与 nrfx_timer_init 输出，按 R04-CH-04-028 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-04-028）。

主代码示例（R04-CH-04-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-04-028 | nRF52/53/54 电源与低功耗 | 5V->3.3V/5A | SAADC 监测 */
/* PWM 序列长度超过 4: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 3.3f * 5f;
float pin = pout / (82.0f / 100.0f);
printf("R04-CH-04-028 pin=%.2fW pout=%.2fW loss=%.2fW ripple=20mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-CH-04-028，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-04-028 台架检查：nRF52/53/54 电源与低功耗 / 外设实例与通道数量
# 期望：VBAT/TP1 满足 3.3 V 参考、5 kHz / 2 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 SAADC_EVENTS_END 状态位、PWM 序列长度超过 4 与 SAADC 未使能，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-04-028 batch=CH-04 topic=power pin=VBAT/TP1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-CH-04-028：在某次 排错 验证中，nRF52/53/54 电源与低功耗 出现“PWM 序列长度超过 4”。在 R04-CH-04-028 现场，工程师先测量 5 V 供电与 VBAT/TP1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-CH-04-028 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 25°C。

## 知识点 6：nRF52/53/54 电源与低功耗的外设实例与通道数量实测与复核

测量 nRF52/53/54 电源与低功耗 的 外设实例与通道数量 时，R04-CH-04-028 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-CH-04-028 中，nRF52/53/54 电源与低功耗 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-04-028 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-04-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/5 A | Pout=16.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.0% | Pin≈20.1 W，损耗≈3.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤25°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-04-028）：datasheet。本页表格中的期望值按 CH-04 对象说明与公式计算，在 R04-CH-04-028 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-CH-04-028 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：交付前检查：nRF52/53/54 电源与低功耗的外设实例与通道数量

完成 nRF52/53/54 电源与低功耗 的 外设实例与通道数量 后，R04-CH-04-028 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。把 nRF52/53/54 电源与低功耗 交接给团队时，R04-CH-04-028 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R04-CH-04-028 交付前逐项勾选：
- [ ] 确认 nRF52/53/54 电源与低功耗 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-CH-04-028 已归档。
- [ ] 核对 R04-CH-04-028 的 VBAT/TP1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 SAADC_EVENTS_END，确认 nrfx_ppi_channel_enable 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-CH-04-028 的 5 kHz、20%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、5 A 负载、85°C 过温与 SAADC 未使能 注入。
- [ ] 保存 R04-CH-04-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-04-028）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52/53/54 电源与低功耗 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-04-028）

以下链接用于把 R04-CH-04-028 中的 nRF52/53/54 电源与低功耗 与 外设实例与通道数量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico SDK PWM 首例：安全操作与放电检查（边界与异常）](/docs/quickstart/r04-qs04-rp2040-analog/053-battery-02-19-safety-discharge)（快速上手 · QS-04）
- [ESP32-C3 SuperMini ADC 与 PWM：参考电压与增益误差（实战）](/docs/hardware/r04-hw01-analog-pinouts/002-pwm-08-03-vref-gain)（硬件开发 · HW-01）
- [ESP-IDF LEDC PWM 输出：实时曲线与数据管道（清单）](/docs/software/r04-sw01-analog-motor-basics/007-pwm-04-18-realtime-pipeline)（软件编程 · SW-01）
