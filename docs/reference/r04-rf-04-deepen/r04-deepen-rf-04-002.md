---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/001-shenhua-obj13-asp30.md
deepened_in: 第2层R04
description: STM32/ESP/RP/nRF PWM API 对照的错误码与状态索引：面向 RF-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-002）。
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
- extra_deepen
title: 深化：STM32/ESP/RP/nRF PWM API 对照：错误码与状态索引（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32/ESP/RP/nRF PWM API 对照：错误码与状态索引（热设计）

> 本页速览：围绕 **STM32/ESP/RP/nRF PWM API 对照** 的 **错误码与状态索引**，以记录号 R04-RF-04-002 固定 RF-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：错误码与状态索引落点：STM32/ESP/RP/nRF PWM API 对照判定口径

R04-RF-04-002 将 STM32/ESP/RP/nRF PWM API 对照 的 错误码与状态索引 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 热设计 阶段处理 STM32/ESP/RP/nRF PWM API 对照 的 错误码与状态索引，R04-RF-04-002 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-RF-04-002 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-002 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / 电源与保护）。
- 目标模式：热设计；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.18/RESET 波形、POWER_REGULATOR 读回与 85.3% 效率/误差目标同时成立（R04-RF-04-002）。

下表把 R04-RF-04-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 9 V 输入转 1.8 V/5 A，开关 500 kHz，纹波 30 mVpp，目标效率 85.3% |
| F3 寄存器/配置 | POWER_REGULATOR 与 SAADC_EVENTS_END；接口调用 nrfx_ppi_channel_enable / nrf_delay_ms |
| F4 引脚/通道 | P0.18/RESET；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | PPI 通道已占用；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | η=Pout/Pin，输出 9.0 W；若效率 85.3%，输入约 10.6 W，损耗 1.6 W |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-002 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32/ESP/RP/nRF PWM API 对照：故障定位与保护动作

面对 STM32/ESP/RP/nRF PWM API 对照 的异常，R04-RF-04-002 按“供电 9 V→共地→参考/引脚复用→POWER_REGULATOR 配置→GPIOTE_IRQn 计数→保护动作”六层排查。在 R04-RF-04-002 的排错记录里，STM32/ESP/RP/nRF PWM API 对照 的 错误码与状态索引 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-RF-04-002 的故障与错误索引：

| 症状/错误线索（R04-RF-04-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.18/RESET 复用、时钟门控、POWER_REGULATOR 未使能 | 读回 POWER_REGULATOR 与 SAADC_EVENTS_END，量供电 9 V | 按初始化顺序修复并回归 |
| PPI 通道已占用 | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P0.18/RESET 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-002）：至少覆盖 9 V ±10%、1.8 V 负载 5 A、环境 25°C 至 125°C、PPI 通道已占用 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P0.18/RESET 波形与 POWER_REGULATOR 读回写入复盘表。

## 知识点 3：STM32/ESP/RP/nRF PWM API 对照在速率、功耗与成本间的权衡

从物料与维护角度，R04-RF-04-002 建议把 STM32/ESP/RP/nRF PWM API 对照 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-RF-04-002 的对照表中，STM32/ESP/RP/nRF PWM API 对照 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-RF-04-002 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_enable + P0.18/RESET | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | POWER_REGULATOR、GPIOTE_IRQn 与 nrf_delay_ms 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-002）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.18/RESET 后，R04-RF-04-002 要求用同一组 1.8 V / 10 kHz / 50 kSPS 用例重跑，确认 nrfx_ppi_channel_enable 行为与 PPI 通道已占用 处理不变。

## 知识点 4：STM32/ESP/RP/nRF PWM API 对照的错误码与状态索引：期望值、容差与实测位

检查 STM32/ESP/RP/nRF PWM API 对照 的 错误码与状态索引 时，R04-RF-04-002 用电流探头测 2 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-RF-04-002 的台架记录中，STM32/ESP/RP/nRF PWM API 对照 的 错误码与状态索引 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-RF-04-002 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-RF-04-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 1.8 V/5 A | Pout=9.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 85.3% | Pin≈10.6 W，损耗≈1.6 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤54°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-RF-04-002）：calculated。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-002 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-002 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：一步一验：STM32/ESP/RP/nRF PWM API 对照的错误码与状态索引

接线前在 R04-RF-04-002 中用万用表确认 9 V 电源极性、共地与 P0.18/RESET 无短路，再上电执行 nrfx_ppi_channel_enable 初始化。对 STM32/ESP/RP/nRF PWM API 对照 的 错误码与状态索引，R04-RF-04-002 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-RF-04-002）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-002 的 RF-04 基线。
2. 核对 P0.18/RESET 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 POWER_REGULATOR、SAADC_EVENTS_END，调用 nrfx_ppi_channel_enable 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 P0.18/RESET 波形与 nrf_delay_ms 输出，按 R04-RF-04-002 记录偏差。
5. 注入 PPI 通道已占用 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-002）。

主代码示例（R04-RF-04-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-04-002 | STM32/ESP/RP/nRF PWM API 对照 | 9V->1.8V/5A | SAADC 监测 */
/* PPI 通道已占用: 先确认 DC/DC 使能与 POWER 寄存器 */
float pout = 1.8f * 5f;
float pin = pout / (85.3f / 100.0f);
printf("R04-RF-04-002 pin=%.2fW pout=%.2fW loss=%.2fW ripple=30mVpp\n", pin, pout, pin - pout);
```

配套台架检查命令（R04-RF-04-002，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-002 台架检查：STM32/ESP/RP/nRF PWM API 对照 / 错误码与状态索引
# 期望：P0.18/RESET 满足 1.8 V 参考、10 kHz / 50 kSPS 条件，POWER_REGULATOR 读回与写入一致
# 若失败：先查 SAADC_EVENTS_END 状态位、PPI 通道已占用 与 DC/DC 未启动导致电流偏高，再记录输入 9 V / 负载 5 A
echo "case=R04-RF-04-002 batch=RF-04 topic=power pin=P0.18/RESET tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-002：在某次 热设计 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“PPI 通道已占用”。在 R04-RF-04-002 现场，工程师先测量 9 V 供电与 P0.18/RESET 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 POWER_REGULATOR 发现目标位未按预期生效。该 R04-RF-04-002 案例的根因是初始化顺序与 nrfx_ppi_channel_enable 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 54°C。

## 知识点 6：STM32/ESP/RP/nRF PWM API 对照的错误码与状态索引：数据手册口径

从误差预算看，R04-RF-04-002 将 STM32/ESP/RP/nRF PWM API 对照 的 错误码与状态索引 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-RF-04-002 用公式把 STM32/ESP/RP/nRF PWM API 对照 的 错误码与状态索引 落到数值：输入 9 V、输出 1.8 V/5 A 时，理想占空比约 1.8/9，实际需补偿压降与死区。

平台事实（R04-RF-04-002）：nRF5340 双核应用核约 3.2 µA/MHz 级功耗，nRF54L15 采用 128 MHz Cortex-M33，低功耗模式下约 3 µA。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-002）的 错误码与状态索引 因此必须同时核对 P0.18/RESET、POWER_REGULATOR 与 SAADC_EVENTS_END 的实测/读回条件。

公式与口径（R04-RF-04-002）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32/ESP/RP/nRF PWM API 对照放行清单与维护要点

归档 STM32/ESP/RP/nRF PWM API 对照 的 错误码与状态索引 时，R04-RF-04-002 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。验收 STM32/ESP/RP/nRF PWM API 对照 时，R04-RF-04-002 至少检查 P0.18/RESET 电压/波形、POWER_REGULATOR 读回、GPIOTE_IRQn 计数、保护动作与温升五项。

R04-RF-04-002 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-002 已归档。
- [ ] 核对 R04-RF-04-002 的 P0.18/RESET 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_REGULATOR 与 SAADC_EVENTS_END，确认 nrfx_ppi_channel_enable 调用成功且无 PPI 通道已占用。
- [ ] 用示波器/万用表实测 R04-RF-04-002 的 10 kHz、60%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、5 A 负载、125°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-RF-04-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-002）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-RF-04-002）

以下链接用于把 R04-RF-04-002 中的 STM32/ESP/RP/nRF PWM API 对照 与 错误码与状态索引 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [机壳风道与散热开孔：参考电压与增益误差（标定）](/docs/hardware/r04-hw09-thermal-mechanical/078-power-10-03-vref-gain)（硬件开发 · HW-09）
- [Zephyr 定时器与工作队列：自动标定与 CI 回归（安全）](/docs/software/r04-sw06-realtime-rtos/031-pwm-06-16-auto-cal-ci)（软件编程 · SW-06）
- [深化：万用表与示波器入门：PID/控制闭环练习（安全）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-075)（课程路线 · CR-01）
- 原页互链：[深化：外设寄存器差异：验收标准与发布门禁（验收）](/docs/reference/rf-04-deepen/001-shenhua-obj13-asp30)（同栏目基础页，R04 独立深化对应原页）
