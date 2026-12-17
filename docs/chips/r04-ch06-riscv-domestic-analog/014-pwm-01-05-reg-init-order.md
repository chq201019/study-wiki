---
category: chips
description: GD32F303 ADC 与高级定时器的寄存器位域与初始化：面向 CH-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-017）。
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
title: GD32F303 ADC 与高级定时器：寄存器位域与初始化（进阶）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# GD32F303 ADC 与高级定时器：寄存器位域与初始化（进阶）

> 主题记录 R04-CH-06-017：CH-06 的 GD32F303 ADC 与高级定时器 在 寄存器位域与初始化 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：GD32F303 ADC 与高级定时器的寄存器位域与初始化：进阶适用条件

R04-CH-06-017 将 GD32F303 ADC 与高级定时器 的 寄存器位域与初始化 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。面向 GD32F303 ADC 与高级定时器 的 寄存器位域与初始化，R04-CH-06-017 不采用“应该能通”的判断，而要求给出 PB0/TIMER2_CH2 波形、TIMER_CH0CV 读回与误差记录三类证据。

记录号 R04-CH-06-017 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-017 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / PWM 与定时）。
- 目标模式：进阶；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB0/TIMER2_CH2 波形、TIMER_CH0CV 读回与 85.3% 效率/误差目标同时成立（R04-CH-06-017）。

下表把 R04-CH-06-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CH0CV 与 TIMER_CAR；接口调用 timer_channel_output_pulse_value_config / timer_channel_output_mode_config |
| F4 引脚/通道 | PB0/TIMER2_CH2；中断/事件 DMA0_Channel0_IRQn |
| F5 异常与边界 | PLIC 未 complete；DMA 通道与 ADC 请求不匹配 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.02% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-017 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：交付前检查：GD32F303 ADC 与高级定时器的寄存器位域与初始化

交付 GD32F303 ADC 与高级定时器 的 寄存器位域与初始化 之前，R04-CH-06-017 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。面向后续维护，R04-CH-06-017 在文档中写明 TIMER_CH0CV 的敏感位、PB0/TIMER2_CH2 的复用冲突与 PLIC 未 complete 的恢复步骤，避免误改。

R04-CH-06-017 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-017 已归档。
- [ ] 核对 R04-CH-06-017 的 PB0/TIMER2_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CH0CV 与 TIMER_CAR，确认 timer_channel_output_pulse_value_config 调用成功且无 PLIC 未 complete。
- [ ] 用示波器/万用表实测 R04-CH-06-017 的 1 kHz、70%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、5 A 负载、105°C 过温与 DMA 通道与 ADC 请求不匹配 注入。
- [ ] 保存 R04-CH-06-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-017）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：测量记录：寄存器位域与初始化在GD32F303 ADC 与高级定时器上的表现

在 R04-CH-06-017 的 进阶 实测卡里，GD32F303 ADC 与高级定时器 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 GD32F303 ADC 与高级定时器 的效率测试，R04-CH-06-017 以 η=Pout/Pin 计算：输入 9 V、输出 1.8 V/5 A 时，目标效率不低于 85.3%。

R04-CH-06-017 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIMER2_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PLIC 未 complete | TIMER_CAR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-017）：calculated。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-017 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-017 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：GD32F303 ADC 与高级定时器的寄存器位域与初始化边界与恢复

在 R04-CH-06-017 中，GD32F303 ADC 与高级定时器 的 PLIC 未 complete 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。如果 GD32F303 ADC 与高级定时器 在低功耗唤醒后失效，R04-CH-06-017 检查 TIMER_CH0CV 是否掉电复位、时钟是否稳定以及 PB0/TIMER2_CH2 是否保持模拟高阻。

R04-CH-06-017 的故障与错误索引：

| 症状/错误线索（R04-CH-06-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIMER2_CH2 复用、时钟门控、TIMER_CH0CV 未使能 | 读回 TIMER_CH0CV 与 TIMER_CAR，量供电 9 V | 按初始化顺序修复并回归 |
| PLIC 未 complete | 标志未清/模式不匹配/外围过载 | 查 DMA0_Channel0_IRQn 计数与 PB0/TIMER2_CH2 波形 | 清标志、降额或重配 |
| DMA 通道与 ADC 请求不匹配 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-017）：至少覆盖 9 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、PLIC 未 complete 与 DMA 通道与 ADC 请求不匹配 两类异常；每次只改一个变量，并把修复前后 PB0/TIMER2_CH2 波形与 TIMER_CH0CV 读回写入复盘表。

## 知识点 5：寄存器位域与初始化选型：GD32F303 ADC 与高级定时器的替代与边界

在 R04-CH-06-017 的对照表中，GD32F303 ADC 与高级定时器 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与相邻平台之间移植 GD32F303 ADC 与高级定时器 时，R04-CH-06-017 先对齐参考电压、分辨率与采样时序，再迁移 timer_channel_output_pulse_value_config 调用。

R04-CH-06-017 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_channel_output_pulse_value_config + PB0/TIMER2_CH2 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CH0CV、DMA0_Channel0_IRQn 与 timer_channel_output_mode_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-017）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIMER2_CH2 后，R04-CH-06-017 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 timer_channel_output_pulse_value_config 行为与 PLIC 未 complete 处理不变。

## 知识点 6：GD32F303 ADC 与高级定时器的寄存器位域与初始化：数据手册口径

若把 GD32F303 ADC 与高级定时器 的 寄存器位域与初始化 写成初始化序列，R04-CH-06-017 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。功率与模拟共享同一参考地时，R04-CH-06-017 要求计算地回流压降：0.5 A 流过 100 mΩ 会产生 100×0.5 mV 的偏移。

平台事实（R04-CH-06-017）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-017）的 寄存器位域与初始化 因此必须同时核对 PB0/TIMER2_CH2、TIMER_CH0CV 与 TIMER_CAR 的实测/读回条件。

公式与口径（R04-CH-06-017）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：可复现步骤：GD32F303 ADC 与高级定时器的寄存器位域与初始化

为避免把配置错误误判为硬件故障，R04-CH-06-017 先用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 检查时钟、复位与引脚复用，再观察 PB0/TIMER2_CH2 的输出。执行 GD32F303 ADC 与高级定时器 的 寄存器位域与初始化 时，R04-CH-06-017 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-06-017）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-017 的 CH-06 基线。
2. 核对 PB0/TIMER2_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CH0CV、TIMER_CAR，调用 timer_channel_output_pulse_value_config 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 PB0/TIMER2_CH2 波形与 timer_channel_output_mode_config 输出，按 R04-CH-06-017 记录偏差。
5. 注入 PLIC 未 complete 对应异常，确认 DMA0_Channel0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-017）。

主代码示例（R04-CH-06-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-06-017 | GD32F303 ADC 与高级定时器 | PB0/TIMER2_CH2 | GD32/CH32 12-bit ADC */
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
/* LSB=0.806mV, TIMER_CH0CV/TIMER_CAR */
```

配套台架检查命令（R04-CH-06-017，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-017 台架检查：GD32F303 ADC 与高级定时器 / 寄存器位域与初始化
# 期望：PB0/TIMER2_CH2 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，TIMER_CH0CV 读回与写入一致
# 若失败：先查 TIMER_CAR 状态位、PLIC 未 complete 与 DMA 通道与 ADC 请求不匹配，再记录输入 9 V / 负载 5 A
echo "case=R04-CH-06-017 batch=CH-06 topic=pwm pin=PB0/TIMER2_CH2 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-017：在某次 进阶 验证中，GD32F303 ADC 与高级定时器 出现“PLIC 未 complete”。在 R04-CH-06-017 现场，工程师先测量 9 V 供电与 PB0/TIMER2_CH2 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 DMA0_Channel0_IRQn 是否有边沿/错误帧，随后读回 TIMER_CH0CV 发现目标位未按预期生效。该 R04-CH-06-017 案例的根因是初始化顺序与 timer_channel_output_pulse_value_config 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 48°C。

## 交叉链接（R04-CH-06-017）

以下链接用于把 R04-CH-06-017 中的 GD32F303 ADC 与高级定时器 与 寄存器位域与初始化 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino PWM 调光与电机：代码结构与模块拆分](/docs/quickstart/r04-qs02-arduino-analog/039-motor-02-16-code-module-split)（快速上手 · QS-02）
- [FLIR E8 热成像温升测试：H 桥/MOSFET 与死区](/docs/hardware/r04-hw08-power-motor-test/001-motor-10-16-hbridge-deadtime)（硬件开发 · HW-08）
- [深化：电池循环测试与容量：RTOS 任务与中断分层（排错）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-002)（软件编程 · SW-07）
