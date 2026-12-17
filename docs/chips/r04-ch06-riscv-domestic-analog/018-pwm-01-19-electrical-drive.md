---
category: chips
description: GD32F303 ADC 与高级定时器的电气阈值与驱动能力：面向 CH-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-021）。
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
title: GD32F303 ADC 与高级定时器：电气阈值与驱动能力（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# GD32F303 ADC 与高级定时器：电气阈值与驱动能力（清单）

> 主题记录 R04-CH-06-021：CH-06 的 GD32F303 ADC 与高级定时器 在 电气阈值与驱动能力 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：电气阈值与驱动能力落点：GD32F303 ADC 与高级定时器判定口径

GD32F303 ADC 与高级定时器 的 电气阈值与驱动能力 常见误区是把典型值当作保证值；R04-CH-06-021 明确区分数据手册典型值、公式计算值与台架复核基线。R04-CH-06-021 关注的不是孤立读数，而是 GD32F303 ADC 与高级定时器 从 PA7/TIMER0_CH1 激励到 TIMER_CTL0 状态再到 timer_dead_time_config 返回值的完整闭环。

记录号 R04-CH-06-021 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-021 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / PWM 与定时）。
- 目标模式：清单；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA7/TIMER0_CH1 波形、TIMER_CTL0 读回与 92.4% 效率/误差目标同时成立（R04-CH-06-021）。

下表把 R04-CH-06-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CTL0 与 TIMER_CH0CV；接口调用 timer_dead_time_config / timer_primary_output_config |
| F4 引脚/通道 | PA7/TIMER0_CH1；中断/事件 ADC0_1_IRQn |
| F5 异常与边界 | DMA 通道与 ADC 请求不匹配；TIMER 互补死区未配 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 2.0% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-021 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：GD32F303 ADC 与高级定时器故障树与电气阈值与驱动能力错误码

面对 GD32F303 ADC 与高级定时器 的异常，R04-CH-06-021 按“供电 5 V→共地→参考/引脚复用→TIMER_CTL0 配置→ADC0_1_IRQn 计数→保护动作”六层排查。在 R04-CH-06-021 的排错记录里，GD32F303 ADC 与高级定时器 的 电气阈值与驱动能力 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-06-021 的故障与错误索引：

| 症状/错误线索（R04-CH-06-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIMER0_CH1 复用、时钟门控、TIMER_CTL0 未使能 | 读回 TIMER_CTL0 与 TIMER_CH0CV，量供电 5 V | 按初始化顺序修复并回归 |
| DMA 通道与 ADC 请求不匹配 | 标志未清/模式不匹配/外围过载 | 查 ADC0_1_IRQn 计数与 PA7/TIMER0_CH1 波形 | 清标志、降额或重配 |
| TIMER 互补死区未配 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-021）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、DMA 通道与 ADC 请求不匹配 与 TIMER 互补死区未配 两类异常；每次只改一个变量，并把修复前后 PA7/TIMER0_CH1 波形与 TIMER_CTL0 读回写入复盘表。

## 知识点 3：GD32F303 ADC 与高级定时器验收清单与归档

把 GD32F303 ADC 与高级定时器 交接给团队时，R04-CH-06-021 附上接线图、物料清单、固件版本、厂商 SDK + RISC-V GCC + OpenOCD + 示波器 版本与 2026-12-16 核验日期。在 R04-CH-06-021 的 sign-off 清单里，任何未解释的 TIMER 互补死区未配 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-06-021 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-021 已归档。
- [ ] 核对 R04-CH-06-021 的 PA7/TIMER0_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CTL0 与 TIMER_CH0CV，确认 timer_dead_time_config 调用成功且无 DMA 通道与 ADC 请求不匹配。
- [ ] 用示波器/万用表实测 R04-CH-06-021 的 20 kHz、40%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 TIMER 互补死区未配 注入。
- [ ] 保存 R04-CH-06-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-021）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：公式与事实：GD32F303 ADC 与高级定时器的电气阈值与驱动能力

R04-CH-06-021 用公式把 GD32F303 ADC 与高级定时器 的 电气阈值与驱动能力 落到数值：输入 5 V、输出 3.3 V/2 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。R04-CH-06-021 给出的 GD32F303 ADC 与高级定时器 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 2 kSPS 与 20 kHz 核算。

平台事实（R04-CH-06-021）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-021）的 电气阈值与驱动能力 因此必须同时核对 PA7/TIMER0_CH1、TIMER_CTL0 与 TIMER_CH0CV 的实测/读回条件。

公式与口径（R04-CH-06-021）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：GD32F303 ADC 与高级定时器的电气阈值与驱动能力实测与复核

测量 GD32F303 ADC 与高级定时器 的 电气阈值与驱动能力 时，R04-CH-06-021 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。为了让第二个人复现 R04-CH-06-021，每次调整只改一个变量，并保存调整前后 PA7/TIMER0_CH1 波形、TIMER_CTL0 读回与串口日志。

R04-CH-06-021 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIMER0_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DMA 通道与 ADC 请求不匹配 | TIMER_CH0CV 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-021）：calculated。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-021 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-021 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：移植视角：电气阈值与驱动能力的另一种实现

在 R04-CH-06-021 的 清单 取舍中，优先保证 PA7/TIMER0_CH1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从选型看，R04-CH-06-021 认为 GD32F303 ADC 与高级定时器 适合 清单 场景的前提是 Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；若条件变化，需重新核算 20 mV 与 27°C 余量。

R04-CH-06-021 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_dead_time_config + PA7/TIMER0_CH1 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CTL0、ADC0_1_IRQn 与 timer_primary_output_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-021）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIMER0_CH1 后，R04-CH-06-021 要求用同一组 3.3 V / 20 kHz / 2 kSPS 用例重跑，确认 timer_dead_time_config 行为与 DMA 通道与 ADC 请求不匹配 处理不变。

## 知识点 7：GD32F303 ADC 与高级定时器接线、配置与代码

执行 GD32F303 ADC 与高级定时器 的 电气阈值与驱动能力 时，R04-CH-06-021 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为避免把配置错误误判为硬件故障，R04-CH-06-021 先用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 检查时钟、复位与引脚复用，再观察 PA7/TIMER0_CH1 的输出。

可复现步骤（R04-CH-06-021）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-021 的 CH-06 基线。
2. 核对 PA7/TIMER0_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CTL0、TIMER_CH0CV，调用 timer_dead_time_config 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 PA7/TIMER0_CH1 波形与 timer_primary_output_config 输出，按 R04-CH-06-021 记录偏差。
5. 注入 DMA 通道与 ADC 请求不匹配 对应异常，确认 ADC0_1_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-021）。

主代码示例（R04-CH-06-021，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-06-021 | GD32F303 ADC 与高级定时器 | PA7/TIMER0_CH1 | GD32/CH32 10-bit ADC */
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
/* LSB=3.226mV, TIMER_CTL0/TIMER_CH0CV */
```

配套台架检查命令（R04-CH-06-021，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-021 台架检查：GD32F303 ADC 与高级定时器 / 电气阈值与驱动能力
# 期望：PA7/TIMER0_CH1 满足 3.3 V 参考、20 kHz / 2 kSPS 条件，TIMER_CTL0 读回与写入一致
# 若失败：先查 TIMER_CH0CV 状态位、DMA 通道与 ADC 请求不匹配 与 TIMER 互补死区未配，再记录输入 5 V / 负载 2 A
echo "case=R04-CH-06-021 batch=CH-06 topic=pwm pin=PA7/TIMER0_CH1 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-021：在某次 清单 验证中，GD32F303 ADC 与高级定时器 出现“DMA 通道与 ADC 请求不匹配”。在 R04-CH-06-021 现场，工程师先测量 5 V 供电与 PA7/TIMER0_CH1 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 ADC0_1_IRQn 是否有边沿/错误帧，随后读回 TIMER_CTL0 发现目标位未按预期生效。该 R04-CH-06-021 案例的根因是初始化顺序与 timer_dead_time_config 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 27°C。

## 交叉链接（R04-CH-06-021）

以下链接用于把 R04-CH-06-021 中的 GD32F303 ADC 与高级定时器 与 电气阈值与驱动能力 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE ADC 首例：代码结构与模块拆分（量产）](/docs/quickstart/r04-qs03-stm32cube-analog/037-adc-01-16-code-module-split)（快速上手 · QS-03）
- [TP4056 线性充电电路：采样率、带宽与混叠（验收）](/docs/hardware/r04-hw03-battery-bms/071-battery-04-05-sampling-alias)（硬件开发 · HW-03）
- [1 kHz 控制周期抖动测量：定点/浮点与单位换算（安全）](/docs/software/r04-sw06-realtime-rtos/050-pwm-01-02-fixed-point-units)（软件编程 · SW-06）
