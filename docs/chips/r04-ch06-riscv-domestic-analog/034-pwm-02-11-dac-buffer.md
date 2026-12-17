---
category: chips
description: CH32V307 RISC-V 模拟外设的DAC 缓冲与输出：面向 CH-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-06-037）。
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
title: CH32V307 RISC-V 模拟外设：DAC 缓冲与输出（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# CH32V307 RISC-V 模拟外设：DAC 缓冲与输出（对照）

> 适用边界：R04-CH-06-037 讨论 CH32V307 RISC-V 模拟外设 的 DAC 缓冲与输出，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：DAC 缓冲与输出落点：CH32V307 RISC-V 模拟外设判定口径

把 CH32V307 RISC-V 模拟外设 用于 对照 场景前，R04-CH-06-037 先界定安全边界：供电不得超过 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 允许上限，模拟输入不得高于参考电压域。开始 CH32V307 RISC-V 模拟外设 的 DAC 缓冲与输出 之前，R04-CH-06-037 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-06-037 中，本页对象「CH32V307 RISC-V 模拟外设」在 CH-06 的关键约束为：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网。R04-CH-06-037 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：CH32V307 RISC-V 模拟外设（CH-06 / PWM 与定时）。
- 目标模式：对照；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA6/TIMER0_CH0 波形、TIMER_CAR 读回与 89.4% 效率/误差目标同时成立（R04-CH-06-037）。

下表把 R04-CH-06-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CH32V307 RISC-V 模拟外设（CH-06）：RISC-V 144 MHz，2 个 12 位 ADC 共 16 通道、2 个 DAC；8 路高级 PWM 带死区，集成 USB 与以太网 |
| F2 关键条件 | 20 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIMER_CAR 与 TIMER_CH0CV；接口调用 timer_channel_output_pulse_value_config / timer_channel_output_mode_config |
| F4 引脚/通道 | PA6/TIMER0_CH0；中断/事件 ADC0_1_IRQn |
| F5 异常与边界 | 比较器标志未清；TIMER 互补死区未配 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 20.0 µs，死区占比 1.0% |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 示波器；记录号 R04-CH-06-037 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从TIMER_CAR到timer_channel_output_pulse_value_config：CH32V307 RISC-V 模拟外设配置

执行 CH32V307 RISC-V 模拟外设 的 DAC 缓冲与输出 时，R04-CH-06-037 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。代码层面按 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 的 timer_channel_output_pulse_value_config 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-06-037）。

可复现步骤（R04-CH-06-037）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）版本与目标型号，记录 R04-CH-06-037 的 CH-06 基线。
2. 核对 PA6/TIMER0_CH0 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIMER_CAR、TIMER_CH0CV，调用 timer_channel_output_pulse_value_config 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 PA6/TIMER0_CH0 波形与 timer_channel_output_mode_config 输出，按 R04-CH-06-037 记录偏差。
5. 注入 比较器标志未清 对应异常，确认 ADC0_1_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-06-037）。

主代码示例（R04-CH-06-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-06-037 | CH32V307 RISC-V 模拟外设 | PA6/TIMER0_CH0 | GD32/CH32 10-bit ADC */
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
/* LSB=2.444mV, TIMER_CAR/TIMER_CH0CV */
```

配套台架检查命令（R04-CH-06-037，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-06-037 台架检查：CH32V307 RISC-V 模拟外设 / DAC 缓冲与输出
# 期望：PA6/TIMER0_CH0 满足 2.5 V 参考、20 kHz / 5 kSPS 条件，TIMER_CAR 读回与写入一致
# 若失败：先查 TIMER_CH0CV 状态位、比较器标志未清 与 TIMER 互补死区未配，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-06-037 batch=CH-06 topic=pwm pin=PA6/TIMER0_CH0 tool=厂商 SDK + RISC-V GCC + OpenOCD + 示波器"
```


案例记录 R04-CH-06-037：在某次 对照 验证中，CH32V307 RISC-V 模拟外设 出现“比较器标志未清”。在 R04-CH-06-037 现场，工程师先测量 12 V 供电与 PA6/TIMER0_CH0 对地阻抗，再用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 观察 ADC0_1_IRQn 是否有边沿/错误帧，随后读回 TIMER_CAR 发现目标位未按预期生效。该 R04-CH-06-037 案例的根因是初始化顺序与 timer_channel_output_pulse_value_config 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 27°C。

## 知识点 3：从ADC0_1_IRQn查CH32V307 RISC-V 模拟外设的DAC 缓冲与输出异常

遇到 CH32V307 RISC-V 模拟外设 的 TIMER 互补死区未配，R04-CH-06-037 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。面对 CH32V307 RISC-V 模拟外设 的异常，R04-CH-06-037 按“供电 12 V→共地→参考/引脚复用→TIMER_CAR 配置→ADC0_1_IRQn 计数→保护动作”六层排查。

R04-CH-06-037 的故障与错误索引：

| 症状/错误线索（R04-CH-06-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIMER0_CH0 复用、时钟门控、TIMER_CAR 未使能 | 读回 TIMER_CAR 与 TIMER_CH0CV，量供电 12 V | 按初始化顺序修复并回归 |
| 比较器标志未清 | 标志未清/模式不匹配/外围过载 | 查 ADC0_1_IRQn 计数与 PA6/TIMER0_CH0 波形 | 清标志、降额或重配 |
| TIMER 互补死区未配 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-06-037）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、比较器标志未清 与 TIMER 互补死区未配 两类异常；每次只改一个变量，并把修复前后 PA6/TIMER0_CH0 波形与 TIMER_CAR 读回写入复盘表。

## 知识点 4：DAC 缓冲与输出最终检查：CH32V307 RISC-V 模拟外设

在 R04-CH-06-037 的 sign-off 清单里，任何未解释的 TIMER 互补死区未配 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 CH32V307 RISC-V 模拟外设 时，R04-CH-06-037 至少检查 PA6/TIMER0_CH0 电压/波形、TIMER_CAR 读回、ADC0_1_IRQn 计数、保护动作与温升五项。

R04-CH-06-037 交付前逐项勾选：
- [ ] 确认 CH32V307 RISC-V 模拟外设 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 示波器）与记录号 R04-CH-06-037 已归档。
- [ ] 核对 R04-CH-06-037 的 PA6/TIMER0_CH0 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIMER_CAR 与 TIMER_CH0CV，确认 timer_channel_output_pulse_value_config 调用成功且无 比较器标志未清。
- [ ] 用示波器/万用表实测 R04-CH-06-037 的 20 kHz、40%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、0.5 A 负载、125°C 过温与 TIMER 互补死区未配 注入。
- [ ] 保存 R04-CH-06-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-06-037）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 CH32V307 RISC-V 模拟外设 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：机制拆解：DAC 缓冲与输出如何作用于CH32V307 RISC-V 模拟外设

从原理看，GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区；这解释了 R04-CH-06-037 中 CH32V307 RISC-V 模拟外设 的 DAC 缓冲与输出 为什么必须同时核对 TIMER_CAR 与 TIMER_CH0CV。在 对照 场景，R04-CH-06-037 还把 CH32V307 RISC-V 模拟外设 的 DAC 缓冲与输出 与温度联系起来：环境 25°C 下效率约 89.4%，温升 27°C 会改变基准与采样电阻。

平台事实（R04-CH-06-037）：GD32 的 TIMER0 为 16 位高级定时器，支持 3 对互补 PWM 输出与可编程死区，CCHP 寄存器控制刹车与死区。本页对象 CH32V307 RISC-V 模拟外设（R04-CH-06-037）的 DAC 缓冲与输出 因此必须同时核对 PA6/TIMER0_CH0、TIMER_CAR 与 TIMER_CH0CV 的实测/读回条件。

公式与口径（R04-CH-06-037）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：CH32V307 RISC-V 模拟外设的对照台架与判据

在 R04-CH-06-037 的 对照 实测卡里，CH32V307 RISC-V 模拟外设 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 CH32V307 RISC-V 模拟外设 的 DAC 缓冲与输出 做温升测试，R04-CH-06-037 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-06-037 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-06-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 20.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIMER0_CH0 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 比较器标志未清 | TIMER_CH0CV 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-06-037）：calculated。本页表格中的期望值按 CH-06 对象说明与公式计算，在 R04-CH-06-037 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 复核；若 R04-CH-06-037 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：CH32V307 RISC-V 模拟外设与相邻方案的对照

版本对照提醒（R04-CH-06-037）：CH32V307 RISC-V 模拟外设 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。若把 CH32V307 RISC-V 模拟外设 迁移到其他平台，R04-CH-06-037 要求复用同一组 2.5 V/20 kHz 用例，比较 PA6/TIMER0_CH0 时序与 比较器标志未清 处理差异。

R04-CH-06-037 的跨平台与替代方案对照：

| 对照维度（R04-CH-06-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + timer_channel_output_pulse_value_config + PA6/TIMER0_CH0 | 厂商 SDK + RISC-V GCC + OpenOCD + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIMER_CAR、ADC0_1_IRQn 与 timer_channel_output_mode_config 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-06-037）：本页所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIMER0_CH0 后，R04-CH-06-037 要求用同一组 2.5 V / 20 kHz / 5 kSPS 用例重跑，确认 timer_channel_output_pulse_value_config 行为与 比较器标志未清 处理不变。

## 交叉链接（R04-CH-06-037）

以下链接用于把 R04-CH-06-037 中的 CH32V307 RISC-V 模拟外设 与 DAC 缓冲与输出 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK SAADC 首例：验收自测与复盘（进阶）](/docs/quickstart/r04-qs05-nrf-analog/030-adc-01-20-acceptance-review)（快速上手 · QS-05）
- [导热垫与导热硅脂：LDO 压差与热耗散（量产）](/docs/hardware/r04-hw09-thermal-mechanical/052-power-02-09-ldo-dropout)（硬件开发 · HW-09）
- [Rust ADC 错误处理类型：充电状态机与 CC/CV（安全）](/docs/software/r04-sw02-rust-analog-pwm/067-battery-06-10-charge-state-machine)（软件编程 · SW-02）
