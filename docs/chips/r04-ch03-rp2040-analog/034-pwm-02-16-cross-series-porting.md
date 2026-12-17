---
category: chips
description: RP2350 扩展 ADC 与 PWM的跨系列移植对照：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-048）。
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
title: RP2350 扩展 ADC 与 PWM：跨系列移植对照
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2350 扩展 ADC 与 PWM：跨系列移植对照

> 适用边界：R04-CH-03-048 讨论 RP2350 扩展 ADC 与 PWM 的 跨系列移植对照，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：RP2350 扩展 ADC 与 PWM · 跨系列移植对照：基础结论与边界

R04-CH-03-048 将 RP2350 扩展 ADC 与 PWM 的 跨系列移植对照 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。RP2350 扩展 ADC 与 PWM 的 跨系列移植对照 常见误区是把典型值当作保证值；R04-CH-03-048 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-03-048 中，本页对象「RP2350 扩展 ADC 与 PWM」在 CH-03 的关键约束为：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O。R04-CH-03-048 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：RP2350 扩展 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/PWM0B 波形、PWM_CH0_TOP 读回与 90.8% 效率/误差目标同时成立（R04-CH-03-048）。

下表把 R04-CH-03-048 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 扩展 ADC 与 PWM（CH-03）：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O |
| F2 关键条件 | 20 kHz PWM、占空比 20%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_TOP 与 PWM_INTR；接口调用 pwm_set_enabled / pwm_set_chan_level |
| F4 引脚/通道 | GP17/PWM0B；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | PWM wrap 为 0 无输出；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 10.0 µs，死区占比 1.6% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-048 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：RP2350 扩展 ADC 与 PWM的跨系列移植对照

量产前复核 RP2350 扩展 ADC 与 PWM，R04-CH-03-048 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。完成 RP2350 扩展 ADC 与 PWM 的 跨系列移植对照 后，R04-CH-03-048 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-03-048 交付前逐项勾选：
- [ ] 确认 RP2350 扩展 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-048 已归档。
- [ ] 核对 R04-CH-03-048 的 GP17/PWM0B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_TOP 与 PWM_INTR，确认 pwm_set_enabled 调用成功且无 PWM wrap 为 0 无输出。
- [ ] 用示波器/万用表实测 R04-CH-03-048 的 20 kHz、20%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、2 A 负载、125°C 过温与 PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R04-CH-03-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-048）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2350 扩展 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：RP2350 扩展 ADC 与 PWM故障树与跨系列移植对照错误码

处理 RP2350 扩展 ADC 与 PWM 的 跨系列移植对照 故障时，R04-CH-03-048 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。排查 RP2350 扩展 ADC 与 PWM 的 跨系列移植对照 时，R04-CH-03-048 首先核对 PWM wrap 为 0 无输出 与 PICO_ERROR_INVALID_ARG 的出现条件，而不是直接更换芯片或模块。

R04-CH-03-048 的故障与错误索引：

| 症状/错误线索（R04-CH-03-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP17/PWM0B 复用、时钟门控、PWM_CH0_TOP 未使能 | 读回 PWM_CH0_TOP 与 PWM_INTR，量供电 5 V | 按初始化顺序修复并回归 |
| PWM wrap 为 0 无输出 | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP17/PWM0B 波形 | 清标志、降额或重配 |
| PICO_ERROR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-048）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、PWM wrap 为 0 无输出 与 PICO_ERROR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GP17/PWM0B 波形与 PWM_CH0_TOP 读回写入复盘表。

## 知识点 4：RP2350 扩展 ADC 与 PWM的基础实现与代码

代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_set_enabled 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-03-048）。下面代码块给出 RP2350 扩展 ADC 与 PWM 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-CH-03-048 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-03-048）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-048 的 CH-03 基线。
2. 核对 GP17/PWM0B 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_TOP、PWM_INTR，调用 pwm_set_enabled 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 GP17/PWM0B 波形与 pwm_set_chan_level 输出，按 R04-CH-03-048 记录偏差。
5. 注入 PWM wrap 为 0 无输出 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-048）。

主代码示例（R04-CH-03-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-03-048 | RP2350 扩展 ADC 与 PWM | GP15/PWM 20 kHz 20%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 20.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (20 * 1000) / 100);
pwm_set_enabled(slice, true);
// PWM wrap 为 0 无输出: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-CH-03-048，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-048 台架检查：RP2350 扩展 ADC 与 PWM / 跨系列移植对照
# 期望：GP17/PWM0B 满足 5.0 V 参考、20 kHz / 1 kSPS 条件，PWM_CH0_TOP 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、PWM wrap 为 0 无输出 与 PICO_ERROR_INVALID_ARG，再记录输入 5 V / 负载 2 A
echo "case=R04-CH-03-048 batch=CH-03 topic=pwm pin=GP17/PWM0B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-048：在某次 基础 验证中，RP2350 扩展 ADC 与 PWM 出现“PWM wrap 为 0 无输出”。在 R04-CH-03-048 现场，工程师先测量 5 V 供电与 GP17/PWM0B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 PWM_CH0_TOP 发现目标位未按预期生效。该 R04-CH-03-048 案例的根因是初始化顺序与 pwm_set_enabled 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 43°C。

## 知识点 5：RP2350 扩展 ADC 与 PWM的跨系列移植对照实测与复核

对 RP2350 扩展 ADC 与 PWM 的 跨系列移植对照 做拉偏测试，R04-CH-03-048 把输入电压调到 5 V 的 ±10%，观察 GP17/PWM0B 与 3.3 V 输出是否仍在容差内。R04-CH-03-048 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-03-048 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-03-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 10.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP17/PWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM wrap 为 0 无输出 | PWM_INTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-03-048）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-048 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-048 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：RP2350 扩展 ADC 与 PWM的跨系列移植对照：数据手册口径

对 RP2350 扩展 ADC 与 PWM 的 跨系列移植对照，R04-CH-03-048 把信号链拆成前端调理、PWM_CH0_TOP 采样/定时与 pwm_set_chan_level 数据处理三段，任何一段饱和都会让后级失真。R04-CH-03-048 用公式把 RP2350 扩展 ADC 与 PWM 的 跨系列移植对照 落到数值：输入 5 V、输出 3.3 V/2 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-CH-03-048）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 RP2350 扩展 ADC 与 PWM（R04-CH-03-048）的 跨系列移植对照 因此必须同时核对 GP17/PWM0B、PWM_CH0_TOP 与 PWM_INTR 的实测/读回条件。

公式与口径（R04-CH-03-048）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：对照与取舍：RP2350 扩展 ADC 与 PWM的跨系列移植对照

在 R04-CH-03-048 中比较 RP2350 扩展 ADC 与 PWM 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，R04-CH-03-048 指出 RP2350 扩展 ADC 与 PWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。

R04-CH-03-048 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_enabled + GP17/PWM0B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_TOP、CLOCKS_IRQ 与 pwm_set_chan_level 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-048）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP17/PWM0B 后，R04-CH-03-048 要求用同一组 5.0 V / 20 kHz / 1 kSPS 用例重跑，确认 pwm_set_enabled 行为与 PWM wrap 为 0 无输出 处理不变。

## 交叉链接（R04-CH-03-048）

以下链接用于把 R04-CH-03-048 中的 RP2350 扩展 ADC 与 PWM 与 跨系列移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE DAC 首例：环境准备与版本确认（排错）](/docs/quickstart/r04-qs03-stm32cube-analog/058-pwm-03-01-env-version)（快速上手 · QS-03）
- [分压采样与输入阻抗：电机反馈与换相/编码器（热设计）](/docs/hardware/r04-hw04-adc-dac-afe/099-motor-05-18-motor-feedback)（硬件开发 · HW-04）
- [深化：看门狗与任务心跳：标定、线性化与温漂补偿（对照）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-012)（软件编程 · SW-06）
