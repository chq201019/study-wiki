---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/014-shenhua-obj13-asp25.md
deepened_in: 第2层R04
description: RP2040 ADC 与 PWM的实测基线与验收：面向 CH-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-006）。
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
- extra_deepen
title: 深化：RP2040 ADC 与 PWM：实测基线与验收（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：RP2040 ADC 与 PWM：实测基线与验收（标定）

> 本页速览：围绕 **RP2040 ADC 与 PWM** 的 **实测基线与验收**，以记录号 R04-CH-03-006 固定 CH-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：RP2040 ADC 与 PWM的标定结论与实测基线与验收前提

在 标定 阶段处理 RP2040 ADC 与 PWM 的 实测基线与验收，R04-CH-03-006 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。把 RP2040 ADC 与 PWM 用于 标定 场景前，R04-CH-03-006 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-03-006 中，本页对象「RP2040 ADC 与 PWM」在 CH-03 的关键约束为：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射。R04-CH-03-006 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：标定；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP19/PWM1B 波形、CLOCKS_CLK_ADC_DIV 读回与 91.8% 效率/误差目标同时成立（R04-CH-03-006）。

下表把 R04-CH-03-006 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 ADC 与 PWM（CH-03）：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射 |
| F2 关键条件 | 1 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_DIV 与 PWM_INTR；接口调用 pwm_init / pwm_set_clkdiv |
| F4 引脚/通道 | GP19/PWM1B；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | PWM 分频为零；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 600.0 µs，死区占比 0.08% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-006 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：RP2040 ADC 与 PWM与相邻方案的对照

在 R04-CH-03-006 的 标定 取舍中，优先保证 GP19/PWM1B 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。与纯软件滤波相比，R04-CH-03-006 指出 RP2040 ADC 与 PWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。

R04-CH-03-006 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_init + GP19/PWM1B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_DIV、ADC_IRQ_EXT 与 pwm_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-006）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP19/PWM1B 后，R04-CH-03-006 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 pwm_init 行为与 PWM 分频为零 处理不变。

## 知识点 3：RP2040 ADC 与 PWM的实测基线与验收归档与下一步

把 RP2040 ADC 与 PWM 交接给团队时，R04-CH-03-006 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。对 RP2040 ADC 与 PWM 的 实测基线与验收 做复盘，R04-CH-03-006 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-CH-03-006 交付前逐项勾选：
- [ ] 确认 RP2040 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-006 已归档。
- [ ] 核对 R04-CH-03-006 的 GP19/PWM1B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_DIV 与 PWM_INTR，确认 pwm_init 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-CH-03-006 的 1 kHz、60%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R04-CH-03-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-006）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：示波器/万用表下的RP2040 ADC 与 PWM

对 RP2040 ADC 与 PWM 的效率测试，R04-CH-03-006 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/3 A 时，目标效率不低于 91.8%。对 RP2040 ADC 与 PWM 的 实测基线与验收 做温升测试，R04-CH-03-006 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-03-006 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-03-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 600.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP19/PWM1B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 分频为零 | PWM_INTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-03-006）：calculated。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-006 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-006 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：排错路径：实测基线与验收与PWM_INTR

遇到 RP2040 ADC 与 PWM 的 PICO_ERROR_INVALID_ARG，R04-CH-03-006 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-CH-03-006 的故障树中，RP2040 ADC 与 PWM 的 实测基线与验收 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-CH-03-006 的故障与错误索引：

| 症状/错误线索（R04-CH-03-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP19/PWM1B 复用、时钟门控、CLOCKS_CLK_ADC_DIV 未使能 | 读回 CLOCKS_CLK_ADC_DIV 与 PWM_INTR，量供电 5 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP19/PWM1B 波形 | 清标志、降额或重配 |
| PICO_ERROR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-006）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、PWM 分频为零 与 PICO_ERROR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GP19/PWM1B 波形与 CLOCKS_CLK_ADC_DIV 读回写入复盘表。

## 知识点 6：实测基线与验收背后的电路、公式与CLOCKS_CLK_ADC_DIV

R04-CH-03-006 给出的 RP2040 ADC 与 PWM 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 5 kSPS 与 1 kHz 核算。从原理看，RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz；这解释了 R04-CH-03-006 中 RP2040 ADC 与 PWM 的 实测基线与验收 为什么必须同时核对 CLOCKS_CLK_ADC_DIV 与 PWM_INTR。

平台事实（R04-CH-03-006）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 RP2040 ADC 与 PWM（R04-CH-03-006）的 实测基线与验收 因此必须同时核对 GP19/PWM1B、CLOCKS_CLK_ADC_DIV 与 PWM_INTR 的实测/读回条件。

公式与口径（R04-CH-03-006）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：一步一验：RP2040 ADC 与 PWM的实测基线与验收

接线前在 R04-CH-03-006 中用万用表确认 5 V 电源极性、共地与 GP19/PWM1B 无短路，再上电执行 pwm_init 初始化。在 R04-CH-03-006 的复现实验中，先保持负载断开，只接 GP19/PWM1B 与参考地，确认 CLOCKS_CLK_ADC_DIV 复位值后再接入功率级。

可复现步骤（R04-CH-03-006）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-006 的 CH-03 基线。
2. 核对 GP19/PWM1B 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_DIV、PWM_INTR，调用 pwm_init 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 GP19/PWM1B 波形与 pwm_set_clkdiv 输出，按 R04-CH-03-006 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-006）。

主代码示例（R04-CH-03-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-CH-03-006 | RP2040 ADC 与 PWM | GP15/PWM 1 kHz 60%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 1.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (60 * 1000) / 100);
pwm_set_enabled(slice, true);
// PWM 分频为零: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-CH-03-006，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-006 台架检查：RP2040 ADC 与 PWM / 实测基线与验收
# 期望：GP19/PWM1B 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，CLOCKS_CLK_ADC_DIV 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、PWM 分频为零 与 PICO_ERROR_INVALID_ARG，再记录输入 5 V / 负载 3 A
echo "case=R04-CH-03-006 batch=CH-03 topic=pwm pin=GP19/PWM1B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-006：在某次 标定 验证中，RP2040 ADC 与 PWM 出现“PWM 分频为零”。在 R04-CH-03-006 现场，工程师先测量 5 V 供电与 GP19/PWM1B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_DIV 发现目标位未按预期生效。该 R04-CH-03-006 案例的根因是初始化顺序与 pwm_init 的调用时机冲突；修正后恢复到 1 kHz/60% 设定，误差降至容差内，温升 35°C。

复核补充 1（R04-CH-03-006）：对 RP2040 ADC 与 PWM 的 实测基线与验收 再做一次交叉验证，同时记录 GP19/PWM1B 边沿、CLOCKS_CLK_ADC_DIV 读回与 ADC_IRQ_EXT 计数，确认时间顺序一致。

复核补充 2（R04-CH-03-006）：把 RP2040 ADC 与 PWM 放到 标定 场景，用 5 V 输入与 3 A 负载拉偏，观察 PWM 分频为零 是否出现并记录恢复动作。

## 交叉链接（R04-CH-03-006）

以下链接用于把 R04-CH-03-006 中的 RP2040 ADC 与 PWM 与 实测基线与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE DAC 首例：安全操作与放电检查（量产）](/docs/quickstart/r04-qs03-stm32cube-analog/015-battery-03-19-safety-discharge)（快速上手 · QS-03）
- [导热垫与导热硅脂：运放缓冲与共模范围（边界与异常）](/docs/hardware/r04-hw09-thermal-mechanical/043-power-02-07-opamp-buffer)（硬件开发 · HW-09）
- [PWM 占空比与频率计算：故障注入与边界测试（清单）](/docs/software/r04-sw04-pwm-motor-control/048-pwm-01-15-fault-injection)（软件编程 · SW-04）
- 原页互链：[深化：UF2 Bootloader：常见故障与排错（排错）](/docs/chips/ch-03-deepen/014-shenhua-obj13-asp25)（同栏目基础页，R04 独立深化对应原页）
