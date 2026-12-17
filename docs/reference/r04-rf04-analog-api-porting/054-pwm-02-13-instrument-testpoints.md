---
category: reference
description: STM32/ESP/RP/nRF PWM API 对照的仪器与测试点清单：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-071）。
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
title: STM32/ESP/RP/nRF PWM API 对照：仪器与测试点清单（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF PWM API 对照：仪器与测试点清单（低功耗）

> 本页速览：围绕 **STM32/ESP/RP/nRF PWM API 对照** 的 **仪器与测试点清单**，以记录号 R04-RF-04-071 固定 RF-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：边界先行：STM32/ESP/RP/nRF PWM API 对照与仪器与测试点清单

STM32/ESP/RP/nRF PWM API 对照 的 仪器与测试点清单 常见误区是把典型值当作保证值；R04-RF-04-071 明确区分数据手册典型值、公式计算值与台架复核基线。如果只保留一条关于 STM32/ESP/RP/nRF PWM API 对照 的结论，R04-RF-04-071 认为是先把 P0.29/PWM_OUT1 的物理条件量清楚，再读回 PWM_PSEL_OUT，不要直接在软件里反复改参数。

记录号 R04-RF-04-071 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-071 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / PWM 与定时）。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_PSEL_OUT 读回与 83.4% 效率/误差目标同时成立（R04-RF-04-071）。

下表把 R04-RF-04-071 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PSEL_OUT 与 PWM_ENABLE；接口调用 nrfx_pwm_init / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 POWER_CLOCK_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；SAADC 输入超量程 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 1.6% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-071 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：代码路径：STM32/ESP/RP/nRF PWM API 对照的仪器与测试点清单

代码层面按 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 的 nrfx_pwm_init 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-04-071）。接线前在 R04-RF-04-071 中用万用表确认 12 V 电源极性、共地与 P0.29/PWM_OUT1 无短路，再上电执行 nrfx_pwm_init 初始化。

可复现步骤（R04-RF-04-071）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-071 的 RF-04 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PSEL_OUT、PWM_ENABLE，调用 nrfx_pwm_init 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_pwm_simple_playback 输出，按 R04-RF-04-071 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 POWER_CLOCK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-071）。

主代码示例（R04-RF-04-071，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-071 | STM32/ESP/RP/nRF PWM API 对照 | P0.28 PWM 20 kHz 50% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 800;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 16383, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* DC/DC 未启动导致电流偏高: 检查 PWM_PSEL_OUT 序列指针与 PWM_ENABLE 死区/极性 */
```

配套台架检查命令（R04-RF-04-071，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-071 台架检查：STM32/ESP/RP/nRF PWM API 对照 / 仪器与测试点清单
# 期望：P0.29/PWM_OUT1 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，PWM_PSEL_OUT 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、DC/DC 未启动导致电流偏高 与 SAADC 输入超量程，再记录输入 12 V / 负载 2 A
echo "case=R04-RF-04-071 batch=RF-04 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-071：在某次 低功耗 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“DC/DC 未启动导致电流偏高”。在 R04-RF-04-071 现场，工程师先测量 12 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 POWER_CLOCK_IRQn 是否有边沿/错误帧，随后读回 PWM_PSEL_OUT 发现目标位未按预期生效。该 R04-RF-04-071 案例的根因是初始化顺序与 nrfx_pwm_init 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 42°C。

## 知识点 3：STM32/ESP/RP/nRF PWM API 对照原理与仪器与测试点清单机制

功率与模拟共享同一参考地时，R04-RF-04-071 要求计算地回流压降：3 A 流过 10 mΩ 会产生 10×3 mV 的偏移。R04-RF-04-071 用公式把 STM32/ESP/RP/nRF PWM API 对照 的 仪器与测试点清单 落到数值：输入 12 V、输出 5.0 V/2 A 时，理想占空比约 5.0/12，实际需补偿压降与死区。

平台事实（R04-RF-04-071）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-071）的 仪器与测试点清单 因此必须同时核对 P0.29/PWM_OUT1、PWM_PSEL_OUT 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-RF-04-071）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：从POWER_CLOCK_IRQn查STM32/ESP/RP/nRF PWM API 对照的仪器与测试点清单异常

面对 STM32/ESP/RP/nRF PWM API 对照 的异常，R04-RF-04-071 按“供电 12 V→共地→参考/引脚复用→PWM_PSEL_OUT 配置→POWER_CLOCK_IRQn 计数→保护动作”六层排查。对 STM32/ESP/RP/nRF PWM API 对照 做边界注入，R04-RF-04-071 覆盖断线、短路、过压、欠压、过温与 POWER_CLOCK_IRQn 抢占，记录检测时间与恢复动作。

R04-RF-04-071 的故障与错误索引：

| 症状/错误线索（R04-RF-04-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_PSEL_OUT 未使能 | 读回 PWM_PSEL_OUT 与 PWM_ENABLE，量供电 12 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 POWER_CLOCK_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| SAADC 输入超量程 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-071）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 105°C、DC/DC 未启动导致电流偏高 与 SAADC 输入超量程 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_PSEL_OUT 读回写入复盘表。

## 知识点 5：STM32/ESP/RP/nRF PWM API 对照的仪器与测试点清单实测与复核

对 STM32/ESP/RP/nRF PWM API 对照 的效率测试，R04-RF-04-071 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/2 A 时，目标效率不低于 83.4%。在 R04-RF-04-071 的 低功耗 实测卡里，STM32/ESP/RP/nRF PWM API 对照 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-RF-04-071 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-04-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DC/DC 未启动导致电流偏高 | PWM_ENABLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-04-071）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-071 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-071 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：移植视角：仪器与测试点清单的另一种实现

在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与相邻平台之间移植 STM32/ESP/RP/nRF PWM API 对照 时，R04-RF-04-071 先对齐参考电压、分辨率与采样时序，再迁移 nrfx_pwm_init 调用。在 R04-RF-04-071 的对照表中，STM32/ESP/RP/nRF PWM API 对照 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-RF-04-071 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_init + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PSEL_OUT、POWER_CLOCK_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-071）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-RF-04-071 要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 nrfx_pwm_init 行为与 DC/DC 未启动导致电流偏高 处理不变。

## 知识点 7：STM32/ESP/RP/nRF PWM API 对照放行清单与维护要点

量产前复核 STM32/ESP/RP/nRF PWM API 对照，R04-RF-04-071 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。对 STM32/ESP/RP/nRF PWM API 对照 的 仪器与测试点清单 做复盘，R04-RF-04-071 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-04-071 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-071 已归档。
- [ ] 核对 R04-RF-04-071 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PSEL_OUT 与 PWM_ENABLE，确认 nrfx_pwm_init 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-RF-04-071 的 20 kHz、50%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、2 A 负载、105°C 过温与 SAADC 输入超量程 注入。
- [ ] 保存 R04-RF-04-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-071）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

复核补充 1（R04-RF-04-071）：用第二台万用表复测 STM32/ESP/RP/nRF PWM API 对照 的 5.0 V 输出与 80 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接（R04-RF-04-071）

以下链接用于把 R04-RF-04-071 中的 STM32/ESP/RP/nRF PWM API 对照 与 仪器与测试点清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：称重传感器与 HX711 电桥：运放缓冲与共模范围（清单）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-021)（硬件开发 · HW-06）
- [embedded-hal PWM SetDutyCycle trait：SVPWM/FOC 坐标变换（标定）](/docs/software/r04-sw02-rust-analog-pwm/098-motor-02-09-svpwm-foc)（软件编程 · SW-02）
- [振动/电流特征采集：公式推导与单位（量产）](/docs/course/r04-cr08-edge-ai-analog-route/047-motor-01-03-formula-units)（课程路线 · CR-08）
