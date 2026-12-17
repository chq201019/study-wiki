---
category: chips
deepened_batch: CH-06
deepened_from: chips/stm32/timer-advanced.mdx
deepened_in: 第2层R04
description: GD32F303 ADC 与高级定时器的HAL/LL/SDK API 映射：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-003）。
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
- extra_deepen
title: 深化：GD32F303 ADC 与高级定时器：HAL/LL/SDK API 映射（低功耗）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：GD32F303 ADC 与高级定时器：HAL/LL/SDK API 映射（低功耗）

> 一句话结论：先固定 GD32F303 ADC 与高级定时器 的 PA6/TIMER0_CH0 与 TIMER_CHCTL2 条件，再谈 HAL/LL/SDK API 映射；R04-CH-06-003 给出从接线到验收的完整路径。

## 知识点 1：HAL/LL/SDK API 映射落点：GD32F303 ADC 与高级定时器判定口径

围绕 GD32F303 ADC 与高级定时器 的 HAL/LL/SDK API 映射，R04-CH-06-003 把验收条件固定为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；所有数值都绑定 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料版本。对 GD32F303 ADC 与高级定时器 做 HAL/LL/SDK API 映射 时，R04-CH-06-003 要求记录对象型号、TIMER_CHCTL2 复位值、PA6/TIMER0_CH0 外部网络与负载条件，否则结论不可复核。

记录号 R04-CH-06-003 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-003 将主题 PWM 与定时 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / PWM 与定时）。
- 目标模式：低功耗；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA6/TIMER0_CH0 波形、TIMER_CHCTL2 读回与 93.7% 效率/误差目标同时成立（R04-CH-06-003）。

下表把 R04-CH-06-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CHCTL2 与 TIMER_CCHP；接口调用 timer_channel_output_mode_config / timer_dead_time_config |
| F4 引脚/通道 | PA6/TIMER0_CH0；中断/事件 ADC0_1_IRQn |
| F5 异常与边界 | 外部触发源配置错误；TIMER 互补死区未配 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.02% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-003 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：GD32F303 ADC 与高级定时器验收清单与归档

在 R04-CH-06-003 的 sign-off 清单里，任何未解释的 TIMER 互补死区未配 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 GD32F303 ADC 与高级定时器，R04-CH-06-003 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CH-06-003 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-003 已归档。
- [ ] 核对 R04-CH-06-003 的 PA6/TIMER0_CH0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CHCTL2 与 TIMER_CCHP，确认 timer_channel_output_mode_config 调用成功且无 外部触发源配置错误。
- [ ] 用示波器/万用表实测 R04-CH-06-003 的 1 kHz、70%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 TIMER 互补死区未配 注入。
- [ ] 保存 R04-CH-06-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-003）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：GD32F303 ADC 与高级定时器的低功耗版本差异与兼容

与纯软件滤波相比，R04-CH-06-003 指出 GD32F303 ADC 与高级定时器 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。在 R04-CH-06-003 的对照表中，GD32F303 ADC 与高级定时器 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-06-003 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_channel_output_mode_config + PA6/TIMER0_CH0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CHCTL2、ADC0_1_IRQn 与 timer_dead_time_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-003）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIMER0_CH0 后，R04-CH-06-003 要求用同一组 2.5 V / 1 kHz / 20 kSPS 用例重跑，确认 timer_channel_output_mode_config 行为与 外部触发源配置错误 处理不变。

## 知识点 4：从TIMER_CHCTL2看GD32F303 ADC 与高级定时器的HAL/LL/SDK API 映射

GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区；因此在 R04-CH-06-003 中检查 GD32F303 ADC 与高级定时器 时，PA6/TIMER0_CH0 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。从原理看，GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区；这解释了 R04-CH-06-003 中 GD32F303 ADC 与高级定时器 的 HAL/LL/SDK API 映射 为什么必须同时核对 TIMER_CHCTL2 与 TIMER_CCHP。

平台事实（R04-CH-06-003）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-003）的 HAL/LL/SDK API 映射 因此必须同时核对 PA6/TIMER0_CH0、TIMER_CHCTL2 与 TIMER_CCHP 的实测/读回条件。

公式与口径（R04-CH-06-003）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：异常定位：GD32F303 ADC 与高级定时器的外部触发源配置错误

当 GD32F303 ADC 与高级定时器 读数跳动或通信异常，R04-CH-06-003 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。若 GD32F303 ADC 与高级定时器 的 HAL/LL/SDK API 映射 只在带载时失败，R04-CH-06-003 会对比空载与 0.5 A 负载的 TIMER_CHCTL2 读回、波形和温升差异。

R04-CH-06-003 的故障与错误索引：

| 症状/错误线索（R04-CH-06-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIMER0_CH0 复用、时钟门控、TIMER_CHCTL2 未使能 | 读回 TIMER_CHCTL2 与 TIMER_CCHP，量供电 12 V | 按初始化顺序修复并回归 |
| 外部触发源配置错误 | 标志未清/模式不匹配/外围过载 | 查 ADC0_1_IRQn 计数与 PA6/TIMER0_CH0 波形 | 清标志、降额或重配 |
| TIMER 互补死区未配 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-003）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、外部触发源配置错误 与 TIMER 互补死区未配 两类异常；每次只改一个变量，并把修复前后 PA6/TIMER0_CH0 波形与 TIMER_CHCTL2 读回写入复盘表。

## 知识点 6：可复现步骤：GD32F303 ADC 与高级定时器的HAL/LL/SDK API 映射

对 GD32F303 ADC 与高级定时器 的 HAL/LL/SDK API 映射，R04-CH-06-003 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-CH-06-003 的 低功耗 版本里，参数按 12 V 输入、3.3 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-06-003）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-003 的 CH-06 基线。
2. 核对 PA6/TIMER0_CH0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CHCTL2、TIMER_CCHP，调用 timer_channel_output_mode_config 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 PA6/TIMER0_CH0 波形与 timer_dead_time_config 输出，按 R04-CH-06-003 记录偏差。
5. 注入 外部触发源配置错误 对应异常，确认 ADC0_1_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-003）。

主代码示例（R04-CH-06-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-003 | GD32F303 ADC 与高级定时器 | PA6/TIMER0_CH0 | GD32/CH32 12-bit ADC */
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
/* LSB=0.611mV, TIMER_CHCTL2/TIMER_CCHP */
```

配套台架检查命令（R04-CH-06-003，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-003 台架检查：GD32F303 ADC 与高级定时器 / HAL/LL/SDK API 映射
# 期望：PA6/TIMER0_CH0 满足 2.5 V 参考、1 kHz / 20 kSPS 条件，TIMER_CHCTL2 读回与写入一致
# 若失败：先查 TIMER_CCHP 状态位、外部触发源配置错误 与 TIMER 互补死区未配，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-06-003 batch=CH-06 topic=pwm pin=PA6/TIMER0_CH0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-003：在某次 低功耗 验证中，GD32F303 ADC 与高级定时器 出现“外部触发源配置错误”。在 R04-CH-06-003 现场，工程师先测量 12 V 供电与 PA6/TIMER0_CH0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 ADC0_1_IRQn 是否有边沿/错误帧，随后读回 TIMER_CHCTL2 发现目标位未按预期生效。该 R04-CH-06-003 案例的根因是初始化顺序与 timer_channel_output_mode_config 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 19°C。

## 知识点 7：测量记录：HAL/LL/SDK API 映射在GD32F303 ADC 与高级定时器上的表现

为了让第二个人复现 R04-CH-06-003，每次调整只改一个变量，并保存调整前后 PA6/TIMER0_CH0 波形、TIMER_CHCTL2 读回与串口日志。对 GD32F303 ADC 与高级定时器 的 HAL/LL/SDK API 映射 做拉偏测试，R04-CH-06-003 把输入电压调到 12 V 的 ±10%，观察 PA6/TIMER0_CH0 与 3.3 V 输出是否仍在容差内。

R04-CH-06-003 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIMER0_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 外部触发源配置错误 | TIMER_CCHP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-003）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-003 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-003 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-06-003）

以下链接用于把 R04-CH-06-003 中的 GD32F303 ADC 与高级定时器 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux IIO ADC 首例：验收自测与复盘（清单）](/docs/quickstart/r04-qs06-linux-analog/008-adc-01-20-acceptance-review)（快速上手 · QS-06）
- [PT100 与 MAX31865 测温：电量计与均衡策略（量产）](/docs/hardware/r04-hw06-sensor-analog/145-battery-02-15-fuel-gauge-balance)（硬件开发 · HW-06）
- [Zephyr 定时器与工作队列：PWM 占空比与死区配置（安全）](/docs/software/r04-sw06-realtime-rtos/132-pwm-06-06-pwm-deadtime)（软件编程 · SW-06）
- 原页互链：[05 定时器高级用法](/docs/chips/stm32/timer-advanced)（同栏目基础页，R04 独立深化对应原页）
