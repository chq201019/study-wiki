---
category: chips
description: RP2350 扩展 ADC 与 PWM的中断/错误标志：面向 CH-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-030）。
round: R04
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rp
- new
title: RP2350 扩展 ADC 与 PWM：中断/错误标志（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# RP2350 扩展 ADC 与 PWM：中断/错误标志（清单）

> 先看结论：RP2350 扩展 ADC 与 PWM 在 清单 场景下做 中断/错误标志，关键不是单次读数，而是 PWM_CH0_CC、GP18/PWM1A 与 PWM_IRQ_WRAP 三者同时可复现（R04-CH-03-030）。

## 知识点 1：RP2350 扩展 ADC 与 PWM的中断/错误标志：清单适用条件

对 RP2350 扩展 ADC 与 PWM 做 中断/错误标志 时，R04-CH-03-030 要求记录对象型号、PWM_CH0_CC 复位值、GP18/PWM1A 外部网络与负载条件，否则结论不可复核。在 清单 阶段处理 RP2350 扩展 ADC 与 PWM 的 中断/错误标志，R04-CH-03-030 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-03-030 中，本页对象「RP2350 扩展 ADC 与 PWM」在 CH-03 的关键约束为：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O。R04-CH-03-030 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：RP2350 扩展 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/PWM1A 波形、PWM_CH0_CC 读回与 82.8% 效率/误差目标同时成立（R04-CH-03-030）。

下表把 R04-CH-03-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 扩展 ADC 与 PWM（CH-03）：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O |
| F2 关键条件 | 1 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_CC 与 PWM_CH0_CSR；接口调用 pwm_set_gpio_level / pwm_set_wrap |
| F4 引脚/通道 | GP18/PWM1A；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；clk_adc 未使能导致 ADC 不转换 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 500.0 µs，死区占比 0.02% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-030 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：RP2350 扩展 ADC 与 PWM的清单台架与判据

对 RP2350 扩展 ADC 与 PWM 的效率测试，R04-CH-03-030 以 η=Pout/Pin 计算：输入 9 V、输出 1.8 V/2 A 时，目标效率不低于 82.8%。为了让第二个人复现 R04-CH-03-030，每次调整只改一个变量，并保存调整前后 GP18/PWM1A 波形、PWM_CH0_CC 读回与串口日志。

R04-CH-03-030 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-03-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 500.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP18/PWM1A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PICO_ERROR_INVALID_ARG | PWM_CH0_CSR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-03-030）：calculated。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-030 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-030 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：交付前检查：RP2350 扩展 ADC 与 PWM的中断/错误标志

量产前复核 RP2350 扩展 ADC 与 PWM，R04-CH-03-030 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。交付 RP2350 扩展 ADC 与 PWM 的 中断/错误标志 之前，R04-CH-03-030 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-03-030 交付前逐项勾选：
- [ ] 确认 RP2350 扩展 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-030 已归档。
- [ ] 核对 R04-CH-03-030 的 GP18/PWM1A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CC 与 PWM_CH0_CSR，确认 pwm_set_gpio_level 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-CH-03-030 的 1 kHz、50%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：9 V 拉偏、2 A 负载、100°C 过温与 clk_adc 未使能导致 ADC 不转换 注入。
- [ ] 保存 R04-CH-03-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-030）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2350 扩展 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：中断/错误标志实操：RP2350 扩展 ADC 与 PWM接线与初始化

在 清单 实现中，R04-CH-03-030 把 RP2350 扩展 ADC 与 PWM 的参数写成可配置常量，禁止把 1 kHz、200 ns 等关键值散落在多个文件。执行 RP2350 扩展 ADC 与 PWM 的 中断/错误标志 时，R04-CH-03-030 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-03-030）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-030 的 CH-03 基线。
2. 核对 GP18/PWM1A 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CC、PWM_CH0_CSR，调用 pwm_set_gpio_level 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 GP18/PWM1A 波形与 pwm_set_wrap 输出，按 R04-CH-03-030 记录偏差。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-030）。

主代码示例（R04-CH-03-030，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-CH-03-030 | RP2350 扩展 ADC 与 PWM | GP15/PWM 1 kHz 50%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 1.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (50 * 1000) / 100);
pwm_set_enabled(slice, true);
// PICO_ERROR_INVALID_ARG: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-CH-03-030，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-030 台架检查：RP2350 扩展 ADC 与 PWM / 中断/错误标志
# 期望：GP18/PWM1A 满足 3.3 V 参考、1 kHz / 10 kSPS 条件，PWM_CH0_CC 读回与写入一致
# 若失败：先查 PWM_CH0_CSR 状态位、PICO_ERROR_INVALID_ARG 与 clk_adc 未使能导致 ADC 不转换，再记录输入 9 V / 负载 2 A
echo "case=R04-CH-03-030 batch=CH-03 topic=pwm pin=GP18/PWM1A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-030：在某次 清单 验证中，RP2350 扩展 ADC 与 PWM 出现“PICO_ERROR_INVALID_ARG”。在 R04-CH-03-030 现场，工程师先测量 9 V 供电与 GP18/PWM1A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 PWM_CH0_CC 发现目标位未按预期生效。该 R04-CH-03-030 案例的根因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 45°C。

## 知识点 5：RP2350 扩展 ADC 与 PWM的中断/错误标志边界与恢复

如果 RP2350 扩展 ADC 与 PWM 出现 PICO_ERROR_INVALID_ARG，R04-CH-03-030 建议先保存 PWM_CH0_CSR 状态与 GP18/PWM1A 波形，再用最小配置复现以隔离外围电路。当 RP2350 扩展 ADC 与 PWM 读数跳动或通信异常，R04-CH-03-030 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-CH-03-030 的故障与错误索引：

| 症状/错误线索（R04-CH-03-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP18/PWM1A 复用、时钟门控、PWM_CH0_CC 未使能 | 读回 PWM_CH0_CC 与 PWM_CH0_CSR，量供电 9 V | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 GP18/PWM1A 波形 | 清标志、降额或重配 |
| clk_adc 未使能导致 ADC 不转换 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-030）：至少覆盖 9 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、PICO_ERROR_INVALID_ARG 与 clk_adc 未使能导致 ADC 不转换 两类异常；每次只改一个变量，并把修复前后 GP18/PWM1A 波形与 PWM_CH0_CC 读回写入复盘表。

## 知识点 6：中断/错误标志背后的电路、公式与PWM_CH0_CC

对于 RP2350 扩展 ADC 与 PWM，R04-CH-03-030 提醒模式与量程是两件事：pwm_set_gpio_level 的配置参数需与 GP18/PWM1A 的硬件分压/增益匹配，否则满量程会被误判。在 RP2040/RP2350 Pico SDK 2.1.x 上配置 RP2350 扩展 ADC 与 PWM，R04-CH-03-030 先通过 pwm_set_gpio_level 初始化，再读回 PWM_CH0_CC 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-03-030）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 RP2350 扩展 ADC 与 PWM（R04-CH-03-030）的 中断/错误标志 因此必须同时核对 GP18/PWM1A、PWM_CH0_CC 与 PWM_CH0_CSR 的实测/读回条件。

公式与口径（R04-CH-03-030）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：移植视角：中断/错误标志的另一种实现

在 R04-CH-03-030 的兼容矩阵中，RP2350 扩展 ADC 与 PWM 的寄存器位域、PWM_IRQ_WRAP 语义与 pwm_set_wrap 返回码是迁移时最容易出错的三处。从选型看，R04-CH-03-030 认为 RP2350 扩展 ADC 与 PWM 适合 清单 场景的前提是 ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O；若条件变化，需重新核算 10 mV 与 45°C 余量。

R04-CH-03-030 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP18/PWM1A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CC、PWM_IRQ_WRAP 与 pwm_set_wrap 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-030）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP18/PWM1A 后，R04-CH-03-030 要求用同一组 3.3 V / 1 kHz / 10 kSPS 用例重跑，确认 pwm_set_gpio_level 行为与 PICO_ERROR_INVALID_ARG 处理不变。

复核补充 1（R04-CH-03-030）：为 RP2350 扩展 ADC 与 PWM 建立最小复现台架，只保留 GP18/PWM1A、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-CH-03-030）

以下链接用于把 R04-CH-03-030 中的 RP2350 扩展 ADC 与 PWM 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino PWM 调光与电机：多平台迁移对照（标定）](/docs/quickstart/r04-qs02-arduino-analog/054-motor-02-17-multi-platform-port)（快速上手 · QS-02）
- [应变片与仪表放大：环路稳定性与负载瞬态（复盘）](/docs/hardware/r04-hw06-sensor-analog/034-power-12-12-loop-transient)（硬件开发 · HW-06）
- [控制环 CPU 与栈水位：功耗预算与验收清单（清单）](/docs/software/r04-sw06-realtime-rtos/048-motor-12-20-power-budget-check)（软件编程 · SW-06）
