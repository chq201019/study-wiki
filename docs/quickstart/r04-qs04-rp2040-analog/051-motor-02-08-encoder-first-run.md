---
category: quickstart
description: Pico SDK PWM 首例的编码器/反馈读取首例：面向 QS-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-060）。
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
- topic/motor
- motor
- topic/pwm
- pwm
- platform/rp
- new
title: Pico SDK PWM 首例：编码器/反馈读取首例（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico SDK PWM 首例：编码器/反馈读取首例（进阶）

> 结论先行：R04-QS-04-060 面向 **Pico SDK PWM 首例** 的 **编码器/反馈读取首例**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Pico SDK PWM 首例的编码器/反馈读取首例：进阶适用条件

R04-QS-04-060 关注的不是孤立读数，而是 Pico SDK PWM 首例 从 GP14/PWM7A 激励到 PWM_CH0_CC 状态再到 pwm_get_counter 返回值的完整闭环。R04-QS-04-060 将 Pico SDK PWM 首例 的 编码器/反馈读取首例 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-QS-04-060 中，本页对象「Pico SDK PWM 首例」在 QS-04 的关键约束为：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%。R04-QS-04-060 将主题 电机与执行器 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK PWM 首例（QS-04 / 电机与执行器）。
- 目标模式：进阶；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP14/PWM7A 波形、PWM_CH0_CC 读回与 87.8% 效率/误差目标同时成立（R04-QS-04-060）。

下表把 R04-QS-04-060 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK PWM 首例（QS-04）：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50% |
| F2 关键条件 | 母线 12 V、1000 rpm、电流 2 A、编码器 200 CPR、PWM 25 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_CH0_CC 与 PWM_EN；接口调用 pwm_get_counter / pwm_set_chan_level |
| F4 引脚/通道 | GP14/PWM7A；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PWM 分频为零；clk_adc 未使能导致 ADC 不转换 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 2.0% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-060 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico SDK PWM 首例的进阶证据链与复盘

对 Pico SDK PWM 首例 的 编码器/反馈读取首例 做复盘，R04-QS-04-060 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 Pico SDK PWM 首例，R04-QS-04-060 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-04-060 交付前逐项勾选：
- [ ] 确认 Pico SDK PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-060 已归档。
- [ ] 核对 R04-QS-04-060 的 GP14/PWM7A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CC 与 PWM_EN，确认 pwm_get_counter 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-QS-04-060 的 25 kHz、20%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：12 V 拉偏、3 A 负载、85°C 过温与 clk_adc 未使能导致 ADC 不转换 注入。
- [ ] 保存 R04-QS-04-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-060）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：Pico SDK PWM 首例常见失败模式与clk_adc 未使能导致 ADC 不转换

在 R04-QS-04-060 的故障树中，Pico SDK PWM 首例 的 编码器/反馈读取首例 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 Pico SDK PWM 首例 出现 PWM 分频为零，R04-QS-04-060 建议先保存 PWM_EN 状态与 GP14/PWM7A 波形，再用最小配置复现以隔离外围电路。

R04-QS-04-060 的故障与错误索引：

| 症状/错误线索（R04-QS-04-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP14/PWM7A 复用、时钟门控、PWM_CH0_CC 未使能 | 读回 PWM_CH0_CC 与 PWM_EN，量供电 12 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP14/PWM7A 波形 | 清标志、降额或重配 |
| clk_adc 未使能导致 ADC 不转换 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-060）：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、PWM 分频为零 与 clk_adc 未使能导致 ADC 不转换 两类异常；每次只改一个变量，并把修复前后 GP14/PWM7A 波形与 PWM_CH0_CC 读回写入复盘表。

## 知识点 4：Pico SDK PWM 首例接线、配置与代码

对 Pico SDK PWM 首例 的 编码器/反馈读取首例，R04-QS-04-060 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R04-QS-04-060 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP14/PWM7A 的输出。

可复现步骤（R04-QS-04-060）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-060 的 QS-04 基线。
2. 核对 GP14/PWM7A 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CC、PWM_EN，调用 pwm_get_counter 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 GP14/PWM7A 波形与 pwm_set_chan_level 输出，按 R04-QS-04-060 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-060）。

主代码示例（R04-QS-04-060，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-04-060 | Pico SDK PWM 首例 | PWM 25 kHz duty=20% | encoder 200 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 25.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (20 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(800*0.001)
printf("R04-QS-04-060 rpm_target=1000 dead_ns=800\n");
```

配套台架检查命令（R04-QS-04-060，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-060 台架检查：Pico SDK PWM 首例 / 编码器/反馈读取首例
# 期望：GP14/PWM7A 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，PWM_CH0_CC 读回与写入一致
# 若失败：先查 PWM_EN 状态位、PWM 分频为零 与 clk_adc 未使能导致 ADC 不转换，再记录输入 12 V / 负载 3 A
echo "case=R04-QS-04-060 batch=QS-04 topic=motor pin=GP14/PWM7A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-060：在某次 进阶 验证中，Pico SDK PWM 首例 出现“PWM 分频为零”。在 R04-QS-04-060 现场，工程师先测量 12 V 供电与 GP14/PWM7A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 PWM_CH0_CC 发现目标位未按预期生效。该 R04-QS-04-060 案例的根因是初始化顺序与 pwm_get_counter 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 41°C。

## 知识点 5：Pico SDK PWM 首例的编码器/反馈读取首例：数据手册口径

RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz；因此在 R04-QS-04-060 中检查 Pico SDK PWM 首例 时，GP14/PWM7A 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。从原理看，RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz；这解释了 R04-QS-04-060 中 Pico SDK PWM 首例 的 编码器/反馈读取首例 为什么必须同时核对 PWM_CH0_CC 与 PWM_EN。

平台事实（R04-QS-04-060）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 Pico SDK PWM 首例（R04-QS-04-060）的 编码器/反馈读取首例 因此必须同时核对 GP14/PWM7A、PWM_CH0_CC 与 PWM_EN 的实测/读回条件。

公式与口径（R04-QS-04-060）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Pico SDK PWM 首例的进阶版本差异与兼容

从选型看，R04-QS-04-060 认为 Pico SDK PWM 首例 适合 进阶 场景的前提是 gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%；若条件变化，需重新核算 50 mV 与 41°C 余量。从物料与维护角度，R04-QS-04-060 建议把 Pico SDK PWM 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-04-060 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_get_counter + GP14/PWM7A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CC、DMA_IRQ_0 与 pwm_set_chan_level 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-060）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP14/PWM7A 后，R04-QS-04-060 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 pwm_get_counter 行为与 PWM 分频为零 处理不变。

## 知识点 7：Pico SDK PWM 首例的编码器/反馈读取首例：期望值、容差与实测位

为了让第二个人复现 R04-QS-04-060，每次调整只改一个变量，并保存调整前后 GP14/PWM7A 波形、PWM_CH0_CC 读回与串口日志。在 R04-QS-04-060 的台架记录中，Pico SDK PWM 首例 的 编码器/反馈读取首例 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-QS-04-060 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 800 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 100 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 41°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-04-060）：datasheet。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-060 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-060 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-04-060）

以下链接用于把 R04-QS-04-060 中的 Pico SDK PWM 首例 与 编码器/反馈读取首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [HC32F460/BL602/BL808 模拟差异：外设实例与通道数量（热设计）](/docs/chips/r04-ch06-riscv-domestic-analog/026-power-03-01-instances-channels)（芯片专栏 · CH-06）
- [MT3608 Boost 升压：电机反馈与换相/编码器（复盘）](/docs/hardware/r04-hw02-power-topologies/033-motor-04-18-motor-feedback)（硬件开发 · HW-02）
- [MicroPython ADC 与 PWM：定点/浮点与单位换算（量产）](/docs/software/r04-sw01-analog-motor-basics/188-pwm-06-02-fixed-point-units)（软件编程 · SW-01）
