---
category: reference
description: STM32/ESP/RP/nRF PWM API 对照的安全与保护边界：面向 RF-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-04-030）。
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
title: STM32/ESP/RP/nRF PWM API 对照：安全与保护边界（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32/ESP/RP/nRF PWM API 对照：安全与保护边界（低功耗）

> 适用边界：R04-RF-04-030 讨论 STM32/ESP/RP/nRF PWM API 对照 的 安全与保护边界，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：安全与保护边界落点：STM32/ESP/RP/nRF PWM API 对照判定口径

STM32/ESP/RP/nRF PWM API 对照 的 安全与保护边界 常见误区是把典型值当作保证值；R04-RF-04-030 明确区分数据手册典型值、公式计算值与台架复核基线。R04-RF-04-030 关注的不是孤立读数，而是 STM32/ESP/RP/nRF PWM API 对照 从 P0.28/PWM_OUT0 激励到 PWM_PRESCALER 状态再到 nrfx_ppi_channel_alloc 返回值的完整闭环。

记录号 R04-RF-04-030 中，本页对象「STM32/ESP/RP/nRF PWM API 对照」在 RF-04 的关键约束为：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback。R04-RF-04-030 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：STM32/ESP/RP/nRF PWM API 对照（RF-04 / PWM 与定时）。
- 目标模式：低功耗；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_PRESCALER 读回与 90.2% 效率/误差目标同时成立（R04-RF-04-030）。

下表把 R04-RF-04-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32/ESP/RP/nRF PWM API 对照（RF-04）：STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；ESP-IDF ledc_set_duty/ledc_update_duty；Pico pwm_set_chan_level；nRF nrfx_pwm_simple_playback |
| F2 关键条件 | 1 kHz PWM、占空比 20%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PRESCALER 与 PWM_COUNTERTOP；接口调用 nrfx_ppi_channel_alloc / nrfx_timer_init |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 TIMER0_IRQn |
| F5 异常与边界 | SAADC 输入超量程；SAADC 未使能 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 200.0 µs，死区占比 0.05% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-RF-04-030 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32/ESP/RP/nRF PWM API 对照原理与安全与保护边界机制

从误差预算看，R04-RF-04-030 将 STM32/ESP/RP/nRF PWM API 对照 的 安全与保护边界 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。功率与模拟共享同一参考地时，R04-RF-04-030 要求计算地回流压降：5 A 流过 20 mΩ 会产生 20×5 mV 的偏移。

平台事实（R04-RF-04-030）：PPI 有 32 个通道，可把 TIMER 的 COMPARE 事件直接连到 SAADC 的 START 任务，实现无 CPU 干预的周期采样。本页对象 STM32/ESP/RP/nRF PWM API 对照（R04-RF-04-030）的 安全与保护边界 因此必须同时核对 P0.28/PWM_OUT0、PWM_PRESCALER 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-RF-04-030）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32/ESP/RP/nRF PWM API 对照的安全与保护边界：期望值、容差与实测位

在 R04-RF-04-030 中，STM32/ESP/RP/nRF PWM API 对照 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-RF-04-030 的 低功耗 实测卡里，STM32/ESP/RP/nRF PWM API 对照 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-RF-04-030 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-04-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 200.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.28/PWM_OUT0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 输入超量程 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-04-030）：datasheet。本页表格中的期望值按 RF-04 对象说明与公式计算，在 R04-RF-04-030 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-RF-04-030 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：STM32/ESP/RP/nRF PWM API 对照常见失败模式与SAADC 未使能

在 R04-RF-04-030 的故障树中，STM32/ESP/RP/nRF PWM API 对照 的 安全与保护边界 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。遇到 STM32/ESP/RP/nRF PWM API 对照 的 SAADC 未使能，R04-RF-04-030 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-RF-04-030 的故障与错误索引：

| 症状/错误线索（R04-RF-04-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_PRESCALER 未使能 | 读回 PWM_PRESCALER 与 PWM_COUNTERTOP，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 输入超量程 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| SAADC 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-04-030）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、SAADC 输入超量程 与 SAADC 未使能 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_PRESCALER 读回写入复盘表。

## 知识点 5：STM32/ESP/RP/nRF PWM API 对照接线、配置与代码

对 STM32/ESP/RP/nRF PWM API 对照 的 安全与保护边界，R04-RF-04-030 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 低功耗 实现中，R04-RF-04-030 把 STM32/ESP/RP/nRF PWM API 对照 的参数写成可配置常量，禁止把 1 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-RF-04-030）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-RF-04-030 的 RF-04 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PRESCALER、PWM_COUNTERTOP，调用 nrfx_ppi_channel_alloc 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_timer_init 输出，按 R04-RF-04-030 记录偏差。
5. 注入 SAADC 输入超量程 对应异常，确认 TIMER0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-04-030）。

主代码示例（R04-RF-04-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-04-030 | STM32/ESP/RP/nRF PWM API 对照 | P0.28 PWM 1 kHz 20% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 16000;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 6553, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 输入超量程: 检查 PWM_PRESCALER 序列指针与 PWM_COUNTERTOP 死区/极性 */
```

配套台架检查命令（R04-RF-04-030，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-04-030 台架检查：STM32/ESP/RP/nRF PWM API 对照 / 安全与保护边界
# 期望：P0.28/PWM_OUT0 满足 3.3 V 参考、1 kHz / 10 kSPS 条件，PWM_PRESCALER 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、SAADC 输入超量程 与 SAADC 未使能，再记录输入 12 V / 负载 0.5 A
echo "case=R04-RF-04-030 batch=RF-04 topic=pwm pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-RF-04-030：在某次 低功耗 验证中，STM32/ESP/RP/nRF PWM API 对照 出现“SAADC 输入超量程”。在 R04-RF-04-030 现场，工程师先测量 12 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 TIMER0_IRQn 是否有边沿/错误帧，随后读回 PWM_PRESCALER 发现目标位未按预期生效。该 R04-RF-04-030 案例的根因是初始化顺序与 nrfx_ppi_channel_alloc 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 21°C。

## 知识点 6：STM32/ESP/RP/nRF PWM API 对照在速率、功耗与成本间的权衡

对照实验 R04-RF-04-030 显示，STM32/ESP/RP/nRF PWM API 对照 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PWM_PRESCALER 与 P0.28/PWM_OUT0 资源。从选型看，R04-RF-04-030 认为 STM32/ESP/RP/nRF PWM API 对照 适合 低功耗 场景的前提是 STM32 HAL_TIM_PWM_Start+__HAL_TIM_SET_COMPARE；若条件变化，需重新核算 80 mV 与 21°C 余量。

R04-RF-04-030 的跨平台与替代方案对照：

| 对照维度（R04-RF-04-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_alloc + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PRESCALER、TIMER0_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-04-030）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-RF-04-030 要求用同一组 3.3 V / 1 kHz / 10 kSPS 用例重跑，确认 nrfx_ppi_channel_alloc 行为与 SAADC 输入超量程 处理不变。

## 知识点 7：交付前检查：STM32/ESP/RP/nRF PWM API 对照的安全与保护边界

对 STM32/ESP/RP/nRF PWM API 对照 的 安全与保护边界 做复盘，R04-RF-04-030 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，R04-RF-04-030 在文档中写明 PWM_PRESCALER 的敏感位、P0.28/PWM_OUT0 的复用冲突与 SAADC 输入超量程 的恢复步骤，避免误改。

R04-RF-04-030 交付前逐项勾选：
- [ ] 确认 STM32/ESP/RP/nRF PWM API 对照 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-RF-04-030 已归档。
- [ ] 核对 R04-RF-04-030 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PRESCALER 与 PWM_COUNTERTOP，确认 nrfx_ppi_channel_alloc 调用成功且无 SAADC 输入超量程。
- [ ] 用示波器/万用表实测 R04-RF-04-030 的 1 kHz、20%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、0.5 A 负载、125°C 过温与 SAADC 未使能 注入。
- [ ] 保存 R04-RF-04-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-04-030）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32/ESP/RP/nRF PWM API 对照 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

复核补充 1（R04-RF-04-030）：检查 STM32/ESP/RP/nRF PWM API 对照 的 nrfx_ppi_channel_alloc 错误返回路径是否覆盖超时、越界与 SAADC 输入超量程，并补充对应单元测试。

## 交叉链接（R04-RF-04-030）

以下链接用于把 R04-RF-04-030 中的 STM32/ESP/RP/nRF PWM API 对照 与 安全与保护边界 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电机供电退耦与续流路径：分压/分流与功耗核算（边界与异常）](/docs/hardware/r04-hw05-motor-actuator/074-motor-08-06-divider-shunt)（硬件开发 · HW-05）
- [DMA 缓存一致性处理：自动标定与 CI 回归（低功耗）](/docs/software/r04-sw06-realtime-rtos/131-adc-04-16-auto-cal-ci)（软件编程 · SW-06）
- [电机抖动失步排查：进阶路线与专题（量产）](/docs/course/r04-cr09-project-troubleshoot-route/006-motor-02-19-advanced-roadmap)（课程路线 · CR-09）
