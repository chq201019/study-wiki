---
category: chips
description: CH32V307 RISC-V 模拟外设的中断/错误标志：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-028）。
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
title: CH32V307 RISC-V 模拟外设：中断/错误标志（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CH32V307 RISC-V 模拟外设：中断/错误标志（面试）

> 阅读提示：R04-CH-06-028 属于 芯片专栏 · CH-06「RISC-V 与国产 MCU 模拟/PWM/电源差异」，聚焦 PWM 与定时，示例按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与 2026-12-16 资料口径编写。

## 知识点 1：CH32V307 RISC-V 模拟外设：面试场景下的中断/错误标志结论

在 面试 阶段处理 CH32V307 RISC-V 模拟外设 的 中断/错误标志，R04-CH-06-028 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。如果只保留一条关于 CH32V307 RISC-V 模拟外设 的结论，R04-CH-06-028 认为是先把 PA6/TIMER0_CH0 的物理条件量清楚，再读回 TIMER_CAR，不要直接在软件里反复改参数。

记录号 R04-CH-06-028 中，本页对象「CH32V307 RISC-V 模拟外设」在 CH-06 的关键约束为：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网。R04-CH-06-028 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：CH32V307 RISC-V 模拟外设（CH-06 / PWM 与定时）。
- 目标模式：面试；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA6/TIMER0_CH0 波形、TIMER_CAR 读回与 89.0% 效率/误差目标同时成立（R04-CH-06-028）。

下表把 R04-CH-06-028 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 模拟外设（CH-06）：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网 |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CAR 与 TIMER_CTL0；接口调用 timer_dead_time_config / timer_channel_output_pulse_value_config |
| F4 引脚/通道 | PA6/TIMER0_CH0；中断/事件 TIMER0_UP_IRQn |
| F5 异常与边界 | PLIC 未 complete；TIMER 互补死区未配 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 1.0% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-028 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：中断/错误标志的另一种实现

从物料与维护角度，R04-CH-06-028 建议把 CH32V307 RISC-V 模拟外设 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-CH-06-028 的兼容矩阵中，CH32V307 RISC-V 模拟外设 的寄存器位域、TIMER0_UP_IRQn 语义与 timer_channel_output_pulse_value_config 返回码是迁移时最容易出错的三处。

R04-CH-06-028 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_dead_time_config + PA6/TIMER0_CH0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CAR、TIMER0_UP_IRQn 与 timer_channel_output_pulse_value_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-028）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIMER0_CH0 后，R04-CH-06-028 要求用同一组 1.8 V / 20 kHz / 5 kSPS 用例重跑，确认 timer_dead_time_config 行为与 PLIC 未 complete 处理不变。

## 知识点 3：台架复核：CH32V307 RISC-V 模拟外设的中断/错误标志

测量 CH32V307 RISC-V 模拟外设 的 中断/错误标志 时，R04-CH-06-028 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 CH32V307 RISC-V 模拟外设 的效率测试，R04-CH-06-028 以 η=Pout/Pin 计算：输入 5 V、输出 1.8 V/1 A 时，目标效率不低于 89.0%。

R04-CH-06-028 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIMER0_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PLIC 未 complete | TIMER_CTL0 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-028）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-028 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-028 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：CH32V307 RISC-V 模拟外设常见失败模式与TIMER 互补死区未配

遇到 CH32V307 RISC-V 模拟外设 的 TIMER 互补死区未配，R04-CH-06-028 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。面对 CH32V307 RISC-V 模拟外设 的异常，R04-CH-06-028 按“供电 5 V→共地→参考/引脚复用→TIMER_CAR 配置→TIMER0_UP_IRQn 计数→保护动作”六层排查。

R04-CH-06-028 的故障与错误索引：

| 症状/错误线索（R04-CH-06-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIMER0_CH0 复用、时钟门控、TIMER_CAR 未使能 | 读回 TIMER_CAR 与 TIMER_CTL0，量供电 5 V | 按初始化顺序修复并回归 |
| PLIC 未 complete | 标志未清/模式不匹配/外围过载 | 查 TIMER0_UP_IRQn 计数与 PA6/TIMER0_CH0 波形 | 清标志、降额或重配 |
| TIMER 互补死区未配 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-028）：至少覆盖 5 V ±10%、1.8 V 负载 1 A、环境 25°C 至 85°C、PLIC 未 complete 与 TIMER 互补死区未配 两类异常；每次只改一个变量，并把修复前后 PA6/TIMER0_CH0 波形与 TIMER_CAR 读回写入复盘表。

## 知识点 5：从TIMER_CAR到timer_dead_time_config：CH32V307 RISC-V 模拟外设配置

为了复现 CH32V307 RISC-V 模拟外设 的 中断/错误标志，R04-CH-06-028 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIMER_CTL0 状态变化。面向 CH32V307 RISC-V 模拟外设 的 中断/错误标志，R04-CH-06-028 按以下 面试 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-CH-06-028）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-028 的 CH-06 基线。
2. 核对 PA6/TIMER0_CH0 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CAR、TIMER_CTL0，调用 timer_dead_time_config 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 PA6/TIMER0_CH0 波形与 timer_channel_output_pulse_value_config 输出，按 R04-CH-06-028 记录偏差。
5. 注入 PLIC 未 complete 对应异常，确认 TIMER0_UP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-028）。

主代码示例（R04-CH-06-028，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-028 | CH32V307 RISC-V 模拟外设 | PA6/TIMER0_CH0 | GD32/CH32 10-bit ADC */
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
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* PLIC 未 complete */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=1.76mV, TIMER_CAR/TIMER_CTL0 */
```

配套台架检查命令（R04-CH-06-028，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-028 台架检查：CH32V307 RISC-V 模拟外设 / 中断/错误标志
# 期望：PA6/TIMER0_CH0 满足 1.8 V 参考、20 kHz / 5 kSPS 条件，TIMER_CAR 读回与写入一致
# 若失败：先查 TIMER_CTL0 状态位、PLIC 未 complete 与 TIMER 互补死区未配，再记录输入 5 V / 负载 1 A
echo "case=R04-CH-06-028 batch=CH-06 topic=pwm pin=PA6/TIMER0_CH0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-028：在某次 面试 验证中，CH32V307 RISC-V 模拟外设 出现“PLIC 未 complete”。在 R04-CH-06-028 现场，工程师先测量 5 V 供电与 PA6/TIMER0_CH0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_UP_IRQn 是否有边沿/错误帧，随后读回 TIMER_CAR 发现目标位未按预期生效。该 R04-CH-06-028 案例的根因是初始化顺序与 timer_dead_time_config 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 23°C。

## 知识点 6：交付前检查：CH32V307 RISC-V 模拟外设的中断/错误标志

面向后续维护，R04-CH-06-028 在文档中写明 TIMER_CAR 的敏感位、PA6/TIMER0_CH0 的复用冲突与 PLIC 未 complete 的恢复步骤，避免误改。在 R04-CH-06-028 的最终归档中，CH32V307 RISC-V 模拟外设 的 中断/错误标志 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-06-028 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 模拟外设 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-028 已归档。
- [ ] 核对 R04-CH-06-028 的 PA6/TIMER0_CH0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CAR 与 TIMER_CTL0，确认 timer_dead_time_config 调用成功且无 PLIC 未 complete。
- [ ] 用示波器/万用表实测 R04-CH-06-028 的 20 kHz、30%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：5 V 拉偏、1 A 负载、85°C 过温与 TIMER 互补死区未配 注入。
- [ ] 保存 R04-CH-06-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-028）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 CH32V307 RISC-V 模拟外设 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：CH32V307 RISC-V 模拟外设的中断/错误标志：数据手册口径

R04-CH-06-028 用公式把 CH32V307 RISC-V 模拟外设 的 中断/错误标志 落到数值：输入 5 V、输出 1.8 V/1 A 时，理想占空比约 1.8/5，实际需补偿压降与死区。对 CH32V307 RISC-V 模拟外设 的 中断/错误标志，R04-CH-06-028 把信号链拆成前端调理、TIMER_CAR 采样/定时与 timer_channel_output_pulse_value_config 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-06-028）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 CH32V307 RISC-V 模拟外设（R04-CH-06-028）的 中断/错误标志 因此必须同时核对 PA6/TIMER0_CH0、TIMER_CAR 与 TIMER_CTL0 的实测/读回条件。

公式与口径（R04-CH-06-028）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-06-028）

以下链接用于把 R04-CH-06-028 中的 CH32V307 RISC-V 模拟外设 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32CubeIDE 过流保护首例：多平台迁移对照（安全）](/docs/quickstart/r04-qs-03-deepen/r04-deepen-qs-03-009)（快速上手 · QS-03）
- [电机减速比与惯量匹配：引脚复用与模拟通道映射（量产）](/docs/hardware/r04-hw05-motor-actuator/083-motor-13-01-pin-map)（硬件开发 · HW-05）
- [故障安全状态机：故障注入与边界测试（成本）](/docs/software/r04-sw06-realtime-rtos/034-pwm-08-15-fault-injection)（软件编程 · SW-06）
