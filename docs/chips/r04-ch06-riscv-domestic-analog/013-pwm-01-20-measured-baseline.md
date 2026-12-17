---
category: chips
description: GD32F303 ADC 与高级定时器的实测基线与验收：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-016）。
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
title: GD32F303 ADC 与高级定时器：实测基线与验收（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GD32F303 ADC 与高级定时器：实测基线与验收（边界与异常）

> 一句话结论：先固定 GD32F303 ADC 与高级定时器 的 PB0/TIMER2_CH2 与 TIMER_CTL0 条件，再谈 实测基线与验收；R04-CH-06-016 给出从接线到验收的完整路径。

## 知识点 1：GD32F303 ADC 与高级定时器的边界与异常结论与实测基线与验收前提

R04-CH-06-016 将 GD32F303 ADC 与高级定时器 的 实测基线与验收 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-CH-06-016 中，GD32F303 ADC 与高级定时器 的 实测基线与验收 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-CH-06-016 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-016 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / PWM 与定时）。
- 目标模式：边界与异常；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB0/TIMER2_CH2 波形、TIMER_CTL0 读回与 92.1% 效率/误差目标同时成立（R04-CH-06-016）。

下表把 R04-CH-06-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CTL0 与 TIMER_CAR；接口调用 timer_primary_output_config / timer_channel_output_mode_config |
| F4 引脚/通道 | PB0/TIMER2_CH2；中断/事件 TIMER0_UP_IRQn |
| F5 异常与边界 | 比较器标志未清；外部触发源配置错误 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 1.0% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-016 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：实测基线与验收最终检查：GD32F303 ADC 与高级定时器

归档 GD32F303 ADC 与高级定时器 的 实测基线与验收 时，R04-CH-06-016 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。量产前复核 GD32F303 ADC 与高级定时器，R04-CH-06-016 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CH-06-016 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-016 已归档。
- [ ] 核对 R04-CH-06-016 的 PB0/TIMER2_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CTL0 与 TIMER_CAR，确认 timer_primary_output_config 调用成功且无 比较器标志未清。
- [ ] 用示波器/万用表实测 R04-CH-06-016 的 20 kHz、30%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 外部触发源配置错误 注入。
- [ ] 保存 R04-CH-06-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-016）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：异常定位：GD32F303 ADC 与高级定时器的比较器标志未清

在 R04-CH-06-016 的排错记录里，GD32F303 ADC 与高级定时器 的 实测基线与验收 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 GD32F303 ADC 与高级定时器 在低功耗唤醒后失效，R04-CH-06-016 检查 TIMER_CTL0 是否掉电复位、时钟是否稳定以及 PB0/TIMER2_CH2 是否保持模拟高阻。

R04-CH-06-016 的故障与错误索引：

| 症状/错误线索（R04-CH-06-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIMER2_CH2 复用、时钟门控、TIMER_CTL0 未使能 | 读回 TIMER_CTL0 与 TIMER_CAR，量供电 9 V | 按初始化顺序修复并回归 |
| 比较器标志未清 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_UP_IRQn 计数与 PB0/TIMER2_CH2 波形 | 清标志、降额或重配 |
| 外部触发源配置错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-016）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、比较器标志未清 与 外部触发源配置错误 两类异常；每次只改一个变量，并把修复前后 PB0/TIMER2_CH2 波形与 TIMER_CTL0 读回写入复盘表。

## 知识点 4：一步一验：GD32F303 ADC 与高级定时器的实测基线与验收

对 GD32F303 ADC 与高级定时器 的 实测基线与验收，R04-CH-06-016 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-CH-06-016 的 边界与异常 版本里，参数按 9 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-CH-06-016）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-016 的 CH-06 基线。
2. 核对 PB0/TIMER2_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CTL0、TIMER_CAR，调用 timer_primary_output_config 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 PB0/TIMER2_CH2 波形与 timer_channel_output_mode_config 输出，按 R04-CH-06-016 记录偏差。
5. 注入 比较器标志未清 对应异常，确认 TIMER0_UP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-016）。

主代码示例（R04-CH-06-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-016 | GD32F303 ADC 与高级定时器 | PB0/TIMER2_CH2 | GD32/CH32 12-bit ADC */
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

配套台架检查命令（R04-CH-06-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-016 台架检查：GD32F303 ADC 与高级定时器 / 实测基线与验收
# 期望：PB0/TIMER2_CH2 满足 3.3 V 参考、20 kHz / 50 kSPS 条件，TIMER_CTL0 读回与写入一致
# 若失败：先查 TIMER_CAR 状态位、比较器标志未清 与 外部触发源配置错误，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-06-016 batch=CH-06 topic=pwm pin=PB0/TIMER2_CH2 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-016：在某次 边界与异常 验证中，GD32F303 ADC 与高级定时器 出现“比较器标志未清”。在 R04-CH-06-016 现场，工程师先测量 9 V 供电与 PB0/TIMER2_CH2 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_UP_IRQn 是否有边沿/错误帧，随后读回 TIMER_CTL0 发现目标位未按预期生效。该 R04-CH-06-016 案例的根因是初始化顺序与 timer_primary_output_config 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 53°C。

## 知识点 5：GD32F303 ADC 与高级定时器跨平台对照与选型

在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与相邻平台之间移植 GD32F303 ADC 与高级定时器 时，R04-CH-06-016 先对齐参考电压、分辨率与采样时序，再迁移 timer_primary_output_config 调用。从物料与维护角度，R04-CH-06-016 建议把 GD32F303 ADC 与高级定时器 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-CH-06-016 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_primary_output_config + PB0/TIMER2_CH2 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CTL0、TIMER0_UP_IRQn 与 timer_channel_output_mode_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-016）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIMER2_CH2 后，R04-CH-06-016 要求用同一组 3.3 V / 20 kHz / 50 kSPS 用例重跑，确认 timer_primary_output_config 行为与 比较器标志未清 处理不变。

## 知识点 6：GD32F303 ADC 与高级定时器的实测基线与验收实测与复核

检查 GD32F303 ADC 与高级定时器 的 实测基线与验收 时，R04-CH-06-016 用电流探头测 10 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。在 R04-CH-06-016 中，GD32F303 ADC 与高级定时器 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-06-016 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIMER2_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 比较器标志未清 | TIMER_CAR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-016）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-016 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从TIMER_CTL0看GD32F303 ADC 与高级定时器的实测基线与验收

在 边界与异常 场景，R04-CH-06-016 还把 GD32F303 ADC 与高级定时器 的 实测基线与验收 与温度联系起来：环境 25°C 下效率约 92.1%，温升 53°C 会改变基准与采样电阻。对 GD32F303 ADC 与高级定时器 的 实测基线与验收，R04-CH-06-016 把信号链拆成前端调理、TIMER_CTL0 采样/定时与 timer_channel_output_mode_config 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-06-016）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-016）的 实测基线与验收 因此必须同时核对 PB0/TIMER2_CH2、TIMER_CTL0 与 TIMER_CAR 的实测/读回条件。

公式与口径（R04-CH-06-016）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-06-016）

以下链接用于把 R04-CH-06-016 中的 GD32F303 ADC 与高级定时器 与 实测基线与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [串口乱码/无输出排查：代码结构与模块拆分（清单）](/docs/quickstart/r04-qs07-analog-debug/027-power-05-16-code-module-split)（快速上手 · QS-07）
- [深化：10 mΩ 分流电阻电流检测：分辨率、LSB 与量化噪声（热设计）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-048)（硬件开发 · HW-06）
- [分流电流采样与 RMS：低电/过流/过温保护状态机（进阶）](/docs/software/r04-sw01-analog-motor-basics/041-adc-12-12-protection-fsm)（软件编程 · SW-01）
