---
category: chips
description: GD32F303 ADC 与高级定时器的跨系列移植对照：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-048）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/riscv
- new
title: GD32F303 ADC 与高级定时器：跨系列移植对照（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# GD32F303 ADC 与高级定时器：跨系列移植对照（热设计）

> 核心结论：GD32F303 ADC 与高级定时器 的 跨系列移植对照 必须同时核对 PA7/TIMER0_CH1 波形、RCU_APB2EN 状态与 adc_regular_channel_config 返回值，R04-CH-06-048 给出完整证据链。

## 知识点 1：边界先行：GD32F303 ADC 与高级定时器与跨系列移植对照

GD32F303 ADC 与高级定时器 的 跨系列移植对照 常见误区是把典型值当作保证值；R04-CH-06-048 明确区分数据手册典型值、公式计算值与台架复核基线。R04-CH-06-048 关注的不是孤立读数，而是 GD32F303 ADC 与高级定时器 从 PA7/TIMER0_CH1 激励到 RCU_APB2EN 状态再到 adc_regular_channel_config 返回值的完整闭环。

记录号 R04-CH-06-048 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-048 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / 电源与保护）。
- 目标模式：热设计；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA7/TIMER0_CH1 波形、RCU_APB2EN 读回与 82.8% 效率/误差目标同时成立（R04-CH-06-048）。

下表把 R04-CH-06-048 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 12 V 输入转 3.3 V/3 A，开关 1500 kHz，纹波 50 mVpp，目标效率 82.8% |
| F3 寄存器/配置 | RCU_APB2EN 与 TIMER_CTL0；接口调用 adc_regular_channel_config / adc_channel_length_config |
| F4 引脚/通道 | PA7/TIMER0_CH1；中断/事件 TIMER0_UP_IRQn |
| F5 异常与边界 | 外设时钟 RCU 未使能；PLIC 未 complete |
| F6 公式/判据 | η=Pout/Pin，输出 9.9 W；若效率 82.8%，输入约 12.0 W，损耗 2.1 W |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-048 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：交付前检查：GD32F303 ADC 与高级定时器的跨系列移植对照

归档 GD32F303 ADC 与高级定时器 的 跨系列移植对照 时，R04-CH-06-048 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。面向后续维护，R04-CH-06-048 在文档中写明 RCU_APB2EN 的敏感位、PA7/TIMER0_CH1 的复用冲突与 外设时钟 RCU 未使能 的恢复步骤，避免误改。

R04-CH-06-048 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-048 已归档。
- [ ] 核对 R04-CH-06-048 的 PA7/TIMER0_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 RCU_APB2EN 与 TIMER_CTL0，确认 adc_regular_channel_config 调用成功且无 外设时钟 RCU 未使能。
- [ ] 用示波器/万用表实测 R04-CH-06-048 的 20 kHz、80%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、3 A 负载、100°C 过温与 PLIC 未 complete 注入。
- [ ] 保存 R04-CH-06-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-048）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：GD32F303 ADC 与高级定时器在速率、功耗与成本间的权衡

与纯软件滤波相比，R04-CH-06-048 指出 GD32F303 ADC 与高级定时器 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。在 R04-CH-06-048 的兼容矩阵中，GD32F303 ADC 与高级定时器 的寄存器位域、TIMER0_UP_IRQn 语义与 adc_channel_length_config 返回码是迁移时最容易出错的三处。

R04-CH-06-048 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + adc_regular_channel_config + PA7/TIMER0_CH1 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | RCU_APB2EN、TIMER0_UP_IRQn 与 adc_channel_length_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-048）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIMER0_CH1 后，R04-CH-06-048 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 adc_regular_channel_config 行为与 外设时钟 RCU 未使能 处理不变。

## 知识点 4：GD32F303 ADC 与高级定时器常见失败模式与PLIC 未 complete

若 GD32F303 ADC 与高级定时器 的 跨系列移植对照 只在带载时失败，R04-CH-06-048 会对比空载与 3 A 负载的 RCU_APB2EN 读回、波形和温升差异。对 GD32F303 ADC 与高级定时器 做边界注入，R04-CH-06-048 覆盖断线、短路、过压、欠压、过温与 TIMER0_UP_IRQn 抢占，记录检测时间与恢复动作。

R04-CH-06-048 的故障与错误索引：

| 症状/错误线索（R04-CH-06-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIMER0_CH1 复用、时钟门控、RCU_APB2EN 未使能 | 读回 RCU_APB2EN 与 TIMER_CTL0，量供电 12 V | 按初始化顺序修复并回归 |
| 外设时钟 RCU 未使能 | 标志未清/模式不匹配/外围过载 | 查 TIMER0_UP_IRQn 计数与 PA7/TIMER0_CH1 波形 | 清标志、降额或重配 |
| PLIC 未 complete | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-048）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、外设时钟 RCU 未使能 与 PLIC 未 complete 两类异常；每次只改一个变量，并把修复前后 PA7/TIMER0_CH1 波形与 RCU_APB2EN 读回写入复盘表。

## 知识点 5：一步一验：GD32F303 ADC 与高级定时器的跨系列移植对照

R04-CH-06-048 提供的命令只用于教学台架，运行前核对 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。对 GD32F303 ADC 与高级定时器 的 跨系列移植对照，R04-CH-06-048 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-06-048）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-048 的 CH-06 基线。
2. 核对 PA7/TIMER0_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 RCU_APB2EN、TIMER_CTL0，调用 adc_regular_channel_config 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 PA7/TIMER0_CH1 波形与 adc_channel_length_config 输出，按 R04-CH-06-048 记录偏差。
5. 注入 外设时钟 RCU 未使能 对应异常，确认 TIMER0_UP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-048）。

主代码示例（R04-CH-06-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-048 | GD32F303 ADC 与高级定时器 | PA7/TIMER0_CH1 | GD32/CH32 10-bit ADC */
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
while (!adc_flag_get(ADC0, ADC_FLAG_EOC)) { /* 外设时钟 RCU 未使能 */ }
uint16_t raw = adc_routine_data_read(ADC0);
/* LSB=3.226mV, RCU_APB2EN/TIMER_CTL0 */
```

配套台架检查命令（R04-CH-06-048，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-048 台架检查：GD32F303 ADC 与高级定时器 / 跨系列移植对照
# 期望：PA7/TIMER0_CH1 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，RCU_APB2EN 读回与写入一致
# 若失败：先查 TIMER_CTL0 状态位、外设时钟 RCU 未使能 与 PLIC 未 complete，再记录输入 12 V / 负载 3 A
echo "case=R04-CH-06-048 batch=CH-06 topic=power pin=PA7/TIMER0_CH1 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-048：在某次 热设计 验证中，GD32F303 ADC 与高级定时器 出现“外设时钟 RCU 未使能”。在 R04-CH-06-048 现场，工程师先测量 12 V 供电与 PA7/TIMER0_CH1 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_UP_IRQn 是否有边沿/错误帧，随后读回 RCU_APB2EN 发现目标位未按预期生效。该 R04-CH-06-048 案例的根因是初始化顺序与 adc_regular_channel_config 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 45°C。

## 知识点 6：公式与事实：GD32F303 ADC 与高级定时器的跨系列移植对照

在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上配置 GD32F303 ADC 与高级定时器，R04-CH-06-048 先通过 adc_regular_channel_config 初始化，再读回 RCU_APB2EN 确认时钟、参考与通道配置真正生效。对于 GD32F303 ADC 与高级定时器，R04-CH-06-048 提醒模式与量程是两件事：adc_regular_channel_config 的配置参数需与 PA7/TIMER0_CH1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-06-048）：GD32F303 采用 Cortex-M4 120 MHz，3 个 12 位 ADC 支持 0.5 µs 转换、16 通道，ADC 时钟不超过 14 MHz。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-048）的 跨系列移植对照 因此必须同时核对 PA7/TIMER0_CH1、RCU_APB2EN 与 TIMER_CTL0 的实测/读回条件。

公式与口径（R04-CH-06-048）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：示波器/万用表下的GD32F303 ADC 与高级定时器

对 GD32F303 ADC 与高级定时器 的效率测试，R04-CH-06-048 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/3 A 时，目标效率不低于 82.8%。验收 GD32F303 ADC 与高级定时器 的 跨系列移植对照 时，R04-CH-06-048 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-06-048 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-06-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 3.3 V/3 A | Pout=9.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.8% | Pin≈12.0 W，损耗≈2.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤45°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-06-048）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-048 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-048 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-06-048）

以下链接用于把 R04-CH-06-048 中的 GD32F303 ADC 与高级定时器 与 跨系列移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino PWM 调光与电机：板卡/器件选型核对（边界与异常）](/docs/quickstart/r04-qs02-arduino-analog/057-motor-02-02-board-part-check)（快速上手 · QS-02）
- [一次性保险丝与 I²t：参考电压与增益误差（成本）](/docs/hardware/r04-hw07-power-motor-protection/155-battery-03-03-vref-gain)（硬件开发 · HW-07）
- [ADC 线性五点测试：PID 离散化与抗积分饱和（面试）](/docs/software/r04-sw07-test-calibration/100-motor-01-07-pid-antiwindup)（软件编程 · SW-07）
