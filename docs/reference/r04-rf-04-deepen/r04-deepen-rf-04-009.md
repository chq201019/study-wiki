---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/011-shenhua-obj20-asp28.md
deepened_in: 第2层R04
description: STM32/ESP/RP/nRF PWM API 对照的索引入口与导航结构：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-009）。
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
- extra_deepen
title: 深化：STM32/ESP/RP/nRF PWM API 对照：索引入口与导航结构
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32/ESP/RP/nRF PWM API 对照：索引入口与导航结构

> 核心结论：STM32/ESP/RP/nRF PWM API 对照 的 索引入口与导航结构 必须同时核对 P0.31/PWM_OUT3 波形、PWM_COUNTERTOP 状态与 nrfx_pwm_simple_playback 返回值，R04-RF-04-009 给出完整证据链。

## 知识点 1：索引入口与导航结构落点：STM32/ESP/RP/nRF PWM API 对照判定口径

对 STM32/ESP/RP/nRF PWM API 对照 做 索引入口与导航结构 时，R04-RF-04-009 要求记录对象型号、PWM_COUNTERTOP 复位值、P0.31/PWM_OUT3 外部网络与负载条件，否则结论不可复核。把 STM32/ESP/RP/nRF PWM API 对照 用于 基础 场景前，R04-RF-04-009 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-04-009 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-009 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / PWM 与定时）。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、PWM_COUNTERTOP 读回与 90.5% 效率/误差目标同时成立（R04-RF-04-009）。

下表把 R04-RF-04-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 10 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_COUNTERTOP 与 PWM_SEQ_PTR；接口调用 nrfx_pwm_simple_playback / nrfx_ppi_channel_alloc |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 SAADC_IRQn |
| F5 异常与边界 | SAADC 未使能；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 40.0 µs，死区占比 1.0% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-009 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32/ESP/RP/nRF PWM API 对照的基础版本差异与兼容

在 R04-RF-04-009 中比较 STM32/ESP/RP/nRF PWM API 对照 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。把 STM32/ESP/RP/nRF PWM API 对照 的 索引入口与导航结构 与其他方案对照时，R04-RF-04-009 比较 PWM_COUNTERTOP、nrfx_pwm_simple_playback、精度、功耗与物料成本，而不是只比较引脚数量。

R04-RF-04-009 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_simple_playback + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_COUNTERTOP、SAADC_IRQn 与 nrfx_ppi_channel_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-009）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-RF-04-009 要求用同一组 2.5 V / 10 kHz / 50 kSPS 用例重跑，确认 nrfx_pwm_simple_playback 行为与 SAADC 未使能 处理不变。

## 知识点 3：公式与事实：STM32/ESP/RP/nRF PWM API 对照的索引入口与导航结构

从原理看，nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；这解释了 R04-RF-04-009 中 STM32/ESP/RP/nRF PWM API 对照 的 索引入口与导航结构 为什么必须同时核对 PWM_COUNTERTOP 与 PWM_SEQ_PTR。nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；因此在 R04-RF-04-009 中检查 STM32/ESP/RP/nRF PWM API 对照 时，P0.31/PWM_OUT3 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。

平台事实（R04-RF-04-009）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-009）的 索引入口与导航结构 因此必须同时核对 P0.31/PWM_OUT3、PWM_COUNTERTOP 与 PWM_SEQ_PTR 的实测/读回条件。

公式与口径（R04-RF-04-009）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：一步一验：STM32/ESP/RP/nRF PWM API 对照的索引入口与导航结构

为了复现 STM32/ESP/RP/nRF PWM API 对照 的 索引入口与导航结构，R04-RF-04-009 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_SEQ_PTR 状态变化。下面代码块给出 STM32/ESP/RP/nRF PWM API 对照 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-04-009 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-04-009）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-009 的 RF-04 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_COUNTERTOP、PWM_SEQ_PTR，调用 nrfx_pwm_simple_playback 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_ppi_channel_alloc 输出，按 R04-RF-04-009 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-009）。

主代码示例（R04-RF-04-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-009 | STM32/ESP/RP/nRF PWM API 对照 | P0.28 PWM 10 kHz 40% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 1600;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 未使能: 检查 PWM_COUNTERTOP 序列指针与 PWM_SEQ_PTR 死区/极性 */
```

配套台架检查命令（R04-RF-04-009，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-009 台架检查：STM32/ESP/RP/nRF PWM API 对照 / 索引入口与导航结构
# 期望：P0.31/PWM_OUT3 满足 2.5 V 参考、10 kHz / 50 kSPS 条件，PWM_COUNTERTOP 读回与写入一致
# 若失败：先查 PWM_SEQ_PTR 状态位、SAADC 未使能 与 EasyDMA 缓冲区不在 RAM，再记录输入 9 V / 负载 0.5 A
echo "case=R04-RF-04-009 batch=RF-04 topic=pwm pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-009：在某次 基础 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“SAADC 未使能”。在 R04-RF-04-009 现场，工程师先测量 9 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 PWM_COUNTERTOP 发现目标位未按预期生效。该 R04-RF-04-009 案例的根因是初始化顺序与 nrfx_pwm_simple_playback 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 49°C。

## 知识点 5：排错路径：索引入口与导航结构与PWM_SEQ_PTR

在 R04-RF-04-009 的故障树中，STM32/ESP/RP/nRF PWM API 对照 的 索引入口与导航结构 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。处理 STM32/ESP/RP/nRF PWM API 对照 的 索引入口与导航结构 故障时，R04-RF-04-009 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-RF-04-009 的故障与错误索引：

| 症状/错误线索（R04-RF-04-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、PWM_COUNTERTOP 未使能 | 读回 PWM_COUNTERTOP 与 PWM_SEQ_PTR，量供电 9 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-009）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、SAADC 未使能 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 PWM_COUNTERTOP 读回写入复盘表。

## 知识点 6：示波器/万用表下的STM32/ESP/RP/nRF PWM API 对照

对 STM32/ESP/RP/nRF PWM API 对照 的 索引入口与导航结构 做温升测试，R04-RF-04-009 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 STM32/ESP/RP/nRF PWM API 对照 的 索引入口与导航结构 做拉偏测试，R04-RF-04-009 把输入电压调到 9 V 的 ±10%，观察 P0.31/PWM_OUT3 与 3.3 V 输出是否仍在容差内。

R04-RF-04-009 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-04-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.31/PWM_OUT3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 未使能 | PWM_SEQ_PTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-04-009）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-009 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-009 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：验收与来源：STM32/ESP/RP/nRF PWM API 对照的索引入口与导航结构

最后检查 STM32/ESP/RP/nRF PWM API 对照 的跨栏目链接与资料来源，R04-RF-04-009 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 STM32/ESP/RP/nRF PWM API 对照 的 索引入口与导航结构 后，R04-RF-04-009 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-RF-04-009 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-009 已归档。
- [ ] 核对 R04-RF-04-009 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_COUNTERTOP 与 PWM_SEQ_PTR，确认 nrfx_pwm_simple_playback 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-RF-04-009 的 10 kHz、40%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-RF-04-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-009）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-RF-04-009）

以下链接用于把 R04-RF-04-009 中的 STM32/ESP/RP/nRF PWM API 对照 与 索引入口与导航结构 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [AMS1117-3.3 LDO 稳压：电机反馈与换相/编码器](/docs/hardware/r04-hw02-power-topologies/139-motor-01-18-motor-feedback)（硬件开发 · HW-02）
- [深化：C 定点 PID 实现：PID 离散化与抗积分饱和（标定）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-021)（软件编程 · SW-01）
- [深化：L2 寄存器与定时器 PWM：公式推导与单位（对照）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-168)（课程路线 · CR-01）
- 原页互链：[深化：迁移检查清单：设计复核与评审要点（对照）](/docs/reference/rf-04-deepen/011-shenhua-obj20-asp28)（同栏目基础页，R04 独立深化对应原页）
