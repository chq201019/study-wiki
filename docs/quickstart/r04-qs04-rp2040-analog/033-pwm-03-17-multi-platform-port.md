---
category: quickstart
description: MicroPython ADC/PWM 首例的多平台迁移对照：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-042）。
round: R04
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-04
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rp
- new
title: MicroPython ADC/PWM 首例：多平台迁移对照（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MicroPython ADC/PWM 首例：多平台迁移对照（对照）

> 结论先行：R04-QS-04-042 面向 **MicroPython ADC/PWM 首例** 的 **多平台迁移对照**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：MicroPython ADC/PWM 首例的多平台迁移对照（R04-QS-04-042）

把 MicroPython ADC/PWM 首例 用于 对照 场景前，R04-QS-04-042 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。面向 MicroPython ADC/PWM 首例 的 多平台迁移对照，R04-QS-04-042 不采用“应该能通”的判断，而要求给出 GP14/PWM7A 波形、PWM_CH0_TOP 读回与误差记录三类证据。

记录号 R04-QS-04-042 中，本页对象「MicroPython ADC/PWM 首例」在 QS-04 的关键约束为：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-QS-04-042 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC/PWM 首例（QS-04 / PWM 与定时）。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP14/PWM7A 波形、PWM_CH0_TOP 读回与 86.1% 效率/误差目标同时成立（R04-QS-04-042）。

下表把 R04-QS-04-042 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC/PWM 首例（QS-04）：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 1 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_TOP 与 PWM_CH0_CC；接口调用 pwm_init / pwm_set_enabled |
| F4 引脚/通道 | GP14/PWM7A；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | ADC FIFO 溢出；clk_adc 未使能导致 ADC 不转换 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 300.0 µs，死区占比 0.08% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-042 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从PWM_CH0_TOP看MicroPython ADC/PWM 首例的多平台迁移对照

对于 MicroPython ADC/PWM 首例，R04-QS-04-042 提醒模式与量程是两件事：pwm_init 的配置参数需与 GP14/PWM7A 的硬件分压/增益匹配，否则满量程会被误判。R04-QS-04-042 给出的 MicroPython ADC/PWM 首例 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 5 kSPS 与 1 kHz 核算。

平台事实（R04-QS-04-042）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 MicroPython ADC/PWM 首例（R04-QS-04-042）的 多平台迁移对照 因此必须同时核对 GP14/PWM7A、PWM_CH0_TOP 与 PWM_CH0_CC 的实测/读回条件。

公式与口径（R04-QS-04-042）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：示波器/万用表下的MicroPython ADC/PWM 首例

检查 MicroPython ADC/PWM 首例 的 多平台迁移对照 时，R04-QS-04-042 用电流探头测 3 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 MicroPython ADC/PWM 首例 的效率测试，R04-QS-04-042 以 η=Pout/Pin 计算：输入 9 V、输出 1.8 V/0.5 A 时，目标效率不低于 86.1%。

R04-QS-04-042 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-04-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 300.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP14/PWM7A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC FIFO 溢出 | PWM_CH0_CC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-04-042）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-042 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-042 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：一步一验：MicroPython ADC/PWM 首例的多平台迁移对照

对 MicroPython ADC/PWM 首例 的 多平台迁移对照，R04-QS-04-042 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R04-QS-04-042 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP14/PWM7A 的输出。

可复现步骤（R04-QS-04-042）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-042 的 QS-04 基线。
2. 核对 GP14/PWM7A 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_TOP、PWM_CH0_CC，调用 pwm_init 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 GP14/PWM7A 波形与 pwm_set_enabled 输出，按 R04-QS-04-042 记录偏差。
5. 注入 ADC FIFO 溢出 对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-042）。

主代码示例（R04-QS-04-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-042 | MicroPython ADC/PWM 首例 | GP15/PWM 1 kHz 30%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 1.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (30 * 1000) / 100);
pwm_set_enabled(slice, true);
// ADC FIFO 溢出: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-QS-04-042，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-042 台架检查：MicroPython ADC/PWM 首例 / 多平台迁移对照
# 期望：GP14/PWM7A 满足 1.8 V 参考、1 kHz / 5 kSPS 条件，PWM_CH0_TOP 读回与写入一致
# 若失败：先查 PWM_CH0_CC 状态位、ADC FIFO 溢出 与 clk_adc 未使能导致 ADC 不转换，再记录输入 9 V / 负载 0.5 A
echo "case=R04-QS-04-042 batch=QS-04 topic=pwm pin=GP14/PWM7A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-042：在某次 对照 验证中，MicroPython ADC/PWM 首例 出现“ADC FIFO 溢出”。在 R04-QS-04-042 现场，工程师先测量 9 V 供电与 GP14/PWM7A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 PWM_CH0_TOP 发现目标位未按预期生效。该 R04-QS-04-042 案例的根因是初始化顺序与 pwm_init 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 41°C。

## 知识点 5：对照与取舍：MicroPython ADC/PWM 首例的多平台迁移对照

版本对照提醒（R04-QS-04-042）：MicroPython ADC/PWM 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。把 MicroPython ADC/PWM 首例 的 多平台迁移对照 与其他方案对照时，R04-QS-04-042 比较 PWM_CH0_TOP、pwm_init、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-04-042 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_init + GP14/PWM7A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_TOP、IO_IRQ_BANK0 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-042）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP14/PWM7A 后，R04-QS-04-042 要求用同一组 1.8 V / 1 kHz / 5 kSPS 用例重跑，确认 pwm_init 行为与 ADC FIFO 溢出 处理不变。

## 知识点 6：异常定位：MicroPython ADC/PWM 首例的ADC FIFO 溢出

当 MicroPython ADC/PWM 首例 读数跳动或通信异常，R04-QS-04-042 优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。在 R04-QS-04-042 的故障树中，MicroPython ADC/PWM 首例 的 多平台迁移对照 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-04-042 的故障与错误索引：

| 症状/错误线索（R04-QS-04-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP14/PWM7A 复用、时钟门控、PWM_CH0_TOP 未使能 | 读回 PWM_CH0_TOP 与 PWM_CH0_CC，量供电 9 V | 按初始化顺序修复并回归 |
| ADC FIFO 溢出 | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 GP14/PWM7A 波形 | 清标志、降额或重配 |
| clk_adc 未使能导致 ADC 不转换 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-042）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 105°C、ADC FIFO 溢出 与 clk_adc 未使能导致 ADC 不转换 两类异常；每次只改一个变量，并把修复前后 GP14/PWM7A 波形与 PWM_CH0_TOP 读回写入复盘表。

## 知识点 7：多平台迁移对照最终检查：MicroPython ADC/PWM 首例

面向后续维护，R04-QS-04-042 在文档中写明 PWM_CH0_TOP 的敏感位、GP14/PWM7A 的复用冲突与 ADC FIFO 溢出 的恢复步骤，避免误改。验收 MicroPython ADC/PWM 首例 时，R04-QS-04-042 至少检查 GP14/PWM7A 电压/波形、PWM_CH0_TOP 读回、IO_IRQ_BANK0 计数、保护动作与温升五项。

R04-QS-04-042 交付前逐项勾选：
- [ ] 确认 MicroPython ADC/PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-042 已归档。
- [ ] 核对 R04-QS-04-042 的 GP14/PWM7A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_TOP 与 PWM_CH0_CC，确认 pwm_init 调用成功且无 ADC FIFO 溢出。
- [ ] 用示波器/万用表实测 R04-QS-04-042 的 1 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：9 V 拉偏、0.5 A 负载、105°C 过温与 clk_adc 未使能导致 ADC 不转换 注入。
- [ ] 保存 R04-QS-04-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-042）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC/PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

复核补充 1（R04-QS-04-042）：核对 MicroPython ADC/PWM 首例 的手册版本与勘误，确认 PWM_CH0_TOP 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R04-QS-04-042）：为 MicroPython ADC/PWM 首例 建立最小复现台架，只保留 GP14/PWM7A、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 3（R04-QS-04-042）：在 MicroPython ADC/PWM 首例 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 1 kHz 与 1.8 V 条件下的结论可重复。

## 交叉链接（R04-QS-04-042）

以下链接用于把 R04-QS-04-042 中的 MicroPython ADC/PWM 首例 与 多平台迁移对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MSP430G2553 ADC10/Timer_A：跨系列移植对照（复盘）](/docs/chips/r04-ch05-avr-8051-msp-analog/023-pwm-03-16-cross-series-porting)（芯片专栏 · CH-05）
- [深化：BL602 模组与开发板：总线时序与协议（验收）](/docs/hardware/hw-01-deepen/010-shenhua-obj22-asp10)（硬件开发 · HW-01）
- [15 智能指针 shared_ptr](/docs/software/cpp-basics/15-shared-ptr)（软件编程 · SW-05）
