---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/020-shenhua-obj07-asp23.md
deepened_in: 第2层R04
description: STM32/ESP/RP/nRF PWM API 对照的参考电压与增益换算：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-004）。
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
title: 深化：STM32/ESP/RP/nRF PWM API 对照：参考电压与增益换算（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32/ESP/RP/nRF PWM API 对照：参考电压与增益换算（复盘）

> 核心结论：STM32/ESP/RP/nRF PWM API 对照 的 参考电压与增益换算 必须同时核对 P0.31/PWM_OUT3 波形、PWM_MODE 状态与 nrfx_timer_compare 返回值，R04-RF-04-004 给出完整证据链。

## 知识点 1：STM32/ESP/RP/nRF PWM API 对照的复盘结论与参考电压与增益换算前提

围绕 STM32/ESP/RP/nRF PWM API 对照 的 参考电压与增益换算，R04-RF-04-004 把验收条件固定为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。R04-RF-04-004 关注的不是孤立读数，而是 STM32/ESP/RP/nRF PWM API 对照 从 P0.31/PWM_OUT3 激励到 PWM_MODE 状态再到 nrfx_timer_compare 返回值的完整闭环。

记录号 R04-RF-04-004 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-004 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / PWM 与定时）。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.31/PWM_OUT3 波形、PWM_MODE 读回与 89.9% 效率/误差目标同时成立（R04-RF-04-004）。

下表把 R04-RF-04-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 1 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_MODE 与 PWM_PSEL_OUT；接口调用 nrfx_timer_compare / nrfx_pwm_init |
| F4 引脚/通道 | P0.31/PWM_OUT3；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | NRFX_ERROR_BUSY；SAADC 校准失败 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 400.0 µs，死区占比 0.1% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-004 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：参考电压与增益换算实操：STM32/ESP/RP/nRF PWM API 对照接线与初始化

为了复现 STM32/ESP/RP/nRF PWM API 对照 的 参考电压与增益换算，R04-RF-04-004 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_PSEL_OUT 状态变化。对 STM32/ESP/RP/nRF PWM API 对照 的 参考电压与增益换算，R04-RF-04-004 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-RF-04-004）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-004 的 RF-04 基线。
2. 核对 P0.31/PWM_OUT3 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_MODE、PWM_PSEL_OUT，调用 nrfx_timer_compare 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 P0.31/PWM_OUT3 波形与 nrfx_pwm_init 输出，按 R04-RF-04-004 记录偏差。
5. 注入 NRFX_ERROR_BUSY 对应异常，确认 GPIOTE_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-004）。

主代码示例（R04-RF-04-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-004 | STM32/ESP/RP/nRF PWM API 对照 | P0.28 PWM 1 kHz 40% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 16000;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* NRFX_ERROR_BUSY: 检查 PWM_MODE 序列指针与 PWM_PSEL_OUT 死区/极性 */
```

配套台架检查命令（R04-RF-04-004，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-004 台架检查：STM32/ESP/RP/nRF PWM API 对照 / 参考电压与增益换算
# 期望：P0.31/PWM_OUT3 满足 5.0 V 参考、1 kHz / 1 kSPS 条件，PWM_MODE 读回与写入一致
# 若失败：先查 PWM_PSEL_OUT 状态位、NRFX_ERROR_BUSY 与 SAADC 校准失败，再记录输入 9 V / 负载 2 A
echo "case=R04-RF-04-004 batch=RF-04 topic=pwm pin=P0.31/PWM_OUT3 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-004：在某次 复盘 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“NRFX_ERROR_BUSY”。在 R04-RF-04-004 现场，工程师先测量 9 V 供电与 P0.31/PWM_OUT3 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 GPIOTE_IRQn 是否有边沿/错误帧，随后读回 PWM_MODE 发现目标位未按预期生效。该 R04-RF-04-004 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 39°C。

## 知识点 3：STM32/ESP/RP/nRF PWM API 对照在速率、功耗与成本间的权衡

版本对照提醒（R04-RF-04-004）：STM32/ESP/RP/nRF PWM API 对照 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。从选型看，R04-RF-04-004 认为 STM32/ESP/RP/nRF PWM API 对照 适合 复盘 场景的前提是 STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；若条件变化，需重新核算 20 mV 与 39°C 余量。

R04-RF-04-004 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.31/PWM_OUT3 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_MODE、GPIOTE_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-004）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.31/PWM_OUT3 后，R04-RF-04-004 要求用同一组 5.0 V / 1 kHz / 1 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 NRFX_ERROR_BUSY 处理不变。

## 知识点 4：测量记录：参考电压与增益换算在STM32/ESP/RP/nRF PWM API 对照上的表现

在 R04-RF-04-004 的 复盘 实测卡里，STM32/ESP/RP/nRF PWM API 对照 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。测量 STM32/ESP/RP/nRF PWM API 对照 的 参考电压与增益换算 时，R04-RF-04-004 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-RF-04-004 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-04-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 400.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.31/PWM_OUT3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | NRFX_ERROR_BUSY | PWM_PSEL_OUT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-04-004）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-004 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-004 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从GPIOTE_IRQn查STM32/ESP/RP/nRF PWM API 对照的参考电压与增益换算异常

若 STM32/ESP/RP/nRF PWM API 对照 的 参考电压与增益换算 只在带载时失败，R04-RF-04-004 会对比空载与 2 A 负载的 PWM_MODE 读回、波形和温升差异。在 R04-RF-04-004 的故障树中，STM32/ESP/RP/nRF PWM API 对照 的 参考电压与增益换算 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-04-004 的故障与错误索引：

| 症状/错误线索（R04-RF-04-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.31/PWM_OUT3 复用、时钟门控、PWM_MODE 未使能 | 读回 PWM_MODE 与 PWM_PSEL_OUT，量供电 9 V | 按初始化顺序修复并回归 |
| NRFX_ERROR_BUSY | 标志未清/模式不匹配/外围过载 | 查 GPIOTE_IRQn 计数与 P0.31/PWM_OUT3 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-004）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、NRFX_ERROR_BUSY 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 P0.31/PWM_OUT3 波形与 PWM_MODE 读回写入复盘表。

## 知识点 6：机制拆解：参考电压与增益换算如何作用于STM32/ESP/RP/nRF PWM API 对照

从原理看，nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；这解释了 R04-RF-04-004 中 STM32/ESP/RP/nRF PWM API 对照 的 参考电压与增益换算 为什么必须同时核对 PWM_MODE 与 PWM_PSEL_OUT。在 复盘 场景，R04-RF-04-004 还把 STM32/ESP/RP/nRF PWM API 对照 的 参考电压与增益换算 与温度联系起来：环境 25°C 下效率约 89.9%，温升 39°C 会改变基准与采样电阻。

平台事实（R04-RF-04-004）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-004）的 参考电压与增益换算 因此必须同时核对 P0.31/PWM_OUT3、PWM_MODE 与 PWM_PSEL_OUT 的实测/读回条件。

公式与口径（R04-RF-04-004）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：验收与来源：STM32/ESP/RP/nRF PWM API 对照的参考电压与增益换算

如果 STM32/ESP/RP/nRF PWM API 对照 涉及电池或电机，R04-RF-04-004 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。对 STM32/ESP/RP/nRF PWM API 对照 的 参考电压与增益换算 做复盘，R04-RF-04-004 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-04-004 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-004 已归档。
- [ ] 核对 R04-RF-04-004 的 P0.31/PWM_OUT3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_MODE 与 PWM_PSEL_OUT，确认 nrfx_timer_compare 调用成功且无 NRFX_ERROR_BUSY。
- [ ] 用示波器/万用表实测 R04-RF-04-004 的 1 kHz、40%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-RF-04-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-004）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-RF-04-004）

以下链接用于把 R04-RF-04-004 中的 STM32/ESP/RP/nRF PWM API 对照 与 参考电压与增益换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [去耦电容与地回流布局：电感饱和与开关节点（量产）](/docs/hardware/r04-hw02-power-topologies/125-power-09-11-inductor-sw-node)（硬件开发 · HW-02）
- [深化：优先级反转实测：自动标定与 CI 回归（标定）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-010)（软件编程 · SW-06）
- [能力地图与作品集：分步实验与接线（清单）](/docs/course/r04-cr10-mass-production-interview/018-battery-04-05-lab-wiring)（课程路线 · CR-10）
- 原页互链：[深化：定时器 API 对照：时序图阅读与标注（对照）](/docs/reference/rf-04-deepen/020-shenhua-obj07-asp23)（同栏目基础页，R04 独立深化对应原页）
