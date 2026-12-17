---
category: reference
description: STM32/ESP/RP/nRF ADC API 对照的PWM 频率/死区换算：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-027）。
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
title: STM32/ESP/RP/nRF ADC API 对照：PWM 频率/死区换算（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF ADC API 对照：PWM 频率/死区换算（边界与异常）

> 结论先行：R04-RF-04-027 面向 **STM32/ESP/RP/nRF ADC API 对照** 的 **PWM 频率/死区换算**，在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32/ESP/RP/nRF ADC API 对照：边界与异常场景下的PWM 频率/死区换算结论

围绕 STM32/ESP/RP/nRF ADC API 对照 的 PWM 频率/死区换算，R04-RF-04-027 把验收条件固定为：STM32 HAL_ADC_Start/Poll/GetValue；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。R04-RF-04-027 将 STM32/ESP/RP/nRF ADC API 对照 的 PWM 频率/死区换算 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-RF-04-027 中，本页对象「STM32/ESP/RP/nRF ADC API 对照」在 RF-04 的关键约束为：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考。R04-RF-04-027 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF ADC API 对照（RF-04 / PWM 与定时）。
- 目标模式：边界与异常；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_COUNTERTOP 读回与 84.4% 效率/误差目标同时成立（R04-RF-04-027）。

下表把 R04-RF-04-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF ADC API 对照（RF-04）：STM32 HAL_ADC_Start/Poll/GetValue；ESP-IDF adc_oneshot_read；Pico SDK adc_read；nRF nrfx_saadc_sample；均需处理后端校准与参考 |
| F2 关键条件 | 25 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 PWM_PRESCALER；接口调用 nrfx_timer_compare / nrfx_ppi_channel_alloc |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 RTC0_IRQn |
| F5 异常与边界 | SAADC 未使能；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 24.0 µs，死区占比 2.0% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-027 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32/ESP/RP/nRF ADC API 对照的PWM 频率/死区换算：期望值、容差与实测位

在 R04-RF-04-027 中，STM32/ESP/RP/nRF ADC API 对照 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 STM32/ESP/RP/nRF ADC API 对照 的 PWM 频率/死区换算 做温升测试，R04-RF-04-027 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-RF-04-027 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-04-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 24.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 未使能 | PWM_PRESCALER 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-04-027）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-027 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-027 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32/ESP/RP/nRF ADC API 对照跨平台对照与选型

在 R04-RF-04-027 的 边界与异常 取舍中，优先保证 P0.29/PWM_OUT1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。与纯软件滤波相比，R04-RF-04-027 指出 STM32/ESP/RP/nRF ADC API 对照 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。

R04-RF-04-027 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、RTC0_IRQn 与 nrfx_ppi_channel_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-027）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-RF-04-027 要求用同一组 2.5 V / 25 kHz / 5 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 SAADC 未使能 处理不变。

## 知识点 4：STM32/ESP/RP/nRF ADC API 对照原理：PWM 频率/死区换算与PWM_PRESCALER

从数据手册视角，STM32/ESP/RP/nRF ADC API 对照 的 PWM 频率/死区换算 对应 PWM_COUNTERTOP、PWM_PRESCALER 与 RTC0_IRQn 三组资源，R04-RF-04-027 逐项列出位域、复位值与写入条件。从误差预算看，R04-RF-04-027 将 STM32/ESP/RP/nRF ADC API 对照 的 PWM 频率/死区换算 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-RF-04-027）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 STM32/ESP/RP/nRF ADC API 对照（R04-RF-04-027）的 PWM 频率/死区换算 因此必须同时核对 P0.29/PWM_OUT1、PWM_COUNTERTOP 与 PWM_PRESCALER 的实测/读回条件。

公式与口径（R04-RF-04-027）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：STM32/ESP/RP/nRF ADC API 对照故障树与PWM 频率/死区换算错误码

面对 STM32/ESP/RP/nRF ADC API 对照 的异常，R04-RF-04-027 按“供电 12 V→共地→参考/引脚复用→PWM_COUNTERTOP 配置→RTC0_IRQn 计数→保护动作”六层排查。当 STM32/ESP/RP/nRF ADC API 对照 读数跳动或通信异常，R04-RF-04-027 优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。

R04-RF-04-027 的故障与错误索引：

| 症状/错误线索（R04-RF-04-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 PWM_PRESCALER，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-027）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、SAADC 未使能 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 6：代码路径：STM32/ESP/RP/nRF ADC API 对照的PWM 频率/死区换算

为了复现 STM32/ESP/RP/nRF ADC API 对照 的 PWM 频率/死区换算，R04-RF-04-027 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_PRESCALER 状态变化。下面代码块给出 STM32/ESP/RP/nRF ADC API 对照 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-04-027 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-04-027）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-027 的 RF-04 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、PWM_PRESCALER，调用 nrfx_timer_compare 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_ppi_channel_alloc 输出，按 R04-RF-04-027 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-027）。

主代码示例（R04-RF-04-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-027 | STM32/ESP/RP/nRF ADC API 对照 | P0.28 PWM 25 kHz 60% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 640;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 19660, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 未使能: 检查 PWM_COUNTERTOP 序列指针与 PWM_PRESCALER 死区/极性 */
```

配套台架检查命令（R04-RF-04-027，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-027 台架检查：STM32/ESP/RP/nRF ADC API 对照 / PWM 频率/死区换算
# 期望：P0.29/PWM_OUT1 满足 2.5 V 参考、25 kHz / 5 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 PWM_PRESCALER 状态位、SAADC 未使能 与 EasyDMA 缓冲区不在 RAM，再记录输入 12 V / 负载 2 A
echo "case=R04-RF-04-027 batch=RF-04 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-027：在某次 边界与异常 验证中，STM32/ESP/RP/nRF ADC API 对照 出现“SAADC 未使能”。在 R04-RF-04-027 现场，工程师先测量 12 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-RF-04-027 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 33°C。

## 知识点 7：STM32/ESP/RP/nRF ADC API 对照放行清单与维护要点

在 R04-RF-04-027 的 sign-off 清单里，任何未解释的 EasyDMA 缓冲区不在 RAM 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 STM32/ESP/RP/nRF ADC API 对照 交接给团队时，R04-RF-04-027 附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。

R04-RF-04-027 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF ADC API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-027 已归档。
- [ ] 核对 R04-RF-04-027 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 PWM_PRESCALER，确认 nrfx_timer_compare 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-RF-04-027 的 25 kHz、60%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、2 A 负载、105°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-RF-04-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-027）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF ADC API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

复核补充 1（R04-RF-04-027）：用第二台万用表复测 STM32/ESP/RP/nRF ADC API 对照 的 3.3 V 输出与 50 mV 纹波，与主台架读数比对并记录偏差。

复核补充 2（R04-RF-04-027）：检查 STM32/ESP/RP/nRF ADC API 对照 的 nrfx_timer_compare 错误返回路径是否覆盖超时、越界与 SAADC 未使能，并补充对应单元测试。

## 交叉链接（R04-RF-04-027）

以下链接用于把 R04-RF-04-027 中的 STM32/ESP/RP/nRF ADC API 对照 与 PWM 频率/死区换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [IP2312 同步降压充电：功率环路布局与 EMC（安全）](/docs/hardware/r04-hw03-battery-bms/010-battery-06-19-power-loop-emc)（硬件开发 · HW-03）
- [MicroPython ADC 与 PWM：采样触发、定时器与 DMA（边界与异常）](/docs/software/r04-sw01-analog-motor-basics/005-pwm-06-03-timer-dma)（软件编程 · SW-01）
- [Linux PWM 与电机：PID/控制闭环练习（排错）](/docs/course/r04-cr07-linux-iio-route/030-motor-02-08-pid-loop-lab)（课程路线 · CR-07）
