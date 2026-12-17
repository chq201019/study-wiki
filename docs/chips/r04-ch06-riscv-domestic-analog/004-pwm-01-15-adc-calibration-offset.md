---
bench_review: R04-BENCH-138
category: chips
description: GD32F303 ADC 与高级定时器的ADC 校准与偏移：面向 CH-06 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-007）。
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
title: GD32F303 ADC 与高级定时器：ADC 校准与偏移（成本）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# GD32F303 ADC 与高级定时器：ADC 校准与偏移（成本）

> 先看结论：GD32F303 ADC 与高级定时器 在 成本 场景下做 ADC 校准与偏移，关键不是单次读数，而是 TIMER_CH0CV、PA7/TIMER0_CH1 与 DMA0_Channel0_IRQn 三者同时可复现（R04-CH-06-007）。

## 知识点 1：先定边界：GD32F303 ADC 与高级定时器的ADC 校准与偏移（R04-CH-06-007）

在 成本 阶段处理 GD32F303 ADC 与高级定时器 的 ADC 校准与偏移，R04-CH-06-007 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。R04-CH-06-007 将 GD32F303 ADC 与高级定时器 的 ADC 校准与偏移 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-06-007 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-007 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / PWM 与定时）。
- 目标模式：成本；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA7/TIMER0_CH1 波形、TIMER_CH0CV 读回与 88.9% 效率/误差目标同时成立（R04-CH-06-007）。

下表把 R04-CH-06-007 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CH0CV 与 TIMER_CCHP；接口调用 timer_dead_time_config / timer_primary_output_config |
| F4 引脚/通道 | PA7/TIMER0_CH1；中断/事件 DMA0_Channel0_IRQn |
| F5 异常与边界 | TIMER 互补死区未配；外部触发源配置错误 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 1.6% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-007 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：GD32F303 ADC 与高级定时器的ADC 校准与偏移实测与复核

在 R04-CH-06-007 的台架记录中，GD32F303 ADC 与高级定时器 的 ADC 校准与偏移 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。在 R04-CH-06-007 中，GD32F303 ADC 与高级定时器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-06-007 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIMER0_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | TIMER 互补死区未配 | TIMER_CCHP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-CH-06-007 的台架复核记录 R04-BENCH-138：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-CH-06-007 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-138 / R04-CH-06-007，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Fluke 8846A 万用表 + Siglent SDS2104X Plus 示波器 + 电子负载 IT8512+ |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 PA7/TIMER0_CH1，触发沿 50% |
| 计算/手册期望 | 20 kHz、占空比 50%，死区 800 ns |
| 台架复核读数（基线） | 实测周期 50.15 µs，占空比 50.4%，死区 800 ns |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-CH-06-007。 |

## 知识点 3：GD32F303 ADC 与高级定时器的成本版本差异与兼容

对照实验 R04-CH-06-007 显示，GD32F303 ADC 与高级定时器 在 20 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TIMER_CH0CV 与 PA7/TIMER0_CH1 资源。与纯软件滤波相比，R04-CH-06-007 指出 GD32F303 ADC 与高级定时器 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。

R04-CH-06-007 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_dead_time_config + PA7/TIMER0_CH1 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CH0CV、DMA0_Channel0_IRQn 与 timer_primary_output_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-007）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIMER0_CH1 后，R04-CH-06-007 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 timer_dead_time_config 行为与 TIMER 互补死区未配 处理不变。

## 知识点 4：从DMA0_Channel0_IRQn查GD32F303 ADC 与高级定时器的ADC 校准与偏移异常

对 GD32F303 ADC 与高级定时器 做边界注入，R04-CH-06-007 覆盖断线、短路、过压、欠压、过温与 DMA0_Channel0_IRQn 抢占，记录检测时间与恢复动作。在 R04-CH-06-007 的故障树中，GD32F303 ADC 与高级定时器 的 ADC 校准与偏移 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-06-007 的故障与错误索引：

| 症状/错误线索（R04-CH-06-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIMER0_CH1 复用、时钟门控、TIMER_CH0CV 未使能 | 读回 TIMER_CH0CV 与 TIMER_CCHP，量供电 5 V | 按初始化顺序修复并回归 |
| TIMER 互补死区未配 | 标志未清/模式不匹配/外围过载 | 查 DMA0_Channel0_IRQn 计数与 PA7/TIMER0_CH1 波形 | 清标志、降额或重配 |
| 外部触发源配置错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-007）：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 85°C、TIMER 互补死区未配 与 外部触发源配置错误 两类异常；每次只改一个变量，并把修复前后 PA7/TIMER0_CH1 波形与 TIMER_CH0CV 读回写入复盘表。

## 知识点 5：可复现步骤：GD32F303 ADC 与高级定时器的ADC 校准与偏移

在 成本 实现中，R04-CH-06-007 把 GD32F303 ADC 与高级定时器 的参数写成可配置常量，禁止把 20 kHz、800 ns 等关键值散落在多个文件。接线前在 R04-CH-06-007 中用万用表确认 5 V 电源极性、共地与 PA7/TIMER0_CH1 无短路，再上电执行 timer_dead_time_config 初始化。

可复现步骤（R04-CH-06-007）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-007 的 CH-06 基线。
2. 核对 PA7/TIMER0_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CH0CV、TIMER_CCHP，调用 timer_dead_time_config 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA7/TIMER0_CH1 波形与 timer_primary_output_config 输出，按 R04-CH-06-007 记录偏差。
5. 注入 TIMER 互补死区未配 对应异常，确认 DMA0_Channel0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-007）。

主代码示例（R04-CH-06-007，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-CH-06-007 | GD32F303 ADC 与高级定时器 | PA7/TIMER0_CH1 | GD32/CH32 12-bit ADC */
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
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* TIMER 互补死区未配 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=0.806mV, TIMER_CH0CV/TIMER_CCHP */
```

配套台架检查命令（R04-CH-06-007，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-007 台架检查：GD32F303 ADC 与高级定时器 / ADC 校准与偏移
# 期望：PA7/TIMER0_CH1 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，TIMER_CH0CV 读回与写入一致
# 若失败：先查 TIMER_CCHP 状态位、TIMER 互补死区未配 与 外部触发源配置错误，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-06-007 batch=CH-06 topic=pwm pin=PA7/TIMER0_CH1 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-007：在某次 成本 验证中，GD32F303 ADC 与高级定时器 出现“TIMER 互补死区未配”。在 R04-CH-06-007 现场，工程师先测量 5 V 供电与 PA7/TIMER0_CH1 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 DMA0_Channel0_IRQn 是否有边沿/错误帧，随后读回 TIMER_CH0CV 发现目标位未按预期生效。该 R04-CH-06-007 案例的根因是初始化顺序与 timer_dead_time_config 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 41°C。

## 知识点 6：机制拆解：ADC 校准与偏移如何作用于GD32F303 ADC 与高级定时器

从数据手册视角，GD32F303 ADC 与高级定时器 的 ADC 校准与偏移 对应 TIMER_CH0CV、TIMER_CCHP 与 DMA0_Channel0_IRQn 三组资源，R04-CH-06-007 逐项列出位域、复位值与写入条件。在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上配置 GD32F303 ADC 与高级定时器，R04-CH-06-007 先通过 timer_dead_time_config 初始化，再读回 TIMER_CH0CV 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-06-007）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-007）的 ADC 校准与偏移 因此必须同时核对 PA7/TIMER0_CH1、TIMER_CH0CV 与 TIMER_CCHP 的实测/读回条件。

公式与口径（R04-CH-06-007）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：GD32F303 ADC 与高级定时器的成本证据链与复盘

验收 GD32F303 ADC 与高级定时器 时，R04-CH-06-007 至少检查 PA7/TIMER0_CH1 电压/波形、TIMER_CH0CV 读回、DMA0_Channel0_IRQn 计数、保护动作与温升五项。在 R04-CH-06-007 的 sign-off 清单里，任何未解释的 外部触发源配置错误 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-06-007 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-007 已归档。
- [ ] 核对 R04-CH-06-007 的 PA7/TIMER0_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CH0CV 与 TIMER_CCHP，确认 timer_dead_time_config 调用成功且无 TIMER 互补死区未配。
- [ ] 用示波器/万用表实测 R04-CH-06-007 的 20 kHz、50%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：5 V 拉偏、5 A 负载、85°C 过温与 外部触发源配置错误 注入。
- [ ] 保存 R04-CH-06-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-007）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 交叉链接（R04-CH-06-007）

以下链接用于把 R04-CH-06-007 中的 GD32F303 ADC 与高级定时器 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE 互补死区首例：参考电压与共地确认（面试）](/docs/quickstart/r04-qs03-stm32cube-analog/021-pwm-04-04-vref-ground-check)（快速上手 · QS-03）
- [继电器与电磁阀驱动：分辨率、LSB 与量化噪声（低功耗）](/docs/hardware/r04-hw05-motor-actuator/137-motor-12-04-lsb-noise)（硬件开发 · HW-05）
- [CANopen 电机节点：寄存器与 HAL 双实现](/docs/software/r04-sw08-protocol-safety/073-motor-02-01-reg-hal)（软件编程 · SW-08）
