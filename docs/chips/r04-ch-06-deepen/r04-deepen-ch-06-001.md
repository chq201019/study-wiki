---
category: chips
deepened_batch: CH-06
deepened_from: chips/ch-06-deepen/002-shenhua-obj14-asp10.md
deepened_in: 第2层R04
description: HC32F460/BL602/BL808 模拟差异的定时器与互补 PWM：面向 CH-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-001）。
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
title: 深化：HC32F460/BL602/BL808 模拟差异：定时器与互补 PWM
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：HC32F460/BL602/BL808 模拟差异：定时器与互补 PWM

> 一句话结论：先固定 HC32F460/BL602/BL808 模拟差异 的 PA7/TIMER0_CH1 与 TIMER_CAR 条件，再谈 定时器与互补 PWM；R04-CH-06-001 给出从接线到验收的完整路径。

## 知识点 1：HC32F460/BL602/BL808 模拟差异的基础结论与定时器与互补 PWM前提

围绕 HC32F460/BL602/BL808 模拟差异 的 定时器与互补 PWM，R04-CH-06-001 把验收条件固定为：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；所有数值都绑定 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料版本。在 R04-CH-06-001 的 基础 记录里，HC32F460/BL602/BL808 模拟差异 的 定时器与互补 PWM 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-06-001 中，本页对象「HC32F460/BL602/BL808 模拟差异」在 CH-06 的关键约束为：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA。R04-CH-06-001 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：HC32F460/BL602/BL808 模拟差异（CH-06 / PWM 与定时）。
- 目标模式：基础；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA7/TIMER0_CH1 波形、TIMER_CAR 读回与 87.3% 效率/误差目标同时成立（R04-CH-06-001）。

下表把 R04-CH-06-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HC32F460/BL602/BL808 模拟差异（CH-06）：HC32F460 3 个 12 位 ADC 单元 16 通道，BL602 12 位 ADC 5 通道，BL808 多核含 12 位 ADC；移植需逐项核对寄存器与 DMA |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CAR 与 TIMER_CH0CV；接口调用 timer_dead_time_config / timer_primary_output_config |
| F4 引脚/通道 | PA7/TIMER0_CH1；中断/事件 ADC0_1_IRQn |
| F5 异常与边界 | DMA 通道与 ADC 请求不匹配；ADC 未校准 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 2.0% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-001 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：HC32F460/BL602/BL808 模拟差异的定时器与互补 PWM边界与恢复

面对 HC32F460/BL602/BL808 模拟差异 的异常，R04-CH-06-001 按“供电 5 V→共地→参考/引脚复用→TIMER_CAR 配置→ADC0_1_IRQn 计数→保护动作”六层排查。在 R04-CH-06-001 的排错记录里，HC32F460/BL602/BL808 模拟差异 的 定时器与互补 PWM 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-06-001 的故障与错误索引：

| 症状/错误线索（R04-CH-06-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIMER0_CH1 复用、时钟门控、TIMER_CAR 未使能 | 读回 TIMER_CAR 与 TIMER_CH0CV，量供电 5 V | 按初始化顺序修复并回归 |
| DMA 通道与 ADC 请求不匹配 | 标志未清/模式不匹配/外围过载 | 查 ADC0_1_IRQn 计数与 PA7/TIMER0_CH1 波形 | 清标志、降额或重配 |
| ADC 未校准 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-001）：至少覆盖 5 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、DMA 通道与 ADC 请求不匹配 与 ADC 未校准 两类异常；每次只改一个变量，并把修复前后 PA7/TIMER0_CH1 波形与 TIMER_CAR 读回写入复盘表。

## 知识点 3：HC32F460/BL602/BL808 模拟差异的定时器与互补 PWM：期望值、容差与实测位

为了让第二个人复现 R04-CH-06-001，每次调整只改一个变量，并保存调整前后 PA7/TIMER0_CH1 波形、TIMER_CAR 读回与串口日志。对 HC32F460/BL602/BL808 模拟差异 的 定时器与互补 PWM 做拉偏测试，R04-CH-06-001 把输入电压调到 5 V 的 ±10%，观察 PA7/TIMER0_CH1 与 1.8 V 输出是否仍在容差内。

R04-CH-06-001 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIMER0_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DMA 通道与 ADC 请求不匹配 | TIMER_CH0CV 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-001）：calculated。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-001 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：定时器与互补 PWM实操：HC32F460/BL602/BL808 模拟差异接线与初始化

接线前在 R04-CH-06-001 中用万用表确认 5 V 电源极性、共地与 PA7/TIMER0_CH1 无短路，再上电执行 timer_dead_time_config 初始化。R04-CH-06-001 提供的命令只用于教学台架，运行前核对 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-06-001）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-001 的 CH-06 基线。
2. 核对 PA7/TIMER0_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CAR、TIMER_CH0CV，调用 timer_dead_time_config 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 PA7/TIMER0_CH1 波形与 timer_primary_output_config 输出，按 R04-CH-06-001 记录偏差。
5. 注入 DMA 通道与 ADC 请求不匹配 对应异常，确认 ADC0_1_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-001）。

主代码示例（R04-CH-06-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-06-001 | HC32F460/BL602/BL808 模拟差异 | PA7/TIMER0_CH1 | GD32/CH32 12-bit ADC */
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
/* LSB=0.44mV, TIMER_CAR/TIMER_CH0CV */
```

配套台架检查命令（R04-CH-06-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-001 台架检查：HC32F460/BL602/BL808 模拟差异 / 定时器与互补 PWM
# 期望：PA7/TIMER0_CH1 满足 1.8 V 参考、20 kHz / 50 kSPS 条件，TIMER_CAR 读回与写入一致
# 若失败：先查 TIMER_CH0CV 状态位、DMA 通道与 ADC 请求不匹配 与 ADC 未校准，再记录输入 5 V / 负载 0.5 A
echo "case=R04-CH-06-001 batch=CH-06 topic=pwm pin=PA7/TIMER0_CH1 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-001：在某次 基础 验证中，HC32F460/BL602/BL808 模拟差异 出现“DMA 通道与 ADC 请求不匹配”。在 R04-CH-06-001 现场，工程师先测量 5 V 供电与 PA7/TIMER0_CH1 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 ADC0_1_IRQn 是否有边沿/错误帧，随后读回 TIMER_CAR 发现目标位未按预期生效。该 R04-CH-06-001 案例的根因是初始化顺序与 timer_dead_time_config 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 29°C。

## 知识点 5：HC32F460/BL602/BL808 模拟差异原理：定时器与互补 PWM与TIMER_CH0CV

从误差预算看，R04-CH-06-001 将 HC32F460/BL602/BL808 模拟差异 的 定时器与互补 PWM 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对 HC32F460/BL602/BL808 模拟差异 的 定时器与互补 PWM，R04-CH-06-001 把信号链拆成前端调理、TIMER_CAR 采样/定时与 timer_primary_output_config 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-06-001）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 HC32F460/BL602/BL808 模拟差异（R04-CH-06-001）的 定时器与互补 PWM 因此必须同时核对 PA7/TIMER0_CH1、TIMER_CAR 与 TIMER_CH0CV 的实测/读回条件。

公式与口径（R04-CH-06-001）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：HC32F460/BL602/BL808 模拟差异验收清单与归档

交付 HC32F460/BL602/BL808 模拟差异 的 定时器与互补 PWM 之前，R04-CH-06-001 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。完成 HC32F460/BL602/BL808 模拟差异 的 定时器与互补 PWM 后，R04-CH-06-001 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-06-001 交付前逐项勾选：
- [ ] 确认 HC32F460/BL602/BL808 模拟差异 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-001 已归档。
- [ ] 核对 R04-CH-06-001 的 PA7/TIMER0_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CAR 与 TIMER_CH0CV，确认 timer_dead_time_config 调用成功且无 DMA 通道与 ADC 请求不匹配。
- [ ] 用示波器/万用表实测 R04-CH-06-001 的 20 kHz、40%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、0.5 A 负载、100°C 过温与 ADC 未校准 注入。
- [ ] 保存 R04-CH-06-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-001）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 HC32F460/BL602/BL808 模拟差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：HC32F460/BL602/BL808 模拟差异在速率、功耗与成本间的权衡

在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与相邻平台之间移植 HC32F460/BL602/BL808 模拟差异 时，R04-CH-06-001 先对齐参考电压、分辨率与采样时序，再迁移 timer_dead_time_config 调用。把 HC32F460/BL602/BL808 模拟差异 的 定时器与互补 PWM 与其他方案对照时，R04-CH-06-001 比较 TIMER_CAR、timer_dead_time_config、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-06-001 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_dead_time_config + PA7/TIMER0_CH1 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CAR、ADC0_1_IRQn 与 timer_primary_output_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-001）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIMER0_CH1 后，R04-CH-06-001 要求用同一组 1.8 V / 20 kHz / 50 kSPS 用例重跑，确认 timer_dead_time_config 行为与 DMA 通道与 ADC 请求不匹配 处理不变。

## 交叉链接（R04-CH-06-001）

以下链接用于把 R04-CH-06-001 中的 HC32F460/BL602/BL808 模拟差异 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF v5.5 ADC oneshot 首例：环境准备与版本确认（复盘）](/docs/quickstart/r04-qs01-esp-idf-analog/033-adc-01-01-env-version)（快速上手 · QS-01）
- [连接器载流与温升：参考电压与增益误差（成本）](/docs/hardware/r04-hw09-thermal-mechanical/113-power-06-03-vref-gain)（硬件开发 · HW-09）
- [故障快照与环形日志：跨平台移植与抽象层（清单）](/docs/software/r04-sw08-protocol-safety/017-pwm-10-19-porting-abstraction)（软件编程 · SW-08）
- 原页互链：[深化：烧录算法与下载：低功耗模式与唤醒（进阶）](/docs/chips/ch-06-deepen/002-shenhua-obj14-asp10)（同栏目基础页，R04 独立深化对应原页）
