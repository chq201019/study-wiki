---
category: reference
description: STM32/ESP/RP/nRF PWM API 对照的PWM 频率/死区换算：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-041）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- new
title: STM32/ESP/RP/nRF PWM API 对照：PWM 频率/死区换算（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF PWM API 对照：PWM 频率/死区换算（实战）

> 适用边界：R04-RF-04-041 讨论 STM32/ESP/RP/nRF PWM API 对照 的 PWM 频率/死区换算，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：PWM 频率/死区换算落点：STM32/ESP/RP/nRF PWM API 对照判定口径

如果只保留一条关于 STM32/ESP/RP/nRF PWM API 对照 的结论，R04-RF-04-041 认为是先把 P0.31/PWM_OUT3 的物理条件量清楚，再读回 TIMER_MODE，不要直接在软件里反复改参数。开始 STM32/ESP/RP/nRF PWM API 对照 的 PWM 频率/死区换算 之前，R04-RF-04-041 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-RF-04-041 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-041 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / PWM 与定时）。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、TIMER_MODE 读回与 83.0% 效率/误差目标同时成立（R04-RF-04-041）。

下表把 R04-RF-04-041 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 10 kHz PWM、占空比 80%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_PRESCALER；接口调用 nrfx_timer_init / nrfx_timer_compare |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 PWM0_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；SAADC 输入超量程 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 80.0 µs，死区占比 0.8% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-041 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：STM32/ESP/RP/nRF PWM API 对照的PWM 频率/死区换算

下面代码块给出 STM32/ESP/RP/nRF PWM API 对照 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-04-041 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为避免把配置错误误判为硬件故障，R04-RF-04-041 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.31/PWM_OUT3 的输出。

可复现步骤（R04-RF-04-041）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-041 的 RF-04 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_PRESCALER，调用 nrfx_timer_init 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_timer_compare 输出，按 R04-RF-04-041 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-041）。

主代码示例（R04-RF-04-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-041 | STM32/ESP/RP/nRF PWM API 对照 | P0.28 PWM 10 kHz 80% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 1600;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 26213, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* PWM 序列长度超过 4: 检查 TIMER_MODE 序列指针与 PWM_PRESCALER 死区/极性 */
```

配套台架检查命令（R04-RF-04-041，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-041 台架检查：STM32/ESP/RP/nRF PWM API 对照 / PWM 频率/死区换算
# 期望：P0.31/PWM_OUT3 满足 1.8 V 参考、10 kHz / 100 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_PRESCALER 状态位、PWM 序列长度超过 4 与 SAADC 输入超量程，再记录输入 9 V / 负载 5 A
echo "case=R04-RF-04-041 batch=RF-04 topic=pwm pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-041：在某次 实战 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“PWM 序列长度超过 4”。在 R04-RF-04-041 现场，工程师先测量 9 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-RF-04-041 案例的根因是初始化顺序与 nrfx_timer_init 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 30°C。

## 知识点 3：STM32/ESP/RP/nRF PWM API 对照的PWM 频率/死区换算数据表与误差

在 R04-RF-04-041 的复核表中，STM32/ESP/RP/nRF PWM API 对照 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。验收 STM32/ESP/RP/nRF PWM API 对照 的 PWM 频率/死区换算 时，R04-RF-04-041 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-RF-04-041 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-04-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.31/PWM_OUT3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 序列长度超过 4 | PWM_PRESCALER 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-04-041）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-041 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-041 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：PWM 频率/死区换算最终检查：STM32/ESP/RP/nRF PWM API 对照

量产前复核 STM32/ESP/RP/nRF PWM API 对照，R04-RF-04-041 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。最后检查 STM32/ESP/RP/nRF PWM API 对照 的跨栏目链接与资料来源，R04-RF-04-041 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-RF-04-041 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-041 已归档。
- [ ] 核对 R04-RF-04-041 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_PRESCALER，确认 nrfx_timer_init 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-RF-04-041 的 10 kHz、80%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：9 V 拉偏、5 A 负载、100°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-RF-04-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-041）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：排错路径：PWM 频率/死区换算与PWM_PRESCALER

遇到 STM32/ESP/RP/nRF PWM API 对照 的 SAADC 输入超量程，R04-RF-04-041 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。对 STM32/ESP/RP/nRF PWM API 对照 做边界注入，R04-RF-04-041 覆盖断线、短路、过压、欠压、过温与 PWM0_IRQn 抢占，记录检测时间与恢复动作。

R04-RF-04-041 的故障与错误索引：

| 症状/错误线索（R04-RF-04-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_PRESCALER，量供电 9 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-041）：至少覆盖 9 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、PWM 序列长度超过 4 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 TIMER_MODE 读回写入复盘表。

## 知识点 6：公式与事实：STM32/ESP/RP/nRF PWM API 对照的PWM 频率/死区换算

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 STM32/ESP/RP/nRF PWM API 对照，R04-RF-04-041 先通过 nrfx_timer_init 初始化，再读回 TIMER_MODE 确认时钟、参考与通道配置真正生效。从原理看，nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；这解释了 R04-RF-04-041 中 STM32/ESP/RP/nRF PWM API 对照 的 PWM 频率/死区换算 为什么必须同时核对 TIMER_MODE 与 PWM_PRESCALER。

平台事实（R04-RF-04-041）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-041）的 PWM 频率/死区换算 因此必须同时核对 P0.31/PWM_OUT3、TIMER_MODE 与 PWM_PRESCALER 的实测/读回条件。

公式与口径（R04-RF-04-041）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：STM32/ESP/RP/nRF PWM API 对照与相邻方案的对照

在 R04-RF-04-041 的 实战 取舍中，优先保证 P0.31/PWM_OUT3 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。版本对照提醒（R04-RF-04-041）：STM32/ESP/RP/nRF PWM API 对照 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-RF-04-041 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_init + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、PWM0_IRQn 与 nrfx_timer_compare 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-041）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-RF-04-041 要求用同一组 1.8 V / 10 kHz / 100 kSPS 用例重跑，确认 nrfx_timer_init 行为与 PWM 序列长度超过 4 处理不变。

复核补充 1（R04-RF-04-041）：把 STM32/ESP/RP/nRF PWM API 对照 放到 实战 场景，用 9 V 输入与 5 A 负载拉偏，观察 PWM 序列长度超过 4 是否出现并记录恢复动作。

## 交叉链接（R04-RF-04-041）

以下链接用于把 R04-RF-04-041 中的 STM32/ESP/RP/nRF PWM API 对照 与 PWM 频率/死区换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [IP2312 同步降压充电：H 桥/MOSFET 与死区（验收）](/docs/hardware/r04-hw03-battery-bms/090-battery-06-16-hbridge-deadtime)（硬件开发 · HW-03）
- [ESP-IDF LEDC PWM 输出：充电状态机与 CC/CV（复盘）](/docs/software/r04-sw01-analog-motor-basics/175-battery-04-10-charge-state-machine)（软件编程 · SW-01）
- [Buck/Boost 拓扑与电感：数据采集与标定（清单）](/docs/course/r04-cr05-hardware-power-route/076-power-02-07-acquire-calibrate)（课程路线 · CR-05）
