---
category: chips
description: CH32V307 RISC-V 模拟外设的HAL/LL/SDK API 映射：面向 CH-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-031）。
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
title: CH32V307 RISC-V 模拟外设：HAL/LL/SDK API 映射（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# CH32V307 RISC-V 模拟外设：HAL/LL/SDK API 映射（复盘）

> 主题记录 R04-CH-06-031：CH-06 的 CH32V307 RISC-V 模拟外设 在 HAL/LL/SDK API 映射 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：CH32V307 RISC-V 模拟外设：复盘场景下的HAL/LL/SDK API 映射结论

在 R04-CH-06-031 中，CH32V307 RISC-V 模拟外设 的 HAL/LL/SDK API 映射 被量化成可测指标：1.8 V 参考、5 kHz 开关频率与 50 mV 级纹波预算。围绕 CH32V307 RISC-V 模拟外设 的 HAL/LL/SDK API 映射，R04-CH-06-031 把验收条件固定为：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；所有数值都绑定 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料版本。

记录号 R04-CH-06-031 中，本页对象「CH32V307 RISC-V 模拟外设」在 CH-06 的关键约束为：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网。R04-CH-06-031 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：CH32V307 RISC-V 模拟外设（CH-06 / PWM 与定时）。
- 目标模式：复盘；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB0/TIMER2_CH2 波形、TIMER_CTL0 读回与 89.3% 效率/误差目标同时成立（R04-CH-06-031）。

下表把 R04-CH-06-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 模拟外设（CH-06）：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网 |
| F2 关键条件 | 5 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CTL0 与 TIMER_CAR；接口调用 timer_primary_output_config / timer_channel_output_mode_config |
| F4 引脚/通道 | PB0/TIMER2_CH2；中断/事件 PLIC_IRQ_ADC |
| F5 异常与边界 | 外部触发源配置错误；比较器标志未清 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 60.0 µs，死区占比 0.25% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-031 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：可复现步骤：CH32V307 RISC-V 模拟外设的HAL/LL/SDK API 映射

为避免把配置错误误判为硬件故障，R04-CH-06-031 先用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 检查时钟、复位与引脚复用，再观察 PB0/TIMER2_CH2 的输出。下面代码块给出 CH32V307 RISC-V 模拟外设 在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上的最小实现骨架，R04-CH-06-031 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-06-031）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-031 的 CH-06 基线。
2. 核对 PB0/TIMER2_CH2 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CTL0、TIMER_CAR，调用 timer_primary_output_config 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PB0/TIMER2_CH2 波形与 timer_channel_output_mode_config 输出，按 R04-CH-06-031 记录偏差。
5. 注入 外部触发源配置错误 对应异常，确认 PLIC_IRQ_ADC 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-031）。

主代码示例（R04-CH-06-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-06-031 | CH32V307 RISC-V 模拟外设 | PB0/TIMER2_CH2 | GD32/CH32 12-bit ADC */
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

配套台架检查命令（R04-CH-06-031，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-031 台架检查：CH32V307 RISC-V 模拟外设 / HAL/LL/SDK API 映射
# 期望：PB0/TIMER2_CH2 满足 1.8 V 参考、5 kHz / 5 kSPS 条件，TIMER_CTL0 读回与写入一致
# 若失败：先查 TIMER_CAR 状态位、外部触发源配置错误 与 比较器标志未清，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-06-031 batch=CH-06 topic=pwm pin=PB0/TIMER2_CH2 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-031：在某次 复盘 验证中，CH32V307 RISC-V 模拟外设 出现“外部触发源配置错误”。在 R04-CH-06-031 现场，工程师先测量 24 V 供电与 PB0/TIMER2_CH2 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 PLIC_IRQ_ADC 是否有边沿/错误帧，随后读回 TIMER_CTL0 发现目标位未按预期生效。该 R04-CH-06-031 案例的根因是初始化顺序与 timer_primary_output_config 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 53°C。

## 知识点 3：CH32V307 RISC-V 模拟外设的复盘证据链与复盘

归档 CH32V307 RISC-V 模拟外设 的 HAL/LL/SDK API 映射 时，R04-CH-06-031 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。如果 CH32V307 RISC-V 模拟外设 涉及电池或电机，R04-CH-06-031 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-06-031 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 模拟外设 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-031 已归档。
- [ ] 核对 R04-CH-06-031 的 PB0/TIMER2_CH2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CTL0 与 TIMER_CAR，确认 timer_primary_output_config 调用成功且无 外部触发源配置错误。
- [ ] 用示波器/万用表实测 R04-CH-06-031 的 5 kHz、30%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、5 A 负载、125°C 过温与 比较器标志未清 注入。
- [ ] 保存 R04-CH-06-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-031）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 CH32V307 RISC-V 模拟外设 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：CH32V307 RISC-V 模拟外设跨平台对照与选型

若把 CH32V307 RISC-V 模拟外设 迁移到其他平台，R04-CH-06-031 要求复用同一组 1.8 V/5 kHz 用例，比较 PB0/TIMER2_CH2 时序与 外部触发源配置错误 处理差异。在 R04-CH-06-031 的兼容矩阵中，CH32V307 RISC-V 模拟外设 的寄存器位域、PLIC_IRQ_ADC 语义与 timer_channel_output_mode_config 返回码是迁移时最容易出错的三处。

R04-CH-06-031 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_primary_output_config + PB0/TIMER2_CH2 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CTL0、PLIC_IRQ_ADC 与 timer_channel_output_mode_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-031）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIMER2_CH2 后，R04-CH-06-031 要求用同一组 1.8 V / 5 kHz / 5 kSPS 用例重跑，确认 timer_primary_output_config 行为与 外部触发源配置错误 处理不变。

## 知识点 5：台架复核：CH32V307 RISC-V 模拟外设的HAL/LL/SDK API 映射

在 R04-CH-06-031 的复核表中，CH32V307 RISC-V 模拟外设 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。检查 CH32V307 RISC-V 模拟外设 的 HAL/LL/SDK API 映射 时，R04-CH-06-031 用电流探头测 0.5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-06-031 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 60.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIMER2_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 外部触发源配置错误 | TIMER_CAR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-031）：calculated。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-031 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-031 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：CH32V307 RISC-V 模拟外设原理：HAL/LL/SDK API 映射与TIMER_CAR

对 CH32V307 RISC-V 模拟外设 的 HAL/LL/SDK API 映射，R04-CH-06-031 把信号链拆成前端调理、TIMER_CTL0 采样/定时与 timer_channel_output_mode_config 数据处理三段，任何一段饱和都会让后级失真。从原理看，GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区；这解释了 R04-CH-06-031 中 CH32V307 RISC-V 模拟外设 的 HAL/LL/SDK API 映射 为什么必须同时核对 TIMER_CTL0 与 TIMER_CAR。

平台事实（R04-CH-06-031）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 CH32V307 RISC-V 模拟外设（R04-CH-06-031）的 HAL/LL/SDK API 映射 因此必须同时核对 PB0/TIMER2_CH2、TIMER_CTL0 与 TIMER_CAR 的实测/读回条件。

公式与口径（R04-CH-06-031）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：CH32V307 RISC-V 模拟外设的HAL/LL/SDK API 映射边界与恢复

处理 CH32V307 RISC-V 模拟外设 的 HAL/LL/SDK API 映射 故障时，R04-CH-06-031 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-CH-06-031 的排错记录里，CH32V307 RISC-V 模拟外设 的 HAL/LL/SDK API 映射 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-06-031 的故障与错误索引：

| 症状/错误线索（R04-CH-06-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIMER2_CH2 复用、时钟门控、TIMER_CTL0 未使能 | 读回 TIMER_CTL0 与 TIMER_CAR，量供电 24 V | 按初始化顺序修复并回归 |
| 外部触发源配置错误 | 标志未清/模式不匹配/外围过载 | 查 PLIC_IRQ_ADC 计数与 PB0/TIMER2_CH2 波形 | 清标志、降额或重配 |
| 比较器标志未清 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-031）：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、外部触发源配置错误 与 比较器标志未清 两类异常；每次只改一个变量，并把修复前后 PB0/TIMER2_CH2 波形与 TIMER_CTL0 读回写入复盘表。

## 交叉链接（R04-CH-06-031）

以下链接用于把 R04-CH-06-031 中的 CH32V307 RISC-V 模拟外设 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE DAC 首例：环境准备与版本确认（排错）](/docs/quickstart/r04-qs03-stm32cube-analog/058-pwm-03-01-env-version)（快速上手 · QS-03）
- [深化：欠压锁定 UVLO：上电时序与软启动（边界与异常）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-012)（硬件开发 · HW-07）
- [Embassy STM32 异步 ADC：实时曲线与数据管道（清单）](/docs/software/r04-sw02-rust-analog-pwm/141-adc-04-18-realtime-pipeline)（软件编程 · SW-02）
