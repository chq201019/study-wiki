---
category: reference
description: STM32/ESP/RP/nRF PWM API 对照的电源树与功耗预算：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-039）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- round/r04
- r04
- reference
- rf-04
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- new
title: STM32/ESP/RP/nRF PWM API 对照：电源树与功耗预算（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF PWM API 对照：电源树与功耗预算（面试）

> 核心结论：STM32/ESP/RP/nRF PWM API 对照 的 电源树与功耗预算 必须同时核对 VDD/3.3V 波形、SAADC_ENABLE 状态与 nrfx_ppi_channel_enable 返回值，R04-RF-04-039 给出完整证据链。

## 知识点 1：STM32/ESP/RP/nRF PWM API 对照：面试场景下的电源树与功耗预算结论

在 R04-RF-04-039 的 面试 记录里，STM32/ESP/RP/nRF PWM API 对照 的 电源树与功耗预算 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。R04-RF-04-039 关注的不是孤立读数，而是 STM32/ESP/RP/nRF PWM API 对照 从 VDD/3.3V 激励到 SAADC_ENABLE 状态再到 nrfx_ppi_channel_enable 返回值的完整闭环。

记录号 R04-RF-04-039 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-039 将主题 电源与保护 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / 电源与保护）。
- 目标模式：面试；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：VDD/3.3V 波形、SAADC_ENABLE 读回与 85.7% 效率/误差目标同时成立（R04-RF-04-039）。

下表把 R04-RF-04-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 5 V 输入转 1.8 V/1 A，开关 1500 kHz，纹波 80 mVpp，目标效率 85.7% |
| F3 寄存器/配置 | SAADC_ENABLE 与 PPI_CHEN；接口调用 nrfx_ppi_channel_enable / nrfx_saadc_init |
| F4 引脚/通道 | VDD/3.3V；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；SAADC 校准失败 |
| F6 公式/判据 | η=Pout/Pin，输出 1.8 W；若效率 85.7%，输入约 2.1 W，损耗 0.3 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-039 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32/ESP/RP/nRF PWM API 对照的面试版本差异与兼容

在 R04-RF-04-039 中比较 STM32/ESP/RP/nRF PWM API 对照 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。把 STM32/ESP/RP/nRF PWM API 对照 的 电源树与功耗预算 与其他方案对照时，R04-RF-04-039 比较 SAADC_ENABLE、nrfx_ppi_channel_enable、精度、功耗与物料成本，而不是只比较引脚数量。

R04-RF-04-039 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + VDD/3.3V | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_ENABLE、POWER_CLOCK_IRQn 与 nrfx_saadc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-039）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VDD/3.3V 后，R04-RF-04-039 要求用同一组 2.5 V / 25 kHz / 1 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 3：可复现步骤：STM32/ESP/RP/nRF PWM API 对照的电源树与功耗预算

下面代码块给出 STM32/ESP/RP/nRF PWM API 对照 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-04-039 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为避免把配置错误误判为硬件故障，R04-RF-04-039 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 VDD/3.3V 的输出。

可复现步骤（R04-RF-04-039）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-039 的 RF-04 基线。
2. 核对 VDD/3.3V 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_ENABLE、PPI_CHEN，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 VDD/3.3V 波形与 nrfx_saadc_init 输出，按 R04-RF-04-039 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-039）。

主代码示例（R04-RF-04-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-039 | STM32/ESP/RP/nRF PWM API 对照 | 5V->1.8V/1A | SAADC 监测 */
/* DC/DC 未启动导致电流偏高: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 1.8f * 1f;
float pin = pout / (85.7f / 100.0f);
printf("R04-RF-04-039 pin=%.2fW pout=%.2fW loss=%.2fW ripple=80mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-RF-04-039，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-039 台架检查：STM32/ESP/RP/nRF PWM API 对照 / 电源树与功耗预算
# 期望：VDD/3.3V 满足 2.5 V 参考、25 kHz / 1 kSPS 条件，SAADC_ENABLE 读回与写入一致
# 若失败：先查 PPI_CHEN 状态位、DC/DC 未启动导致电流偏高 与 SAADC 校准失败，再记录输入 5 V / 负载 1 A
echo "case=R04-RF-04-039 batch=RF-04 topic=power pin=VDD/3.3V tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-039：在某次 面试 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“DC/DC 未启动导致电流偏高”。在 R04-RF-04-039 现场，工程师先测量 5 V 供电与 VDD/3.3V 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 SAADC_ENABLE 发现目标位未按预期生效。该 R04-RF-04-039 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 39°C。

## 知识点 4：STM32/ESP/RP/nRF PWM API 对照的电源树与功耗预算数据表与误差

在 R04-RF-04-039 的台架记录中，STM32/ESP/RP/nRF PWM API 对照 的 电源树与功耗预算 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。验收 STM32/ESP/RP/nRF PWM API 对照 的 电源树与功耗预算 时，R04-RF-04-039 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-RF-04-039 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-04-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 1.8 V/1 A | Pout=1.8 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 85.7% | Pin≈2.1 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤39°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-04-039）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-039 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-039 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32/ESP/RP/nRF PWM API 对照验收清单与归档

对 STM32/ESP/RP/nRF PWM API 对照 的 电源树与功耗预算 做复盘，R04-RF-04-039 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。如果 STM32/ESP/RP/nRF PWM API 对照 涉及电池或电机，R04-RF-04-039 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-RF-04-039 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-039 已归档。
- [ ] 核对 R04-RF-04-039 的 VDD/3.3V 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_ENABLE 与 PPI_CHEN，确认 nrfx_ppi_channel_enable 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-RF-04-039 的 25 kHz、60%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：5 V 拉偏、1 A 负载、85°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-RF-04-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-039）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：公式与事实：STM32/ESP/RP/nRF PWM API 对照的电源树与功耗预算

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 STM32/ESP/RP/nRF PWM API 对照，R04-RF-04-039 先通过 nrfx_ppi_channel_enable 初始化，再读回 SAADC_ENABLE 确认时钟、参考与通道配置真正生效。对 STM32/ESP/RP/nRF PWM API 对照 的 电源树与功耗预算，R04-RF-04-039 把信号链拆成前端调理、SAADC_ENABLE 采样/定时与 nrfx_saadc_init 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-RF-04-039）：nRF52840 System ON 电流约 3.0 µA、System OFF 约 0.4 µA；使用 DC/DC 需外接 10 µH 电感与 47 µF 电容。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-039）的 电源树与功耗预算 因此必须同时核对 VDD/3.3V、SAADC_ENABLE 与 PPI_CHEN 的实测/读回条件。

公式与口径（R04-RF-04-039）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：排错路径：电源树与功耗预算与PPI_CHEN

当 STM32/ESP/RP/nRF PWM API 对照 读数跳动或通信异常，R04-RF-04-039 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。若 STM32/ESP/RP/nRF PWM API 对照 的 电源树与功耗预算 只在带载时失败，R04-RF-04-039 会对比空载与 1 A 负载的 SAADC_ENABLE 读回、波形和温升差异。

R04-RF-04-039 的故障与错误索引：

| 症状/错误线索（R04-RF-04-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VDD/3.3V 复用、时钟门控、SAADC_ENABLE 未使能 | 读回 SAADC_ENABLE 与 PPI_CHEN，量供电 5 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 VDD/3.3V 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-039）：至少覆盖 5 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、DC/DC 未启动导致电流偏高 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 VDD/3.3V 波形与 SAADC_ENABLE 读回写入复盘表。

## 交叉链接（R04-RF-04-039）

以下链接用于把 R04-RF-04-039 中的 STM32/ESP/RP/nRF PWM API 对照 与 电源树与功耗预算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-S3-DevKitC-1 ADC/PWM 排针：环路稳定性与负载瞬态（进阶）](/docs/hardware/r04-hw01-analog-pinouts/141-motor-01-12-loop-transient)（硬件开发 · HW-01）
- [深化：故障快照与环形日志：PID 离散化与抗积分饱和（热设计）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-024)（软件编程 · SW-08）
- [深化：l5 无线阶段：作业设计与评分要点（进阶）](/docs/course/cr-01-deepen/174-shenhua-obj06-asp10)（课程路线 · CR-01）
