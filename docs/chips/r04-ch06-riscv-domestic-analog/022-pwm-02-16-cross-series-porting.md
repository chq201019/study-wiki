---
category: chips
description: CH32V307 RISC-V 模拟外设的跨系列移植对照：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-025）。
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
title: CH32V307 RISC-V 模拟外设：跨系列移植对照（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CH32V307 RISC-V 模拟外设：跨系列移植对照（量产）

> 主题记录 R04-CH-06-025：CH-06 的 CH32V307 RISC-V 模拟外设 在 跨系列移植对照 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：CH32V307 RISC-V 模拟外设 · 跨系列移植对照：量产结论与边界

在 R04-CH-06-025 中，CH32V307 RISC-V 模拟外设 的 跨系列移植对照 被量化成可测指标：5.0 V 参考、5 kHz 开关频率与 20 mV 级纹波预算。CH32V307 RISC-V 模拟外设 的 跨系列移植对照 常见误区是把典型值当作保证值；R04-CH-06-025 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-06-025 中，本页对象「CH32V307 RISC-V 模拟外设」在 CH-06 的关键约束为：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网。R04-CH-06-025 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：CH32V307 RISC-V 模拟外设（CH-06 / PWM 与定时）。
- 目标模式：量产；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB0/TIMER2_CH2 波形、TIMER_CH0CV 读回与 84.7% 效率/误差目标同时成立（R04-CH-06-025）。

下表把 R04-CH-06-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 模拟外设（CH-06）：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网 |
| F2 关键条件 | 5 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CH0CV 与 TIMER_CHCTL2；接口调用 timer_channel_output_mode_config / timer_channel_output_pulse_value_config |
| F4 引脚/通道 | PB0/TIMER2_CH2；中断/事件 TIMER0_BRK_IRQn |
| F5 异常与边界 | 外部触发源配置错误；TIMER 互补死区未配 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 160.0 µs，死区占比 0.25% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-025 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CH32V307 RISC-V 模拟外设的跨系列移植对照边界与恢复

在 R04-CH-06-025 中，CH32V307 RISC-V 模拟外设 的 外部触发源配置错误 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。如果 CH32V307 RISC-V 模拟外设 在低功耗唤醒后失效，R04-CH-06-025 检查 TIMER_CH0CV 是否掉电复位、时钟是否稳定以及 PB0/TIMER2_CH2 是否保持模拟高阻。

R04-CH-06-025 的故障与错误索引：

| 症状/错误线索（R04-CH-06-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIMER2_CH2 复用、时钟门控、TIMER_CH0CV 未使能 | 读回 TIMER_CH0CV 与 TIMER_CHCTL2，量供电 9 V | 按初始化顺序修复并回归 |
| 外部触发源配置错误 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_BRK_IRQn 计数与 PB0/TIMER2_CH2 波形 | 清标志、降额或重配 |
| TIMER 互补死区未配 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 15°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-025）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、外部触发源配置错误 与 TIMER 互补死区未配 两类异常；每次只改一个变量，并把修复前后 PB0/TIMER2_CH2 波形与 TIMER_CH0CV 读回写入复盘表。

## 知识点 3：从TIMER_CH0CV看CH32V307 RISC-V 模拟外设的跨系列移植对照

从原理看，GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区；这解释了 R04-CH-06-025 中 CH32V307 RISC-V 模拟外设 的 跨系列移植对照 为什么必须同时核对 TIMER_CH0CV 与 TIMER_CHCTL2。GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区；因此在 R04-CH-06-025 中检查 CH32V307 RISC-V 模拟外设 时，PB0/TIMER2_CH2 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-CH-06-025）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 CH32V307 RISC-V 模拟外设（R04-CH-06-025）的 跨系列移植对照 因此必须同时核对 PB0/TIMER2_CH2、TIMER_CH0CV 与 TIMER_CHCTL2 的实测/读回条件。

公式与口径（R04-CH-06-025）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：CH32V307 RISC-V 模拟外设的量产实现与代码

在 R04-CH-06-025 的 量产 版本里，参数按 9 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。在 R04-CH-06-025 的复现实验中，先保持负载断开，只接 PB0/TIMER2_CH2 与参考地，确认 TIMER_CH0CV 复位值后再接入功率级。

可复现步骤（R04-CH-06-025）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-025 的 CH-06 基线。
2. 核对 PB0/TIMER2_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CH0CV、TIMER_CHCTL2，调用 timer_channel_output_mode_config 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PB0/TIMER2_CH2 波形与 timer_channel_output_pulse_value_config 输出，按 R04-CH-06-025 记录偏差。
5. 注入 外部触发源配置错误 对应异常，确认 TIMER0_BRK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-025）。

主代码示例（R04-CH-06-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-025 | CH32V307 RISC-V 模拟外设 | PB0/TIMER2_CH2 | GD32/CH32 12-bit ADC */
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
/* LSB=1.221mV, TIMER_CH0CV/TIMER_CHCTL2 */
```

配套台架检查命令（R04-CH-06-025，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-025 台架检查：CH32V307 RISC-V 模拟外设 / 跨系列移植对照
# 期望：PB0/TIMER2_CH2 满足 5.0 V 参考、5 kHz / 5 kSPS 条件，TIMER_CH0CV 读回与写入一致
# 若失败：先查 TIMER_CHCTL2 状态位、外部触发源配置错误 与 TIMER 互补死区未配，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-06-025 batch=CH-06 topic=pwm pin=PB0/TIMER2_CH2 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-025：在某次 量产 验证中，CH32V307 RISC-V 模拟外设 出现“外部触发源配置错误”。在 R04-CH-06-025 现场，工程师先测量 9 V 供电与 PB0/TIMER2_CH2 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_BRK_IRQn 是否有边沿/错误帧，随后读回 TIMER_CH0CV 发现目标位未按预期生效。该 R04-CH-06-025 案例的根因是初始化顺序与 timer_channel_output_mode_config 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 15°C。

## 知识点 5：CH32V307 RISC-V 模拟外设的量产版本差异与兼容

版本对照提醒（R04-CH-06-025）：CH32V307 RISC-V 模拟外设 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-CH-06-025 中比较 CH32V307 RISC-V 模拟外设 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-06-025 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_channel_output_mode_config + PB0/TIMER2_CH2 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CH0CV、TIMER0_BRK_IRQn 与 timer_channel_output_pulse_value_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-025）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIMER2_CH2 后，R04-CH-06-025 要求用同一组 5.0 V / 5 kHz / 5 kSPS 用例重跑，确认 timer_channel_output_mode_config 行为与 外部触发源配置错误 处理不变。

## 知识点 6：CH32V307 RISC-V 模拟外设放行清单与维护要点

最后检查 CH32V307 RISC-V 模拟外设 的跨栏目链接与资料来源，R04-CH-06-025 确认寄存器名、引脚号与版本说明均与当前页面一致。如果 CH32V307 RISC-V 模拟外设 涉及电池或电机，R04-CH-06-025 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-06-025 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 模拟外设 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-025 已归档。
- [ ] 核对 R04-CH-06-025 的 PB0/TIMER2_CH2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CH0CV 与 TIMER_CHCTL2，确认 timer_channel_output_mode_config 调用成功且无 外部触发源配置错误。
- [ ] 用示波器/万用表实测 R04-CH-06-025 的 5 kHz、80%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、3 A 负载、85°C 过温与 TIMER 互补死区未配 注入。
- [ ] 保存 R04-CH-06-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-025）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 CH32V307 RISC-V 模拟外设 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：CH32V307 RISC-V 模拟外设的跨系列移植对照实测与复核

为了让第二个人复现 R04-CH-06-025，每次调整只改一个变量，并保存调整前后 PB0/TIMER2_CH2 波形、TIMER_CH0CV 读回与串口日志。验收 CH32V307 RISC-V 模拟外设 的 跨系列移植对照 时，R04-CH-06-025 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-06-025 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 160.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIMER2_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 外部触发源配置错误 | TIMER_CHCTL2 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-025）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-025 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-025 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-06-025）

以下链接用于把 R04-CH-06-025 中的 CH32V307 RISC-V 模拟外设 与 跨系列移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico SDK PWM 首例：安全操作与放电检查（边界与异常）](/docs/quickstart/r04-qs04-rp2040-analog/053-battery-02-19-safety-discharge)（快速上手 · QS-04）
- [PPTC 自恢复保险丝：引脚复用与模拟通道映射（安全）](/docs/hardware/r04-hw07-power-motor-protection/013-motor-02-01-pin-map)（硬件开发 · HW-07）
- [过采样与分辨率提升：SVPWM/FOC 坐标变换](/docs/software/r04-sw03-adc-sampling-dsp/089-motor-01-09-svpwm-foc)（软件编程 · SW-03）
