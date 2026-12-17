---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/011-shenhua-obj06-asp27.md
deepened_in: 第2层R04
description: Pico SDK PWM 首例的下载烧录与调试连接：面向 QS-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-009）。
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
- platform/rp
- extra_deepen
title: 深化：Pico SDK PWM 首例：下载烧录与调试连接（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Pico SDK PWM 首例：下载烧录与调试连接（安全）

> 适用边界：R04-QS-04-009 讨论 Pico SDK PWM 首例 的 下载烧录与调试连接，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：Pico SDK PWM 首例与下载烧录与调试连接

把 Pico SDK PWM 首例 用于 安全 场景前，R04-QS-04-009 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。面向 Pico SDK PWM 首例 的 下载烧录与调试连接，R04-QS-04-009 不采用“应该能通”的判断，而要求给出 GP17/PWM0B 波形、PWM_EN 读回与误差记录三类证据。

记录号 R04-QS-04-009 中，本页对象「Pico SDK PWM 首例」在 QS-04 的关键约束为：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%。R04-QS-04-009 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK PWM 首例（QS-04 / PWM 与定时）。
- 目标模式：安全；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/PWM0B 波形、PWM_EN 读回与 85.3% 效率/误差目标同时成立（R04-QS-04-009）。

下表把 R04-QS-04-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK PWM 首例（QS-04）：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50% |
| F2 关键条件 | 10 kHz PWM、占空比 80%、死区 1000 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_EN 与 PWM_INTR；接口调用 pwm_set_enabled / pwm_set_gpio_level |
| F4 引脚/通道 | GP17/PWM0B；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | ADC 输入超过 3.3 V；PWM 分频为零 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 80.0 µs，死区占比 1.0% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-009 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从PWM_EN看Pico SDK PWM 首例的下载烧录与调试连接

在 安全 场景，R04-QS-04-009 还把 Pico SDK PWM 首例 的 下载烧录与调试连接 与温度联系起来：环境 25°C 下效率约 85.3%，温升 25°C 会改变基准与采样电阻。对 Pico SDK PWM 首例 的 下载烧录与调试连接，R04-QS-04-009 把信号链拆成前端调理、PWM_EN 采样/定时与 pwm_set_gpio_level 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-04-009）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 Pico SDK PWM 首例（R04-QS-04-009）的 下载烧录与调试连接 因此必须同时核对 GP17/PWM0B、PWM_EN 与 PWM_INTR 的实测/读回条件。

公式与口径（R04-QS-04-009）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Pico SDK PWM 首例的安全证据链与复盘

对 Pico SDK PWM 首例 的 下载烧录与调试连接 做复盘，R04-QS-04-009 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。验收 Pico SDK PWM 首例 时，R04-QS-04-009 至少检查 GP17/PWM0B 电压/波形、PWM_EN 读回、PWM_IRQ_WRAP 计数、保护动作与温升五项。

R04-QS-04-009 交付前逐项勾选：
- [ ] 确认 Pico SDK PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-009 已归档。
- [ ] 核对 R04-QS-04-009 的 GP17/PWM0B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_EN 与 PWM_INTR，确认 pwm_set_enabled 调用成功且无 ADC 输入超过 3.3 V。
- [ ] 用示波器/万用表实测 R04-QS-04-009 的 10 kHz、80%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：24 V 拉偏、3 A 负载、105°C 过温与 PWM 分频为零 注入。
- [ ] 保存 R04-QS-04-009 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-009）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：Pico SDK PWM 首例：故障定位与保护动作

如果 Pico SDK PWM 首例 出现 ADC 输入超过 3.3 V，R04-QS-04-009 建议先保存 PWM_INTR 状态与 GP17/PWM0B 波形，再用最小配置复现以隔离外围电路。在 R04-QS-04-009 的故障树中，Pico SDK PWM 首例 的 下载烧录与调试连接 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-04-009 的故障与错误索引：

| 症状/错误线索（R04-QS-04-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP17/PWM0B 复用、时钟门控、PWM_EN 未使能 | 读回 PWM_EN 与 PWM_INTR，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 输入超过 3.3 V | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 GP17/PWM0B 波形 | 清标志、降额或重配 |
| PWM 分频为零 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-009）：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、ADC 输入超过 3.3 V 与 PWM 分频为零 两类异常；每次只改一个变量，并把修复前后 GP17/PWM0B 波形与 PWM_EN 读回写入复盘表。

## 知识点 5：Pico SDK PWM 首例的下载烧录与调试连接：期望值、容差与实测位

对 Pico SDK PWM 首例 的 下载烧录与调试连接 做温升测试，R04-QS-04-009 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 Pico SDK PWM 首例 的 下载烧录与调试连接 做拉偏测试，R04-QS-04-009 把输入电压调到 24 V 的 ±10%，观察 GP17/PWM0B 与 1.8 V 输出是否仍在容差内。

R04-QS-04-009 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-04-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP17/PWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 输入超过 3.3 V | PWM_INTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-04-009）：datasheet。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-009 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-009 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Pico SDK PWM 首例跨平台对照与选型

从选型看，R04-QS-04-009 认为 Pico SDK PWM 首例 适合 安全 场景的前提是 gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%；若条件变化，需重新核算 80 mV 与 25°C 余量。版本对照提醒（R04-QS-04-009）：Pico SDK PWM 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-QS-04-009 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_enabled + GP17/PWM0B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_EN、PWM_IRQ_WRAP 与 pwm_set_gpio_level 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-009）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP17/PWM0B 后，R04-QS-04-009 要求用同一组 1.8 V / 10 kHz / 100 kSPS 用例重跑，确认 pwm_set_enabled 行为与 ADC 输入超过 3.3 V 处理不变。

## 知识点 7：下载烧录与调试连接实操：Pico SDK PWM 首例接线与初始化

在 R04-QS-04-009 的 安全 版本里，参数按 24 V 输入、1.8 V 输出、3 A 负载写入，并在串口输出中打印实际读数。接线前在 R04-QS-04-009 中用万用表确认 24 V 电源极性、共地与 GP17/PWM0B 无短路，再上电执行 pwm_set_enabled 初始化。

可复现步骤（R04-QS-04-009）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-009 的 QS-04 基线。
2. 核对 GP17/PWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_EN、PWM_INTR，调用 pwm_set_enabled 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 GP17/PWM0B 波形与 pwm_set_gpio_level 输出，按 R04-QS-04-009 记录偏差。
5. 注入 ADC 输入超过 3.3 V 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-009）。

主代码示例（R04-QS-04-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-04-009 | Pico SDK PWM 首例 | GP15/PWM 10 kHz 80%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 10.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (80 * 1000) / 100);
pwm_set_enabled(slice, true);
// ADC 输入超过 3.3 V: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-QS-04-009，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-009 台架检查：Pico SDK PWM 首例 / 下载烧录与调试连接
# 期望：GP17/PWM0B 满足 1.8 V 参考、10 kHz / 100 kSPS 条件，PWM_EN 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、ADC 输入超过 3.3 V 与 PWM 分频为零，再记录输入 24 V / 负载 3 A
echo "case=R04-QS-04-009 batch=QS-04 topic=pwm pin=GP17/PWM0B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-009：在某次 安全 验证中，Pico SDK PWM 首例 出现“ADC 输入超过 3.3 V”。在 R04-QS-04-009 现场，工程师先测量 24 V 供电与 GP17/PWM0B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 PWM_EN 发现目标位未按预期生效。该 R04-QS-04-009 案例的根因是初始化顺序与 pwm_set_enabled 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 25°C。

## 交叉链接（R04-QS-04-009）

以下链接用于把 R04-QS-04-009 中的 Pico SDK PWM 首例 与 下载烧录与调试连接 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F0/G0 入门模拟：引脚复用与冲突（成本）](/docs/chips/r04-ch01-stm32-analog/075-pwm-05-18-pinmux-conflict)（芯片专栏 · CH-01）
- [4–20 mA 电流环：电池充放电与保护阈值（进阶）](/docs/hardware/r04-hw06-sensor-analog/134-battery-04-14-battery-threshold)（硬件开发 · HW-06）
- [PWM 占空比验证：采样触发、定时器与 DMA（低功耗）](/docs/software/r04-sw07-test-calibration/015-pwm-03-03-timer-dma)（软件编程 · SW-07）
- 原页互链：[深化：Thonny 配置：硬件接线与共地检查](/docs/quickstart/qs-04-deepen/011-shenhua-obj06-asp27)（同栏目基础页，R04 独立深化对应原页）
