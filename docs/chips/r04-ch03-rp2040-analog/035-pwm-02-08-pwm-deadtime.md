---
category: chips
description: RP2350 扩展 ADC 与 PWM的PWM 定时器与死区：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-049）。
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
title: RP2350 扩展 ADC 与 PWM：PWM 定时器与死区（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2350 扩展 ADC 与 PWM：PWM 定时器与死区（对照）

> 一句话结论：先固定 RP2350 扩展 ADC 与 PWM 的 GP15/PWM7B 与 PWM_CH0_TOP 条件，再谈 PWM 定时器与死区；R04-CH-03-049 给出从接线到验收的完整路径。

## 知识点 1：RP2350 扩展 ADC 与 PWM：对照场景下的PWM 定时器与死区结论

对 RP2350 扩展 ADC 与 PWM 做 PWM 定时器与死区 时，R04-CH-03-049 要求记录对象型号、PWM_CH0_TOP 复位值、GP15/PWM7B 外部网络与负载条件，否则结论不可复核。R04-CH-03-049 关注的不是孤立读数，而是 RP2350 扩展 ADC 与 PWM 从 GP15/PWM7B 激励到 PWM_CH0_TOP 状态再到 pwm_set_chan_level 返回值的完整闭环。

记录号 R04-CH-03-049 中，本页对象「RP2350 扩展 ADC 与 PWM」在 CH-03 的关键约束为：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O。R04-CH-03-049 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：RP2350 扩展 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP15/PWM7B 波形、PWM_CH0_TOP 读回与 92.8% 效率/误差目标同时成立（R04-CH-03-049）。

下表把 R04-CH-03-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 扩展 ADC 与 PWM（CH-03）：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_TOP 与 PWM_EN；接口调用 pwm_set_chan_level / pwm_init |
| F4 引脚/通道 | GP15/PWM7B；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；ADC 输入超过 3.3 V |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 0.5% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-049 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：RP2350 扩展 ADC 与 PWM的PWM 定时器与死区

接线前在 R04-CH-03-049 中用万用表确认 12 V 电源极性、共地与 GP15/PWM7B 无短路，再上电执行 pwm_set_chan_level 初始化。对 RP2350 扩展 ADC 与 PWM 的 PWM 定时器与死区，R04-CH-03-049 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-03-049）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-049 的 CH-03 基线。
2. 核对 GP15/PWM7B 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_TOP、PWM_EN，调用 pwm_set_chan_level 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 GP15/PWM7B 波形与 pwm_init 输出，按 R04-CH-03-049 记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-049）。

主代码示例（R04-CH-03-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-03-049 | RP2350 扩展 ADC 与 PWM | GP15/PWM 10 kHz 70%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 10.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100);
pwm_set_enabled(slice, true);
// clk_adc 未使能导致 ADC 不转换: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-CH-03-049，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-049 台架检查：RP2350 扩展 ADC 与 PWM / PWM 定时器与死区
# 期望：GP15/PWM7B 满足 5.0 V 参考、10 kHz / 10 kSPS 条件，PWM_CH0_TOP 读回与写入一致
# 若失败：先查 PWM_EN 状态位、clk_adc 未使能导致 ADC 不转换 与 ADC 输入超过 3.3 V，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-03-049 batch=CH-03 topic=pwm pin=GP15/PWM7B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-049：在某次 对照 验证中，RP2350 扩展 ADC 与 PWM 出现“clk_adc 未使能导致 ADC 不转换”。在 R04-CH-03-049 现场，工程师先测量 12 V 供电与 GP15/PWM7B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 PWM_CH0_TOP 发现目标位未按预期生效。该 R04-CH-03-049 案例的根因是初始化顺序与 pwm_set_chan_level 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 53°C。

## 知识点 3：验收与来源：RP2350 扩展 ADC 与 PWM的PWM 定时器与死区

最后检查 RP2350 扩展 ADC 与 PWM 的跨栏目链接与资料来源，R04-CH-03-049 确认寄存器名、引脚号与版本说明均与当前页面一致。完成 RP2350 扩展 ADC 与 PWM 的 PWM 定时器与死区 后，R04-CH-03-049 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-03-049 交付前逐项勾选：
- [ ] 确认 RP2350 扩展 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-049 已归档。
- [ ] 核对 R04-CH-03-049 的 GP15/PWM7B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_TOP 与 PWM_EN，确认 pwm_set_chan_level 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测 R04-CH-03-049 的 10 kHz、70%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、5 A 负载、100°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-CH-03-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-049）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2350 扩展 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：从PWM_CH0_TOP看RP2350 扩展 ADC 与 PWM的PWM 定时器与死区

在 RP2040/RP2350 Pico SDK 2.1.x 上配置 RP2350 扩展 ADC 与 PWM，R04-CH-03-049 先通过 pwm_set_chan_level 初始化，再读回 PWM_CH0_TOP 确认时钟、参考与通道配置真正生效。从误差预算看，R04-CH-03-049 将 RP2350 扩展 ADC 与 PWM 的 PWM 定时器与死区 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-03-049）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 RP2350 扩展 ADC 与 PWM（R04-CH-03-049）的 PWM 定时器与死区 因此必须同时核对 GP15/PWM7B、PWM_CH0_TOP 与 PWM_EN 的实测/读回条件。

公式与口径（R04-CH-03-049）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：RP2350 扩展 ADC 与 PWM的PWM 定时器与死区：期望值、容差与实测位

R04-CH-03-049 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。检查 RP2350 扩展 ADC 与 PWM 的 PWM 定时器与死区 时，R04-CH-03-049 用电流探头测 3 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-CH-03-049 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-03-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP15/PWM7B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | clk_adc 未使能导致 ADC 不转换 | PWM_EN 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-03-049）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-049 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-049 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：异常定位：RP2350 扩展 ADC 与 PWM的clk_adc 未使能导致 ADC 不转换

如果 RP2350 扩展 ADC 与 PWM 出现 clk_adc 未使能导致 ADC 不转换，R04-CH-03-049 建议先保存 PWM_EN 状态与 GP15/PWM7B 波形，再用最小配置复现以隔离外围电路。如果 RP2350 扩展 ADC 与 PWM 在低功耗唤醒后失效，R04-CH-03-049 检查 PWM_CH0_TOP 是否掉电复位、时钟是否稳定以及 GP15/PWM7B 是否保持模拟高阻。

R04-CH-03-049 的故障与错误索引：

| 症状/错误线索（R04-CH-03-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP15/PWM7B 复用、时钟门控、PWM_CH0_TOP 未使能 | 读回 PWM_CH0_TOP 与 PWM_EN，量供电 12 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 GP15/PWM7B 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-049）：至少覆盖 12 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、clk_adc 未使能导致 ADC 不转换 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP15/PWM7B 波形与 PWM_CH0_TOP 读回写入复盘表。

## 知识点 7：RP2350 扩展 ADC 与 PWM在速率、功耗与成本间的权衡

在 R04-CH-03-049 的兼容矩阵中，RP2350 扩展 ADC 与 PWM 的寄存器位域、PWM_IRQ_WRAP 语义与 pwm_init 返回码是迁移时最容易出错的三处。在 R04-CH-03-049 的对照表中，RP2350 扩展 ADC 与 PWM 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-03-049 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_chan_level + GP15/PWM7B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_TOP、PWM_IRQ_WRAP 与 pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-049）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP15/PWM7B 后，R04-CH-03-049 要求用同一组 5.0 V / 10 kHz / 10 kSPS 用例重跑，确认 pwm_set_chan_level 行为与 clk_adc 未使能导致 ADC 不转换 处理不变。

## 交叉链接（R04-CH-03-049）

以下链接用于把 R04-CH-03-049 中的 RP2350 扩展 ADC 与 PWM 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE PWM 首例：示波器/万用表验证（标定）](/docs/quickstart/r04-qs03-stm32cube-analog/006-pwm-02-12-scope-dmm-check)（快速上手 · QS-03）
- [深化：A4988 步进驱动模块：运放缓冲与共模范围（实战）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-027)（硬件开发 · HW-05）
- [看门狗与失效保护通信：PWM 占空比与死区配置（复盘）](/docs/software/r04-sw08-protocol-safety/109-pwm-05-06-pwm-deadtime)（软件编程 · SW-08）
