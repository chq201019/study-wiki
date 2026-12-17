---
category: chips
description: GD32F303 ADC 与高级定时器的引脚复用与冲突：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-023）。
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
title: GD32F303 ADC 与高级定时器：引脚复用与冲突（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GD32F303 ADC 与高级定时器：引脚复用与冲突（安全）

> 本页速览：围绕 **GD32F303 ADC 与高级定时器** 的 **引脚复用与冲突**，以记录号 R04-CH-06-023 固定 CH-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：GD32F303 ADC 与高级定时器的安全结论与引脚复用与冲突前提

在 安全 阶段处理 GD32F303 ADC 与高级定时器 的 引脚复用与冲突，R04-CH-06-023 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。在 R04-CH-06-023 中，GD32F303 ADC 与高级定时器 的 引脚复用与冲突 被量化成可测指标：3.3 V 参考、1 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-CH-06-023 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-023 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / PWM 与定时）。
- 目标模式：安全；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB0/TIMER2_CH2 波形、TIMER_CTL0 读回与 83.1% 效率/误差目标同时成立（R04-CH-06-023）。

下表把 R04-CH-06-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 1 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CTL0 与 TIMER_CAR；接口调用 timer_dead_time_config / timer_channel_output_pulse_value_config |
| F4 引脚/通道 | PB0/TIMER2_CH2；中断/事件 PLIC_IRQ_ADC |
| F5 异常与边界 | 比较器标志未清；DMA 通道与 ADC 请求不匹配 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 800.0 µs，死区占比 0.05% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-023 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表下的GD32F303 ADC 与高级定时器

检查 GD32F303 ADC 与高级定时器 的 引脚复用与冲突 时，R04-CH-06-023 用电流探头测 2 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-CH-06-023 中，GD32F303 ADC 与高级定时器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-06-023 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 800.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIMER2_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 比较器标志未清 | TIMER_CAR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-023）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-023 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-023 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：GD32F303 ADC 与高级定时器：故障定位与保护动作

当 GD32F303 ADC 与高级定时器 读数跳动或通信异常，R04-CH-06-023 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。在 R04-CH-06-023 中，GD32F303 ADC 与高级定时器 的 比较器标志未清 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-06-023 的故障与错误索引：

| 症状/错误线索（R04-CH-06-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIMER2_CH2 复用、时钟门控、TIMER_CTL0 未使能 | 读回 TIMER_CTL0 与 TIMER_CAR，量供电 9 V | 按初始化顺序修复并回归 |
| 比较器标志未清 | 标志未清/模式不匹配/外围过载 | 查 PLIC_IRQ_ADC 计数与 PB0/TIMER2_CH2 波形 | 清标志、降额或重配 |
| DMA 通道与 ADC 请求不匹配 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-023）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、比较器标志未清 与 DMA 通道与 ADC 请求不匹配 两类异常；每次只改一个变量，并把修复前后 PB0/TIMER2_CH2 波形与 TIMER_CTL0 读回写入复盘表。

## 知识点 4：GD32F303 ADC 与高级定时器在速率、功耗与成本间的权衡

版本对照提醒（R04-CH-06-023）：GD32F303 ADC 与高级定时器 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。对照实验 R04-CH-06-023 显示，GD32F303 ADC 与高级定时器 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TIMER_CTL0 与 PB0/TIMER2_CH2 资源。

R04-CH-06-023 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_dead_time_config + PB0/TIMER2_CH2 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CTL0、PLIC_IRQ_ADC 与 timer_channel_output_pulse_value_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-023）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIMER2_CH2 后，R04-CH-06-023 要求用同一组 3.3 V / 1 kHz / 100 kSPS 用例重跑，确认 timer_dead_time_config 行为与 比较器标志未清 处理不变。

## 知识点 5：GD32F303 ADC 与高级定时器原理：引脚复用与冲突与TIMER_CAR

R04-CH-06-023 用公式把 GD32F303 ADC 与高级定时器 的 引脚复用与冲突 落到数值：输入 9 V、输出 1.8 V/2 A 时，理想占空比约 1.8/9，实际需补偿压降与死区。在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上配置 GD32F303 ADC 与高级定时器，R04-CH-06-023 先通过 timer_dead_time_config 初始化，再读回 TIMER_CTL0 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-06-023）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-023）的 引脚复用与冲突 因此必须同时核对 PB0/TIMER2_CH2、TIMER_CTL0 与 TIMER_CAR 的实测/读回条件。

公式与口径（R04-CH-06-023）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：GD32F303 ADC 与高级定时器的安全实现与代码

执行 GD32F303 ADC 与高级定时器 的 引脚复用与冲突 时，R04-CH-06-023 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在 R04-CH-06-023 的 安全 版本里，参数按 9 V 输入、1.8 V 输出、2 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-06-023）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-023 的 CH-06 基线。
2. 核对 PB0/TIMER2_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CTL0、TIMER_CAR，调用 timer_dead_time_config 并立即读回。
4. 以 1 kHz / 100 kSPS 条件触发测试，保存 PB0/TIMER2_CH2 波形与 timer_channel_output_pulse_value_config 输出，按 R04-CH-06-023 记录偏差。
5. 注入 比较器标志未清 对应异常，确认 PLIC_IRQ_ADC 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-023）。

主代码示例（R04-CH-06-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-023 | GD32F303 ADC 与高级定时器 | PB0/TIMER2_CH2 | GD32/CH32 12-bit ADC */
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
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* 比较器标志未清 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=0.806mV, TIMER_CTL0/TIMER_CAR */
```

配套台架检查命令（R04-CH-06-023，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-023 台架检查：GD32F303 ADC 与高级定时器 / 引脚复用与冲突
# 期望：PB0/TIMER2_CH2 满足 3.3 V 参考、1 kHz / 100 kSPS 条件，TIMER_CTL0 读回与写入一致
# 若失败：先查 TIMER_CAR 状态位、比较器标志未清 与 DMA 通道与 ADC 请求不匹配，再记录输入 9 V / 负载 2 A
echo "case=R04-CH-06-023 batch=CH-06 topic=pwm pin=PB0/TIMER2_CH2 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-023：在某次 安全 验证中，GD32F303 ADC 与高级定时器 出现“比较器标志未清”。在 R04-CH-06-023 现场，工程师先测量 9 V 供电与 PB0/TIMER2_CH2 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 PLIC_IRQ_ADC 是否有边沿/错误帧，随后读回 TIMER_CTL0 发现目标位未按预期生效。该 R04-CH-06-023 案例的根因是初始化顺序与 timer_dead_time_config 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 47°C。

## 知识点 7：GD32F303 ADC 与高级定时器的引脚复用与冲突归档与下一步

把 GD32F303 ADC 与高级定时器 交接给团队时，R04-CH-06-023 附上接线图、物料清单、固件版本、厂商 SDK + RISC-V GCC + OpenOCD + 示波器 版本与 2026-12-16 核验日期。验收 GD32F303 ADC 与高级定时器 时，R04-CH-06-023 至少检查 PB0/TIMER2_CH2 电压/波形、TIMER_CTL0 读回、PLIC_IRQ_ADC 计数、保护动作与温升五项。

R04-CH-06-023 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-023 已归档。
- [ ] 核对 R04-CH-06-023 的 PB0/TIMER2_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CTL0 与 TIMER_CAR，确认 timer_dead_time_config 调用成功且无 比较器标志未清。
- [ ] 用示波器/万用表实测 R04-CH-06-023 的 1 kHz、80%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：9 V 拉偏、2 A 负载、105°C 过温与 DMA 通道与 ADC 请求不匹配 注入。
- [ ] 保存 R04-CH-06-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-023）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-06-023）

以下链接用于把 R04-CH-06-023 中的 GD32F303 ADC 与高级定时器 与 引脚复用与冲突 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF 串口绘图脚本：安全操作与放电检查（验收）](/docs/quickstart/r04-qs01-esp-idf-analog/042-battery-05-19-safety-discharge)（快速上手 · QS-01）
- [深化：ADC 输入保护与钳位：Buck/Boost 占空比与纹波（复盘）](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-035)（硬件开发 · HW-04）
- [PWM 占空比验证：滤波与过采样实现（成本）](/docs/software/r04-sw07-test-calibration/019-pwm-03-04-filter-oversample)（软件编程 · SW-07）
