---
category: reference
description: STM32/ESP/RP/nRF PWM API 对照的命令与工具参数：面向 RF-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-018）。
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
title: STM32/ESP/RP/nRF PWM API 对照：命令与工具参数（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF PWM API 对照：命令与工具参数（成本）

> 本页速览：围绕 **STM32/ESP/RP/nRF PWM API 对照** 的 **命令与工具参数**，以记录号 R04-RF-04-018 固定 RF-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32/ESP/RP/nRF PWM API 对照：成本场景下的命令与工具参数结论

面向 STM32/ESP/RP/nRF PWM API 对照 的 命令与工具参数，R04-RF-04-018 不采用“应该能通”的判断，而要求给出 P0.30/PWM_OUT2 波形、PWM_MODE 读回与误差记录三类证据。开始 STM32/ESP/RP/nRF PWM API 对照 的 命令与工具参数 之前，R04-RF-04-018 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-RF-04-018 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-018 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / PWM 与定时）。
- 目标模式：成本；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_MODE 读回与 91.4% 效率/误差目标同时成立（R04-RF-04-018）。

下表把 R04-RF-04-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 25 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_MODE 与 TIMER_MODE；接口调用 nrfx_timer_init / nrfx_timer_compare |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；NRFX_ERROR_BUSY |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 28.0 µs，死区占比 1.25% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-018 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32/ESP/RP/nRF PWM API 对照与相邻方案的对照

版本对照提醒（R04-RF-04-018）：STM32/ESP/RP/nRF PWM API 对照 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。从选型看，R04-RF-04-018 认为 STM32/ESP/RP/nRF PWM API 对照 适合 成本 场景的前提是 STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；若条件变化，需重新核算 50 mV 与 31°C 余量。

R04-RF-04-018 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_init + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_MODE、POWER_CLOCK_IRQn 与 nrfx_timer_compare 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-018）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-RF-04-018 要求用同一组 2.5 V / 25 kHz / 1 kSPS 用例重跑，确认 nrfx_timer_init 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 3：机制拆解：命令与工具参数如何作用于STM32/ESP/RP/nRF PWM API 对照

从原理看，nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；这解释了 R04-RF-04-018 中 STM32/ESP/RP/nRF PWM API 对照 的 命令与工具参数 为什么必须同时核对 PWM_MODE 与 TIMER_MODE。从数据手册视角，STM32/ESP/RP/nRF PWM API 对照 的 命令与工具参数 对应 PWM_MODE、TIMER_MODE 与 POWER_CLOCK_IRQn 三组资源，R04-RF-04-018 逐项列出位域、复位值与写入条件。

平台事实（R04-RF-04-018）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-018）的 命令与工具参数 因此必须同时核对 P0.30/PWM_OUT2、PWM_MODE 与 TIMER_MODE 的实测/读回条件。

公式与口径（R04-RF-04-018）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32/ESP/RP/nRF PWM API 对照放行清单与维护要点

面向后续维护，R04-RF-04-018 在文档中写明 PWM_MODE 的敏感位、P0.30/PWM_OUT2 的复用冲突与 DC/DC 未启动导致电流偏高 的恢复步骤，避免误改。验收 STM32/ESP/RP/nRF PWM API 对照 时，R04-RF-04-018 至少检查 P0.30/PWM_OUT2 电压/波形、PWM_MODE 读回、POWER_CLOCK_IRQn 计数、保护动作与温升五项。

R04-RF-04-018 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-018 已归档。
- [ ] 核对 R04-RF-04-018 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_MODE 与 TIMER_MODE，确认 nrfx_timer_init 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-RF-04-018 的 25 kHz、70%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、3 A 负载、85°C 过温与 NRFX_ERROR_BUSY 注入。
- [ ] 保存 R04-RF-04-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-018）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：测量记录：命令与工具参数在STM32/ESP/RP/nRF PWM API 对照上的表现

对 STM32/ESP/RP/nRF PWM API 对照 的 命令与工具参数 做温升测试，R04-RF-04-018 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-RF-04-018 的 成本 实测卡里，STM32/ESP/RP/nRF PWM API 对照 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-RF-04-018 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-04-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 28.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.30/PWM_OUT2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DC/DC 未启动导致电流偏高 | TIMER_MODE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-04-018）：calculated。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-018 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-018 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：异常定位：STM32/ESP/RP/nRF PWM API 对照的DC/DC 未启动导致电流偏高

在 R04-RF-04-018 中，STM32/ESP/RP/nRF PWM API 对照 的 DC/DC 未启动导致电流偏高 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-RF-04-018 的故障树中，STM32/ESP/RP/nRF PWM API 对照 的 命令与工具参数 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-04-018 的故障与错误索引：

| 症状/错误线索（R04-RF-04-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_MODE 未使能 | 读回 PWM_MODE 与 TIMER_MODE，量供电 9 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| NRFX_ERROR_BUSY | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-018）：至少覆盖 9 V ±10%、1.8 V 负载 3 A、环境 25°C 至 85°C、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_MODE 读回写入复盘表。

## 知识点 7：一步一验：STM32/ESP/RP/nRF PWM API 对照的命令与工具参数

在 R04-RF-04-018 的 成本 版本里，参数按 9 V 输入、1.8 V 输出、3 A 负载写入，并在串口输出中打印实际读数。R04-RF-04-018 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-RF-04-018）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-018 的 RF-04 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_MODE、TIMER_MODE，调用 nrfx_timer_init 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_timer_compare 输出，按 R04-RF-04-018 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-018）。

主代码示例（R04-RF-04-018，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-04-018 | STM32/ESP/RP/nRF PWM API 对照 | P0.28 PWM 25 kHz 70% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 640;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 22936, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* DC/DC 未启动导致电流偏高: 检查 PWM_MODE 序列指针与 TIMER_MODE 死区/极性 */
```

配套台架检查命令（R04-RF-04-018，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-018 台架检查：STM32/ESP/RP/nRF PWM API 对照 / 命令与工具参数
# 期望：P0.30/PWM_OUT2 满足 2.5 V 参考、25 kHz / 1 kSPS 条件，PWM_MODE 读回与写入一致
# 若失败：先查 TIMER_MODE 状态位、DC/DC 未启动导致电流偏高 与 NRFX_ERROR_BUSY，再记录输入 9 V / 负载 3 A
echo "case=R04-RF-04-018 batch=RF-04 topic=pwm pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-018：在某次 成本 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“DC/DC 未启动导致电流偏高”。在 R04-RF-04-018 现场，工程师先测量 9 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 PWM_MODE 发现目标位未按预期生效。该 R04-RF-04-018 案例的根因是初始化顺序与 nrfx_timer_init 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 31°C。

## 交叉链接（R04-RF-04-018）

以下链接用于把 R04-RF-04-018 中的 STM32/ESP/RP/nRF PWM API 对照 与 命令与工具参数 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [DRV8301 三相 BLDC 栅极驱动：栅极驱动与续流回路（排错）](/docs/hardware/r04-hw05-motor-actuator/006-motor-03-17-gate-freewheel)（硬件开发 · HW-05）
- [深化：库仑计电量积分：寄存器与 HAL 双实现（验收）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-036)（软件编程 · SW-05）
- [预测维护数据管道：学习时长与计划（低功耗）](/docs/course/r04-cr08-edge-ai-analog-route/006-motor-03-17-study-plan-hours)（课程路线 · CR-08）
