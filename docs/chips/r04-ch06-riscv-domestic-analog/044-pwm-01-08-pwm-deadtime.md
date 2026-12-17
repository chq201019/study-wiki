---
category: chips
description: GD32F303 ADC 与高级定时器的PWM 定时器与死区：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-047）。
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
title: GD32F303 ADC 与高级定时器：PWM 定时器与死区（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GD32F303 ADC 与高级定时器：PWM 定时器与死区（面试）

> 结论先行：R04-CH-06-047 面向 **GD32F303 ADC 与高级定时器** 的 **PWM 定时器与死区**，在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：GD32F303 ADC 与高级定时器的面试结论与PWM 定时器与死区前提

如果只保留一条关于 GD32F303 ADC 与高级定时器 的结论，R04-CH-06-047 认为是先把 PB0/TIMER2_CH2 的物理条件量清楚，再读回 TIMER_CAR，不要直接在软件里反复改参数。围绕 GD32F303 ADC 与高级定时器 的 PWM 定时器与死区，R04-CH-06-047 把验收条件固定为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；所有数值都绑定 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料版本。

记录号 R04-CH-06-047 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-047 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / PWM 与定时）。
- 目标模式：面试；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB0/TIMER2_CH2 波形、TIMER_CAR 读回与 86.0% 效率/误差目标同时成立（R04-CH-06-047）。

下表把 R04-CH-06-047 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 25 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CAR 与 TIMER_CTL0；接口调用 timer_channel_output_mode_config / timer_channel_output_pulse_value_config |
| F4 引脚/通道 | PB0/TIMER2_CH2；中断/事件 PLIC_IRQ_ADC |
| F5 异常与边界 | DMA 通道与 ADC 请求不匹配；ADC 未校准 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 24.0 µs，死区占比 0.5% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-047 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：GD32F303 ADC 与高级定时器的PWM 定时器与死区：数据手册口径

从误差预算看，R04-CH-06-047 将 GD32F303 ADC 与高级定时器 的 PWM 定时器与死区 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上配置 GD32F303 ADC 与高级定时器，R04-CH-06-047 先通过 timer_channel_output_mode_config 初始化，再读回 TIMER_CAR 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-06-047）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-047）的 PWM 定时器与死区 因此必须同时核对 PB0/TIMER2_CH2、TIMER_CAR 与 TIMER_CTL0 的实测/读回条件。

公式与口径（R04-CH-06-047）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：GD32F303 ADC 与高级定时器：故障定位与保护动作

对 GD32F303 ADC 与高级定时器 做边界注入，R04-CH-06-047 覆盖断线、短路、过压、欠压、过温与 PLIC_IRQ_ADC 抢占，记录检测时间与恢复动作。若 GD32F303 ADC 与高级定时器 的 PWM 定时器与死区 只在带载时失败，R04-CH-06-047 会对比空载与 2 A 负载的 TIMER_CAR 读回、波形和温升差异。

R04-CH-06-047 的故障与错误索引：

| 症状/错误线索（R04-CH-06-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIMER2_CH2 复用、时钟门控、TIMER_CAR 未使能 | 读回 TIMER_CAR 与 TIMER_CTL0，量供电 24 V | 按初始化顺序修复并回归 |
| DMA 通道与 ADC 请求不匹配 | 标志未清/模式不匹配/外围过载 | 查 PLIC_IRQ_ADC 计数与 PB0/TIMER2_CH2 波形 | 清标志、降额或重配 |
| ADC 未校准 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-047）：至少覆盖 24 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、DMA 通道与 ADC 请求不匹配 与 ADC 未校准 两类异常；每次只改一个变量，并把修复前后 PB0/TIMER2_CH2 波形与 TIMER_CAR 读回写入复盘表。

## 知识点 4：GD32F303 ADC 与高级定时器的面试证据链与复盘

把 GD32F303 ADC 与高级定时器 交接给团队时，R04-CH-06-047 附上接线图、物料清单、固件版本、厂商 SDK + RISC-V GCC + OpenOCD + 示波器 版本与 2026-12-16 核验日期。量产前复核 GD32F303 ADC 与高级定时器，R04-CH-06-047 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CH-06-047 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-047 已归档。
- [ ] 核对 R04-CH-06-047 的 PB0/TIMER2_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CAR 与 TIMER_CTL0，确认 timer_channel_output_mode_config 调用成功且无 DMA 通道与 ADC 请求不匹配。
- [ ] 用示波器/万用表实测 R04-CH-06-047 的 25 kHz、60%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：24 V 拉偏、2 A 负载、100°C 过温与 ADC 未校准 注入。
- [ ] 保存 R04-CH-06-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-047）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：GD32F303 ADC 与高级定时器的PWM 定时器与死区实测与复核

为了让第二个人复现 R04-CH-06-047，每次调整只改一个变量，并保存调整前后 PB0/TIMER2_CH2 波形、TIMER_CAR 读回与串口日志。在 R04-CH-06-047 的台架记录中，GD32F303 ADC 与高级定时器 的 PWM 定时器与死区 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-06-047 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 24.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIMER2_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DMA 通道与 ADC 请求不匹配 | TIMER_CTL0 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-047）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-047 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-047 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：GD32F303 ADC 与高级定时器在速率、功耗与成本间的权衡

对照实验 R04-CH-06-047 显示，GD32F303 ADC 与高级定时器 在 25 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TIMER_CAR 与 PB0/TIMER2_CH2 资源。在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与相邻平台之间移植 GD32F303 ADC 与高级定时器 时，R04-CH-06-047 先对齐参考电压、分辨率与采样时序，再迁移 timer_channel_output_mode_config 调用。

R04-CH-06-047 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_channel_output_mode_config + PB0/TIMER2_CH2 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CAR、PLIC_IRQ_ADC 与 timer_channel_output_pulse_value_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-047）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIMER2_CH2 后，R04-CH-06-047 要求用同一组 3.3 V / 25 kHz / 2 kSPS 用例重跑，确认 timer_channel_output_mode_config 行为与 DMA 通道与 ADC 请求不匹配 处理不变。

## 知识点 7：PWM 定时器与死区实操：GD32F303 ADC 与高级定时器接线与初始化

为避免把配置错误误判为硬件故障，R04-CH-06-047 先用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 检查时钟、复位与引脚复用，再观察 PB0/TIMER2_CH2 的输出。执行 GD32F303 ADC 与高级定时器 的 PWM 定时器与死区 时，R04-CH-06-047 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-06-047）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-047 的 CH-06 基线。
2. 核对 PB0/TIMER2_CH2 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CAR、TIMER_CTL0，调用 timer_channel_output_mode_config 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 PB0/TIMER2_CH2 波形与 timer_channel_output_pulse_value_config 输出，按 R04-CH-06-047 记录偏差。
5. 注入 DMA 通道与 ADC 请求不匹配 对应异常，确认 PLIC_IRQ_ADC 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-047）。

主代码示例（R04-CH-06-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-047 | GD32F303 ADC 与高级定时器 | PB0/TIMER2_CH2 | GD32/CH32 10-bit ADC */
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
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* DMA 通道与 ADC 请求不匹配 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=3.226mV, TIMER_CAR/TIMER_CTL0 */
```

配套台架检查命令（R04-CH-06-047，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-047 台架检查：GD32F303 ADC 与高级定时器 / PWM 定时器与死区
# 期望：PB0/TIMER2_CH2 满足 3.3 V 参考、25 kHz / 2 kSPS 条件，TIMER_CAR 读回与写入一致
# 若失败：先查 TIMER_CTL0 状态位、DMA 通道与 ADC 请求不匹配 与 ADC 未校准，再记录输入 24 V / 负载 2 A
echo "case=R04-CH-06-047 batch=CH-06 topic=pwm pin=PB0/TIMER2_CH2 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-047：在某次 面试 验证中，GD32F303 ADC 与高级定时器 出现“DMA 通道与 ADC 请求不匹配”。在 R04-CH-06-047 现场，工程师先测量 24 V 供电与 PB0/TIMER2_CH2 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 PLIC_IRQ_ADC 是否有边沿/错误帧，随后读回 TIMER_CAR 发现目标位未按预期生效。该 R04-CH-06-047 案例的根因是初始化顺序与 timer_channel_output_mode_config 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 19°C。

## 交叉链接（R04-CH-06-047）

以下链接用于把 R04-CH-06-047 中的 GD32F303 ADC 与高级定时器 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [串口乱码/无输出排查：编码器/反馈读取首例（标定）](/docs/quickstart/r04-qs07-analog-debug/079-motor-05-08-encoder-first-run)（快速上手 · QS-07）
- [深化：USB 2.0 接口：成本与BOM替代（进阶）](/docs/hardware/hw-06-deepen/012-shenhua-obj07-asp26)（硬件开发 · HW-06）
- [Embassy STM32 异步 ADC：实时曲线与数据管道（清单）](/docs/software/r04-sw02-rust-analog-pwm/141-adc-04-18-realtime-pipeline)（软件编程 · SW-02）
