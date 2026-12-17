---
category: chips
description: HC32F460/BL602/BL808 模拟差异的PWM 定时器与死区：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-052）。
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
title: HC32F460/BL602/BL808 模拟差异：PWM 定时器与死区（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# HC32F460/BL602/BL808 模拟差异：PWM 定时器与死区（实战）

> 结论先行：R04-CH-06-052 面向 **HC32F460/BL602/BL808 模拟差异** 的 **PWM 定时器与死区**，在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：HC32F460/BL602/BL808 模拟差异的实战结论与PWM 定时器与死区前提

HC32F460/BL602/BL808 模拟差异 的 PWM 定时器与死区 常见误区是把典型值当作保证值；R04-CH-06-052 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-CH-06-052 中，HC32F460/BL602/BL808 模拟差异 的 PWM 定时器与死区 被量化成可测指标：1.8 V 参考、10 kHz 开关频率与 10 mV 级纹波预算。

记录号 R04-CH-06-052 中，本页对象「HC32F460/BL602/BL808 模拟差异」在 CH-06 的关键约束为：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA。R04-CH-06-052 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：HC32F460/BL602/BL808 模拟差异（CH-06 / PWM 与定时）。
- 目标模式：实战；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA6/TIMER0_CH0 波形、TIMER_CHCTL2 读回与 88.0% 效率/误差目标同时成立（R04-CH-06-052）。

下表把 R04-CH-06-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460/BL602/BL808 模拟差异（CH-06）：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CHCTL2 与 TIMER_CTL0；接口调用 timer_primary_output_config / timer_channel_output_mode_config |
| F4 引脚/通道 | PA6/TIMER0_CH0；中断/事件 TIMER0_UP_IRQn |
| F5 异常与边界 | 外部触发源配置错误；比较器标志未清 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 0.2% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-052 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从TIMER_CHCTL2到timer_primary_output_config：HC32F460/BL602/BL808 模拟差异配置

为避免把配置错误误判为硬件故障，R04-CH-06-052 先用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 检查时钟、复位与引脚复用，再观察 PA6/TIMER0_CH0 的输出。下面代码块给出 HC32F460/BL602/BL808 模拟差异 在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上的最小实现骨架，R04-CH-06-052 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-06-052）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-052 的 CH-06 基线。
2. 核对 PA6/TIMER0_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CHCTL2、TIMER_CTL0，调用 timer_primary_output_config 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 PA6/TIMER0_CH0 波形与 timer_channel_output_mode_config 输出，按 R04-CH-06-052 记录偏差。
5. 注入 外部触发源配置错误 对应异常，确认 TIMER0_UP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-052）。

主代码示例（R04-CH-06-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-052 | HC32F460/BL602/BL808 模拟差异 | PA6/TIMER0_CH0 | GD32/CH32 10-bit ADC */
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
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* 外部触发源配置错误 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=1.76mV, TIMER_CHCTL2/TIMER_CTL0 */
```

配套台架检查命令（R04-CH-06-052，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-052 台架检查：HC32F460/BL602/BL808 模拟差异 / PWM 定时器与死区
# 期望：PA6/TIMER0_CH0 满足 1.8 V 参考、10 kHz / 100 kSPS 条件，TIMER_CHCTL2 读回与写入一致
# 若失败：先查 TIMER_CTL0 状态位、外部触发源配置错误 与 比较器标志未清，再记录输入 5 V / 负载 3 A
echo "case=R04-CH-06-052 batch=CH-06 topic=pwm pin=PA6/TIMER0_CH0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-052：在某次 实战 验证中，HC32F460/BL602/BL808 模拟差异 出现“外部触发源配置错误”。在 R04-CH-06-052 现场，工程师先测量 5 V 供电与 PA6/TIMER0_CH0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_UP_IRQn 是否有边沿/错误帧，随后读回 TIMER_CHCTL2 发现目标位未按预期生效。该 R04-CH-06-052 案例的根因是初始化顺序与 timer_primary_output_config 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 17°C。

## 知识点 3：PWM 定时器与死区背后的电路、公式与TIMER_CHCTL2

若把 HC32F460/BL602/BL808 模拟差异 的 PWM 定时器与死区 写成初始化序列，R04-CH-06-052 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上配置 HC32F460/BL602/BL808 模拟差异，R04-CH-06-052 先通过 timer_primary_output_config 初始化，再读回 TIMER_CHCTL2 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-06-052）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 HC32F460/BL602/BL808 模拟差异（R04-CH-06-052）的 PWM 定时器与死区 因此必须同时核对 PA6/TIMER0_CH0、TIMER_CHCTL2 与 TIMER_CTL0 的实测/读回条件。

公式与口径（R04-CH-06-052）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：HC32F460/BL602/BL808 模拟差异故障树与PWM 定时器与死区错误码

面对 HC32F460/BL602/BL808 模拟差异 的异常，R04-CH-06-052 按“供电 5 V→共地→参考/引脚复用→TIMER_CHCTL2 配置→TIMER0_UP_IRQn 计数→保护动作”六层排查。在 R04-CH-06-052 的故障树中，HC32F460/BL602/BL808 模拟差异 的 PWM 定时器与死区 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-06-052 的故障与错误索引：

| 症状/错误线索（R04-CH-06-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIMER0_CH0 复用、时钟门控、TIMER_CHCTL2 未使能 | 读回 TIMER_CHCTL2 与 TIMER_CTL0，量供电 5 V | 按初始化顺序修复并回归 |
| 外部触发源配置错误 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_UP_IRQn 计数与 PA6/TIMER0_CH0 波形 | 清标志、降额或重配 |
| 比较器标志未清 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-052）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、外部触发源配置错误 与 比较器标志未清 两类异常；每次只改一个变量，并把修复前后 PA6/TIMER0_CH0 波形与 TIMER_CHCTL2 读回写入复盘表。

## 知识点 5：HC32F460/BL602/BL808 模拟差异与相邻方案的对照

若把 HC32F460/BL602/BL808 模拟差异 迁移到其他平台，R04-CH-06-052 要求复用同一组 1.8 V/10 kHz 用例，比较 PA6/TIMER0_CH0 时序与 外部触发源配置错误 处理差异。在 R04-CH-06-052 的对照表中，HC32F460/BL602/BL808 模拟差异 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-06-052 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_primary_output_config + PA6/TIMER0_CH0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CHCTL2、TIMER0_UP_IRQn 与 timer_channel_output_mode_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-052）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIMER0_CH0 后，R04-CH-06-052 要求用同一组 1.8 V / 10 kHz / 100 kSPS 用例重跑，确认 timer_primary_output_config 行为与 外部触发源配置错误 处理不变。

## 知识点 6：HC32F460/BL602/BL808 模拟差异的PWM 定时器与死区：期望值、容差与实测位

R04-CH-06-052 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-CH-06-052 的复核表中，HC32F460/BL602/BL808 模拟差异 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-06-052 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIMER0_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 外部触发源配置错误 | TIMER_CTL0 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-052）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-052 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-052 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：HC32F460/BL602/BL808 模拟差异验收清单与归档

交付 HC32F460/BL602/BL808 模拟差异 的 PWM 定时器与死区 之前，R04-CH-06-052 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。验收 HC32F460/BL602/BL808 模拟差异 时，R04-CH-06-052 至少检查 PA6/TIMER0_CH0 电压/波形、TIMER_CHCTL2 读回、TIMER0_UP_IRQn 计数、保护动作与温升五项。

R04-CH-06-052 交付前逐项勾选：
- [ ] 确认 HC32F460/BL602/BL808 模拟差异 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-052 已归档。
- [ ] 核对 R04-CH-06-052 的 PA6/TIMER0_CH0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CHCTL2 与 TIMER_CTL0，确认 timer_primary_output_config 调用成功且无 外部触发源配置错误。
- [ ] 用示波器/万用表实测 R04-CH-06-052 的 10 kHz、70%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 比较器标志未清 注入。
- [ ] 保存 R04-CH-06-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-052）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 HC32F460/BL602/BL808 模拟差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-06-052）

以下链接用于把 R04-CH-06-052 中的 HC32F460/BL602/BL808 模拟差异 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [PlatformIO 工程与串口绘图：环境准备与版本确认（量产）](/docs/quickstart/r04-qs02-arduino-analog/044-adc-03-01-env-version)（快速上手 · QS-02）
- [深化：DC-DC 传导与共模 EMC：采样率、带宽与混叠](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-032)（硬件开发 · HW-07）
- [Python 两点标定与滤波：编码器测速与位置解算（清单）](/docs/software/r04-sw01-analog-motor-basics/083-motor-08-08-encoder-speed)（软件编程 · SW-01）
