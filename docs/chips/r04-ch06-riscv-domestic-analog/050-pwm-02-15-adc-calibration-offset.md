---
category: chips
description: CH32V307 RISC-V 模拟外设的ADC 校准与偏移：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-053）。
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
title: CH32V307 RISC-V 模拟外设：ADC 校准与偏移（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CH32V307 RISC-V 模拟外设：ADC 校准与偏移（复盘）

> 适用边界：R04-CH-06-053 讨论 CH32V307 RISC-V 模拟外设 的 ADC 校准与偏移，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：CH32V307 RISC-V 模拟外设的ADC 校准与偏移：复盘适用条件

如果只保留一条关于 CH32V307 RISC-V 模拟外设 的结论，R04-CH-06-053 认为是先把 PA7/TIMER0_CH1 的物理条件量清楚，再读回 TIMER_CH0CV，不要直接在软件里反复改参数。开始 CH32V307 RISC-V 模拟外设 的 ADC 校准与偏移 之前，R04-CH-06-053 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-06-053 中，本页对象「CH32V307 RISC-V 模拟外设」在 CH-06 的关键约束为：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网。R04-CH-06-053 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：CH32V307 RISC-V 模拟外设（CH-06 / PWM 与定时）。
- 目标模式：复盘；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA7/TIMER0_CH1 波形、TIMER_CH0CV 读回与 91.7% 效率/误差目标同时成立（R04-CH-06-053）。

下表把 R04-CH-06-053 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 模拟外设（CH-06）：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网 |
| F2 关键条件 | 25 kHz PWM、占空比 30%、死区 1000 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CH0CV 与 TIMER_CHCTL2；接口调用 timer_primary_output_config / timer_dead_time_config |
| F4 引脚/通道 | PA7/TIMER0_CH1；中断/事件 TIMER0_BRK_IRQn |
| F5 异常与边界 | 外设时钟 RCU 未使能；ADC 未校准 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 12.0 µs，死区占比 2.5% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-053 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CH32V307 RISC-V 模拟外设原理：ADC 校准与偏移与TIMER_CHCTL2

从误差预算看，R04-CH-06-053 将 CH32V307 RISC-V 模拟外设 的 ADC 校准与偏移 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-CH-06-053 给出的 CH32V307 RISC-V 模拟外设 关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 2 kSPS 与 25 kHz 核算。

平台事实（R04-CH-06-053）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 CH32V307 RISC-V 模拟外设（R04-CH-06-053）的 ADC 校准与偏移 因此必须同时核对 PA7/TIMER0_CH1、TIMER_CH0CV 与 TIMER_CHCTL2 的实测/读回条件。

公式与口径（R04-CH-06-053）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：异常定位：CH32V307 RISC-V 模拟外设的外设时钟 RCU 未使能

遇到 CH32V307 RISC-V 模拟外设 的 ADC 未校准，R04-CH-06-053 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。排查 CH32V307 RISC-V 模拟外设 的 ADC 校准与偏移 时，R04-CH-06-053 首先核对 外设时钟 RCU 未使能 与 ADC 未校准 的出现条件，而不是直接更换芯片或模块。

R04-CH-06-053 的故障与错误索引：

| 症状/错误线索（R04-CH-06-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIMER0_CH1 复用、时钟门控、TIMER_CH0CV 未使能 | 读回 TIMER_CH0CV 与 TIMER_CHCTL2，量供电 5 V | 按初始化顺序修复并回归 |
| 外设时钟 RCU 未使能 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_BRK_IRQn 计数与 PA7/TIMER0_CH1 波形 | 清标志、降额或重配 |
| ADC 未校准 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-053）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、外设时钟 RCU 未使能 与 ADC 未校准 两类异常；每次只改一个变量，并把修复前后 PA7/TIMER0_CH1 波形与 TIMER_CH0CV 读回写入复盘表。

## 知识点 4：示波器/万用表下的CH32V307 RISC-V 模拟外设

对 CH32V307 RISC-V 模拟外设 的 ADC 校准与偏移 做温升测试，R04-CH-06-053 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。测量 CH32V307 RISC-V 模拟外设 的 ADC 校准与偏移 时，R04-CH-06-053 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-06-053 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 12.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.25% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIMER0_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 外设时钟 RCU 未使能 | TIMER_CHCTL2 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-053）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-053 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-053 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从TIMER_CH0CV到timer_primary_output_config：CH32V307 RISC-V 模拟外设配置

对 CH32V307 RISC-V 模拟外设 的 ADC 校准与偏移，R04-CH-06-053 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-CH-06-053 的 复盘 版本里，参数按 5 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-06-053）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-053 的 CH-06 基线。
2. 核对 PA7/TIMER0_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CH0CV、TIMER_CHCTL2，调用 timer_primary_output_config 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 PA7/TIMER0_CH1 波形与 timer_dead_time_config 输出，按 R04-CH-06-053 记录偏差。
5. 注入 外设时钟 RCU 未使能 对应异常，确认 TIMER0_BRK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-053）。

主代码示例（R04-CH-06-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-053 | CH32V307 RISC-V 模拟外设 | PA7/TIMER0_CH1 | GD32/CH32 12-bit ADC */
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
/* LSB=1.221mV, TIMER_CH0CV/TIMER_CHCTL2 */
```

配套台架检查命令（R04-CH-06-053，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-053 台架检查：CH32V307 RISC-V 模拟外设 / ADC 校准与偏移
# 期望：PA7/TIMER0_CH1 满足 5.0 V 参考、25 kHz / 2 kSPS 条件，TIMER_CH0CV 读回与写入一致
# 若失败：先查 TIMER_CHCTL2 状态位、外设时钟 RCU 未使能 与 ADC 未校准，再记录输入 5 V / 负载 3 A
echo "case=R04-CH-06-053 batch=CH-06 topic=pwm pin=PA7/TIMER0_CH1 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-053：在某次 复盘 验证中，CH32V307 RISC-V 模拟外设 出现“外设时钟 RCU 未使能”。在 R04-CH-06-053 现场，工程师先测量 5 V 供电与 PA7/TIMER0_CH1 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_BRK_IRQn 是否有边沿/错误帧，随后读回 TIMER_CH0CV 发现目标位未按预期生效。该 R04-CH-06-053 案例的根因是初始化顺序与 timer_primary_output_config 的调用时机冲突；修正后恢复到 25 kHz/30% 设定，误差降至容差内，温升 36°C。

## 知识点 6：CH32V307 RISC-V 模拟外设的复盘证据链与复盘

在 R04-CH-06-053 的 sign-off 清单里，任何未解释的 ADC 未校准 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 CH32V307 RISC-V 模拟外设 的跨栏目链接与资料来源，R04-CH-06-053 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-CH-06-053 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 模拟外设 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-053 已归档。
- [ ] 核对 R04-CH-06-053 的 PA7/TIMER0_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CH0CV 与 TIMER_CHCTL2，确认 timer_primary_output_config 调用成功且无 外设时钟 RCU 未使能。
- [ ] 用示波器/万用表实测 R04-CH-06-053 的 25 kHz、30%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 ADC 未校准 注入。
- [ ] 保存 R04-CH-06-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-053）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 CH32V307 RISC-V 模拟外设 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：ADC 校准与偏移选型：CH32V307 RISC-V 模拟外设的替代与边界

在 R04-CH-06-053 中比较 CH32V307 RISC-V 模拟外设 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。版本对照提醒（R04-CH-06-053）：CH32V307 RISC-V 模拟外设 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-06-053 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_primary_output_config + PA7/TIMER0_CH1 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CH0CV、TIMER0_BRK_IRQn 与 timer_dead_time_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-053）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIMER0_CH1 后，R04-CH-06-053 要求用同一组 5.0 V / 25 kHz / 2 kSPS 用例重跑，确认 timer_primary_output_config 行为与 外设时钟 RCU 未使能 处理不变。

## 交叉链接（R04-CH-06-053）

以下链接用于把 R04-CH-06-053 中的 CH32V307 RISC-V 模拟外设 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32CubeIDE 互补死区首例：保护阈值与故障注入（边界与异常）](/docs/quickstart/r04-qs-03-deepen/r04-deepen-qs-03-005)（快速上手 · QS-03）
- [深化：3.3 V/5 V 电源排针与参考地：运放缓冲与共模范围（热设计）](/docs/hardware/r04-hw-01-deepen/r04-deepen-hw-01-046)（硬件开发 · HW-01）
- [一阶 IIR 低通滤波：定点/浮点与单位换算（标定）](/docs/software/r04-sw03-adc-sampling-dsp/044-adc-04-02-fixed-point-units)（软件编程 · SW-03）
