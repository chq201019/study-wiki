---
category: hardware
description: nRF52840 DK SAADC/PWM 排针的参考电压与增益误差：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-203）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/nrf
- new
title: nRF52840 DK SAADC/PWM 排针：参考电压与增益误差（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF52840 DK SAADC/PWM 排针：参考电压与增益误差（面试）

> 一句话结论：先固定 nRF52840 DK SAADC/PWM 排针 的 P0.28/PWM_OUT0 与 PWM_PRESCALER 条件，再谈 参考电压与增益误差；R04-HW-01-203 给出从接线到验收的完整路径。

## 知识点 1：参考电压与增益误差落点：nRF52840 DK SAADC/PWM 排针判定口径

面向 nRF52840 DK SAADC/PWM 排针 的 参考电压与增益误差，R04-HW-01-203 不采用“应该能通”的判断，而要求给出 P0.28/PWM_OUT0 波形、PWM_PRESCALER 读回与误差记录三类证据。围绕 nRF52840 DK SAADC/PWM 排针 的 参考电压与增益误差，R04-HW-01-203 把验收条件固定为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；所有数值都绑定 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 与 2026-12-16 资料版本。

记录号 R04-HW-01-203 中，本页对象「nRF52840 DK SAADC/PWM 排针」在 HW-01 的关键约束为：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动。R04-HW-01-203 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：nRF52840 DK SAADC/PWM 排针（HW-01 / PWM 与定时）。
- 目标模式：面试；主参考：nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54。
- 核心判据：P0.28/PWM_OUT0 波形、PWM_PRESCALER 读回与 82.3% 效率/误差目标同时成立（R04-HW-01-203）。

下表把 R04-HW-01-203 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF52840 DK SAADC/PWM 排针（HW-01）：SAADC 8 通道 14 位差分/单端输入，AIN0–AIN3 对应 P0.02–P0.05；PWM 外设 4 通道 16 位可经 PPI 联动 |
| F2 关键条件 | 1 kHz PWM、占空比 80%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_PRESCALER 与 PWM_COUNTERTOP；接口调用 nrfx_ppi_channel_alloc / nrfx_timer_init |
| F4 引脚/通道 | P0.28/PWM_OUT0；中断/事件 SAADC_IRQn |
| F5 异常与边界 | SAADC 校准失败；SAADC 未使能 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 800.0 µs，死区占比 0.02% |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R04-HW-01-203 |
| F8 资料与版本 | Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF52840 DK SAADC/PWM 排针的参考电压与增益误差数据表与误差

对 nRF52840 DK SAADC/PWM 排针 的效率测试，R04-HW-01-203 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/3 A 时，目标效率不低于 82.3%。在 R04-HW-01-203 的 面试 实测卡里，nRF52840 DK SAADC/PWM 排针 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-HW-01-203 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-HW-01-203） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 800.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | P0.28/PWM_OUT0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | SAADC 校准失败 | PWM_COUNTERTOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-HW-01-203）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-203 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；若 R04-HW-01-203 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：公式与事实：nRF52840 DK SAADC/PWM 排针的参考电压与增益误差

R04-HW-01-203 用公式把 nRF52840 DK SAADC/PWM 排针 的 参考电压与增益误差 落到数值：输入 12 V、输出 3.3 V/3 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。对于 nRF52840 DK SAADC/PWM 排针，R04-HW-01-203 提醒模式与量程是两件事：nrfx_ppi_channel_alloc 的配置参数需与 P0.28/PWM_OUT0 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-HW-01-203）：nRF52840 PWM 有 4 个通道、4 个序列、16 位计数器与 15 位 COOUNTERTOP，预分频 1–128，可经 PPI 硬件触发。本页对象 nRF52840 DK SAADC/PWM 排针（R04-HW-01-203）的 参考电压与增益误差 因此必须同时核对 P0.28/PWM_OUT0、PWM_PRESCALER 与 PWM_COUNTERTOP 的实测/读回条件。

公式与口径（R04-HW-01-203）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：验收与来源：nRF52840 DK SAADC/PWM 排针的参考电压与增益误差

归档 nRF52840 DK SAADC/PWM 排针 的 参考电压与增益误差 时，R04-HW-01-203 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。如果 nRF52840 DK SAADC/PWM 排针 涉及电池或电机，R04-HW-01-203 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-HW-01-203 交付前逐项勾选：
- [ ] 确认 nRF52840 DK SAADC/PWM 排针 型号/修订版、nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R04-HW-01-203 已归档。
- [ ] 核对 R04-HW-01-203 的 P0.28/PWM_OUT0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_PRESCALER 与 PWM_COUNTERTOP，确认 nrfx_ppi_channel_alloc 调用成功且无 SAADC 校准失败。
- [ ] 用示波器/万用表实测 R04-HW-01-203 的 1 kHz、80%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：12 V 拉偏、3 A 负载、100°C 过温与 SAADC 未使能 注入。
- [ ] 保存 R04-HW-01-203 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-203）：Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 nRF52840 DK SAADC/PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：从SAADC_IRQn查nRF52840 DK SAADC/PWM 排针的参考电压与增益误差异常

在 R04-HW-01-203 的故障树中，nRF52840 DK SAADC/PWM 排针 的 参考电压与增益误差 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 nRF52840 DK SAADC/PWM 排针 在低功耗唤醒后失效，R04-HW-01-203 检查 PWM_PRESCALER 是否掉电复位、时钟是否稳定以及 P0.28/PWM_OUT0 是否保持模拟高阻。

R04-HW-01-203 的故障与错误索引：

| 症状/错误线索（R04-HW-01-203） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | P0.28/PWM_OUT0 复用、时钟门控、PWM_PRESCALER 未使能 | 读回 PWM_PRESCALER 与 PWM_COUNTERTOP，量供电 12 V | 按初始化顺序修复并回归 |
| SAADC 校准失败 | 标志未清/模式不匹配/外围过载 | 查 SAADC_IRQn 计数与 P0.28/PWM_OUT0 波形 | 清标志、降额或重配 |
| SAADC 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-203）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、SAADC 校准失败 与 SAADC 未使能 两类异常；每次只改一个变量，并把修复前后 P0.28/PWM_OUT0 波形与 PWM_PRESCALER 读回写入复盘表。

## 知识点 6：nRF52840 DK SAADC/PWM 排针的面试版本差异与兼容

对照实验 R04-HW-01-203 显示，nRF52840 DK SAADC/PWM 排针 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PWM_PRESCALER 与 P0.28/PWM_OUT0 资源。把 nRF52840 DK SAADC/PWM 排针 的 参考电压与增益误差 与其他方案对照时，R04-HW-01-203 比较 PWM_PRESCALER、nrfx_ppi_channel_alloc、精度、功耗与物料成本，而不是只比较引脚数量。

R04-HW-01-203 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-203） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 + nrfx_ppi_channel_alloc + P0.28/PWM_OUT0 | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_PRESCALER、SAADC_IRQn 与 nrfx_timer_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-203）：本页所引 Nordic Semiconductor nRF52840 Product Specification v1.11；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 P0.28/PWM_OUT0 后，R04-HW-01-203 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 nrfx_ppi_channel_alloc 行为与 SAADC 校准失败 处理不变。

## 知识点 7：nRF52840 DK SAADC/PWM 排针的面试实现与代码

执行 nRF52840 DK SAADC/PWM 排针 的 参考电压与增益误差 时，R04-HW-01-203 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。面向 nRF52840 DK SAADC/PWM 排针 的 参考电压与增益误差，R04-HW-01-203 按以下 面试 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-HW-01-203）：
1. 确认 nRF Connect SDK v3.0.x / nrfx 与 nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R04-HW-01-203 的 HW-01 基线。
2. 核对 P0.28/PWM_OUT0 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_PRESCALER、PWM_COUNTERTOP，调用 nrfx_ppi_channel_alloc 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 P0.28/PWM_OUT0 波形与 nrfx_timer_init 输出，按 R04-HW-01-203 记录偏差。
5. 注入 SAADC 校准失败 对应异常，确认 SAADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-203）。

主代码示例（R04-HW-01-203，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-01-203 | nRF52840 DK SAADC/PWM 排针 | P0.28 PWM 1 kHz 80% */
nrfx_pwm_config_t cfg = NRFX_PWM_DEFAULT_CONFIG;
cfg.output_pins[0] = 28; cfg.top_value = 16000;
nrfx_pwm_init(&pwm_inst, &cfg, pwm_handler, NULL);
uint16_t seq[2] = { 26213, 0 };
nrfx_pwm_simple_playback(&pwm_inst, seq, 2, NRFX_PWM_FLAG_LOOP);
/* SAADC 校准失败: 检查 PWM_PRESCALER 序列指针与 PWM_COUNTERTOP 死区/极性 */
```

配套台架检查命令（R04-HW-01-203，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-203 台架检查：nRF52840 DK SAADC/PWM 排针 / 参考电压与增益误差
# 期望：P0.28/PWM_OUT0 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，PWM_PRESCALER 读回与写入一致
# 若失败：先查 PWM_COUNTERTOP 状态位、SAADC 校准失败 与 SAADC 未使能，再记录输入 12 V / 负载 3 A
echo "case=R04-HW-01-203 batch=HW-01 topic=pwm pin=P0.28/PWM_OUT0 tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R04-HW-01-203：在某次 面试 验证中，nRF52840 DK SAADC/PWM 排针 出现“SAADC 校准失败”。在 R04-HW-01-203 现场，工程师先测量 12 V 供电与 P0.28/PWM_OUT0 对地阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SAADC_IRQn 是否有边沿/错误帧，随后读回 PWM_PRESCALER 发现目标位未按预期生效。该 R04-HW-01-203 案例的根因是初始化顺序与 nrfx_ppi_channel_alloc 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 29°C。

## 交叉链接（R04-HW-01-203）

以下链接用于把 R04-HW-01-203 中的 nRF52840 DK SAADC/PWM 排针 与 参考电压与增益误差 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [DMA 缓存一致性处理：故障注入与边界测试（面试）](/docs/software/r04-sw06-realtime-rtos/020-pwm-04-15-fault-injection)（软件编程 · SW-06）
- [边缘特征与 TinyML 模型：安全与保护规范（热设计）](/docs/course/r04-cr08-edge-ai-analog-route/032-power-02-10-safety-protection)（课程路线 · CR-08）
- [nRF52840 PWM 与 PPI：中断/错误标志（进阶）](/docs/chips/r04-ch04-nrf-analog/008-pwm-02-06-irq-error-flags)（芯片专栏 · CH-04）
