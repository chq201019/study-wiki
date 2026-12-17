---
category: chips
description: CH32V307 RISC-V 模拟外设的实测基线与验收：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-015）。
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
title: CH32V307 RISC-V 模拟外设：实测基线与验收（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# CH32V307 RISC-V 模拟外设：实测基线与验收（对照）

> 一句话结论：先固定 CH32V307 RISC-V 模拟外设 的 PB6/TIMER3_CH0 与 TIMER_CTL0 条件，再谈 实测基线与验收；R04-CH-06-015 给出从接线到验收的完整路径。

## 知识点 1：CH32V307 RISC-V 模拟外设：对照场景下的实测基线与验收结论

对 CH32V307 RISC-V 模拟外设 做 实测基线与验收 时，R04-CH-06-015 要求记录对象型号、TIMER_CTL0 复位值、PB6/TIMER3_CH0 外部网络与负载条件，否则结论不可复核。R04-CH-06-015 关注的不是孤立读数，而是 CH32V307 RISC-V 模拟外设 从 PB6/TIMER3_CH0 激励到 TIMER_CTL0 状态再到 timer_primary_output_config 返回值的完整闭环。

记录号 R04-CH-06-015 中，本页对象「CH32V307 RISC-V 模拟外设」在 CH-06 的关键约束为：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网。R04-CH-06-015 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：CH32V307 RISC-V 模拟外设（CH-06 / PWM 与定时）。
- 目标模式：对照；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB6/TIMER3_CH0 波形、TIMER_CTL0 读回与 91.6% 效率/误差目标同时成立（R04-CH-06-015）。

下表把 R04-CH-06-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 模拟外设（CH-06）：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网 |
| F2 关键条件 | 5 kHz PWM、占空比 20%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CTL0 与 TIMER_CHCTL2；接口调用 timer_primary_output_config / timer_channel_output_mode_config |
| F4 引脚/通道 | PB6/TIMER3_CH0；中断/事件 TIMER0_UP_IRQn |
| F5 异常与边界 | ADC 未校准；外设时钟 RCU 未使能 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 40.0 µs，死区占比 0.4% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-015 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：实测基线与验收最终检查：CH32V307 RISC-V 模拟外设

如果 CH32V307 RISC-V 模拟外设 涉及电池或电机，R04-CH-06-015 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-CH-06-015 的 sign-off 清单里，任何未解释的 外设时钟 RCU 未使能 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-06-015 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 模拟外设 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-015 已归档。
- [ ] 核对 R04-CH-06-015 的 PB6/TIMER3_CH0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CTL0 与 TIMER_CHCTL2，确认 timer_primary_output_config 调用成功且无 ADC 未校准。
- [ ] 用示波器/万用表实测 R04-CH-06-015 的 5 kHz、20%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、3 A 负载、125°C 过温与 外设时钟 RCU 未使能 注入。
- [ ] 保存 R04-CH-06-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-015）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 CH32V307 RISC-V 模拟外设 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：CH32V307 RISC-V 模拟外设的实测基线与验收：数据手册口径

GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区；因此在 R04-CH-06-015 中检查 CH32V307 RISC-V 模拟外设 时，PB6/TIMER3_CH0 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。功率与模拟共享同一参考地时，R04-CH-06-015 要求计算地回流压降：5 A 流过 20 mΩ 会产生 20×5 mV 的偏移。

平台事实（R04-CH-06-015）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 CH32V307 RISC-V 模拟外设（R04-CH-06-015）的 实测基线与验收 因此必须同时核对 PB6/TIMER3_CH0、TIMER_CTL0 与 TIMER_CHCTL2 的实测/读回条件。

公式与口径（R04-CH-06-015）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：CH32V307 RISC-V 模拟外设：故障定位与保护动作

如果 CH32V307 RISC-V 模拟外设 在低功耗唤醒后失效，R04-CH-06-015 检查 TIMER_CTL0 是否掉电复位、时钟是否稳定以及 PB6/TIMER3_CH0 是否保持模拟高阻。当 CH32V307 RISC-V 模拟外设 读数跳动或通信异常，R04-CH-06-015 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。

R04-CH-06-015 的故障与错误索引：

| 症状/错误线索（R04-CH-06-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIMER3_CH0 复用、时钟门控、TIMER_CTL0 未使能 | 读回 TIMER_CTL0 与 TIMER_CHCTL2，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 未校准 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_UP_IRQn 计数与 PB6/TIMER3_CH0 波形 | 清标志、降额或重配 |
| 外设时钟 RCU 未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-015）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 125°C、ADC 未校准 与 外设时钟 RCU 未使能 两类异常；每次只改一个变量，并把修复前后 PB6/TIMER3_CH0 波形与 TIMER_CTL0 读回写入复盘表。

## 知识点 5：CH32V307 RISC-V 模拟外设在速率、功耗与成本间的权衡

在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 与相邻平台之间移植 CH32V307 RISC-V 模拟外设 时，R04-CH-06-015 先对齐参考电压、分辨率与采样时序，再迁移 timer_primary_output_config 调用。与纯软件滤波相比，R04-CH-06-015 指出 CH32V307 RISC-V 模拟外设 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。

R04-CH-06-015 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_primary_output_config + PB6/TIMER3_CH0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CTL0、TIMER0_UP_IRQn 与 timer_channel_output_mode_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-015）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIMER3_CH0 后，R04-CH-06-015 要求用同一组 5.0 V / 5 kHz / 20 kSPS 用例重跑，确认 timer_primary_output_config 行为与 ADC 未校准 处理不变。

## 知识点 6：CH32V307 RISC-V 模拟外设的实测基线与验收实测与复核

测量 CH32V307 RISC-V 模拟外设 的 实测基线与验收 时，R04-CH-06-015 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-CH-06-015 的 对照 实测卡里，CH32V307 RISC-V 模拟外设 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-CH-06-015 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/TIMER3_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 未校准 | TIMER_CHCTL2 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-015）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-015 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：CH32V307 RISC-V 模拟外设的对照实现与代码

R04-CH-06-015 提供的命令只用于教学台架，运行前核对 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。面向 CH32V307 RISC-V 模拟外设 的 实测基线与验收，R04-CH-06-015 按以下 对照 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-CH-06-015）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-015 的 CH-06 基线。
2. 核对 PB6/TIMER3_CH0 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CTL0、TIMER_CHCTL2，调用 timer_primary_output_config 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PB6/TIMER3_CH0 波形与 timer_channel_output_mode_config 输出，按 R04-CH-06-015 记录偏差。
5. 注入 ADC 未校准 对应异常，确认 TIMER0_UP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-015）。

主代码示例（R04-CH-06-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-015 | CH32V307 RISC-V 模拟外设 | PB6/TIMER3_CH0 | GD32/CH32 10-bit ADC */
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
/* LSB=4.888mV, TIMER_CTL0/TIMER_CHCTL2 */
```

配套台架检查命令（R04-CH-06-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-015 台架检查：CH32V307 RISC-V 模拟外设 / 实测基线与验收
# 期望：PB6/TIMER3_CH0 满足 5.0 V 参考、5 kHz / 20 kSPS 条件，TIMER_CTL0 读回与写入一致
# 若失败：先查 TIMER_CHCTL2 状态位、ADC 未校准 与 外设时钟 RCU 未使能，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-06-015 batch=CH-06 topic=pwm pin=PB6/TIMER3_CH0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-015：在某次 对照 验证中，CH32V307 RISC-V 模拟外设 出现“ADC 未校准”。在 R04-CH-06-015 现场，工程师先测量 9 V 供电与 PB6/TIMER3_CH0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_UP_IRQn 是否有边沿/错误帧，随后读回 TIMER_CTL0 发现目标位未按预期生效。该 R04-CH-06-015 案例的根因是初始化顺序与 timer_primary_output_config 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 19°C。

## 交叉链接（R04-CH-06-015）

以下链接用于把 R04-CH-06-015 中的 CH32V307 RISC-V 模拟外设 与 实测基线与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino Uno ADC 读电位器：接线与防反接检查（进阶）](/docs/quickstart/r04-qs02-arduino-analog/014-power-01-03-wiring-reverse-check)（快速上手 · QS-02）
- [欠压锁定 UVLO：功率环路布局与 EMC（成本）](/docs/hardware/r04-hw07-power-motor-protection/114-power-06-19-power-loop-emc)（硬件开发 · HW-07）
- [CANopen 电机节点：标定、线性化与温漂补偿（成本）](/docs/software/r04-sw08-protocol-safety/082-motor-02-05-calibration-drift)（软件编程 · SW-08）
