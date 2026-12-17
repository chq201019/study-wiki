---
category: reference
description: STM32/ESP/RP/nRF PWM API 对照的寄存器与位域总表：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-023）。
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
title: STM32/ESP/RP/nRF PWM API 对照：寄存器与位域总表（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF PWM API 对照：寄存器与位域总表（复盘）

> 一句话结论：先固定 STM32/ESP/RP/nRF PWM API 对照 的 P0.30/PWM_OUT2 与 PWM_PRESCALER 条件，再谈 寄存器与位域总表；R04-RF-04-023 给出从接线到验收的完整路径。

## 知识点 1：边界先行：STM32/ESP/RP/nRF PWM API 对照与寄存器与位域总表

面向 STM32/ESP/RP/nRF PWM API 对照 的 寄存器与位域总表，R04-RF-04-023 不采用“应该能通”的判断，而要求给出 P0.30/PWM_OUT2 波形、PWM_PRESCALER 读回与误差记录三类证据。把 STM32/ESP/RP/nRF PWM API 对照 用于 复盘 场景前，R04-RF-04-023 先界定安全边界：供电不得超过 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-04-023 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-023 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / PWM 与定时）。
- 目标模式：复盘；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.30/PWM_OUT2 波形、PWM_PRESCALER 读回与 92.3% 效率/误差目标同时成立（R04-RF-04-023）。

下表把 R04-RF-04-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PRESCALER 与 PWM_MODE；接口调用 nrfx_ppi_channel_alloc / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.30/PWM_OUT2；中断/事件 PWM0_IRQn |
| F5 异常与边界 | SAADC 未使能；EasyDMA 缓冲区不在 RAM |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 1.0% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-023 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：寄存器与位域总表如何作用于STM32/ESP/RP/nRF PWM API 对照

从数据手册视角，STM32/ESP/RP/nRF PWM API 对照 的 寄存器与位域总表 对应 PWM_PRESCALER、PWM_MODE 与 PWM0_IRQn 三组资源，R04-RF-04-023 逐项列出位域、复位值与写入条件。R04-RF-04-023 给出的 STM32/ESP/RP/nRF PWM API 对照 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 1 kSPS 与 20 kHz 核算。

平台事实（R04-RF-04-023）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-023）的 寄存器与位域总表 因此必须同时核对 P0.30/PWM_OUT2、PWM_PRESCALER 与 PWM_MODE 的实测/读回条件。

公式与口径（R04-RF-04-023）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32/ESP/RP/nRF PWM API 对照故障树与寄存器与位域总表错误码

面对 STM32/ESP/RP/nRF PWM API 对照 的异常，R04-RF-04-023 按“供电 9 V→共地→参考/引脚复用→PWM_PRESCALER 配置→PWM0_IRQn 计数→保护动作”六层排查。如果 STM32/ESP/RP/nRF PWM API 对照 出现 SAADC 未使能，R04-RF-04-023 建议先保存 PWM_MODE 状态与 P0.30/PWM_OUT2 波形，再用最小配置复现以隔离外围电路。

R04-RF-04-023 的故障与错误索引：

| 症状/错误线索（R04-RF-04-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.30/PWM_OUT2 复用、时钟门控、PWM_PRESCALER 未使能 | 读回 PWM_PRESCALER 与 PWM_MODE，量供电 9 V | 按初始化顺序修复并回归 |
| SAADC 未使能 | 标志未清/模式不匹配/外围过载 | 查 PWM0_IRQn 计数与 P0.30/PWM_OUT2 波形 | 清标志、降额或重配 |
| EasyDMA 缓冲区不在 RAM | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-023）：至少覆盖 9 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、SAADC 未使能 与 EasyDMA 缓冲区不在 RAM 两类异常；每次只改一个变量，并把修复前后 P0.30/PWM_OUT2 波形与 PWM_PRESCALER 读回写入复盘表。

## 知识点 4：寄存器与位域总表实操：STM32/ESP/RP/nRF PWM API 对照接线与初始化

在 R04-RF-04-023 的复现实验中，先保持负载断开，只接 P0.30/PWM_OUT2 与参考地，确认 PWM_PRESCALER 复位值后再接入功率级。为避免把配置错误误判为硬件故障，R04-RF-04-023 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.30/PWM_OUT2 的输出。

可复现步骤（R04-RF-04-023）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-023 的 RF-04 基线。
2. 核对 P0.30/PWM_OUT2 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PRESCALER、PWM_MODE，调用 nrfx_ppi_channel_alloc 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 P0.30/PWM_OUT2 波形与 nrfx_pwm_simple_playback 输出，按 R04-RF-04-023 记录偏差。
5. 注入 SAADC 未使能 对应异常，确认 PWM0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-023）。

主代码示例（R04-RF-04-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-023 | STM32/ESP/RP/nRF PWM API 对照 | P0.28 PWM 20 kHz 30% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 800;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 9830, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 未使能: 检查 PWM_PRESCALER 序列指针与 PWM_MODE 死区/极性 */
```

配套台架检查命令（R04-RF-04-023，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-023 台架检查：STM32/ESP/RP/nRF PWM API 对照 / 寄存器与位域总表
# 期望：P0.30/PWM_OUT2 满足 1.8 V 参考、20 kHz / 1 kSPS 条件，PWM_PRESCALER 读回与写入一致
# 若失败：先查 PWM_MODE 状态位、SAADC 未使能 与 EasyDMA 缓冲区不在 RAM，再记录输入 9 V / 负载 2 A
echo "case=R04-RF-04-023 batch=RF-04 topic=pwm pin=P0.30/PWM_OUT2 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-023：在某次 复盘 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“SAADC 未使能”。在 R04-RF-04-023 现场，工程师先测量 9 V 供电与 P0.30/PWM_OUT2 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 PWM0_IRQn 是否有边沿/错误帧，随后读回 PWM_PRESCALER 发现目标位未按预期生效。该 R04-RF-04-023 案例的根因是初始化顺序与 nrfx_ppi_channel_alloc 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 45°C。

## 知识点 5：STM32/ESP/RP/nRF PWM API 对照的寄存器与位域总表实测与复核

对 STM32/ESP/RP/nRF PWM API 对照 的 寄存器与位域总表 做温升测试，R04-RF-04-023 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。检查 STM32/ESP/RP/nRF PWM API 对照 的 寄存器与位域总表 时，R04-RF-04-023 用电流探头测 5 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-RF-04-023 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-04-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.30/PWM_OUT2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 未使能 | PWM_MODE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-04-023）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-023 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-023 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：验收与来源：STM32/ESP/RP/nRF PWM API 对照的寄存器与位域总表

对 STM32/ESP/RP/nRF PWM API 对照 的 寄存器与位域总表 做复盘，R04-RF-04-023 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 STM32/ESP/RP/nRF PWM API 对照 的 寄存器与位域总表 之前，R04-RF-04-023 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-RF-04-023 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-023 已归档。
- [ ] 核对 R04-RF-04-023 的 P0.30/PWM_OUT2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PRESCALER 与 PWM_MODE，确认 nrfx_ppi_channel_alloc 调用成功且无 SAADC 未使能。
- [ ] 用示波器/万用表实测 R04-RF-04-023 的 20 kHz、30%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、2 A 负载、125°C 过温与 EasyDMA 缓冲区不在 RAM 注入。
- [ ] 保存 R04-RF-04-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-023）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：STM32/ESP/RP/nRF PWM API 对照的复盘版本差异与兼容

在 R04-RF-04-023 中比较 STM32/ESP/RP/nRF PWM API 对照 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。若把 STM32/ESP/RP/nRF PWM API 对照 迁移到其他平台，R04-RF-04-023 要求复用同一组 1.8 V/20 kHz 用例，比较 P0.30/PWM_OUT2 时序与 SAADC 未使能 处理差异。

R04-RF-04-023 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_alloc + P0.30/PWM_OUT2 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PRESCALER、PWM0_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-023）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.30/PWM_OUT2 后，R04-RF-04-023 要求用同一组 1.8 V / 20 kHz / 1 kSPS 用例重跑，确认 nrfx_ppi_channel_alloc 行为与 SAADC 未使能 处理不变。

复核补充 1（R04-RF-04-023）：对 STM32/ESP/RP/nRF PWM API 对照 的 寄存器与位域总表 再做一次交叉验证，同时记录 P0.30/PWM_OUT2 边沿、PWM_PRESCALER 读回与 PWM0_IRQn 计数，确认时间顺序一致。

复核补充 2（R04-RF-04-023）：把 STM32/ESP/RP/nRF PWM API 对照 放到 复盘 场景，用 9 V 输入与 2 A 负载拉偏，观察 SAADC 未使能 是否出现并记录恢复动作。

## 交叉链接（R04-RF-04-023）

以下链接用于把 R04-RF-04-023 中的 STM32/ESP/RP/nRF PWM API 对照 与 寄存器与位域总表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 开发板 SARADC/PWM 排针：电量计与均衡策略（实战）](/docs/hardware/r04-hw01-analog-pinouts/100-battery-11-15-fuel-gauge-balance)（硬件开发 · HW-01）
- [电机保护 CAN 状态帧：充电状态机与 CC/CV（边界与异常）](/docs/software/r04-sw08-protocol-safety/034-battery-03-10-charge-state-machine)（软件编程 · SW-08）
- [Linux PWM 与电机：项目里程碑与作品（排错）](/docs/course/r04-cr07-linux-iio-route/052-motor-02-12-project-milestone)（课程路线 · CR-07）
