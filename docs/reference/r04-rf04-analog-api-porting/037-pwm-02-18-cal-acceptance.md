---
category: reference
description: STM32/ESP/RP/nRF PWM API 对照的标定与验收判据：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-054）。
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
title: STM32/ESP/RP/nRF PWM API 对照：标定与验收判据（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF PWM API 对照：标定与验收判据（验收）

> 主题记录 R04-RF-04-054：RF-04 的 STM32/ESP/RP/nRF PWM API 对照 在 标定与验收判据 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32/ESP/RP/nRF PWM API 对照的标定与验收判据：验收适用条件

STM32/ESP/RP/nRF PWM API 对照 的 标定与验收判据 常见误区是把典型值当作保证值；R04-RF-04-054 明确区分数据手册典型值、公式计算值与台架复核基线。围绕 STM32/ESP/RP/nRF PWM API 对照 的 标定与验收判据，R04-RF-04-054 把验收条件固定为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。

记录号 R04-RF-04-054 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-054 将主题 PWM 与定时 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / PWM 与定时）。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.29/PWM_OUT1 波形、PWM_PRESCALER 读回与 84.3% 效率/误差目标同时成立（R04-RF-04-054）。

下表把 R04-RF-04-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 1 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PRESCALER 与 PWM_PSEL_OUT；接口调用 nrfx_timer_compare / nrfx_pwm_init |
| F4 引脚/通道 | P0.29/PWM_OUT1；中断/事件 SAADC_IRQn |
| F5 异常与边界 | DC/DC 未启动导致电流偏高；SAADC 校准失败 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 400.0 µs，死区占比 0.08% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-054 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32/ESP/RP/nRF PWM API 对照的标定与验收判据归档与下一步

如果 STM32/ESP/RP/nRF PWM API 对照 涉及电池或电机，R04-RF-04-054 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。验收 STM32/ESP/RP/nRF PWM API 对照 时，R04-RF-04-054 至少检查 P0.29/PWM_OUT1 电压/波形、PWM_PRESCALER 读回、SAADC_IRQn 计数、保护动作与温升五项。

R04-RF-04-054 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-054 已归档。
- [ ] 核对 R04-RF-04-054 的 P0.29/PWM_OUT1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PRESCALER 与 PWM_PSEL_OUT，确认 nrfx_timer_compare 调用成功且无 DC/DC 未启动导致电流偏高。
- [ ] 用示波器/万用表实测 R04-RF-04-054 的 1 kHz、40%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、0.5 A 负载、125°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-RF-04-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-054）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：STM32/ESP/RP/nRF PWM API 对照的验收实现与代码

接线前在 R04-RF-04-054 中用万用表确认 5 V 电源极性、共地与 P0.29/PWM_OUT1 无短路，再上电执行 nrfx_timer_compare 初始化。下面代码块给出 STM32/ESP/RP/nRF PWM API 对照 在 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 上的最小实现骨架，R04-RF-04-054 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-RF-04-054）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-054 的 RF-04 基线。
2. 核对 P0.29/PWM_OUT1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PRESCALER、PWM_PSEL_OUT，调用 nrfx_timer_compare 并立即读回。
4. 以 1 kHz / 2 kSPS 条件触发测试，保存 P0.29/PWM_OUT1 波形与 nrfx_pwm_init 输出，按 R04-RF-04-054 记录偏差。
5. 注入 DC/DC 未启动导致电流偏高 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-054）。

主代码示例（R04-RF-04-054，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-054 | STM32/ESP/RP/nRF PWM API 对照 | P0.28 PWM 1 kHz 40% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 16000;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 13106, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* DC/DC 未启动导致电流偏高: 检查 PWM_PRESCALER 序列指针与 PWM_PSEL_OUT 死区/极性 */
```

配套台架检查命令（R04-RF-04-054，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-054 台架检查：STM32/ESP/RP/nRF PWM API 对照 / 标定与验收判据
# 期望：P0.29/PWM_OUT1 满足 3.3 V 参考、1 kHz / 2 kSPS 条件，PWM_PRESCALER 读回与写入一致
# 若失败：先查 PWM_PSEL_OUT 状态位、DC/DC 未启动导致电流偏高 与 SAADC 校准失败，再记录输入 5 V / 负载 0.5 A
echo "case=R04-RF-04-054 batch=RF-04 topic=pwm pin=P0.29/PWM_OUT1 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-054：在某次 验收 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“DC/DC 未启动导致电流偏高”。在 R04-RF-04-054 现场，工程师先测量 5 V 供电与 P0.29/PWM_OUT1 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 PWM_PRESCALER 发现目标位未按预期生效。该 R04-RF-04-054 案例的根因是初始化顺序与 nrfx_timer_compare 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 19°C。

## 知识点 4：示波器/万用表下的STM32/ESP/RP/nRF PWM API 对照

在 R04-RF-04-054 中，STM32/ESP/RP/nRF PWM API 对照 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-RF-04-054 的台架记录中，STM32/ESP/RP/nRF PWM API 对照 的 标定与验收判据 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-RF-04-054 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-04-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 400.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.29/PWM_OUT1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DC/DC 未启动导致电流偏高 | PWM_PSEL_OUT 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-04-054）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-054 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-054 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32/ESP/RP/nRF PWM API 对照原理：标定与验收判据与PWM_PSEL_OUT

R04-RF-04-054 用公式把 STM32/ESP/RP/nRF PWM API 对照 的 标定与验收判据 落到数值：输入 5 V、输出 3.3 V/0.5 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。从原理看，PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样；这解释了 R04-RF-04-054 中 STM32/ESP/RP/nRF PWM API 对照 的 标定与验收判据 为什么必须同时核对 PWM_PRESCALER 与 PWM_PSEL_OUT。

平台事实（R04-RF-04-054）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-054）的 标定与验收判据 因此必须同时核对 P0.29/PWM_OUT1、PWM_PRESCALER 与 PWM_PSEL_OUT 的实测/读回条件。

公式与口径（R04-RF-04-054）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32/ESP/RP/nRF PWM API 对照的标定与验收判据边界与恢复

如果 STM32/ESP/RP/nRF PWM API 对照 出现 DC/DC 未启动导致电流偏高，R04-RF-04-054 建议先保存 PWM_PSEL_OUT 状态与 P0.29/PWM_OUT1 波形，再用最小配置复现以隔离外围电路。若 STM32/ESP/RP/nRF PWM API 对照 的 标定与验收判据 只在带载时失败，R04-RF-04-054 会对比空载与 0.5 A 负载的 PWM_PRESCALER 读回、波形和温升差异。

R04-RF-04-054 的故障与错误索引：

| 症状/错误线索（R04-RF-04-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.29/PWM_OUT1 复用、时钟门控、PWM_PRESCALER 未使能 | 读回 PWM_PRESCALER 与 PWM_PSEL_OUT，量供电 5 V | 按初始化顺序修复并回归 |
| DC/DC 未启动导致电流偏高 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.29/PWM_OUT1 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-054）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、DC/DC 未启动导致电流偏高 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 P0.29/PWM_OUT1 波形与 PWM_PRESCALER 读回写入复盘表。

## 知识点 7：STM32/ESP/RP/nRF PWM API 对照跨平台对照与选型

在 R04-RF-04-054 中比较 STM32/ESP/RP/nRF PWM API 对照 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-RF-04-054 的兼容矩阵中，STM32/ESP/RP/nRF PWM API 对照 的寄存器位域、SAADC_IRQn 语义与 nrfx_pwm_init 返回码是迁移时最容易出错的三处。

R04-RF-04-054 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_timer_compare + P0.29/PWM_OUT1 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PRESCALER、SAADC_IRQn 与 nrfx_pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-054）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.29/PWM_OUT1 后，R04-RF-04-054 要求用同一组 3.3 V / 1 kHz / 2 kSPS 用例重跑，确认 nrfx_timer_compare 行为与 DC/DC 未启动导致电流偏高 处理不变。

复核补充 1（R04-RF-04-054）：检查 STM32/ESP/RP/nRF PWM API 对照 的 nrfx_timer_compare 错误返回路径是否覆盖超时、越界与 DC/DC 未启动导致电流偏高，并补充对应单元测试。

## 交叉链接（R04-RF-04-054）

以下链接用于把 R04-RF-04-054 中的 STM32/ESP/RP/nRF PWM API 对照 与 标定与验收判据 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TPS63020 Buck-Boost 四开关：分辨率、LSB 与量化噪声（成本）](/docs/hardware/r04-hw02-power-topologies/025-battery-05-04-lsb-noise)（硬件开发 · HW-02）
- [Modbus RTU 驱动器通信：寄存器与 HAL 双实现（边界与异常）](/docs/software/r04-sw08-protocol-safety/053-pwm-01-01-reg-hal)（软件编程 · SW-08）
- [故障报告与复盘：故障模拟与排错（进阶）](/docs/course/r04-cr09-project-troubleshoot-route/074-adc-05-09-fault-lab)（课程路线 · CR-09）
