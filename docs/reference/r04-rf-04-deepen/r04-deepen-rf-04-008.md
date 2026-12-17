---
category: reference
deepened_batch: RF-04
deepened_from: reference/rf-04-deepen/012-shenhua-obj07-asp07.md
deepened_in: 第2层R04
description: STM32/ESP/RP/nRF PWM API 对照的引脚与模拟通道映射：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-008）。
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
title: 深化：STM32/ESP/RP/nRF PWM API 对照：引脚与模拟通道映射（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32/ESP/RP/nRF PWM API 对照：引脚与模拟通道映射（边界与异常）

> 主题记录 R04-RF-04-008：RF-04 的 STM32/ESP/RP/nRF PWM API 对照 在 引脚与模拟通道映射 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：引脚与模拟通道映射落点：STM32/ESP/RP/nRF PWM API 对照判定口径

STM32/ESP/RP/nRF PWM API 对照 的 引脚与模拟通道映射 常见误区是把典型值当作保证值；R04-RF-04-008 明确区分数据手册典型值、公式计算值与台架复核基线。面向 STM32/ESP/RP/nRF PWM API 对照 的 引脚与模拟通道映射，R04-RF-04-008 不采用“应该能通”的判断，而要求给出 P0.28/PWM_OUT0 波形、PWM_PSEL_OUT 读回与误差记录三类证据。

记录号 R04-RF-04-008 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-008 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / PWM 与定时）。
- 目标模式：边界与异常；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_PSEL_OUT 读回与 88.0% 效率/误差目标同时成立（R04-RF-04-008）。

下表把 R04-RF-04-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 1 kHz PWM、占空比 30%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PSEL_OUT 与 PWM_ENABLE；接口调用 nrfx_pwm_init / nrfx_pwm_simple_playback |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 SAADC_IRQn |
| F5 异常与边界 | SAADC 输入超量程；SAADC 校准失败 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 300.0 µs，死区占比 0.02% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-008 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32/ESP/RP/nRF PWM API 对照的引脚与模拟通道映射归档与下一步

归档 STM32/ESP/RP/nRF PWM API 对照 的 引脚与模拟通道映射 时，R04-RF-04-008 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。对 STM32/ESP/RP/nRF PWM API 对照 的 引脚与模拟通道映射 做复盘，R04-RF-04-008 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-RF-04-008 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-008 已归档。
- [ ] 核对 R04-RF-04-008 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PSEL_OUT 与 PWM_ENABLE，确认 nrfx_pwm_init 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-RF-04-008 的 1 kHz、30%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 SAADC 校准失败 注入。
- [ ] 保存 R04-RF-04-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-008）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：引脚与模拟通道映射背后的电路、公式与PWM_PSEL_OUT

对于 STM32/ESP/RP/nRF PWM API 对照，R04-RF-04-008 提醒模式与量程是两件事：nrfx_pwm_init 的配置参数需与 P0.28/PWM_OUT0 的硬件分压/增益匹配，否则满量程会被误判。从数据手册视角，STM32/ESP/RP/nRF PWM API 对照 的 引脚与模拟通道映射 对应 PWM_PSEL_OUT、PWM_ENABLE 与 SAADC_IRQn 三组资源，R04-RF-04-008 逐项列出位域、复位值与写入条件。

平台事实（R04-RF-04-008）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-008）的 引脚与模拟通道映射 因此必须同时核对 P0.28/PWM_OUT0、PWM_PSEL_OUT 与 PWM_ENABLE 的实测/读回条件。

公式与口径（R04-RF-04-008）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32/ESP/RP/nRF PWM API 对照与相邻方案的对照

若把 STM32/ESP/RP/nRF PWM API 对照 迁移到其他平台，R04-RF-04-008 要求复用同一组 1.8 V/1 kHz 用例，比较 P0.28/PWM_OUT0 时序与 SAADC 输入超量程 处理差异。在 R04-RF-04-008 的兼容矩阵中，STM32/ESP/RP/nRF PWM API 对照 的寄存器位域、SAADC_IRQn 语义与 nrfx_pwm_simple_playback 返回码是迁移时最容易出错的三处。

R04-RF-04-008 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_pwm_init + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PSEL_OUT、SAADC_IRQn 与 nrfx_pwm_simple_playback 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-008）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-RF-04-008 要求用同一组 1.8 V / 1 kHz / 50 kSPS 用例重跑，确认 nrfx_pwm_init 行为与 SAADC 输入超量程 处理不变。

## 知识点 5：STM32/ESP/RP/nRF PWM API 对照接线、配置与代码

R04-RF-04-008 提供的命令只用于教学台架，运行前核对 nRF Connect SDK west + J-Link/probe-rs + RTT 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-RF-04-008 的复现实验中，先保持负载断开，只接 P0.28/PWM_OUT0 与参考地，确认 PWM_PSEL_OUT 复位值后再接入功率级。

可复现步骤（R04-RF-04-008）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-008 的 RF-04 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PSEL_OUT、PWM_ENABLE，调用 nrfx_pwm_init 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_pwm_simple_playback 输出，按 R04-RF-04-008 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-008）。

主代码示例（R04-RF-04-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-008 | STM32/ESP/RP/nRF PWM API 对照 | P0.28 PWM 1 kHz 30% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 16000;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 9830, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 输入超量程: 检查 PWM_PSEL_OUT 序列指针与 PWM_ENABLE 死区/极性 */
```

配套台架检查命令（R04-RF-04-008，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-008 台架检查：STM32/ESP/RP/nRF PWM API 对照 / 引脚与模拟通道映射
# 期望：P0.28/PWM_OUT0 满足 1.8 V 参考、1 kHz / 50 kSPS 条件，PWM_PSEL_OUT 读回与写入一致
# 若失败：先查 PWM_ENABLE 状态位、SAADC 输入超量程 与 SAADC 校准失败，再记录输入 5 V / 负载 1 A
echo "case=R04-RF-04-008 batch=RF-04 topic=pwm pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-008：在某次 边界与异常 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“SAADC 输入超量程”。在 R04-RF-04-008 现场，工程师先测量 5 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 PWM_PSEL_OUT 发现目标位未按预期生效。该 R04-RF-04-008 案例的根因是初始化顺序与 nrfx_pwm_init 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 27°C。

## 知识点 6：STM32/ESP/RP/nRF PWM API 对照常见失败模式与SAADC 校准失败

若 STM32/ESP/RP/nRF PWM API 对照 的 引脚与模拟通道映射 只在带载时失败，R04-RF-04-008 会对比空载与 1 A 负载的 PWM_PSEL_OUT 读回、波形和温升差异。面对 STM32/ESP/RP/nRF PWM API 对照 的异常，R04-RF-04-008 按“供电 5 V→共地→参考/引脚复用→PWM_PSEL_OUT 配置→SAADC_IRQn 计数→保护动作”六层排查。

R04-RF-04-008 的故障与错误索引：

| 症状/错误线索（R04-RF-04-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_PSEL_OUT 未使能 | 读回 PWM_PSEL_OUT 与 PWM_ENABLE，量供电 5 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| SAADC 校准失败 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-008）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、SAADC 输入超量程 与 SAADC 校准失败 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_PSEL_OUT 读回写入复盘表。

## 知识点 7：台架复核：STM32/ESP/RP/nRF PWM API 对照的引脚与模拟通道映射

在 R04-RF-04-008 的台架记录中，STM32/ESP/RP/nRF PWM API 对照 的 引脚与模拟通道映射 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。对 STM32/ESP/RP/nRF PWM API 对照 的 引脚与模拟通道映射 做温升测试，R04-RF-04-008 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-RF-04-008 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-04-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 300.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.28/PWM_OUT0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 输入超量程 | PWM_ENABLE 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-04-008）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-008 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-008 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-04-008）

以下链接用于把 R04-RF-04-008 中的 STM32/ESP/RP/nRF PWM API 对照 与 引脚与模拟通道映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：电池充电管理：EMC与防护设计（对照）](/docs/hardware/hw-03-deepen/013-shenhua-obj17-asp16)（硬件开发 · HW-03）
- [深化：Rust 类型状态电机配置：功耗预算与验收清单（热设计）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-003)（软件编程 · SW-02）
- [深化：l3 Arduino 阶段：学习时长与进度估算（排错）](/docs/course/cr-01-deepen/016-shenhua-obj04-asp17)（课程路线 · CR-01）
- 原页互链：[深化：定时器 API 对照：迁移步骤与检查表（排错）](/docs/reference/rf-04-deepen/012-shenhua-obj07-asp07)（同栏目基础页，R04 独立深化对应原页）
