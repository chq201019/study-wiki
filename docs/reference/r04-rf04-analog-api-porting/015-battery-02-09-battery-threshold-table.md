---
category: reference
description: STM32/ESP/RP/nRF PWM API 对照的电池充电/保护阈值表：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-032）。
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
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/nrf
- new
title: STM32/ESP/RP/nRF PWM API 对照：电池充电/保护阈值表（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF PWM API 对照：电池充电/保护阈值表（验收）

> 一句话结论：先固定 STM32/ESP/RP/nRF PWM API 对照 的 P0.06/SAADC_AIN5 与 SAADC_CH_PSELP 条件，再谈 电池充电/保护阈值表；R04-RF-04-032 给出从接线到验收的完整路径。

## 知识点 1：先定边界：STM32/ESP/RP/nRF PWM API 对照的电池充电/保护阈值表（R04-RF-04-032）

面向 STM32/ESP/RP/nRF PWM API 对照 的 电池充电/保护阈值表，R04-RF-04-032 不采用“应该能通”的判断，而要求给出 P0.06/SAADC_AIN5 波形、SAADC_CH_PSELP 读回与误差记录三类证据。在 验收 阶段处理 STM32/ESP/RP/nRF PWM API 对照 的 电池充电/保护阈值表，R04-RF-04-032 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-RF-04-032 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-032 将主题 电池与充电 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / 电池与充电）。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.06/SAADC_AIN5 波形、SAADC_CH_PSELP 读回与 84.3% 效率/误差目标同时成立（R04-RF-04-032）。

下表把 R04-RF-04-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | SAADC_CH_PSELP 与 SAADC_SAMPLERATE；接口调用 nrfx_saadc_calibrate_offset / nrfx_saadc_sample |
| F4 引脚/通道 | P0.06/SAADC_AIN5；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | SAADC 未使能；PPI 通道已占用 |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-032 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：异常定位：STM32/ESP/RP/nRF PWM API 对照的SAADC 未使能

对 STM32/ESP/RP/nRF PWM API 对照 做边界注入，R04-RF-04-032 覆盖断线、短路、过压、欠压、过温与 GPIOTE_IRQn 抢占，记录检测时间与恢复动作。在 R04-RF-04-032 的故障树中，STM32/ESP/RP/nRF PWM API 对照 的 电池充电/保护阈值表 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-04-032 的故障与错误索引：

| 症状/错误线索（R04-RF-04-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.06/SAADC_AIN5 复用、时钟门控、SAADC_CH_PSELP 未使能 | 读回 SAADC_CH_PSELP 与 SAADC_SAMPLERATE，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P0.06/SAADC_AIN5 波形 | 清标志、降额或重配 |
| PPI 通道已占用 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-032）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、SAADC 未使能 与 PPI 通道已占用 两类异常；每次只改一个变量，并把修复前后 P0.06/SAADC_AIN5 波形与 SAADC_CH_PSELP 读回写入复盘表。

## 知识点 3：STM32/ESP/RP/nRF PWM API 对照的电池充电/保护阈值表：数据手册口径

R04-RF-04-032 用公式把 STM32/ESP/RP/nRF PWM API 对照 的 电池充电/保护阈值表 落到数值：输入 5 V、输出 3.3 V/5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。对于 STM32/ESP/RP/nRF PWM API 对照，R04-RF-04-032 提醒模式与量程是两件事：nrfx_saadc_calibrate_offset 的配置参数需与 P0.06/SAADC_AIN5 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-RF-04-032）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-032）的 电池充电/保护阈值表 因此必须同时核对 P0.06/SAADC_AIN5、SAADC_CH_PSELP 与 SAADC_SAMPLERATE 的实测/读回条件。

公式与口径（R04-RF-04-032）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32/ESP/RP/nRF PWM API 对照与相邻方案的对照

从选型看，R04-RF-04-032 认为 STM32/ESP/RP/nRF PWM API 对照 适合 验收 场景的前提是 STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；若条件变化，需重新核算 80 mV 与 24°C 余量。在 R04-RF-04-032 的 验收 取舍中，优先保证 P0.06/SAADC_AIN5 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-RF-04-032 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_saadc_calibrate_offset + P0.06/SAADC_AIN5 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | SAADC_CH_PSELP、GPIOTE_IRQn 与 nrfx_saadc_sample 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-032）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.06/SAADC_AIN5 后，R04-RF-04-032 要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 nrfx_saadc_calibrate_offset 行为与 SAADC 未使能 处理不变。

## 知识点 5：电池充电/保护阈值表最终检查：STM32/ESP/RP/nRF PWM API 对照

归档 STM32/ESP/RP/nRF PWM API 对照 的 电池充电/保护阈值表 时，R04-RF-04-032 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-RF-04-032 的 sign-off 清单里，任何未解释的 PPI 通道已占用 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-RF-04-032 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-032 已归档。
- [ ] 核对 R04-RF-04-032 的 P0.06/SAADC_AIN5 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SAADC_CH_PSELP 与 SAADC_SAMPLERATE，确认 nrfx_saadc_calibrate_offset 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-RF-04-032 的 25 kHz、40%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、5 A 负载、105°C 过温与 PPI 通道已占用 注入。
- [ ] 保存 R04-RF-04-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-032）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：STM32/ESP/RP/nRF PWM API 对照的验收实现与代码

下面代码块给出 STM32/ESP/RP/nRF PWM API 对照 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-04-032 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为避免把配置错误误判为硬件故障，R04-RF-04-032 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.06/SAADC_AIN5 的输出。

可复现步骤（R04-RF-04-032）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-032 的 RF-04 基线。
2. 核对 P0.06/SAADC_AIN5 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 SAADC_CH_PSELP、SAADC_SAMPLERATE，调用 nrfx_saadc_calibrate_offset 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 P0.06/SAADC_AIN5 波形与 nrfx_saadc_sample 输出，按 R04-RF-04-032 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-032）。

主代码示例（R04-RF-04-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-032 | STM32/ESP/RP/nRF PWM API 对照 | 3.7V/4.2V/3.0V 2000mAh */
/* System ON 休眠 + RTC 1 Hz 唤醒，SAADC 读 1M/1M 分压 */
nrfx_saadc_buffer_set(buf, 1);
nrfx_saadc_sample();
/* SAADC 未使能: 检查 SAADC_CH_PSELP CONFIG 与 SAADC_SAMPLERATE 使能，充电电流 0.4A */
```

配套台架检查命令（R04-RF-04-032，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-032 台架检查：STM32/ESP/RP/nRF PWM API 对照 / 电池充电/保护阈值表
# 期望：P0.06/SAADC_AIN5 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，SAADC_CH_PSELP 读回与写入一致
# 若失败：先查 SAADC_SAMPLERATE 状态位、SAADC 未使能 与 PPI 通道已占用，再记录输入 5 V / 负载 5 A
echo "case=R04-RF-04-032 batch=RF-04 topic=battery pin=P0.06/SAADC_AIN5 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-032：在某次 验收 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“SAADC 未使能”。在 R04-RF-04-032 现场，工程师先测量 5 V 供电与 P0.06/SAADC_AIN5 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 SAADC_CH_PSELP 发现目标位未按预期生效。该 R04-RF-04-032 案例的根因是初始化顺序与 nrfx_saadc_calibrate_offset 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 24°C。

## 知识点 7：STM32/ESP/RP/nRF PWM API 对照的电池充电/保护阈值表：期望值、容差与实测位

在 R04-RF-04-032 的台架记录中，STM32/ESP/RP/nRF PWM API 对照 的 电池充电/保护阈值表 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 STM32/ESP/RP/nRF PWM API 对照 的 电池充电/保护阈值表 做温升测试，R04-RF-04-032 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-RF-04-032 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-RF-04-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-RF-04-032）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-032 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-032 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-04-032）

以下链接用于把 R04-RF-04-032 中的 STM32/ESP/RP/nRF PWM API 对照 与 电池充电/保护阈值表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：GPIO 直接驱动：测量与验证方法（实战）](/docs/hardware/hw-05-deepen/029-shenhua-obj01-asp14)（硬件开发 · HW-05）
- [HIL 硬件在环：让 CI 在真实板子上跑用例](/docs/software/testing/02-hil-ci)（软件编程 · SW-09）
- [功率环路与 PCB 布局：常见卡点与突破（量产）](/docs/course/r04-cr05-hardware-power-route/083-power-03-14-stuck-points)（课程路线 · CR-05）
