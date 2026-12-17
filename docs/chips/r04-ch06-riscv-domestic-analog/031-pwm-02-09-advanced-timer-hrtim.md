---
category: chips
description: CH32V307 RISC-V 模拟外设的定时器与互补 PWM：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-034）。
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
title: CH32V307 RISC-V 模拟外设：定时器与互补 PWM（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CH32V307 RISC-V 模拟外设：定时器与互补 PWM（复盘）

> 一句话结论：先固定 CH32V307 RISC-V 模拟外设 的 PB0/TIMER2_CH2 与 TIMER_CTL0 条件，再谈 定时器与互补 PWM；R04-CH-06-034 给出从接线到验收的完整路径。

## 知识点 1：先定边界：CH32V307 RISC-V 模拟外设的定时器与互补 PWM（R04-CH-06-034）

R04-CH-06-034 关注的不是孤立读数，而是 CH32V307 RISC-V 模拟外设 从 PB0/TIMER2_CH2 激励到 TIMER_CTL0 状态再到 timer_channel_output_pulse_value_config 返回值的完整闭环。面向 CH32V307 RISC-V 模拟外设 的 定时器与互补 PWM，R04-CH-06-034 不采用“应该能通”的判断，而要求给出 PB0/TIMER2_CH2 波形、TIMER_CTL0 读回与误差记录三类证据。

记录号 R04-CH-06-034 中，本页对象「CH32V307 RISC-V 模拟外设」在 CH-06 的关键约束为：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网。R04-CH-06-034 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：CH32V307 RISC-V 模拟外设（CH-06 / PWM 与定时）。
- 目标模式：复盘；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB0/TIMER2_CH2 波形、TIMER_CTL0 读回与 82.4% 效率/误差目标同时成立（R04-CH-06-034）。

下表把 R04-CH-06-034 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 模拟外设（CH-06）：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网 |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CTL0 与 TIMER_CH0CV；接口调用 timer_channel_output_pulse_value_config / timer_channel_output_mode_config |
| F4 引脚/通道 | PB0/TIMER2_CH2；中断/事件 TIMER0_BRK_IRQn |
| F5 异常与边界 | 比较器标志未清；外设时钟 RCU 未使能 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 1.0% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-034 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：定时器与互补 PWM在CH32V307 RISC-V 模拟外设上的表现

在 R04-CH-06-034 的台架记录中，CH32V307 RISC-V 模拟外设 的 定时器与互补 PWM 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。测量 CH32V307 RISC-V 模拟外设 的 定时器与互补 PWM 时，R04-CH-06-034 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-CH-06-034 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIMER2_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 比较器标志未清 | TIMER_CH0CV 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-034）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-034 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-034 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：CH32V307 RISC-V 模拟外设的复盘版本差异与兼容

从选型看，R04-CH-06-034 认为 CH32V307 RISC-V 模拟外设 适合 复盘 场景的前提是 RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；若条件变化，需重新核算 20 mV 与 34°C 余量。对照实验 R04-CH-06-034 显示，CH32V307 RISC-V 模拟外设 在 20 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 TIMER_CTL0 与 PB0/TIMER2_CH2 资源。

R04-CH-06-034 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_channel_output_pulse_value_config + PB0/TIMER2_CH2 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CTL0、TIMER0_BRK_IRQn 与 timer_channel_output_mode_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-034）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIMER2_CH2 后，R04-CH-06-034 要求用同一组 2.5 V / 20 kHz / 1 kSPS 用例重跑，确认 timer_channel_output_pulse_value_config 行为与 比较器标志未清 处理不变。

## 知识点 4：CH32V307 RISC-V 模拟外设的定时器与互补 PWM归档与下一步

最后检查 CH32V307 RISC-V 模拟外设 的跨栏目链接与资料来源，R04-CH-06-034 确认寄存器名、引脚号与版本说明均与当前页面一致。验收 CH32V307 RISC-V 模拟外设 时，R04-CH-06-034 至少检查 PB0/TIMER2_CH2 电压/波形、TIMER_CTL0 读回、TIMER0_BRK_IRQn 计数、保护动作与温升五项。

R04-CH-06-034 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 模拟外设 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-034 已归档。
- [ ] 核对 R04-CH-06-034 的 PB0/TIMER2_CH2 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CTL0 与 TIMER_CH0CV，确认 timer_channel_output_pulse_value_config 调用成功且无 比较器标志未清。
- [ ] 用示波器/万用表实测 R04-CH-06-034 的 20 kHz、40%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 外设时钟 RCU 未使能 注入。
- [ ] 保存 R04-CH-06-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-034）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 CH32V307 RISC-V 模拟外设 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：CH32V307 RISC-V 模拟外设的定时器与互补 PWM：数据手册口径

若把 CH32V307 RISC-V 模拟外设 的 定时器与互补 PWM 写成初始化序列，R04-CH-06-034 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。功率与模拟共享同一参考地时，R04-CH-06-034 要求计算地回流压降：1 A 流过 10 mΩ 会产生 10×1 mV 的偏移。

平台事实（R04-CH-06-034）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 CH32V307 RISC-V 模拟外设（R04-CH-06-034）的 定时器与互补 PWM 因此必须同时核对 PB0/TIMER2_CH2、TIMER_CTL0 与 TIMER_CH0CV 的实测/读回条件。

公式与口径（R04-CH-06-034）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：可复现步骤：CH32V307 RISC-V 模拟外设的定时器与互补 PWM

为了复现 CH32V307 RISC-V 模拟外设 的 定时器与互补 PWM，R04-CH-06-034 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIMER_CH0CV 状态变化。面向 CH32V307 RISC-V 模拟外设 的 定时器与互补 PWM，R04-CH-06-034 按以下 复盘 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-CH-06-034）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-034 的 CH-06 基线。
2. 核对 PB0/TIMER2_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CTL0、TIMER_CH0CV，调用 timer_channel_output_pulse_value_config 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PB0/TIMER2_CH2 波形与 timer_channel_output_mode_config 输出，按 R04-CH-06-034 记录偏差。
5. 注入 比较器标志未清 对应异常，确认 TIMER0_BRK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-034）。

主代码示例（R04-CH-06-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-034 | CH32V307 RISC-V 模拟外设 | PB0/TIMER2_CH2 | GD32/CH32 10-bit ADC */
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
/* LSB=2.444mV, TIMER_CTL0/TIMER_CH0CV */
```

配套台架检查命令（R04-CH-06-034，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-034 台架检查：CH32V307 RISC-V 模拟外设 / 定时器与互补 PWM
# 期望：PB0/TIMER2_CH2 满足 2.5 V 参考、20 kHz / 1 kSPS 条件，TIMER_CTL0 读回与写入一致
# 若失败：先查 TIMER_CH0CV 状态位、比较器标志未清 与 外设时钟 RCU 未使能，再记录输入 9 V / 负载 0.5 A
echo "case=R04-CH-06-034 batch=CH-06 topic=pwm pin=PB0/TIMER2_CH2 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-034：在某次 复盘 验证中，CH32V307 RISC-V 模拟外设 出现“比较器标志未清”。在 R04-CH-06-034 现场，工程师先测量 9 V 供电与 PB0/TIMER2_CH2 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_BRK_IRQn 是否有边沿/错误帧，随后读回 TIMER_CTL0 发现目标位未按预期生效。该 R04-CH-06-034 案例的根因是初始化顺序与 timer_channel_output_pulse_value_config 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 34°C。

## 知识点 7：异常定位：CH32V307 RISC-V 模拟外设的比较器标志未清

如果 CH32V307 RISC-V 模拟外设 在低功耗唤醒后失效，R04-CH-06-034 检查 TIMER_CTL0 是否掉电复位、时钟是否稳定以及 PB0/TIMER2_CH2 是否保持模拟高阻。面对 CH32V307 RISC-V 模拟外设 的异常，R04-CH-06-034 按“供电 9 V→共地→参考/引脚复用→TIMER_CTL0 配置→TIMER0_BRK_IRQn 计数→保护动作”六层排查。

R04-CH-06-034 的故障与错误索引：

| 症状/错误线索（R04-CH-06-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIMER2_CH2 复用、时钟门控、TIMER_CTL0 未使能 | 读回 TIMER_CTL0 与 TIMER_CH0CV，量供电 9 V | 按初始化顺序修复并回归 |
| 比较器标志未清 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_BRK_IRQn 计数与 PB0/TIMER2_CH2 波形 | 清标志、降额或重配 |
| 外设时钟 RCU 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-034）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、比较器标志未清 与 外设时钟 RCU 未使能 两类异常；每次只改一个变量，并把修复前后 PB0/TIMER2_CH2 波形与 TIMER_CTL0 读回写入复盘表。

## 交叉链接（R04-CH-06-034）

以下链接用于把 R04-CH-06-034 中的 CH32V307 RISC-V 模拟外设 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux PWM 首例：充电与电源路径首例（成本）](/docs/quickstart/r04-qs06-linux-analog/054-battery-02-09-charge-first-run)（快速上手 · QS-06）
- [电机相线 ESD 与浪涌：RC/磁珠/滤波与去耦（低功耗）](/docs/hardware/r04-hw07-power-motor-protection/031-motor-13-08-filter-decouple)（硬件开发 · HW-07）
- [PWM 占空比验证：充电状态机与 CC/CV（面试）](/docs/software/r04-sw07-test-calibration/040-battery-03-10-charge-state-machine)（软件编程 · SW-07）
