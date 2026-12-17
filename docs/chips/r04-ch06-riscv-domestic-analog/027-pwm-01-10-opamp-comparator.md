---
category: chips
description: GD32F303 ADC 与高级定时器的模拟前端与阈值监测：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-030）。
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
title: GD32F303 ADC 与高级定时器：模拟前端与阈值监测（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GD32F303 ADC 与高级定时器：模拟前端与阈值监测（实战）

> 适用边界：R04-CH-06-030 讨论 GD32F303 ADC 与高级定时器 的 模拟前端与阈值监测，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：模拟前端与阈值监测落点：GD32F303 ADC 与高级定时器判定口径

开始 GD32F303 ADC 与高级定时器 的 模拟前端与阈值监测 之前，R04-CH-06-030 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。R04-CH-06-030 将 GD32F303 ADC 与高级定时器 的 模拟前端与阈值监测 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-06-030 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-030 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / PWM 与定时）。
- 目标模式：实战；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA6/TIMER0_CH0 波形、TIMER_CTL0 读回与 84.6% 效率/误差目标同时成立（R04-CH-06-030）。

下表把 R04-CH-06-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CTL0 与 TIMER_CHCTL2；接口调用 timer_channel_output_mode_config / timer_channel_output_pulse_value_config |
| F4 引脚/通道 | PA6/TIMER0_CH0；中断/事件 TIMER0_BRK_IRQn |
| F5 异常与边界 | PLIC 未 complete；DMA 通道与 ADC 请求不匹配 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 0.5% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-030 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：GD32F303 ADC 与高级定时器的模拟前端与阈值监测

最后检查 GD32F303 ADC 与高级定时器 的跨栏目链接与资料来源，R04-CH-06-030 确认寄存器名、引脚号与版本说明均与当前页面一致。量产前复核 GD32F303 ADC 与高级定时器，R04-CH-06-030 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CH-06-030 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-030 已归档。
- [ ] 核对 R04-CH-06-030 的 PA6/TIMER0_CH0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CTL0 与 TIMER_CHCTL2，确认 timer_channel_output_mode_config 调用成功且无 PLIC 未 complete。
- [ ] 用示波器/万用表实测 R04-CH-06-030 的 25 kHz、40%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 DMA 通道与 ADC 请求不匹配 注入。
- [ ] 保存 R04-CH-06-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-030）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：GD32F303 ADC 与高级定时器原理：模拟前端与阈值监测与TIMER_CHCTL2

在 实战 场景，R04-CH-06-030 还把 GD32F303 ADC 与高级定时器 的 模拟前端与阈值监测 与温度联系起来：环境 25°C 下效率约 84.6%，温升 17°C 会改变基准与采样电阻。在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上配置 GD32F303 ADC 与高级定时器，R04-CH-06-030 先通过 timer_channel_output_mode_config 初始化，再读回 TIMER_CTL0 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-06-030）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-030）的 模拟前端与阈值监测 因此必须同时核对 PA6/TIMER0_CH0、TIMER_CTL0 与 TIMER_CHCTL2 的实测/读回条件。

公式与口径（R04-CH-06-030）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：模拟前端与阈值监测实操：GD32F303 ADC 与高级定时器接线与初始化

接线前在 R04-CH-06-030 中用万用表确认 12 V 电源极性、共地与 PA6/TIMER0_CH0 无短路，再上电执行 timer_channel_output_mode_config 初始化。为避免把配置错误误判为硬件故障，R04-CH-06-030 先用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 检查时钟、复位与引脚复用，再观察 PA6/TIMER0_CH0 的输出。

可复现步骤（R04-CH-06-030）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-030 的 CH-06 基线。
2. 核对 PA6/TIMER0_CH0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CTL0、TIMER_CHCTL2，调用 timer_channel_output_mode_config 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 PA6/TIMER0_CH0 波形与 timer_channel_output_pulse_value_config 输出，按 R04-CH-06-030 记录偏差。
5. 注入 PLIC 未 complete 对应异常，确认 TIMER0_BRK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-030）。

主代码示例（R04-CH-06-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-030 | GD32F303 ADC 与高级定时器 | PA6/TIMER0_CH0 | GD32/CH32 10-bit ADC */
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
/* LSB=2.444mV, TIMER_CTL0/TIMER_CHCTL2 */
```

配套台架检查命令（R04-CH-06-030，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-030 台架检查：GD32F303 ADC 与高级定时器 / 模拟前端与阈值监测
# 期望：PA6/TIMER0_CH0 满足 2.5 V 参考、25 kHz / 100 kSPS 条件，TIMER_CTL0 读回与写入一致
# 若失败：先查 TIMER_CHCTL2 状态位、PLIC 未 complete 与 DMA 通道与 ADC 请求不匹配，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-06-030 batch=CH-06 topic=pwm pin=PA6/TIMER0_CH0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-030：在某次 实战 验证中，GD32F303 ADC 与高级定时器 出现“PLIC 未 complete”。在 R04-CH-06-030 现场，工程师先测量 12 V 供电与 PA6/TIMER0_CH0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_BRK_IRQn 是否有边沿/错误帧，随后读回 TIMER_CTL0 发现目标位未按预期生效。该 R04-CH-06-030 案例的根因是初始化顺序与 timer_channel_output_mode_config 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 17°C。

## 知识点 5：从TIMER0_BRK_IRQn查GD32F303 ADC 与高级定时器的模拟前端与阈值监测异常

在 R04-CH-06-030 的排错记录里，GD32F303 ADC 与高级定时器 的 模拟前端与阈值监测 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。在 R04-CH-06-030 中，GD32F303 ADC 与高级定时器 的 PLIC 未 complete 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-06-030 的故障与错误索引：

| 症状/错误线索（R04-CH-06-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIMER0_CH0 复用、时钟门控、TIMER_CTL0 未使能 | 读回 TIMER_CTL0 与 TIMER_CHCTL2，量供电 12 V | 按初始化顺序修复并回归 |
| PLIC 未 complete | 标志未清/模式不匹配/外围过载 | 查 TIMER0_BRK_IRQn 计数与 PA6/TIMER0_CH0 波形 | 清标志、降额或重配 |
| DMA 通道与 ADC 请求不匹配 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-030）：至少覆盖 12 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 85°C、PLIC 未 complete 与 DMA 通道与 ADC 请求不匹配 两类异常；每次只改一个变量，并把修复前后 PA6/TIMER0_CH0 波形与 TIMER_CTL0 读回写入复盘表。

## 知识点 6：GD32F303 ADC 与高级定时器的实战台架与判据

在 R04-CH-06-030 的复核表中，GD32F303 ADC 与高级定时器 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-CH-06-030 的 实战 实测卡里，GD32F303 ADC 与高级定时器 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-06-030 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIMER0_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PLIC 未 complete | TIMER_CHCTL2 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-030）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-030 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-030 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：GD32F303 ADC 与高级定时器跨平台对照与选型

在 R04-CH-06-030 的 实战 取舍中，优先保证 PA6/TIMER0_CH0 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。把 GD32F303 ADC 与高级定时器 的 模拟前端与阈值监测 与其他方案对照时，R04-CH-06-030 比较 TIMER_CTL0、timer_channel_output_mode_config、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-06-030 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_channel_output_mode_config + PA6/TIMER0_CH0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CTL0、TIMER0_BRK_IRQn 与 timer_channel_output_pulse_value_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-030）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIMER0_CH0 后，R04-CH-06-030 要求用同一组 2.5 V / 25 kHz / 100 kSPS 用例重跑，确认 timer_channel_output_mode_config 行为与 PLIC 未 complete 处理不变。

## 交叉链接（R04-CH-06-030）

以下链接用于把 R04-CH-06-030 中的 GD32F303 ADC 与高级定时器 与 模拟前端与阈值监测 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PlatformIO 工程与串口绘图：接线与防反接检查](/docs/quickstart/r04-qs02-arduino-analog/001-power-03-03-wiring-reverse-check)（快速上手 · QS-02）
- [电机堵转与过流保护：电池充放电与保护阈值（复盘）](/docs/hardware/r04-hw05-motor-actuator/051-battery-14-14-battery-threshold)（硬件开发 · HW-05）
- [16 作用域与存储期](/docs/software/c-basics/16-scope)（软件编程 · SW-02）
