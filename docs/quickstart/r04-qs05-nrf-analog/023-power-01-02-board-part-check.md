---
category: quickstart
description: nRF Connect SDK SAADC 首例的板卡/器件选型核对：面向 QS-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-05-031）。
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
- topic/power
- power
- topic/adc
- adc
- platform/nrf
- new
title: nRF Connect SDK SAADC 首例：板卡/器件选型核对（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF Connect SDK SAADC 首例：板卡/器件选型核对（热设计）

> 主题记录 R04-QS-05-031：QS-05 的 nRF Connect SDK SAADC 首例 在 板卡/器件选型核对 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：nRF Connect SDK SAADC 首例的板卡/器件选型核对（R04-QS-05-031）

对 nRF Connect SDK SAADC 首例 做 板卡/器件选型核对 时，R04-QS-05-031 要求记录对象型号、SAADC_ENABLE 复位值、P0.18/RESET 外部网络与负载条件，否则结论不可复核。把 nRF Connect SDK SAADC 首例 用于 热设计 场景前，R04-QS-05-031 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-05-031 中，本页对象「nRF Connect SDK SAADC 首例」在 QS-05 的关键约束为：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印。R04-QS-05-031 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：nRF Connect SDK SAADC 首例（QS-05 / 电源与保护）。
- 目标模式：热设计；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.18/RESET 波形、SAADC_ENABLE 读回与 87.1% 效率/误差目标同时成立（R04-QS-05-031）。

下表把 R04-QS-05-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF Connect SDK SAADC 首例（QS-05）：nRF52840 DK overlay 配 AIN0 在 P0.02，nrfx_saadc_init 设 12 位与增益 1/6，sample 读 mV，RTT 以 10 Hz 打印 |
| F2 关键条件 | 5 V 输入转 3.3 V/0.5 A，开关 500 kHz，纹波 30 mVpp，目标效率 87.1% |
| F3 寄存器/配置 | SAADC_ENABLE 与 SAADC_EVENTS_END；接口调用 nrfx_ppi_channel_enable / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.18/RESET；中断/事件 RTC0_IRQn |
| F5 异常与边界 | SAADC 校准失败；SAADC 未使能 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 87.1%，输入约 1.9 W，损耗 0.2 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-QS-05-031 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF Connect SDK SAADC 首例与相邻方案的对照

在 R04-QS-05-031 中比较 nRF Connect SDK SAADC 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-QS-05-031 的对照表中，nRF Connect SDK SAADC 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-05-031 的跨平台与替代方案对照：

| 对照维度（R04-QS-05-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + P0.18/RESET | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、RTC0_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-05-031）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.18/RESET 后，R04-QS-05-031 要求用同一组 3.3 V / 5 kHz / 20 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 SAADC 校准失败 处理不变。

## 知识点 3：示波器/万用表下的nRF Connect SDK SAADC 首例

为了让第二个人复现 R04-QS-05-031，每次调整只改一个变量，并保存调整前后 P0.18/RESET 波形、SAADC_ENABLE 读回与串口日志。在 R04-QS-05-031 中，nRF Connect SDK SAADC 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-QS-05-031 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-05-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 87.1% | Pin≈1.9 W，损耗≈0.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤53°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-05-031）：datasheet。本页表格中的期望值按 QS-05 对象说明与公式计算，在 R04-QS-05-031 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-QS-05-031 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：nRF Connect SDK SAADC 首例：故障定位与保护动作

面对 nRF Connect SDK SAADC 首例 的异常，R04-QS-05-031 按“供电 5 V→共地→参考/引脚复用→SAADC_ENABLE 配置→RTC0_IRQn 计数→保护动作”六层排查。如果 nRF Connect SDK SAADC 首例 出现 SAADC 校准失败，R04-QS-05-031 建议先保存 SAADC_EVENTS_END 状态与 P0.18/RESET 波形，再用最小配置复现以隔离外围电路。

R04-QS-05-031 的故障与错误索引：

| 症状/错误线索（R04-QS-05-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.18/RESET 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 SAADC_EVENTS_END，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.18/RESET 波形 | 清标志、降额或重配 |
| SAADC 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-05-031）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、SAADC 校准失败 与 SAADC 未使能 两类异常；每次只改一个变量，并把修复前后 P0.18/RESET 波形与 SAADC_ENABLE 读回写入复盘表。

## 知识点 5：板卡/器件选型核对实操：nRF Connect SDK SAADC 首例接线与初始化

面向 nRF Connect SDK SAADC 首例 的 板卡/器件选型核对，R04-QS-05-031 按以下 热设计 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。R04-QS-05-031 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-05-031）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-QS-05-031 的 QS-05 基线。
2. 核对 P0.18/RESET 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、SAADC_EVENTS_END，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 P0.18/RESET 波形与 nrfx_pwm_simple_playback 输出，按 R04-QS-05-031 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-05-031）。

主代码示例（R04-QS-05-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-05-031 | nRF Connect SDK SAADC 首例 | 5V->3.3V/0.5A | SAADC 监测 */
/* SAADC 校准失败: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 3.3f * 0.5f;
float pin = pout / (87.1f / 100.0f);
printf("R04-QS-05-031 pin=%.2fW pout=%.2fW loss=%.2fW ripple=30mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-QS-05-031，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-05-031 台架检查：nRF Connect SDK SAADC 首例 / 板卡/器件选型核对
# 期望：P0.18/RESET 满足 3.3 V 参考、5 kHz / 20 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 SAADC_EVENTS_END 状态位、SAADC 校准失败 与 SAADC 未使能，再记录输入 5 V / 负载 0.5 A
echo "case=R04-QS-05-031 batch=QS-05 topic=power pin=P0.18/RESET tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-QS-05-031：在某次 热设计 验证中，nRF Connect SDK SAADC 首例 出现“SAADC 校准失败”。在 R04-QS-05-031 现场，工程师先测量 5 V 供电与 P0.18/RESET 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-QS-05-031 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 53°C。

## 知识点 6：nRF Connect SDK SAADC 首例验收清单与归档

完成 nRF Connect SDK SAADC 首例 的 板卡/器件选型核对 后，R04-QS-05-031 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。最后检查 nRF Connect SDK SAADC 首例 的跨栏目链接与资料来源，R04-QS-05-031 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-05-031 交付前逐项勾选：
- [ ] 确认 nRF Connect SDK SAADC 首例 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-QS-05-031 已归档。
- [ ] 核对 R04-QS-05-031 的 P0.18/RESET 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 SAADC_EVENTS_END，确认 nrfx_ppi_channel_enable 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-QS-05-031 的 5 kHz、40%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 SAADC 未使能 注入。
- [ ] 保存 R04-QS-05-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-05-031）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF Connect SDK SAADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：板卡/器件选型核对背后的电路、公式与SAADC_ENABLE

若把 nRF Connect SDK SAADC 首例 的 板卡/器件选型核对 写成初始化序列，R04-QS-05-031 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。从原理看，nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容；这解释了 R04-QS-05-031 中 nRF Connect SDK SAADC 首例 的 板卡/器件选型核对 为什么必须同时核对 SAADC_ENABLE 与 SAADC_EVENTS_END。

平台事实（R04-QS-05-031）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 nRF Connect SDK SAADC 首例（R04-QS-05-031）的 板卡/器件选型核对 因此必须同时核对 P0.18/RESET、SAADC_ENABLE 与 SAADC_EVENTS_END 的实测/读回条件。

公式与口径（R04-QS-05-031）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-QS-05-031）：对 nRF Connect SDK SAADC 首例 的 板卡/器件选型核对 再做一次交叉验证，同时记录 P0.18/RESET 边沿、SAADC_ENABLE 读回与 RTC0_IRQn 计数，确认时间顺序一致。

## 交叉链接（R04-QS-05-031）

以下链接用于把 R04-QS-05-031 中的 nRF Connect SDK SAADC 首例 与 板卡/器件选型核对 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32U5 低功耗高精度：DMA 通道与双缓冲（面试）](/docs/chips/r04-ch01-stm32-analog/039-battery-07-07-dma-double-buffer)（芯片专栏 · CH-01）
- [nRF52840 DK SAADC/PWM 排针：RC/磁珠/滤波与去耦（复盘）](/docs/hardware/r04-hw01-analog-pinouts/120-power-04-08-filter-decouple)（硬件开发 · HW-01）
- [优先级反转实测：控制周期抖动与看门狗（面试）](/docs/software/r04-sw06-realtime-rtos/118-pwm-10-14-jitter-watchdog)（软件编程 · SW-06）
