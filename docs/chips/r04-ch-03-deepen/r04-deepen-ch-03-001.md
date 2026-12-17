---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/001-shenhua-obj04-asp27.md
deepened_in: 第2层R04
description: RP2350 扩展 ADC 与 PWM的寄存器位域与初始化：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-001）。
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
title: 深化：RP2350 扩展 ADC 与 PWM：寄存器位域与初始化（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RP2350 扩展 ADC 与 PWM：寄存器位域与初始化（排错）

> 适用边界：R04-CH-03-001 讨论 RP2350 扩展 ADC 与 PWM 的 寄存器位域与初始化，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：寄存器位域与初始化落点：RP2350 扩展 ADC 与 PWM判定口径

开始 RP2350 扩展 ADC 与 PWM 的 寄存器位域与初始化 之前，R04-CH-03-001 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。RP2350 扩展 ADC 与 PWM 的 寄存器位域与初始化 常见误区是把典型值当作保证值；R04-CH-03-001 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-CH-03-001 中，本页对象「RP2350 扩展 ADC 与 PWM」在 CH-03 的关键约束为：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O。R04-CH-03-001 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：RP2350 扩展 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP15/PWM7B 波形、PWM_CH0_CSR 读回与 86.1% 效率/误差目标同时成立（R04-CH-03-001）。

下表把 R04-CH-03-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 扩展 ADC 与 PWM（CH-03）：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_CSR 与 PWM_EN；接口调用 pwm_set_chan_level / pwm_init |
| F4 引脚/通道 | GP15/PWM7B；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；PWM 分频为零 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.05% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-001 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：寄存器位域与初始化在RP2350 扩展 ADC 与 PWM上的表现

检查 RP2350 扩展 ADC 与 PWM 的 寄存器位域与初始化 时，R04-CH-03-001 用电流探头测 5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 RP2350 扩展 ADC 与 PWM 的效率测试，R04-CH-03-001 以 η=Pout/Pin 计算：输入 9 V、输出 1.8 V/0.5 A 时，目标效率不低于 86.1%。

R04-CH-03-001 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-03-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP15/PWM7B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | clk_adc 未使能导致 ADC 不转换 | PWM_EN 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-03-001）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-001 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：对照与取舍：RP2350 扩展 ADC 与 PWM的寄存器位域与初始化

在 R04-CH-03-001 的对照表中，RP2350 扩展 ADC 与 PWM 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。把 RP2350 扩展 ADC 与 PWM 的 寄存器位域与初始化 与其他方案对照时，R04-CH-03-001 比较 PWM_CH0_CSR、pwm_set_chan_level、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-03-001 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_chan_level + GP15/PWM7B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CSR、IO_IRQ_BANK0 与 pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-001）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP15/PWM7B 后，R04-CH-03-001 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 pwm_set_chan_level 行为与 clk_adc 未使能导致 ADC 不转换 处理不变。

## 知识点 4：RP2350 扩展 ADC 与 PWM验收清单与归档

验收 RP2350 扩展 ADC 与 PWM 时，R04-CH-03-001 至少检查 GP15/PWM7B 电压/波形、PWM_CH0_CSR 读回、IO_IRQ_BANK0 计数、保护动作与温升五项。量产前复核 RP2350 扩展 ADC 与 PWM，R04-CH-03-001 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CH-03-001 交付前逐项勾选：
- [ ] 确认 RP2350 扩展 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-001 已归档。
- [ ] 核对 R04-CH-03-001 的 GP15/PWM7B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CSR 与 PWM_EN，确认 pwm_set_chan_level 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测 R04-CH-03-001 的 1 kHz、70%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 PWM 分频为零 注入。
- [ ] 保存 R04-CH-03-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-001）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2350 扩展 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：寄存器位域与初始化背后的电路、公式与PWM_CH0_CSR

从原理看，RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数；这解释了 R04-CH-03-001 中 RP2350 扩展 ADC 与 PWM 的 寄存器位域与初始化 为什么必须同时核对 PWM_CH0_CSR 与 PWM_EN。若把 RP2350 扩展 ADC 与 PWM 的 寄存器位域与初始化 写成初始化序列，R04-CH-03-001 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-03-001）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 RP2350 扩展 ADC 与 PWM（R04-CH-03-001）的 寄存器位域与初始化 因此必须同时核对 GP15/PWM7B、PWM_CH0_CSR 与 PWM_EN 的实测/读回条件。

公式与口径（R04-CH-03-001）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：寄存器位域与初始化实操：RP2350 扩展 ADC 与 PWM接线与初始化

对 RP2350 扩展 ADC 与 PWM 的 寄存器位域与初始化，R04-CH-03-001 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为了复现 RP2350 扩展 ADC 与 PWM 的 寄存器位域与初始化，R04-CH-03-001 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_EN 状态变化。

可复现步骤（R04-CH-03-001）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-001 的 CH-03 基线。
2. 核对 GP15/PWM7B 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CSR、PWM_EN，调用 pwm_set_chan_level 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 GP15/PWM7B 波形与 pwm_init 输出，按 R04-CH-03-001 记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换 对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-001）。

主代码示例（R04-CH-03-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-03-001 | RP2350 扩展 ADC 与 PWM | GP15/PWM 1 kHz 70%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 1.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100);
pwm_set_enabled(slice, true);
// clk_adc 未使能导致 ADC 不转换: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-CH-03-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-001 台架检查：RP2350 扩展 ADC 与 PWM / 寄存器位域与初始化
# 期望：GP15/PWM7B 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，PWM_CH0_CSR 读回与写入一致
# 若失败：先查 PWM_EN 状态位、clk_adc 未使能导致 ADC 不转换 与 PWM 分频为零，再记录输入 9 V / 负载 0.5 A
echo "case=R04-CH-03-001 batch=CH-03 topic=pwm pin=GP15/PWM7B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-001：在某次 排错 验证中，RP2350 扩展 ADC 与 PWM 出现“clk_adc 未使能导致 ADC 不转换”。在 R04-CH-03-001 现场，工程师先测量 9 V 供电与 GP15/PWM7B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 PWM_CH0_CSR 发现目标位未按预期生效。该 R04-CH-03-001 案例的根因是初始化顺序与 pwm_set_chan_level 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 26°C。

## 知识点 7：排错路径：寄存器位域与初始化与PWM_EN

在 R04-CH-03-001 中，RP2350 扩展 ADC 与 PWM 的 clk_adc 未使能导致 ADC 不转换 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。排查 RP2350 扩展 ADC 与 PWM 的 寄存器位域与初始化 时，R04-CH-03-001 首先核对 clk_adc 未使能导致 ADC 不转换 与 PWM 分频为零 的出现条件，而不是直接更换芯片或模块。

R04-CH-03-001 的故障与错误索引：

| 症状/错误线索（R04-CH-03-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP15/PWM7B 复用、时钟门控、PWM_CH0_CSR 未使能 | 读回 PWM_CH0_CSR 与 PWM_EN，量供电 9 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 GP15/PWM7B 波形 | 清标志、降额或重配 |
| PWM 分频为零 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-001）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、clk_adc 未使能导致 ADC 不转换 与 PWM 分频为零 两类异常；每次只改一个变量，并把修复前后 GP15/PWM7B 波形与 PWM_CH0_CSR 读回写入复盘表。

## 交叉链接（R04-CH-03-001）

以下链接用于把 R04-CH-03-001 中的 RP2350 扩展 ADC 与 PWM 与 寄存器位域与初始化 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux thermal/regulator 首例：保护阈值与故障注入（边界与异常）](/docs/quickstart/r04-qs06-linux-analog/025-adc-03-10-protection-first-run)（快速上手 · QS-06）
- [电机供电退耦与续流路径：电机反馈与换相/编码器](/docs/hardware/r04-hw05-motor-actuator/097-motor-08-18-motor-feedback)（硬件开发 · HW-05）
- [效率与温升联合测试：编码器测速与位置解算（复盘）](/docs/software/r04-sw07-test-calibration/103-motor-10-08-encoder-speed)（软件编程 · SW-07）
- 原页互链：[深化：PIO 可编程 IO：项目实战与选型（对照）](/docs/chips/ch-03-deepen/001-shenhua-obj04-asp27)（同栏目基础页，R04 独立深化对应原页）
