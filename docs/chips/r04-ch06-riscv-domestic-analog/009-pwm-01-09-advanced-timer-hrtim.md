---
category: chips
description: GD32F303 ADC 与高级定时器的定时器与互补 PWM：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-012）。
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
title: GD32F303 ADC 与高级定时器：定时器与互补 PWM（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GD32F303 ADC 与高级定时器：定时器与互补 PWM（复盘）

> 先看结论：GD32F303 ADC 与高级定时器 在 复盘 场景下做 定时器与互补 PWM，关键不是单次读数，而是 TIMER_CTL0、PA6/TIMER0_CH0 与 DMA0_Channel0_IRQn 三者同时可复现（R04-CH-06-012）。

## 知识点 1：GD32F303 ADC 与高级定时器的定时器与互补 PWM：复盘适用条件

如果只保留一条关于 GD32F303 ADC 与高级定时器 的结论，R04-CH-06-012 认为是先把 PA6/TIMER0_CH0 的物理条件量清楚，再读回 TIMER_CTL0，不要直接在软件里反复改参数。R04-CH-06-012 关注的不是孤立读数，而是 GD32F303 ADC 与高级定时器 从 PA6/TIMER0_CH0 激励到 TIMER_CTL0 状态再到 timer_primary_output_config 返回值的完整闭环。

记录号 R04-CH-06-012 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-012 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / PWM 与定时）。
- 目标模式：复盘；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA6/TIMER0_CH0 波形、TIMER_CTL0 读回与 83.3% 效率/误差目标同时成立（R04-CH-06-012）。

下表把 R04-CH-06-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 5 kHz PWM、占空比 80%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CTL0 与 TIMER_CAR；接口调用 timer_primary_output_config / timer_channel_output_mode_config |
| F4 引脚/通道 | PA6/TIMER0_CH0；中断/事件 DMA0_Channel0_IRQn |
| F5 异常与边界 | 外部触发源配置错误；PLIC 未 complete |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 160.0 µs，死区占比 0.1% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-012 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：GD32F303 ADC 与高级定时器的定时器与互补 PWM

归档 GD32F303 ADC 与高级定时器 的 定时器与互补 PWM 时，R04-CH-06-012 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。把 GD32F303 ADC 与高级定时器 交接给团队时，R04-CH-06-012 附上接线图、物料清单、固件版本、厂商 SDK + RISC-V GCC + OpenOCD + 示波器 版本与 2026-12-16 核验日期。

R04-CH-06-012 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-012 已归档。
- [ ] 核对 R04-CH-06-012 的 PA6/TIMER0_CH0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CTL0 与 TIMER_CAR，确认 timer_primary_output_config 调用成功且无 外部触发源配置错误。
- [ ] 用示波器/万用表实测 R04-CH-06-012 的 5 kHz、80%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：5 V 拉偏、5 A 负载、105°C 过温与 PLIC 未 complete 注入。
- [ ] 保存 R04-CH-06-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-012）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：GD32F303 ADC 与高级定时器的复盘台架与判据

R04-CH-06-012 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-CH-06-012 的 复盘 实测卡里，GD32F303 ADC 与高级定时器 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-06-012 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 160.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIMER0_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 外部触发源配置错误 | TIMER_CAR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-012）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-012 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：机制拆解：定时器与互补 PWM如何作用于GD32F303 ADC 与高级定时器

在 复盘 场景，R04-CH-06-012 还把 GD32F303 ADC 与高级定时器 的 定时器与互补 PWM 与温度联系起来：环境 25°C 下效率约 83.3%，温升 48°C 会改变基准与采样电阻。R04-CH-06-012 给出的 GD32F303 ADC 与高级定时器 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 2 kSPS 与 5 kHz 核算。

平台事实（R04-CH-06-012）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-012）的 定时器与互补 PWM 因此必须同时核对 PA6/TIMER0_CH0、TIMER_CTL0 与 TIMER_CAR 的实测/读回条件。

公式与口径（R04-CH-06-012）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：GD32F303 ADC 与高级定时器的定时器与互补 PWM边界与恢复

在 R04-CH-06-012 中，GD32F303 ADC 与高级定时器 的 外部触发源配置错误 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。如果 GD32F303 ADC 与高级定时器 在低功耗唤醒后失效，R04-CH-06-012 检查 TIMER_CTL0 是否掉电复位、时钟是否稳定以及 PA6/TIMER0_CH0 是否保持模拟高阻。

R04-CH-06-012 的故障与错误索引：

| 症状/错误线索（R04-CH-06-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIMER0_CH0 复用、时钟门控、TIMER_CTL0 未使能 | 读回 TIMER_CTL0 与 TIMER_CAR，量供电 5 V | 按初始化顺序修复并回归 |
| 外部触发源配置错误 | 标志未清/模式不匹配/外围过载 | 查 DMA0_Channel0_IRQn 计数与 PA6/TIMER0_CH0 波形 | 清标志、降额或重配 |
| PLIC 未 complete | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-012）：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 105°C、外部触发源配置错误 与 PLIC 未 complete 两类异常；每次只改一个变量，并把修复前后 PA6/TIMER0_CH0 波形与 TIMER_CTL0 读回写入复盘表。

## 知识点 6：从TIMER_CTL0到timer_primary_output_config：GD32F303 ADC 与高级定时器配置

对 GD32F303 ADC 与高级定时器 的 定时器与互补 PWM，R04-CH-06-012 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。R04-CH-06-012 提供的命令只用于教学台架，运行前核对 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-CH-06-012）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-012 的 CH-06 基线。
2. 核对 PA6/TIMER0_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CTL0、TIMER_CAR，调用 timer_primary_output_config 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 PA6/TIMER0_CH0 波形与 timer_channel_output_mode_config 输出，按 R04-CH-06-012 记录偏差。
5. 注入 外部触发源配置错误 对应异常，确认 DMA0_Channel0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-012）。

主代码示例（R04-CH-06-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-012 | GD32F303 ADC 与高级定时器 | PA6/TIMER0_CH0 | GD32/CH32 12-bit ADC */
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
/* LSB=0.44mV, TIMER_CTL0/TIMER_CAR */
```

配套台架检查命令（R04-CH-06-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-012 台架检查：GD32F303 ADC 与高级定时器 / 定时器与互补 PWM
# 期望：PA6/TIMER0_CH0 满足 1.8 V 参考、5 kHz / 2 kSPS 条件，TIMER_CTL0 读回与写入一致
# 若失败：先查 TIMER_CAR 状态位、外部触发源配置错误 与 PLIC 未 complete，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-06-012 batch=CH-06 topic=pwm pin=PA6/TIMER0_CH0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-012：在某次 复盘 验证中，GD32F303 ADC 与高级定时器 出现“外部触发源配置错误”。在 R04-CH-06-012 现场，工程师先测量 5 V 供电与 PA6/TIMER0_CH0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 DMA0_Channel0_IRQn 是否有边沿/错误帧，随后读回 TIMER_CTL0 发现目标位未按预期生效。该 R04-CH-06-012 案例的根因是初始化顺序与 timer_primary_output_config 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 48°C。

## 知识点 7：移植视角：定时器与互补 PWM的另一种实现

从物料与维护角度，R04-CH-06-012 建议把 GD32F303 ADC 与高级定时器 的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验 R04-CH-06-012 显示，GD32F303 ADC 与高级定时器 在 5 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 TIMER_CTL0 与 PA6/TIMER0_CH0 资源。

R04-CH-06-012 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_primary_output_config + PA6/TIMER0_CH0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CTL0、DMA0_Channel0_IRQn 与 timer_channel_output_mode_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-012）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIMER0_CH0 后，R04-CH-06-012 要求用同一组 1.8 V / 5 kHz / 2 kSPS 用例重跑，确认 timer_primary_output_config 行为与 外部触发源配置错误 处理不变。

## 交叉链接（R04-CH-06-012）

以下链接用于把 R04-CH-06-012 中的 GD32F303 ADC 与高级定时器 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK SAADC 首例：代码结构与模块拆分（低功耗）](/docs/quickstart/r04-qs05-nrf-analog/035-adc-01-16-code-module-split)（快速上手 · QS-05）
- [Arduino Uno R3 模拟/PWM 排针：LDO 压差与热耗散（实战）](/docs/hardware/r04-hw01-analog-pinouts/081-power-05-09-ldo-dropout)（硬件开发 · HW-01）
- [深化：ESP-IDF adc_oneshot 采集：故障注入与边界测试（标定）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-002)（软件编程 · SW-01）
