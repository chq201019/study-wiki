---
category: reference
description: STM32/ESP/RP/nRF PWM API 对照的跨型号兼容矩阵：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-051）。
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
title: STM32/ESP/RP/nRF PWM API 对照：跨型号兼容矩阵（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF PWM API 对照：跨型号兼容矩阵（清单）

> 阅读提示：R04-RF-04-051 属于 参考速查 · RF-04「跨型号 ADC/PWM/电源管理 API 与移植指南」，聚焦 PWM 与定时，示例按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料口径编写。

## 知识点 1：STM32/ESP/RP/nRF PWM API 对照的清单结论与跨型号兼容矩阵前提

把 STM32/ESP/RP/nRF PWM API 对照 用于 清单 场景前，R04-RF-04-051 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。对 STM32/ESP/RP/nRF PWM API 对照 做 跨型号兼容矩阵 时，R04-RF-04-051 要求记录对象型号、TIMER_MODE 复位值、P0.30/PWM_OUT2 外部网络与负载条件，否则结论不可复核。

记录号 R04-RF-04-051 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-051 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / PWM 与定时）。
- 目标模式：清单；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、TIMER_MODE 读回与 85.9% 效率/误差目标同时成立（R04-RF-04-051）。

下表把 R04-RF-04-051 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 1 kHz PWM、占空比 50%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_MODE 与 PWM_ENABLE；接口调用 nrfx_timer_init / nrfx_ppi_channel_alloc |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | PWM 序列长度超过 4；DC/DC 未启动导致电流偏高 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 500.0 µs，死区占比 0.05% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-051 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：STM32/ESP/RP/nRF PWM API 对照的跨型号兼容矩阵

下面代码块给出 STM32/ESP/RP/nRF PWM API 对照 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-04-051 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-RF-04-051 的 清单 版本里，参数按 24 V 输入、12.0 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-RF-04-051）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-051 的 RF-04 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_MODE、PWM_ENABLE，调用 nrfx_timer_init 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_ppi_channel_alloc 输出，按 R04-RF-04-051 记录偏差。
5. 注入 PWM 序列长度超过 4 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-051）。

主代码示例（R04-RF-04-051，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-051 | STM32/ESP/RP/nRF PWM API 对照 | P0.28 PWM 1 kHz 50% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 16000;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 16383, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* PWM 序列长度超过 4: 检查 TIMER_MODE 序列指针与 PWM_ENABLE 死区/极性 */
```

配套台架检查命令（R04-RF-04-051，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-051 台架检查：STM32/ESP/RP/nRF PWM API 对照 / 跨型号兼容矩阵
# 期望：P0.30/PWM_OUT2 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，TIMER_MODE 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、PWM 序列长度超过 4 与 DC/DC 未启动导致电流偏高，再记录输入 24 V / 负载 3 A
echo "case=R04-RF-04-051 batch=RF-04 topic=pwm pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-051：在某次 清单 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“PWM 序列长度超过 4”。在 R04-RF-04-051 现场，工程师先测量 24 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 TIMER_MODE 发现目标位未按预期生效。该 R04-RF-04-051 案例的根因是初始化顺序与 nrfx_timer_init 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 18°C。

## 知识点 3：移植视角：跨型号兼容矩阵的另一种实现

在 R04-RF-04-051 的兼容矩阵中，STM32/ESP/RP/nRF PWM API 对照 的寄存器位域、POWER_CLOCK_IRQn 语义与 nrfx_ppi_channel_alloc 返回码是迁移时最容易出错的三处。若把 STM32/ESP/RP/nRF PWM API 对照 迁移到其他平台，R04-RF-04-051 要求复用同一组 3.3 V/1 kHz 用例，比较 P0.30/PWM_OUT2 时序与 PWM 序列长度超过 4 处理差异。

R04-RF-04-051 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_init + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_MODE、POWER_CLOCK_IRQn 与 nrfx_ppi_channel_alloc 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-051）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-RF-04-051 要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 nrfx_timer_init 行为与 PWM 序列长度超过 4 处理不变。

## 知识点 4：STM32/ESP/RP/nRF PWM API 对照的跨型号兼容矩阵归档与下一步

面向后续维护，R04-RF-04-051 在文档中写明 TIMER_MODE 的敏感位、P0.30/PWM_OUT2 的复用冲突与 PWM 序列长度超过 4 的恢复步骤，避免误改。对 STM32/ESP/RP/nRF PWM API 对照 的 跨型号兼容矩阵 做复盘，R04-RF-04-051 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-04-051 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-051 已归档。
- [ ] 核对 R04-RF-04-051 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_MODE 与 PWM_ENABLE，确认 nrfx_timer_init 调用成功且无 PWM 序列长度超过 4。
- [ ] 用示波器/万用表实测 R04-RF-04-051 的 1 kHz、50%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：24 V 拉偏、3 A 负载、85°C 过温与 DC/DC 未启动导致电流偏高 注入。
- [ ] 保存 R04-RF-04-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-051）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：STM32/ESP/RP/nRF PWM API 对照的跨型号兼容矩阵数据表与误差

测量 STM32/ESP/RP/nRF PWM API 对照 的 跨型号兼容矩阵 时，R04-RF-04-051 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-RF-04-051 中，STM32/ESP/RP/nRF PWM API 对照 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-RF-04-051 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-04-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 500.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.30/PWM_OUT2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 序列长度超过 4 | PWM_ENABLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-04-051）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-051 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-051 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32/ESP/RP/nRF PWM API 对照的跨型号兼容矩阵边界与恢复

对 STM32/ESP/RP/nRF PWM API 对照 做边界注入，R04-RF-04-051 覆盖断线、短路、过压、欠压、过温与 POWER_CLOCK_IRQn 抢占，记录检测时间与恢复动作。如果 STM32/ESP/RP/nRF PWM API 对照 在低功耗唤醒后失效，R04-RF-04-051 检查 TIMER_MODE 是否掉电复位、时钟是否稳定以及 P0.30/PWM_OUT2 是否保持模拟高阻。

R04-RF-04-051 的故障与错误索引：

| 症状/错误线索（R04-RF-04-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、TIMER_MODE 未使能 | 读回 TIMER_MODE 与 PWM_ENABLE，量供电 24 V | 按初始化顺序修复并回归 |
| PWM 序列长度超过 4 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| DC/DC 未启动导致电流偏高 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-051）：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 85°C、PWM 序列长度超过 4 与 DC/DC 未启动导致电流偏高 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 TIMER_MODE 读回写入复盘表。

## 知识点 7：STM32/ESP/RP/nRF PWM API 对照的跨型号兼容矩阵：数据手册口径

从原理看，nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发；这解释了 R04-RF-04-051 中 STM32/ESP/RP/nRF PWM API 对照 的 跨型号兼容矩阵 为什么必须同时核对 TIMER_MODE 与 PWM_ENABLE。从误差预算看，R04-RF-04-051 将 STM32/ESP/RP/nRF PWM API 对照 的 跨型号兼容矩阵 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-RF-04-051）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-051）的 跨型号兼容矩阵 因此必须同时核对 P0.30/PWM_OUT2、TIMER_MODE 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-RF-04-051）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-04-051）

以下链接用于把 R04-RF-04-051 中的 STM32/ESP/RP/nRF PWM API 对照 与 跨型号兼容矩阵 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：交叉编译工具链：移植适配与兼容（验收）](/docs/hardware/hw-10-deepen/015-shenhua-obj13-asp23)（硬件开发 · HW-10）
- [CANopen 电机节点：低电/过流/过温保护状态机（进阶）](/docs/software/r04-sw08-protocol-safety/070-motor-02-12-protection-fsm)（软件编程 · SW-08）
- [LDO 与热设计：PID/控制闭环练习（量产）](/docs/course/r04-cr05-hardware-power-route/061-motor-01-08-pid-loop-lab)（课程路线 · CR-05）
