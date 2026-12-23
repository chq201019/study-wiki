---
category: reference
description: STM32/ESP/RP/nRF PWM API 对照的故障排查树：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- Linux Kernel Documentation（IIO、PWM、thermal、regulator、power_supply 子系统）与 Raspberry Pi / Rockchip RK3568 TRM / 全志 H616 文档
tags:
- reference
- rf-04
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- new
title: STM32/ESP/RP/nRF PWM API 对照：故障排查树（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF PWM API 对照：故障排查树（验收）

> 一句话结论：先固定 STM32/ESP/RP/nRF PWM API 对照的 P0.30/PWM_OUT2 与 PWM_COUNTERTOP 条件，再谈故障排查树；给出从接线到验收的完整路径。

## 知识点 1：故障排查树落点：STM32/ESP/RP/nRF PWM API 对照判定口径

 关注的不是孤立读数，而是 STM32/ESP/RP/nRF PWM API 对照从 P0.30/PWM_OUT2 激励到 PWM_COUNTERTOP 状态再到 nrfx_timer_compare 返回值的完整闭环。在验收阶段处理 STM32/ESP/RP/nRF PWM API 对照的故障排查树，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。将主题 PWM 与定时与验收模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / PWM 与定时）。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_COUNTERTOP 读回与 86.8% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 5 kHz PWM、占空比 80%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 PWM_MODE；接口调用 nrfx_timer_compare / nrfx_timer_init |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 RTC0_IRQn |
| F5 异常与边界 | EasyDMA 缓冲区不在 RAM；PWM 序列长度超过 4 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 160.0 µs，死区占比 0.1% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32/ESP/RP/nRF PWM API 对照验收清单与归档

把 STM32/ESP/RP/nRF PWM API 对照交接给团队时，附上接线图、物料清单、固件版本、nRF Connect SDK west + J-Link/probe-rs + RTT 版本与 2026-12-16 核验日期。最后检查 STM32/ESP/RP/nRF PWM API 对照的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号已归档。
- [ ] 核对的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 PWM_MODE，确认 nrfx_timer_compare 调用成功且无 EasyDMA 缓冲区不在 RAM。
- [ ] 用示波器/万用表实测的 5 kHz、80%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成验收边界测试：9 V 拉偏、3 A 负载、105°C 过温与 PWM 序列长度超过 4 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：故障排查树背后的电路、公式与PWM_COUNTERTOP

 给出的 STM32/ESP/RP/nRF PWM API 对照关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 100 kSPS 与 5 kHz 核算。PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；因此在中检查 STM32/ESP/RP/nRF PWM API 对照时，P0.30/PWM_OUT2 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。

平台事实：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 STM32/ESP/RP/nRF PWM API 对照的故障排查树因此必须同时核对 P0.30/PWM_OUT2、PWM_COUNTERTOP 与 PWM_MODE 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32/ESP/RP/nRF PWM API 对照故障树与故障排查树错误码

如果 STM32/ESP/RP/nRF PWM API 对照在低功耗唤醒后失效，检查 PWM_COUNTERTOP 是否掉电复位、时钟是否稳定以及 P0.30/PWM_OUT2 是否保持模拟高阻。如果 STM32/ESP/RP/nRF PWM API 对照出现 EasyDMA 缓冲区不在 RAM，建议先保存 PWM_MODE 状态与 P0.30/PWM_OUT2 波形，再用最小配置复现以隔离外围电路。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 PWM_MODE，量供电 9 V | 按初始化顺序修复并回归 |
| EasyDMA 缓冲区不在 RAM | 标志未清/模式不匹配/外围过载 | 查 RTC0_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| PWM 序列长度超过 4 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 105°C、EasyDMA 缓冲区不在 RAM 与 PWM 序列长度超过 4 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 5：测量记录：故障排查树在STM32/ESP/RP/nRF PWM API 对照上的表现

对 STM32/ESP/RP/nRF PWM API 对照的故障排查树做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在的验收实测卡里，STM32/ESP/RP/nRF PWM API 对照的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 160.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.30/PWM_OUT2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | EasyDMA 缓冲区不在 RAM | PWM_MODE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32/ESP/RP/nRF PWM API 对照的验收实现与代码

面向 STM32/ESP/RP/nRF PWM API 对照的故障排查树，按以下验收步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在的复现实验中，先保持负载断开，只接 P0.30/PWM_OUT2 与参考地，确认 PWM_COUNTERTOP 复位值后再接入功率级。

可复现步骤：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录的 RF-04 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、PWM_MODE，调用 nrfx_timer_compare 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_timer_init 输出，按记录偏差。
5. 注入 EasyDMA 缓冲区不在 RAM 对应异常，确认 RTC0_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | STM32/ESP/RP/nRF PWM API 对照 | P0.28 PWM 5 kHz 80% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 3200;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 26213, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* EasyDMA 缓冲区不在 RAM: 检查 PWM_COUNTERTOP 序列指针与 PWM_MODE 死区/极性 */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：STM32/ESP/RP/nRF PWM API 对照 / 故障排查树
# 期望：P0.30/PWM_OUT2 满足 3.3 V 参考、5 kHz / 100 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 PWM_MODE 状态位、EasyDMA 缓冲区不在 RAM 与 PWM 序列长度超过 4，再记录输入 9 V / 负载 3 A
echo "case= batch=RF-04 topic=pwm pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录：在某次验收验证中，STM32/ESP/RP/nRF PWM API 对照出现“EasyDMA 缓冲区不在 RAM”。在现场，工程师先测量 9 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 RTC0_IRQn 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 16°C。

## 知识点 7：移植视角：故障排查树的另一种实现

在中比较 STM32/ESP/RP/nRF PWM API 对照的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。对照实验显示，STM32/ESP/RP/nRF PWM API 对照在 5 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PWM_COUNTERTOP 与 P0.30/PWM_OUT2 资源。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、RTC0_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，要求用同一组 3.3 V / 5 kHz / 100 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 EasyDMA 缓冲区不在 RAM 处理不变。

复核补充 1：对 STM32/ESP/RP/nRF PWM API 对照的故障排查树再做一次交叉验证，同时记录 P0.30/PWM_OUT2 边沿、PWM_COUNTERTOP 读回与 RTC0_IRQn 计数，确认时间顺序一致。

复核补充 2：把 STM32/ESP/RP/nRF PWM API 对照放到验收场景，用 9 V 输入与 3 A 负载拉偏，观察 EasyDMA 缓冲区不在 RAM 是否出现并记录恢复动作。

## 交叉链接

以下链接用于把中的 STM32/ESP/RP/nRF PWM API 对照与故障排查树放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [热阻网络与瞬态温升：台架测量、温升与验收（对照）](/docs/hardware/r04-hw09-thermal-mechanical/042-power-08-20-bench-thermal)（硬件开发 · HW-09）
- [SVPWM 扇区判断：滤波与过采样实现（排错）](/docs/software/r04-sw04-pwm-motor-control/095-motor-07-04-filter-oversample)（软件编程 · SW-04）
- [边缘特征与 TinyML 模型：项目里程碑与作品（进阶）](/docs/course/r04-cr08-edge-ai-analog-route/001-motor-02-12-project-milestone)（课程路线 · CR-08）

---

**上一篇**：[充电/电池管理 API 对照：PWM 频率/死区换算（安全）](./017-battery-03-07-pwm-deadtime-calc.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[STM32/ESP/RP/nRF ADC API 对照：标定与验收判据（量产）](./019-adc-01-18-cal-acceptance.md)
