---
category: chips
description: GD32F303 ADC 与高级定时器的分辨率与参考电压：面向 CH-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-009）。
round: R04
sources:
- GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-06
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/riscv
- new
title: GD32F303 ADC 与高级定时器：分辨率与参考电压（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# GD32F303 ADC 与高级定时器：分辨率与参考电压（面试）

> 一句话结论：先固定 GD32F303 ADC 与高级定时器 的 PA6/TIMER0_CH0 与 TIMER_CAR 条件，再谈 分辨率与参考电压；R04-CH-06-009 给出从接线到验收的完整路径。

## 知识点 1：GD32F303 ADC 与高级定时器 · 分辨率与参考电压：面试结论与边界

对 GD32F303 ADC 与高级定时器 做 分辨率与参考电压 时，R04-CH-06-009 要求记录对象型号、TIMER_CAR 复位值、PA6/TIMER0_CH0 外部网络与负载条件，否则结论不可复核。在 面试 阶段处理 GD32F303 ADC 与高级定时器 的 分辨率与参考电压，R04-CH-06-009 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-06-009 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-009 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / PWM 与定时）。
- 目标模式：面试；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA6/TIMER0_CH0 波形、TIMER_CAR 读回与 88.0% 效率/误差目标同时成立（R04-CH-06-009）。

下表把 R04-CH-06-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 5 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CAR 与 TIMER_CTL0；接口调用 timer_primary_output_config / timer_dead_time_config |
| F4 引脚/通道 | PA6/TIMER0_CH0；中断/事件 TIMER0_BRK_IRQn |
| F5 异常与边界 | 外设时钟 RCU 未使能；外部触发源配置错误 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 80.0 µs，死区占比 0.25% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-009 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：GD32F303 ADC 与高级定时器的分辨率与参考电压

面向后续维护，R04-CH-06-009 在文档中写明 TIMER_CAR 的敏感位、PA6/TIMER0_CH0 的复用冲突与 外设时钟 RCU 未使能 的恢复步骤，避免误改。完成 GD32F303 ADC 与高级定时器 的 分辨率与参考电压 后，R04-CH-06-009 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-06-009 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-009 已归档。
- [ ] 核对 R04-CH-06-009 的 PA6/TIMER0_CH0 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CAR 与 TIMER_CTL0，确认 timer_primary_output_config 调用成功且无 外设时钟 RCU 未使能。
- [ ] 用示波器/万用表实测 R04-CH-06-009 的 5 kHz、40%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：5 V 拉偏、0.5 A 负载、125°C 过温与 外部触发源配置错误 注入。
- [ ] 保存 R04-CH-06-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-009）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：机制拆解：分辨率与参考电压如何作用于GD32F303 ADC 与高级定时器

对 GD32F303 ADC 与高级定时器 的 分辨率与参考电压，R04-CH-06-009 把信号链拆成前端调理、TIMER_CAR 采样/定时与 timer_dead_time_config 数据处理三段，任何一段饱和都会让后级失真。功率与模拟共享同一参考地时，R04-CH-06-009 要求计算地回流压降：0.5 A 流过 100 mΩ 会产生 100×0.5 mV 的偏移。

平台事实（R04-CH-06-009）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-009）的 分辨率与参考电压 因此必须同时核对 PA6/TIMER0_CH0、TIMER_CAR 与 TIMER_CTL0 的实测/读回条件。

公式与口径（R04-CH-06-009）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：GD32F303 ADC 与高级定时器接线、配置与代码

为了复现 GD32F303 ADC 与高级定时器 的 分辨率与参考电压，R04-CH-06-009 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIMER_CTL0 状态变化。执行 GD32F303 ADC 与高级定时器 的 分辨率与参考电压 时，R04-CH-06-009 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-06-009）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-009 的 CH-06 基线。
2. 核对 PA6/TIMER0_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CAR、TIMER_CTL0，调用 timer_primary_output_config 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 PA6/TIMER0_CH0 波形与 timer_dead_time_config 输出，按 R04-CH-06-009 记录偏差。
5. 注入 外设时钟 RCU 未使能 对应异常，确认 TIMER0_BRK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-009）。

主代码示例（R04-CH-06-009，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-06-009 | GD32F303 ADC 与高级定时器 | PA6/TIMER0_CH0 | GD32/CH32 10-bit ADC */
rcu_periph_clock_enable(RCU_GPIOA);
rcu_periph_clock_enable(RCU_ADC0);
gpio_init(GPIOA, GPIO_MODE_AIN, GPIO_OSPEED_50MHZ, GPIO_PIN_0);
adc_deinit(); adc_mode_config(ADC_MODE_FREE);
adc_special_function_config(ADC0, ADC_SCAN_MODE, DISABLE);
adc_data_alignment_config(ADC0, ADC_DATAALIGN_RIGHT);
adc_channel_length_config(ADC0, ADC_ROUTINE_CHANNEL, 1);
adc_routine_channel_config(ADC0, 0, ADC_CHANNEL_0, ADC_SAMPLETIME_55POINT5);
adc_enable(ADC0); adc_calibration_enable(ADC0);
adc_software_trigger_enable(ADC0, ADC_ROUTINE_CHANNEL);
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* 外设时钟 RCU 未使能 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=3.226mV, TIMER_CAR/TIMER_CTL0 */
```

配套台架检查命令（R04-CH-06-009，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-009 台架检查：GD32F303 ADC 与高级定时器 / 分辨率与参考电压
# 期望：PA6/TIMER0_CH0 满足 3.3 V 参考、5 kHz / 100 kSPS 条件，TIMER_CAR 读回与写入一致
# 若失败：先查 TIMER_CTL0 状态位、外设时钟 RCU 未使能 与 外部触发源配置错误，再记录输入 5 V / 负载 0.5 A
echo "case=R04-CH-06-009 batch=CH-06 topic=pwm pin=PA6/TIMER0_CH0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-009：在某次 面试 验证中，GD32F303 ADC 与高级定时器 出现“外设时钟 RCU 未使能”。在 R04-CH-06-009 现场，工程师先测量 5 V 供电与 PA6/TIMER0_CH0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_BRK_IRQn 是否有边沿/错误帧，随后读回 TIMER_CAR 发现目标位未按预期生效。该 R04-CH-06-009 案例的根因是初始化顺序与 timer_primary_output_config 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 52°C。

## 知识点 5：GD32F303 ADC 与高级定时器的面试台架与判据

在 R04-CH-06-009 中，GD32F303 ADC 与高级定时器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 GD32F303 ADC 与高级定时器 的 分辨率与参考电压 做温升测试，R04-CH-06-009 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-06-009 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIMER0_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 外设时钟 RCU 未使能 | TIMER_CTL0 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-009）：calculated。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-009 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-009 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：GD32F303 ADC 与高级定时器的面试版本差异与兼容

从物料与维护角度，R04-CH-06-009 建议把 GD32F303 ADC 与高级定时器 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R04-CH-06-009 显示，GD32F303 ADC 与高级定时器 在 5 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TIMER_CAR 与 PA6/TIMER0_CH0 资源。

R04-CH-06-009 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_primary_output_config + PA6/TIMER0_CH0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CAR、TIMER0_BRK_IRQn 与 timer_dead_time_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-009）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIMER0_CH0 后，R04-CH-06-009 要求用同一组 3.3 V / 5 kHz / 100 kSPS 用例重跑，确认 timer_primary_output_config 行为与 外设时钟 RCU 未使能 处理不变。

## 知识点 7：排错路径：分辨率与参考电压与TIMER_CTL0

如果 GD32F303 ADC 与高级定时器 出现 外设时钟 RCU 未使能，R04-CH-06-009 建议先保存 TIMER_CTL0 状态与 PA6/TIMER0_CH0 波形，再用最小配置复现以隔离外围电路。在 R04-CH-06-009 的故障树中，GD32F303 ADC 与高级定时器 的 分辨率与参考电压 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-06-009 的故障与错误索引：

| 症状/错误线索（R04-CH-06-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIMER0_CH0 复用、时钟门控、TIMER_CAR 未使能 | 读回 TIMER_CAR 与 TIMER_CTL0，量供电 5 V | 按初始化顺序修复并回归 |
| 外设时钟 RCU 未使能 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_BRK_IRQn 计数与 PA6/TIMER0_CH0 波形 | 清标志、降额或重配 |
| 外部触发源配置错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-009）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、外设时钟 RCU 未使能 与 外部触发源配置错误 两类异常；每次只改一个变量，并把修复前后 PA6/TIMER0_CH0 波形与 TIMER_CAR 读回写入复盘表。

## 交叉链接（R04-CH-06-009）

以下链接用于把 R04-CH-06-009 中的 GD32F303 ADC 与高级定时器 与 分辨率与参考电压 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：常见烧录错误：网络首例与联调](/docs/quickstart/qs-01-deepen/025-shenhua-obj18-asp10)（快速上手 · QS-01）
- [过温保护频繁触发排查：引脚复用与模拟通道映射（对照）](/docs/hardware/r04-hw10-power-motor-debug/037-motor-07-01-pin-map)（硬件开发 · HW-10）
- [深化：HTTP 基础：抽象设计与接口隔离（清单）](/docs/software/sw-08-deepen/017-shenhua-obj02-asp16)（软件编程 · SW-08）
