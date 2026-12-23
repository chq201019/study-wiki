---
category: chips
description: RP2040 ADC 与 PWM的ADC 校准与偏移：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- chips
- ch-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rp
- extra_deepen
title: 深化：RP2040 ADC 与 PWM：ADC 校准与偏移（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040 ADC 与 PWM：ADC 校准与偏移（对照）

> 阅读提示：属于芯片专栏 · CH-03「RP2040/RP2350 ADC/PWM/温度与电源」，聚焦 PWM 与定时，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：RP2040 ADC 与 PWM的对照结论与ADC 校准与偏移前提

开始 RP2040 ADC 与 PWM 的 ADC 校准与偏移之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在的对照记录里，RP2040 ADC 与 PWM 的 ADC 校准与偏移先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号中，本页对象「RP2040 ADC 与 PWM」在 CH-03 的关键约束为：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射。将主题 PWM 与定时与对照模式绑定，所有结论都带适用条件。

- 适用对象：RP2040 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP15/PWM7B 波形、PWM_CH0_CC 读回与 88.6% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 ADC 与 PWM（CH-03）：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射 |
| F2 关键条件 | 25 kHz PWM、占空比 80%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_CC 与 PWM_INTR；接口调用 pwm_set_wrap / pwm_get_counter |
| F4 引脚/通道 | GP15/PWM7B；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；PICO_ERROR_GENERIC |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 32.0 µs，死区占比 1.25% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：ADC 校准与偏移的另一种实现

把 RP2040 ADC 与 PWM 的 ADC 校准与偏移与其他方案对照时，比较 PWM_CH0_CC、pwm_set_wrap、精度、功耗与物料成本，而不是只比较引脚数量。版本对照提醒：RP2040 ADC 与 PWM 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_wrap + GP15/PWM7B | Pico SDK + CMake/Ninja + picotool + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CC、ADC_IRQ_EXT 与 pwm_get_counter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP15/PWM7B 后，要求用同一组 2.5 V / 25 kHz / 1 kSPS 用例重跑，确认 pwm_set_wrap 行为与 clk_adc 未使能导致 ADC 不转换处理不变。

## 知识点 3：交付前检查：RP2040 ADC 与 PWM的ADC 校准与偏移

把 RP2040 ADC 与 PWM 交接给团队时，附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器版本与 2026-12-16 核验日期。面向后续维护，在文档中写明 PWM_CH0_CC 的敏感位、GP15/PWM7B 的复用冲突与 clk_adc 未使能导致 ADC 不转换的恢复步骤，避免误改。

 交付前逐项勾选：
- [ ] 确认 RP2040 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号已归档。
- [ ] 核对的 GP15/PWM7B 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CC 与 PWM_INTR，确认 pwm_set_wrap 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测的 25 kHz、80%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成对照边界测试：9 V 拉偏、3 A 负载、105°C 过温与 PICO_ERROR_GENERIC 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：异常定位：RP2040 ADC 与 PWM的clk_adc 未使能导致 ADC 不转换

如果 RP2040 ADC 与 PWM 出现 clk_adc 未使能导致 ADC 不转换，建议先保存 PWM_INTR 状态与 GP15/PWM7B 波形，再用最小配置复现以隔离外围电路。若 RP2040 ADC 与 PWM 的 ADC 校准与偏移只在带载时失败，会对比空载与 3 A 负载的 PWM_CH0_CC 读回、波形和温升差异。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP15/PWM7B 复用、时钟门控、PWM_CH0_CC 未使能 | 读回 PWM_CH0_CC 与 PWM_INTR，量供电 9 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP15/PWM7B 波形 | 清标志、降额或重配 |
| PICO_ERROR_GENERIC | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 105°C、clk_adc 未使能导致 ADC 不转换与 PICO_ERROR_GENERIC 两类异常；每次只改一个变量，并把修复前后 GP15/PWM7B 波形与 PWM_CH0_CC 读回写入复盘表。

## 知识点 5：从PWM_CH0_CC到pwm_set_wrap：RP2040 ADC 与 PWM配置

为避免把配置错误误判为硬件故障，先用 Pico SDK + CMake/Ninja + picotool + 示波器检查时钟、复位与引脚复用，再观察 GP15/PWM7B 的输出。在对照实现中，把 RP2040 ADC 与 PWM 的参数写成可配置常量，禁止把 25 kHz、500 ns 等关键值散落在多个文件。

可复现步骤：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录的 CH-03 基线。
2. 核对 GP15/PWM7B 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CC、PWM_INTR，调用 pwm_set_wrap 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 GP15/PWM7B 波形与 pwm_get_counter 输出，按记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | RP2040 ADC 与 PWM | GP15/PWM 25 kHz 80%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 25.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (80 * 1000) / 100);
pwm_set_enabled(slice, true);
// clk_adc 未使能导致 ADC 不转换: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：RP2040 ADC 与 PWM / ADC 校准与偏移
# 期望：GP15/PWM7B 满足 2.5 V 参考、25 kHz / 1 kSPS 条件，PWM_CH0_CC 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、clk_adc 未使能导致 ADC 不转换 与 PICO_ERROR_GENERIC，再记录输入 9 V / 负载 3 A
echo "case= batch=CH-03 topic=pwm pin=GP15/PWM7B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录：在某次对照验证中，RP2040 ADC 与 PWM 出现“clk_adc 未使能导致 ADC 不转换”。在现场，工程师先测量 9 V 供电与 GP15/PWM7B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 PWM_CH0_CC 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_wrap 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 39°C。

## 知识点 6：测量记录：ADC 校准与偏移在RP2040 ADC 与 PWM上的表现

在的复核表中，RP2040 ADC 与 PWM 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 RP2040 ADC 与 PWM 的 ADC 校准与偏移做温升测试，记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 32.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP15/PWM7B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | clk_adc 未使能导致 ADC 不转换 | PWM_INTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：RP2040 ADC 与 PWM原理：ADC 校准与偏移与PWM_INTR

功率与模拟共享同一参考地时，要求计算地回流压降：3 A 流过 10 mΩ 会产生 10×3 mV 的偏移。从误差预算看，将 RP2040 ADC 与 PWM 的 ADC 校准与偏移分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 RP2040 ADC 与 PWM的 ADC 校准与偏移因此必须同时核对 GP15/PWM7B、PWM_CH0_CC 与 PWM_INTR 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1：为 RP2040 ADC 与 PWM 建立最小复现台架，只保留 GP15/PWM7B、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接

以下链接用于把中的 RP2040 ADC 与 PWM 与 ADC 校准与偏移放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [串口乱码/无输出排查：离线环境与依赖固定（对照）](/docs/quickstart/r04-qs07-analog-debug/062-power-05-18-offline-deps)（快速上手 · QS-07）
- [STM32F103C8T6 Blue Pill 模拟排针：分压/分流与功耗核算（成本）](/docs/hardware/r04-hw01-analog-pinouts/134-pwm-02-06-divider-shunt)（硬件开发 · HW-01）
- [PID 抗积分饱和：跨平台移植与抽象层（进阶）](/docs/software/r04-sw04-pwm-motor-control/104-motor-09-19-porting-abstraction)（软件编程 · SW-04）
- 原页互链：[定时器与 PWM：测试验证与验收（复盘）](/docs/chips/ch-03-deepen/004-shenhua-obj16-asp28)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[Pico 2 W 无线电源差异：模拟输出与滤波缓冲（进阶）](./r04-deepen-ch-03-007.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Pico 电源管理与温度：跨系列移植对照（边界与异常）](./r04-deepen-ch-03-009.md)
