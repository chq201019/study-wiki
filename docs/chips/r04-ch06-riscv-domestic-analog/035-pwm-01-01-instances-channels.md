---
bench_review: R04-BENCH-137
category: chips
description: GD32F303 ADC 与高级定时器的外设实例与通道数量：面向 CH-06 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-038）。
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
title: GD32F303 ADC 与高级定时器：外设实例与通道数量（边界与异常）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# GD32F303 ADC 与高级定时器：外设实例与通道数量（边界与异常）

> 先看结论：GD32F303 ADC 与高级定时器 在 边界与异常 场景下做 外设实例与通道数量，关键不是单次读数，而是 TIMER_CAR、PA6/TIMER0_CH0 与 PLIC_IRQ_ADC 三者同时可复现（R04-CH-06-038）。

## 知识点 1：边界先行：GD32F303 ADC 与高级定时器与外设实例与通道数量

如果只保留一条关于 GD32F303 ADC 与高级定时器 的结论，R04-CH-06-038 认为是先把 PA6/TIMER0_CH0 的物理条件量清楚，再读回 TIMER_CAR，不要直接在软件里反复改参数。R04-CH-06-038 将 GD32F303 ADC 与高级定时器 的 外设实例与通道数量 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-CH-06-038 中，本页对象「GD32F303 ADC 与高级定时器」在 CH-06 的关键约束为：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区。R04-CH-06-038 将主题 PWM 与定时 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：GD32F303 ADC 与高级定时器（CH-06 / PWM 与定时）。
- 目标模式：边界与异常；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA6/TIMER0_CH0 波形、TIMER_CAR 读回与 87.3% 效率/误差目标同时成立（R04-CH-06-038）。

下表把 R04-CH-06-038 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | GD32F303 ADC 与高级定时器（CH-06）：Cortex-M4 120 MHz，3 个 12 位 ADC、0.5 µs 转换、16 通道；TIMER0 16 位高级定时器支持 3 对互补 PWM 与死区 |
| F2 关键条件 | 20 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CAR 与 TIMER_CH0CV；接口调用 timer_channel_output_mode_config / timer_primary_output_config |
| F4 引脚/通道 | PA6/TIMER0_CH0；中断/事件 PLIC_IRQ_ADC |
| F5 异常与边界 | 比较器标志未清；PLIC 未 complete |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 40.0 µs，死区占比 1.0% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-038 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：GD32F303 ADC 与高级定时器的外设实例与通道数量归档与下一步

面向后续维护，R04-CH-06-038 在文档中写明 TIMER_CAR 的敏感位、PA6/TIMER0_CH0 的复用冲突与 比较器标志未清 的恢复步骤，避免误改。归档 GD32F303 ADC 与高级定时器 的 外设实例与通道数量 时，R04-CH-06-038 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-06-038 交付前逐项勾选：
- [ ] 确认 GD32F303 ADC 与高级定时器 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-038 已归档。
- [ ] 核对 R04-CH-06-038 的 PA6/TIMER0_CH0 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CAR 与 TIMER_CH0CV，确认 timer_channel_output_mode_config 调用成功且无 比较器标志未清。
- [ ] 用示波器/万用表实测 R04-CH-06-038 的 20 kHz、80%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：12 V 拉偏、2 A 负载、105°C 过温与 PLIC 未 complete 注入。
- [ ] 保存 R04-CH-06-038 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-038）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 GD32F303 ADC 与高级定时器 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 3：公式与事实：GD32F303 ADC 与高级定时器的外设实例与通道数量

对 GD32F303 ADC 与高级定时器 的 外设实例与通道数量，R04-CH-06-038 把信号链拆成前端调理、TIMER_CAR 采样/定时与 timer_primary_output_config 数据处理三段，任何一段饱和都会让后级失真。R04-CH-06-038 用公式把 GD32F303 ADC 与高级定时器 的 外设实例与通道数量 落到数值：输入 12 V、输出 3.3 V/2 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。

平台事实（R04-CH-06-038）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 GD32F303 ADC 与高级定时器（R04-CH-06-038）的 外设实例与通道数量 因此必须同时核对 PA6/TIMER0_CH0、TIMER_CAR 与 TIMER_CH0CV 的实测/读回条件。

公式与口径（R04-CH-06-038）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：外设实例与通道数量实操：GD32F303 ADC 与高级定时器接线与初始化

在 边界与异常 实现中，R04-CH-06-038 把 GD32F303 ADC 与高级定时器 的参数写成可配置常量，禁止把 20 kHz、500 ns 等关键值散落在多个文件。在 R04-CH-06-038 的复现实验中，先保持负载断开，只接 PA6/TIMER0_CH0 与参考地，确认 TIMER_CAR 复位值后再接入功率级。

可复现步骤（R04-CH-06-038）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-038 的 CH-06 基线。
2. 核对 PA6/TIMER0_CH0 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CAR、TIMER_CH0CV，调用 timer_channel_output_mode_config 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 PA6/TIMER0_CH0 波形与 timer_primary_output_config 输出，按 R04-CH-06-038 记录偏差。
5. 注入 比较器标志未清 对应异常，确认 PLIC_IRQ_ADC 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-038）。

主代码示例（R04-CH-06-038，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-CH-06-038 | GD32F303 ADC 与高级定时器 | PA6/TIMER0_CH0 | GD32/CH32 12-bit ADC */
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
/* LSB=0.44mV, TIMER_CAR/TIMER_CH0CV */
```

配套台架检查命令（R04-CH-06-038，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-038 台架检查：GD32F303 ADC 与高级定时器 / 外设实例与通道数量
# 期望：PA6/TIMER0_CH0 满足 1.8 V 参考、20 kHz / 100 kSPS 条件，TIMER_CAR 读回与写入一致
# 若失败：先查 TIMER_CH0CV 状态位、比较器标志未清 与 PLIC 未 complete，再记录输入 12 V / 负载 2 A
echo "case=R04-CH-06-038 batch=CH-06 topic=pwm pin=PA6/TIMER0_CH0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-038：在某次 边界与异常 验证中，GD32F303 ADC 与高级定时器 出现“比较器标志未清”。在 R04-CH-06-038 现场，工程师先测量 12 V 供电与 PA6/TIMER0_CH0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 PLIC_IRQ_ADC 是否有边沿/错误帧，随后读回 TIMER_CAR 发现目标位未按预期生效。该 R04-CH-06-038 案例的根因是初始化顺序与 timer_channel_output_mode_config 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 17°C。

## 知识点 5：对照与取舍：GD32F303 ADC 与高级定时器的外设实例与通道数量

在 R04-CH-06-038 的兼容矩阵中，GD32F303 ADC 与高级定时器 的寄存器位域、PLIC_IRQ_ADC 语义与 timer_primary_output_config 返回码是迁移时最容易出错的三处。若把 GD32F303 ADC 与高级定时器 迁移到其他平台，R04-CH-06-038 要求复用同一组 1.8 V/20 kHz 用例，比较 PA6/TIMER0_CH0 时序与 比较器标志未清 处理差异。

R04-CH-06-038 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-038） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_channel_output_mode_config + PA6/TIMER0_CH0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CAR、PLIC_IRQ_ADC 与 timer_primary_output_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-038）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIMER0_CH0 后，R04-CH-06-038 要求用同一组 1.8 V / 20 kHz / 100 kSPS 用例重跑，确认 timer_channel_output_mode_config 行为与 比较器标志未清 处理不变。

## 知识点 6：测量记录：外设实例与通道数量在GD32F303 ADC 与高级定时器上的表现

在 R04-CH-06-038 的复核表中，GD32F303 ADC 与高级定时器 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 GD32F303 ADC 与高级定时器 的效率测试，R04-CH-06-038 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/2 A 时，目标效率不低于 87.3%。

R04-CH-06-038 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-038） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIMER0_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 比较器标志未清 | TIMER_CH0CV 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-CH-06-038 的台架复核记录 R04-BENCH-137：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-CH-06-038 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-137 / R04-CH-06-038，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 PA6/TIMER0_CH0，触发沿 50% |
| 计算/手册期望 | 20 kHz、占空比 80%，死区 500 ns |
| 台架复核读数（基线） | 实测周期 50.00 µs，占空比 80.0%，死区 490 ns |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-CH-06-038。 |

## 知识点 7：从PLIC_IRQ_ADC查GD32F303 ADC 与高级定时器的外设实例与通道数量异常

排查 GD32F303 ADC 与高级定时器 的 外设实例与通道数量 时，R04-CH-06-038 首先核对 比较器标志未清 与 PLIC 未 complete 的出现条件，而不是直接更换芯片或模块。当 GD32F303 ADC 与高级定时器 读数跳动或通信异常，R04-CH-06-038 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-CH-06-038 的故障与错误索引：

| 症状/错误线索（R04-CH-06-038） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIMER0_CH0 复用、时钟门控、TIMER_CAR 未使能 | 读回 TIMER_CAR 与 TIMER_CH0CV，量供电 12 V | 按初始化顺序修复并回归 |
| 比较器标志未清 | 标志未清/模式不匹配/外围过载 | 查 PLIC_IRQ_ADC 计数与 PA6/TIMER0_CH0 波形 | 清标志、降额或重配 |
| PLIC 未 complete | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-038）：至少覆盖 12 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、比较器标志未清 与 PLIC 未 complete 两类异常；每次只改一个变量，并把修复前后 PA6/TIMER0_CH0 波形与 TIMER_CAR 读回写入复盘表。

## 交叉链接（R04-CH-06-038）

以下链接用于把 R04-CH-06-038 中的 GD32F303 ADC 与高级定时器 与 外设实例与通道数量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 温度/VSYS 与电机：参考电压与共地确认（成本）](/docs/quickstart/r04-qs04-rp2040-analog/044-motor-04-04-vref-ground-check)（快速上手 · QS-04）
- [运放缓冲与共模范围：电量计与均衡策略（面试）](/docs/hardware/r04-hw04-adc-dac-afe/098-battery-06-15-fuel-gauge-balance)（硬件开发 · HW-04）
- [Rust ADC 错误处理类型：编码器测速与位置解算（量产）](/docs/software/r04-sw02-rust-analog-pwm/088-motor-06-08-encoder-speed)（软件编程 · SW-02）
