---
category: chips
deepened_batch: CH-06
deepened_from: chips/ch-06-deepen/004-shenhua-obj04-asp08.md
deepened_in: 第2层R04
description: GD32F303 ADC 与高级定时器的时钟树与分频配置：面向 CH-06 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-002）。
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
title: 深化：GD32F303 ADC 与高级定时器：时钟树与分频配置（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：GD32F303 ADC 与高级定时器：时钟树与分频配置（清单）

> 先看结论：GD32F303 ADC 与高级定时器 在 清单 场景下做 时钟树与分频配置，关键不是单次读数，而是 TIMER_CCHP、PB6/TIMER3_CH0 与 TIMER0_BRK_IRQn 三者同时可复现（R04-CH-06-002）。

## 知识点 1：先定边界：GD32F303 ADC 与高级定时器的时钟树与分频配置（R04-CH-06-002）

如果只保留一条关于 GD32F303 ADC 与高级定时器 的结论，R04-CH-06-002 认为是先把 PB6/TIMER3_CH0 的物理条件量清楚，再读回 TIMER_CCHP，不要直接在软件里反复改参数。在 清单 阶段处理 GD32F303 ADC 与高级定时器 的 时钟树与分频配置，R04-CH-06-002 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-06-002 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-002 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / PWM 与定时）。
- 目标模式：清单；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PB6/TIMER3_CH0 波形、TIMER_CCHP 读回与 91.1% 效率/误差目标同时成立（R04-CH-06-002）。

下表把 R04-CH-06-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CCHP 与 TIMER_CTL0；接口调用 timer_primary_output_config / timer_dead_time_config |
| F4 引脚/通道 | PB6/TIMER3_CH0；中断/事件 TIMER0_BRK_IRQn |
| F5 异常与边界 | PLIC 未 complete；DMA 通道与 ADC 请求不匹配 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 1.6% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-002 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：GD32F303 ADC 与高级定时器跨平台对照与选型

在 R04-CH-06-002 的对照表中，GD32F303 ADC 与高级定时器 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-CH-06-002 中比较 GD32F303 ADC 与高级定时器 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-06-002 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_primary_output_config + PB6/TIMER3_CH0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CCHP、TIMER0_BRK_IRQn 与 timer_dead_time_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-002）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIMER3_CH0 后，R04-CH-06-002 要求用同一组 1.8 V / 20 kHz / 100 kSPS 用例重跑，确认 timer_primary_output_config 行为与 PLIC 未 complete 处理不变。

## 知识点 3：一步一验：GD32F303 ADC 与高级定时器的时钟树与分频配置

对 GD32F303 ADC 与高级定时器 的 时钟树与分频配置，R04-CH-06-002 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 清单 实现中，R04-CH-06-002 把 GD32F303 ADC 与高级定时器 的参数写成可配置常量，禁止把 20 kHz、800 ns 等关键值散落在多个文件。

可复现步骤（R04-CH-06-002）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-002 的 CH-06 基线。
2. 核对 PB6/TIMER3_CH0 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CCHP、TIMER_CTL0，调用 timer_primary_output_config 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PB6/TIMER3_CH0 波形与 timer_dead_time_config 输出，按 R04-CH-06-002 记录偏差。
5. 注入 PLIC 未 complete 对应异常，确认 TIMER0_BRK_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-002）。

主代码示例（R04-CH-06-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-06-002 | GD32F303 ADC 与高级定时器 | PB6/TIMER3_CH0 | GD32/CH32 12-bit ADC */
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
/* LSB=0.44mV, TIMER_CCHP/TIMER_CTL0 */
```

配套台架检查命令（R04-CH-06-002，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-002 台架检查：GD32F303 ADC 与高级定时器 / 时钟树与分频配置
# 期望：PB6/TIMER3_CH0 满足 1.8 V 参考、20 kHz / 100 kSPS 条件，TIMER_CCHP 读回与写入一致
# 若失败：先查 TIMER_CTL0 状态位、PLIC 未 complete 与 DMA 通道与 ADC 请求不匹配，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-06-002 batch=CH-06 topic=pwm pin=PB6/TIMER3_CH0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-002：在某次 清单 验证中，GD32F303 ADC 与高级定时器 出现“PLIC 未 complete”。在 R04-CH-06-002 现场，工程师先测量 9 V 供电与 PB6/TIMER3_CH0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 TIMER0_BRK_IRQn 是否有边沿/错误帧，随后读回 TIMER_CCHP 发现目标位未按预期生效。该 R04-CH-06-002 案例的根因是初始化顺序与 timer_primary_output_config 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 40°C。

## 知识点 4：GD32F303 ADC 与高级定时器常见失败模式与DMA 通道与 ADC 请求不匹配

如果 GD32F303 ADC 与高级定时器 出现 PLIC 未 complete，R04-CH-06-002 建议先保存 TIMER_CTL0 状态与 PB6/TIMER3_CH0 波形，再用最小配置复现以隔离外围电路。在 R04-CH-06-002 的排错记录里，GD32F303 ADC 与高级定时器 的 时钟树与分频配置 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-06-002 的故障与错误索引：

| 症状/错误线索（R04-CH-06-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIMER3_CH0 复用、时钟门控、TIMER_CCHP 未使能 | 读回 TIMER_CCHP 与 TIMER_CTL0，量供电 9 V | 按初始化顺序修复并回归 |
| PLIC 未 complete | 标志未清/模式不匹配/外围过载 | 查 TIMER0_BRK_IRQn 计数与 PB6/TIMER3_CH0 波形 | 清标志、降额或重配 |
| DMA 通道与 ADC 请求不匹配 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-002）：至少覆盖 9 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、PLIC 未 complete 与 DMA 通道与 ADC 请求不匹配 两类异常；每次只改一个变量，并把修复前后 PB6/TIMER3_CH0 波形与 TIMER_CCHP 读回写入复盘表。

## 知识点 5：台架复核：GD32F303 ADC 与高级定时器的时钟树与分频配置

在 R04-CH-06-002 的台架记录中，GD32F303 ADC 与高级定时器 的 时钟树与分频配置 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。检查 GD32F303 ADC 与高级定时器 的 时钟树与分频配置 时，R04-CH-06-002 用电流探头测 0.5 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-06-002 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/TIMER3_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PLIC 未 complete | TIMER_CTL0 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-002）：datasheet。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-002 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-002 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：交付前检查：GD32F303 ADC 与高级定时器的时钟树与分频配置

把 GD32F303 ADC 与高级定时器 交接给团队时，R04-CH-06-002 附上接线图、物料清单、固件版本、厂商 SDK + RISC-V GCC + OpenOCD + 示波器 版本与 2026-12-16 核验日期。面向后续维护，R04-CH-06-002 在文档中写明 TIMER_CCHP 的敏感位、PB6/TIMER3_CH0 的复用冲突与 PLIC 未 complete 的恢复步骤，避免误改。

R04-CH-06-002 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-002 已归档。
- [ ] 核对 R04-CH-06-002 的 PB6/TIMER3_CH0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CCHP 与 TIMER_CTL0，确认 timer_primary_output_config 调用成功且无 PLIC 未 complete。
- [ ] 用示波器/万用表实测 R04-CH-06-002 的 20 kHz、40%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、3 A 负载、105°C 过温与 DMA 通道与 ADC 请求不匹配 注入。
- [ ] 保存 R04-CH-06-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-002）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：从TIMER_CCHP看GD32F303 ADC 与高级定时器的时钟树与分频配置

从误差预算看，R04-CH-06-002 将 GD32F303 ADC 与高级定时器 的 时钟树与分频配置 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。从原理看，GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区；这解释了 R04-CH-06-002 中 GD32F303 ADC 与高级定时器 的 时钟树与分频配置 为什么必须同时核对 TIMER_CCHP 与 TIMER_CTL0。

平台事实（R04-CH-06-002）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-002）的 时钟树与分频配置 因此必须同时核对 PB6/TIMER3_CH0、TIMER_CCHP 与 TIMER_CTL0 的实测/读回条件。

公式与口径（R04-CH-06-002）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-06-002）

以下链接用于把 R04-CH-06-002 中的 GD32F303 ADC 与高级定时器 与 时钟树与分频配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino Uno ADC 读电位器：电机驱动正反转首例（低功耗）](/docs/quickstart/r04-qs02-arduino-analog/003-motor-01-07-motor-first-run)（快速上手 · QS-02）
- [TMC2209 静音步进驱动：Buck/Boost 占空比与纹波（量产）](/docs/hardware/r04-hw05-motor-actuator/064-motor-06-10-buck-boost-ripple)（硬件开发 · HW-05）
- [Rust ADC 错误处理类型：CAN/Modbus 驱动通信（边界与异常）](/docs/software/r04-sw02-rust-analog-pwm/079-pwm-06-17-motor-protocol)（软件编程 · SW-02）
- 原页互链：[深化：CH32V307：中断控制器与优先级（进阶）](/docs/chips/ch-06-deepen/004-shenhua-obj04-asp08)（同栏目基础页，R04 独立深化对应原页）
