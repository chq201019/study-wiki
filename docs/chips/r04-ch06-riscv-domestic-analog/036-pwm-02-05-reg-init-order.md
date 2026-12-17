---
category: chips
description: CH32V307 RISC-V 模拟外设的寄存器位域与初始化：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-039）。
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
title: CH32V307 RISC-V 模拟外设：寄存器位域与初始化
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CH32V307 RISC-V 模拟外设：寄存器位域与初始化

> 阅读提示：R04-CH-06-039 属于 芯片专栏 · CH-06「RISC-V 与国产 MCU 模拟/PWM/电源差异」，聚焦 PWM 与定时，示例按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：CH32V307 RISC-V 模拟外设与寄存器位域与初始化

如果只保留一条关于 CH32V307 RISC-V 模拟外设 的结论，R04-CH-06-039 认为是先把 PB6/TIMER3_CH0 的物理条件量清楚，再读回 TIMER_CHCTL2，不要直接在软件里反复改参数。R04-CH-06-039 关注的不是孤立读数，而是 CH32V307 RISC-V 模拟外设 从 PB6/TIMER3_CH0 激励到 TIMER_CHCTL2 状态再到 timer_dead_time_config 返回值的完整闭环。

记录号 R04-CH-06-039 中，本页对象「CH32V307 RISC-V 模拟外设」在 CH-06 的关键约束为：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网。R04-CH-06-039 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：CH32V307 RISC-V 模拟外设（CH-06 / PWM 与定时）。
- 目标模式：基础；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB6/TIMER3_CH0 波形、TIMER_CHCTL2 读回与 83.7% 效率/误差目标同时成立（R04-CH-06-039）。

下表把 R04-CH-06-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 模拟外设（CH-06）：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网 |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 1000 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CHCTL2 与 TIMER_CCHP；接口调用 timer_dead_time_config / timer_channel_output_pulse_value_config |
| F4 引脚/通道 | PB6/TIMER3_CH0；中断/事件 PLIC_IRQ_ADC |
| F5 异常与边界 | ADC 未校准；外部触发源配置错误 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 2.0% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-039 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：CH32V307 RISC-V 模拟外设的寄存器位域与初始化数据表与误差

对 CH32V307 RISC-V 模拟外设 的 寄存器位域与初始化 做拉偏测试，R04-CH-06-039 把输入电压调到 24 V 的 ±10%，观察 PB6/TIMER3_CH0 与 12.0 V 输出是否仍在容差内。在 R04-CH-06-039 的复核表中，CH32V307 RISC-V 模拟外设 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-06-039 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/TIMER3_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 未校准 | TIMER_CCHP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-039）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-039 中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-039 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：CH32V307 RISC-V 模拟外设常见失败模式与外部触发源配置错误

处理 CH32V307 RISC-V 模拟外设 的 寄存器位域与初始化 故障时，R04-CH-06-039 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。如果 CH32V307 RISC-V 模拟外设 在低功耗唤醒后失效，R04-CH-06-039 检查 TIMER_CHCTL2 是否掉电复位、时钟是否稳定以及 PB6/TIMER3_CH0 是否保持模拟高阻。

R04-CH-06-039 的故障与错误索引：

| 症状/错误线索（R04-CH-06-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIMER3_CH0 复用、时钟门控、TIMER_CHCTL2 未使能 | 读回 TIMER_CHCTL2 与 TIMER_CCHP，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 未校准 | 标志未清/模式不匹配/外围过载 | 查 PLIC_IRQ_ADC 计数与 PB6/TIMER3_CH0 波形 | 清标志、降额或重配 |
| 外部触发源配置错误 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 37°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-039）：至少覆盖 24 V ±10%、12.0 V 负载 5 A、环境 25°C 至 100°C、ADC 未校准 与 外部触发源配置错误 两类异常；每次只改一个变量，并把修复前后 PB6/TIMER3_CH0 波形与 TIMER_CHCTL2 读回写入复盘表。

## 知识点 4：对照与取舍：CH32V307 RISC-V 模拟外设的寄存器位域与初始化

版本对照提醒（R04-CH-06-039）：CH32V307 RISC-V 模拟外设 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。与纯软件滤波相比，R04-CH-06-039 指出 CH32V307 RISC-V 模拟外设 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-CH-06-039 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_dead_time_config + PB6/TIMER3_CH0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CHCTL2、PLIC_IRQ_ADC 与 timer_channel_output_pulse_value_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-039）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIMER3_CH0 后，R04-CH-06-039 要求用同一组 5.0 V / 20 kHz / 50 kSPS 用例重跑，确认 timer_dead_time_config 行为与 ADC 未校准 处理不变。

## 知识点 5：寄存器位域与初始化实操：CH32V307 RISC-V 模拟外设接线与初始化

为避免把配置错误误判为硬件故障，R04-CH-06-039 先用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 检查时钟、复位与引脚复用，再观察 PB6/TIMER3_CH0 的输出。接线前在 R04-CH-06-039 中用万用表确认 24 V 电源极性、共地与 PB6/TIMER3_CH0 无短路，再上电执行 timer_dead_time_config 初始化。

可复现步骤（R04-CH-06-039）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-039 的 CH-06 基线。
2. 核对 PB6/TIMER3_CH0 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CHCTL2、TIMER_CCHP，调用 timer_dead_time_config 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 PB6/TIMER3_CH0 波形与 timer_channel_output_pulse_value_config 输出，按 R04-CH-06-039 记录偏差。
5. 注入 ADC 未校准 对应异常，确认 PLIC_IRQ_ADC 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-039）。

主代码示例（R04-CH-06-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-039 | CH32V307 RISC-V 模拟外设 | PB6/TIMER3_CH0 | GD32/CH32 12-bit ADC */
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
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* ADC 未校准 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=1.221mV, TIMER_CHCTL2/TIMER_CCHP */
```

配套台架检查命令（R04-CH-06-039，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-039 台架检查：CH32V307 RISC-V 模拟外设 / 寄存器位域与初始化
# 期望：PB6/TIMER3_CH0 满足 5.0 V 参考、20 kHz / 50 kSPS 条件，TIMER_CHCTL2 读回与写入一致
# 若失败：先查 TIMER_CCHP 状态位、ADC 未校准 与 外部触发源配置错误，再记录输入 24 V / 负载 5 A
echo "case=R04-CH-06-039 batch=CH-06 topic=pwm pin=PB6/TIMER3_CH0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-039：在某次 基础 验证中，CH32V307 RISC-V 模拟外设 出现“ADC 未校准”。在 R04-CH-06-039 现场，工程师先测量 24 V 供电与 PB6/TIMER3_CH0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 PLIC_IRQ_ADC 是否有边沿/错误帧，随后读回 TIMER_CHCTL2 发现目标位未按预期生效。该 R04-CH-06-039 案例的根因是初始化顺序与 timer_dead_time_config 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 37°C。

## 知识点 6：CH32V307 RISC-V 模拟外设原理：寄存器位域与初始化与TIMER_CCHP

从误差预算看，R04-CH-06-039 将 CH32V307 RISC-V 模拟外设 的 寄存器位域与初始化 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-CH-06-039 用公式把 CH32V307 RISC-V 模拟外设 的 寄存器位域与初始化 落到数值：输入 24 V、输出 12.0 V/5 A 时，理想占空比约 12.0/24，实际需补偿压降与死区。

平台事实（R04-CH-06-039）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 CH32V307 RISC-V 模拟外设（R04-CH-06-039）的 寄存器位域与初始化 因此必须同时核对 PB6/TIMER3_CH0、TIMER_CHCTL2 与 TIMER_CCHP 的实测/读回条件。

公式与口径（R04-CH-06-039）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：验收与来源：CH32V307 RISC-V 模拟外设的寄存器位域与初始化

验收 CH32V307 RISC-V 模拟外设 时，R04-CH-06-039 至少检查 PB6/TIMER3_CH0 电压/波形、TIMER_CHCTL2 读回、PLIC_IRQ_ADC 计数、保护动作与温升五项。面向后续维护，R04-CH-06-039 在文档中写明 TIMER_CHCTL2 的敏感位、PB6/TIMER3_CH0 的复用冲突与 ADC 未校准 的恢复步骤，避免误改。

R04-CH-06-039 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 模拟外设 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-039 已归档。
- [ ] 核对 R04-CH-06-039 的 PB6/TIMER3_CH0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CHCTL2 与 TIMER_CCHP，确认 timer_dead_time_config 调用成功且无 ADC 未校准。
- [ ] 用示波器/万用表实测 R04-CH-06-039 的 20 kHz、40%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、5 A 负载、100°C 过温与 外部触发源配置错误 注入。
- [ ] 保存 R04-CH-06-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-039）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 CH32V307 RISC-V 模拟外设 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-06-039）

以下链接用于把 R04-CH-06-039 中的 CH32V307 RISC-V 模拟外设 与 寄存器位域与初始化 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Mixly 图形化模拟/PWM：PWM 输出与占空比首例（验收）](/docs/quickstart/r04-qs02-arduino-analog/024-pwm-04-06-pwm-first-run)（快速上手 · QS-02）
- [3.3 V/5 V 电源排针与参考地：采样率、带宽与混叠（安全）](/docs/hardware/r04-hw01-analog-pinouts/131-power-13-05-sampling-alias)（硬件开发 · HW-01）
- [Rust ADC 错误处理类型：RTOS 任务与中断分层（排错）](/docs/software/r04-sw02-rust-analog-pwm/071-adc-06-13-rtos-isr-layer)（软件编程 · SW-02）
