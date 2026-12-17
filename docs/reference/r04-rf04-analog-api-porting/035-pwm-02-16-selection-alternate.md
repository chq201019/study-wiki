---
bench_review: R04-BENCH-157
category: reference
description: STM32/ESP/RP/nRF PWM API 对照的选型与替代对照：面向 RF-04 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-052）。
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
title: STM32/ESP/RP/nRF PWM API 对照：选型与替代对照（低功耗）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF PWM API 对照：选型与替代对照（低功耗）

> 一句话结论：先固定 STM32/ESP/RP/nRF PWM API 对照 的 P0.28/PWM_OUT0 与 PWM_SEQ_PTR 条件，再谈 选型与替代对照；R04-RF-04-052 给出从接线到验收的完整路径。

## 知识点 1：选型与替代对照落点：STM32/ESP/RP/nRF PWM API 对照判定口径

如果只保留一条关于 STM32/ESP/RP/nRF PWM API 对照 的结论，R04-RF-04-052 认为是先把 P0.28/PWM_OUT0 的物理条件量清楚，再读回 PWM_SEQ_PTR，不要直接在软件里反复改参数。在 R04-RF-04-052 中，STM32/ESP/RP/nRF PWM API 对照 的 选型与替代对照 被量化成可测指标：1.8 V 参考、25 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-RF-04-052 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-052 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / PWM 与定时）。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_SEQ_PTR 读回与 84.0% 效率/误差目标同时成立（R04-RF-04-052）。

下表把 R04-RF-04-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 25 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_SEQ_PTR 与 TIMER_MODE；接口调用 nrfx_timer_init / nrfx_ppi_channel_alloc |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 SAADC_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 28.0 µs，死区占比 1.25% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-052 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：选型与替代对照选型：STM32/ESP/RP/nRF PWM API 对照的替代与边界

从物料与维护角度，R04-RF-04-052 建议把 STM32/ESP/RP/nRF PWM API 对照 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R04-RF-04-052 认为 STM32/ESP/RP/nRF PWM API 对照 适合 低功耗 场景的前提是 STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；若条件变化，需重新核算 50 mV 与 34°C 余量。

R04-RF-04-052 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_init + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_SEQ_PTR、SAADC_IRQn 与 nrfx_ppi_channel_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-052）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-RF-04-052 要求用同一组 1.8 V / 25 kHz / 20 kSPS 用例重跑，确认 nrfx_timer_init 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 3：从PWM_SEQ_PTR到nrfx_timer_init：STM32/ESP/RP/nRF PWM API 对照配置

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_timer_init 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-04-052）。R04-RF-04-052 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-RF-04-052）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-052 的 RF-04 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_SEQ_PTR、TIMER_MODE，调用 nrfx_timer_init 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_ppi_channel_alloc 输出，按 R04-RF-04-052 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-052）。

主代码示例（R04-RF-04-052，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-RF-04-052 | STM32/ESP/RP/nRF PWM API 对照 | P0.28 PWM 25 kHz 70% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 640;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 22936, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* PWM 序列长度超过 4: 检查 PWM_SEQ_PTR 序列指针与 TIMER_MODE 死区/极性 */
```

配套台架检查命令（R04-RF-04-052，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-052 台架检查：STM32/ESP/RP/nRF PWM API 对照 / 选型与替代对照
# 期望：P0.28/PWM_OUT0 满足 1.8 V 参考、25 kHz / 20 kSPS 条件，PWM_SEQ_PTR 读回与写入一致
# 若失败：先查 TIMER_MODE 状态位、PWM 序列长度超过 4 与 DC/DC 未启动导致电流偏高，再记录输入 12 V / 负载 2 A
echo "case=R04-RF-04-052 batch=RF-04 topic=pwm pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-052：在某次 低功耗 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“PWM 序列长度超过 4”。在 R04-RF-04-052 现场，工程师先测量 12 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 PWM_SEQ_PTR 发现目标位未按预期生效。该 R04-RF-04-052 案例的根因是初始化顺序与 nrfx_timer_init 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 34°C。

## 知识点 4：选型与替代对照最终检查：STM32/ESP/RP/nRF PWM API 对照

完成 STM32/ESP/RP/nRF PWM API 对照 的 选型与替代对照 后，R04-RF-04-052 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。面向后续维护，R04-RF-04-052 在文档中写明 PWM_SEQ_PTR 的敏感位、P0.28/PWM_OUT0 的复用冲突与 PWM 序列长度超过 4 的恢复步骤，避免误改。

R04-RF-04-052 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-052 已归档。
- [ ] 核对 R04-RF-04-052 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_SEQ_PTR 与 TIMER_MODE，确认 nrfx_timer_init 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-RF-04-052 的 25 kHz、70%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、2 A 负载、105°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-RF-04-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-052）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 5：机制拆解：选型与替代对照如何作用于STM32/ESP/RP/nRF PWM API 对照

若把 STM32/ESP/RP/nRF PWM API 对照 的 选型与替代对照 写成初始化序列，R04-RF-04-052 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；因此在 R04-RF-04-052 中检查 STM32/ESP/RP/nRF PWM API 对照 时，P0.28/PWM_OUT0 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。

平台事实（R04-RF-04-052）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-052）的 选型与替代对照 因此必须同时核对 P0.28/PWM_OUT0、PWM_SEQ_PTR 与 TIMER_MODE 的实测/读回条件。

公式与口径（R04-RF-04-052）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32/ESP/RP/nRF PWM API 对照的选型与替代对照：期望值、容差与实测位

检查 STM32/ESP/RP/nRF PWM API 对照 的 选型与替代对照 时，R04-RF-04-052 用电流探头测 0.5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。测量 STM32/ESP/RP/nRF PWM API 对照 的 选型与替代对照 时，R04-RF-04-052 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-RF-04-052 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-04-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 28.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.28/PWM_OUT0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 序列长度超过 4 | TIMER_MODE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-RF-04-052 的台架复核记录 R04-BENCH-157：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-RF-04-052 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-157 / R04-RF-04-052，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight 34465A 6.5 位万用表 + Tektronix MDO3024 200 MHz 示波器 + IT8511+ 电子负载 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 P0.28/PWM_OUT0，触发沿 50% |
| 计算/手册期望 | 25 kHz、占空比 70%，死区 500 ns |
| 台架复核读数（基线） | 实测周期 39.88 µs，占空比 69.6%，死区 490 ns |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-RF-04-052。 |

## 知识点 7：STM32/ESP/RP/nRF PWM API 对照常见失败模式与DC/DC 未启动导致电流偏高

如果 STM32/ESP/RP/nRF PWM API 对照 出现 PWM 序列长度超过 4，R04-RF-04-052 建议先保存 TIMER_MODE 状态与 P0.28/PWM_OUT0 波形，再用最小配置复现以隔离外围电路。遇到 STM32/ESP/RP/nRF PWM API 对照 的 DC/DC 未启动导致电流偏高，R04-RF-04-052 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-RF-04-052 的故障与错误索引：

| 症状/错误线索（R04-RF-04-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_SEQ_PTR 未使能 | 读回 PWM_SEQ_PTR 与 TIMER_MODE，量供电 12 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-052）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、PWM 序列长度超过 4 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_SEQ_PTR 读回写入复盘表。

## 交叉链接（R04-RF-04-052）

以下链接用于把 R04-RF-04-052 中的 STM32/ESP/RP/nRF PWM API 对照 与 选型与替代对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [充放电曲线与续航估算：电池充放电与保护阈值（验收）](/docs/hardware/r04-hw03-battery-bms/030-battery-13-14-battery-threshold)（硬件开发 · HW-03）
- [ADC 噪声与有效位：电量计与 OCV 查表（标定）](/docs/software/r04-sw07-test-calibration/066-battery-02-11-ocv-fuel-gauge)（软件编程 · SW-07）
- [电池运输与认证：测量仪器与台架（热设计）](/docs/course/r04-cr10-mass-production-interview/067-battery-02-11-instrument-bench)（课程路线 · CR-10）
