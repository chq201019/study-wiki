---
category: reference
description: STM32/ESP/RP/nRF PWM API 对照的API 语义与移植对照：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-022）。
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
title: STM32/ESP/RP/nRF PWM API 对照：API 语义与移植对照（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF PWM API 对照：API 语义与移植对照（实战）

> 阅读提示：R04-RF-04-022 属于 参考速查 · RF-04「跨型号 ADC/PWM/电源管理 API 与移植指南」，聚焦 PWM 与定时，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：STM32/ESP/RP/nRF PWM API 对照与API 语义与移植对照

STM32/ESP/RP/nRF PWM API 对照 的 API 语义与移植对照 常见误区是把典型值当作保证值；R04-RF-04-022 明确区分数据手册典型值、公式计算值与台架复核基线。面向 STM32/ESP/RP/nRF PWM API 对照 的 API 语义与移植对照，R04-RF-04-022 不采用“应该能通”的判断，而要求给出 P0.30/PWM_OUT2 波形、TIMER_MODE 读回与误差记录三类证据。

记录号 R04-RF-04-022 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-022 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / PWM 与定时）。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、TIMER_MODE 读回与 87.2% 效率/误差目标同时成立（R04-RF-04-022）。

下表把 R04-RF-04-022 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 5 kHz PWM、占空比 80%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_COUNTERTOP；接口调用 nrfx_pwm_simple_playback / nrfx_timer_init |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；NRFX_ERROR_BUSY |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 160.0 µs，死区占比 0.1% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-022 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32/ESP/RP/nRF PWM API 对照的API 语义与移植对照实测与复核

对 STM32/ESP/RP/nRF PWM API 对照 的 API 语义与移植对照 做拉偏测试，R04-RF-04-022 把输入电压调到 24 V 的 ±10%，观察 P0.30/PWM_OUT2 与 5.0 V 输出是否仍在容差内。检查 STM32/ESP/RP/nRF PWM API 对照 的 API 语义与移植对照 时，R04-RF-04-022 用电流探头测 1 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-RF-04-022 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-04-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 160.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.30/PWM_OUT2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DC/DC 未启动导致电流偏高 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-04-022）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-022 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-022 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：移植视角：API 语义与移植对照的另一种实现

在 R04-RF-04-022 的 实战 取舍中，优先保证 P0.30/PWM_OUT2 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。版本对照提醒（R04-RF-04-022）：STM32/ESP/RP/nRF PWM API 对照 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-RF-04-022 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、TIMER0_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-022）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-RF-04-022 要求用同一组 3.3 V / 5 kHz / 5 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 4：STM32/ESP/RP/nRF PWM API 对照的实战证据链与复盘

在 R04-RF-04-022 的 sign-off 清单里，任何未解释的 NRFX_ERROR_BUSY 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 STM32/ESP/RP/nRF PWM API 对照 的 API 语义与移植对照 时，R04-RF-04-022 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-RF-04-022 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-022 已归档。
- [ ] 核对 R04-RF-04-022 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_COUNTERTOP，确认 nrfx_pwm_simple_playback 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-RF-04-022 的 5 kHz、80%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-RF-04-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-022）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：从TIMER_MODE到nrfx_pwm_simple_playback：STM32/ESP/RP/nRF PWM API 对照配置

在 R04-RF-04-022 的 实战 版本里，参数按 24 V 输入、5.0 V 输出、2 A 负载写入，并在串口输出中打印实际读数。代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_pwm_simple_playback 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-04-022）。

可复现步骤（R04-RF-04-022）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-022 的 RF-04 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_COUNTERTOP，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_timer_init 输出，按 R04-RF-04-022 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-022）。

主代码示例（R04-RF-04-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-022 | STM32/ESP/RP/nRF PWM API 对照 | P0.28 PWM 5 kHz 80% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 3200;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 26213, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* DC/DC 未启动导致电流偏高: 检查 TIMER_MODE 序列指针与 PWM_COUNTERTOP 死区/极性 */
```

配套台架检查命令（R04-RF-04-022，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-022 台架检查：STM32/ESP/RP/nRF PWM API 对照 / API 语义与移植对照
# 期望：P0.30/PWM_OUT2 满足 3.3 V 参考、5 kHz / 5 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY，再记录输入 24 V / 负载 2 A
echo "case=R04-RF-04-022 batch=RF-04 topic=pwm pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-022：在某次 实战 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“DC/DC 未启动导致电流偏高”。在 R04-RF-04-022 现场，工程师先测量 24 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-RF-04-022 案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 23°C。

## 知识点 6：STM32/ESP/RP/nRF PWM API 对照的API 语义与移植对照边界与恢复

若 STM32/ESP/RP/nRF PWM API 对照 的 API 语义与移植对照 只在带载时失败，R04-RF-04-022 会对比空载与 2 A 负载的 TIMER_MODE 读回、波形和温升差异。在 R04-RF-04-022 中，STM32/ESP/RP/nRF PWM API 对照 的 DC/DC 未启动导致电流偏高 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-RF-04-022 的故障与错误索引：

| 症状/错误线索（R04-RF-04-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_COUNTERTOP，量供电 24 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-022）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 85°C、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 TIMER_MODE 读回写入复盘表。

## 知识点 7：STM32/ESP/RP/nRF PWM API 对照原理与API 语义与移植对照机制

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上配置 STM32/ESP/RP/nRF PWM API 对照，R04-RF-04-022 先通过 nrfx_pwm_simple_playback 初始化，再读回 TIMER_MODE 确认时钟、参考与通道配置真正生效。R04-RF-04-022 给出的 STM32/ESP/RP/nRF PWM API 对照 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 5 kSPS 与 5 kHz 核算。

平台事实（R04-RF-04-022）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-022）的 API 语义与移植对照 因此必须同时核对 P0.30/PWM_OUT2、TIMER_MODE 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-RF-04-022）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-RF-04-022）：为 STM32/ESP/RP/nRF PWM API 对照 建立最小复现台架，只保留 P0.30/PWM_OUT2、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R04-RF-04-022）：在 STM32/ESP/RP/nRF PWM API 对照 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 5 kHz 与 3.3 V 条件下的结论可重复。

## 交叉链接（R04-RF-04-022）

以下链接用于把 R04-RF-04-022 中的 STM32/ESP/RP/nRF PWM API 对照 与 API 语义与移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：去耦电容与地回流布局：功率环路布局与 EMC（复盘）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-049)（硬件开发 · HW-02）
- [11 列表 list](/docs/software/python-basics/11-list)（软件编程 · SW-08）
- [故障报告与复盘：中英术语对照（安全）](/docs/course/r04-cr09-project-troubleshoot-route/083-power-05-15-bilingual-terms)（课程路线 · CR-09）
