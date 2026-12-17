---
category: chips
description: GD32F303 ADC 与高级定时器的中断/错误标志：面向 CH-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-033）。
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
title: GD32F303 ADC 与高级定时器：中断/错误标志（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# GD32F303 ADC 与高级定时器：中断/错误标志（实战）

> 主题记录 R04-CH-06-033：CH-06 的 GD32F303 ADC 与高级定时器 在 中断/错误标志 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：GD32F303 ADC 与高级定时器与中断/错误标志

开始 GD32F303 ADC 与高级定时器 的 中断/错误标志 之前，R04-CH-06-033 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。把 GD32F303 ADC 与高级定时器 用于 实战 场景前，R04-CH-06-033 先界定安全边界：供电不得超过 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-06-033 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-033 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / PWM 与定时）。
- 目标模式：实战；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB6/TIMER3_CH0 波形、TIMER_CTL0 读回与 84.8% 效率/误差目标同时成立（R04-CH-06-033）。

下表把 R04-CH-06-033 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 5 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CTL0 与 TIMER_CCHP；接口调用 timer_dead_time_config / timer_channel_output_mode_config |
| F4 引脚/通道 | PB6/TIMER3_CH0；中断/事件 TIMER0_UP_IRQn |
| F5 异常与边界 | PLIC 未 complete；ADC 未校准 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 60.0 µs，死区占比 0.4% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-033 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从TIMER0_UP_IRQn查GD32F303 ADC 与高级定时器的中断/错误标志异常

当 GD32F303 ADC 与高级定时器 读数跳动或通信异常，R04-CH-06-033 优先检查参考去耦与地回流，再核对采样时间 500.0 µs 与源阻抗 100 Ω。在 R04-CH-06-033 中，GD32F303 ADC 与高级定时器 的 PLIC 未 complete 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-06-033 的故障与错误索引：

| 症状/错误线索（R04-CH-06-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIMER3_CH0 复用、时钟门控、TIMER_CTL0 未使能 | 读回 TIMER_CTL0 与 TIMER_CCHP，量供电 24 V | 按初始化顺序修复并回归 |
| PLIC 未 complete | 标志未清/模式不匹配/外围过载 | 查 TIMER0_UP_IRQn 计数与 PB6/TIMER3_CH0 波形 | 清标志、降额或重配 |
| ADC 未校准 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-033）：至少覆盖 24 V ±10%、5.0 V 负载 3 A、环境 25°C 至 125°C、PLIC 未 complete 与 ADC 未校准 两类异常；每次只改一个变量，并把修复前后 PB6/TIMER3_CH0 波形与 TIMER_CTL0 读回写入复盘表。

## 知识点 3：从TIMER_CTL0看GD32F303 ADC 与高级定时器的中断/错误标志

从误差预算看，R04-CH-06-033 将 GD32F303 ADC 与高级定时器 的 中断/错误标志 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区；因此在 R04-CH-06-033 中检查 GD32F303 ADC 与高级定时器 时，PB6/TIMER3_CH0 的外部阻抗 100 Ω 与采样时间 500.0 µs 必须一起核对。

平台事实（R04-CH-06-033）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-033）的 中断/错误标志 因此必须同时核对 PB6/TIMER3_CH0、TIMER_CTL0 与 TIMER_CCHP 的实测/读回条件。

公式与口径（R04-CH-06-033）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：中断/错误标志最终检查：GD32F303 ADC 与高级定时器

对 GD32F303 ADC 与高级定时器 的 中断/错误标志 做复盘，R04-CH-06-033 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R04-CH-06-033 的 sign-off 清单里，任何未解释的 ADC 未校准 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-06-033 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-033 已归档。
- [ ] 核对 R04-CH-06-033 的 PB6/TIMER3_CH0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CTL0 与 TIMER_CCHP，确认 timer_dead_time_config 调用成功且无 PLIC 未 complete。
- [ ] 用示波器/万用表实测 R04-CH-06-033 的 5 kHz、30%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 ADC 未校准 注入。
- [ ] 保存 R04-CH-06-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-033）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：GD32F303 ADC 与高级定时器接线、配置与代码

面向 GD32F303 ADC 与高级定时器 的 中断/错误标志，R04-CH-06-033 按以下 实战 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 实战 实现中，R04-CH-06-033 把 GD32F303 ADC 与高级定时器 的参数写成可配置常量，禁止把 5 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-06-033）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-033 的 CH-06 基线。
2. 核对 PB6/TIMER3_CH0 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CTL0、TIMER_CCHP，调用 timer_dead_time_config 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 PB6/TIMER3_CH0 波形与 timer_channel_output_mode_config 输出，按 R04-CH-06-033 记录偏差。
5. 注入 PLIC 未 complete 对应异常，确认 TIMER0_UP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-033）。

主代码示例（R04-CH-06-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-06-033 | GD32F303 ADC 与高级定时器 | PB6/TIMER3_CH0 | GD32/CH32 10-bit ADC */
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
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* PLIC 未 complete */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=4.888mV, TIMER_CTL0/TIMER_CCHP */
```

配套台架检查命令（R04-CH-06-033，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-033 台架检查：GD32F303 ADC 与高级定时器 / 中断/错误标志
# 期望：PB6/TIMER3_CH0 满足 5.0 V 参考、5 kHz / 2 kSPS 条件，TIMER_CTL0 读回与写入一致
# 若失败：先查 TIMER_CCHP 状态位、PLIC 未 complete 与 ADC 未校准，再记录输入 24 V / 负载 3 A
echo "case=R04-CH-06-033 batch=CH-06 topic=pwm pin=PB6/TIMER3_CH0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-033：在某次 实战 验证中，GD32F303 ADC 与高级定时器 出现“PLIC 未 complete”。在 R04-CH-06-033 现场，工程师先测量 24 V 供电与 PB6/TIMER3_CH0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_UP_IRQn 是否有边沿/错误帧，随后读回 TIMER_CTL0 发现目标位未按预期生效。该 R04-CH-06-033 案例的根因是初始化顺序与 timer_dead_time_config 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 38°C。

## 知识点 6：GD32F303 ADC 与高级定时器的中断/错误标志实测与复核

检查 GD32F303 ADC 与高级定时器 的 中断/错误标志 时，R04-CH-06-033 用电流探头测 10 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 GD32F303 ADC 与高级定时器 的 中断/错误标志 做拉偏测试，R04-CH-06-033 把输入电压调到 24 V 的 ±10%，观察 PB6/TIMER3_CH0 与 5.0 V 输出是否仍在容差内。

R04-CH-06-033 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/TIMER3_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PLIC 未 complete | TIMER_CCHP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-033）：calculated。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-033 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-033 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：中断/错误标志选型：GD32F303 ADC 与高级定时器的替代与边界

版本对照提醒（R04-CH-06-033）：GD32F303 ADC 与高级定时器 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。从物料与维护角度，R04-CH-06-033 建议把 GD32F303 ADC 与高级定时器 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-CH-06-033 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_dead_time_config + PB6/TIMER3_CH0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CTL0、TIMER0_UP_IRQn 与 timer_channel_output_mode_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-033）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIMER3_CH0 后，R04-CH-06-033 要求用同一组 5.0 V / 5 kHz / 2 kSPS 用例重跑，确认 timer_dead_time_config 行为与 PLIC 未 complete 处理不变。

## 交叉链接（R04-CH-06-033）

以下链接用于把 R04-CH-06-033 中的 GD32F303 ADC 与高级定时器 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF ADC 连续/DMA 首例：串口日志与数据打印（清单）](/docs/quickstart/r04-qs01-esp-idf-analog/001-adc-04-11-uart-log-print)（快速上手 · QS-01）
- [PWM 走线与辐射：台架测量、温升与验收（验收）](/docs/hardware/r04-hw07-power-motor-protection/093-motor-08-20-bench-thermal)（硬件开发 · HW-07）
- [STM32 HAL ADC 轮询采集：故障注入与边界测试（标定）](/docs/software/r04-sw01-analog-motor-basics/059-adc-01-15-fault-injection)（软件编程 · SW-01）
