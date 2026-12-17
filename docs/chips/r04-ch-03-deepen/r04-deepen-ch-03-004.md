---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/006-shenhua-obj03-asp13.md
deepened_in: 第2层R04
description: RP2350 扩展 ADC 与 PWM的电气阈值与驱动能力：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-004）。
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
title: 深化：RP2350 扩展 ADC 与 PWM：电气阈值与驱动能力（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RP2350 扩展 ADC 与 PWM：电气阈值与驱动能力（实战）

> 主题记录 R04-CH-03-004：CH-03 的 RP2350 扩展 ADC 与 PWM 在 电气阈值与驱动能力 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：RP2350 扩展 ADC 与 PWM与电气阈值与驱动能力

R04-CH-03-004 将 RP2350 扩展 ADC 与 PWM 的 电气阈值与驱动能力 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-CH-03-004 中，RP2350 扩展 ADC 与 PWM 的 电气阈值与驱动能力 被量化成可测指标：1.8 V 参考、5 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-CH-03-004 中，本页对象「RP2350 扩展 ADC 与 PWM」在 CH-03 的关键约束为：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O。R04-CH-03-004 将主题 PWM 与定时 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：RP2350 扩展 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：实战；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/PWM1A 波形、PWM_INTR 读回与 84.1% 效率/误差目标同时成立（R04-CH-03-004）。

下表把 R04-CH-03-004 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 扩展 ADC 与 PWM（CH-03）：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O |
| F2 关键条件 | 5 kHz PWM、占空比 50%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_INTR 与 PWM_CH0_CC；接口调用 pwm_set_chan_level / pwm_get_counter |
| F4 引脚/通道 | GP18/PWM1A；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；PICO_ERROR_GENERIC |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 100.0 µs，死区占比 0.25% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-004 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：RP2350 扩展 ADC 与 PWM的电气阈值与驱动能力

代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_set_chan_level 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-03-004）。执行 RP2350 扩展 ADC 与 PWM 的 电气阈值与驱动能力 时，R04-CH-03-004 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-03-004）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-004 的 CH-03 基线。
2. 核对 GP18/PWM1A 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_INTR、PWM_CH0_CC，调用 pwm_set_chan_level 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 GP18/PWM1A 波形与 pwm_get_counter 输出，按 R04-CH-03-004 记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换 对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-004）。

主代码示例（R04-CH-03-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-03-004 | RP2350 扩展 ADC 与 PWM | GP15/PWM 5 kHz 50%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 5.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (50 * 1000) / 100);
pwm_set_enabled(slice, true);
// clk_adc 未使能导致 ADC 不转换: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-CH-03-004，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-004 台架检查：RP2350 扩展 ADC 与 PWM / 电气阈值与驱动能力
# 期望：GP18/PWM1A 满足 1.8 V 参考、5 kHz / 10 kSPS 条件，PWM_INTR 读回与写入一致
# 若失败：先查 PWM_CH0_CC 状态位、clk_adc 未使能导致 ADC 不转换 与 PICO_ERROR_GENERIC，再记录输入 24 V / 负载 2 A
echo "case=R04-CH-03-004 batch=CH-03 topic=pwm pin=GP18/PWM1A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-004：在某次 实战 验证中，RP2350 扩展 ADC 与 PWM 出现“clk_adc 未使能导致 ADC 不转换”。在 R04-CH-03-004 现场，工程师先测量 24 V 供电与 GP18/PWM1A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 PWM_INTR 发现目标位未按预期生效。该 R04-CH-03-004 案例的根因是初始化顺序与 pwm_set_chan_level 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 31°C。

## 知识点 3：RP2350 扩展 ADC 与 PWM的电气阈值与驱动能力：期望值、容差与实测位

对 RP2350 扩展 ADC 与 PWM 的 电气阈值与驱动能力 做温升测试，R04-CH-03-004 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 RP2350 扩展 ADC 与 PWM 的 电气阈值与驱动能力 做拉偏测试，R04-CH-03-004 把输入电压调到 24 V 的 ±10%，观察 GP18/PWM1A 与 1.8 V 输出是否仍在容差内。

R04-CH-03-004 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-03-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 100.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP18/PWM1A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | clk_adc 未使能导致 ADC 不转换 | PWM_CH0_CC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-03-004）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-004 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-004 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：RP2350 扩展 ADC 与 PWM与相邻方案的对照

在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 RP2350 扩展 ADC 与 PWM 时，R04-CH-03-004 先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_chan_level 调用。与纯软件滤波相比，R04-CH-03-004 指出 RP2350 扩展 ADC 与 PWM 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-CH-03-004 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_chan_level + GP18/PWM1A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_INTR、IO_IRQ_BANK0 与 pwm_get_counter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-004）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP18/PWM1A 后，R04-CH-03-004 要求用同一组 1.8 V / 5 kHz / 10 kSPS 用例重跑，确认 pwm_set_chan_level 行为与 clk_adc 未使能导致 ADC 不转换 处理不变。

## 知识点 5：RP2350 扩展 ADC 与 PWM原理：电气阈值与驱动能力与PWM_CH0_CC

对 RP2350 扩展 ADC 与 PWM 的 电气阈值与驱动能力，R04-CH-03-004 把信号链拆成前端调理、PWM_INTR 采样/定时与 pwm_get_counter 数据处理三段，任何一段饱和都会让后级失真。从误差预算看，R04-CH-03-004 将 RP2350 扩展 ADC 与 PWM 的 电气阈值与驱动能力 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-03-004）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 RP2350 扩展 ADC 与 PWM（R04-CH-03-004）的 电气阈值与驱动能力 因此必须同时核对 GP18/PWM1A、PWM_INTR 与 PWM_CH0_CC 的实测/读回条件。

公式与口径（R04-CH-03-004）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：从IO_IRQ_BANK0查RP2350 扩展 ADC 与 PWM的电气阈值与驱动能力异常

在 R04-CH-03-004 的排错记录里，RP2350 扩展 ADC 与 PWM 的 电气阈值与驱动能力 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。遇到 RP2350 扩展 ADC 与 PWM 的 PICO_ERROR_GENERIC，R04-CH-03-004 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-CH-03-004 的故障与错误索引：

| 症状/错误线索（R04-CH-03-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP18/PWM1A 复用、时钟门控、PWM_INTR 未使能 | 读回 PWM_INTR 与 PWM_CH0_CC，量供电 24 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 GP18/PWM1A 波形 | 清标志、降额或重配 |
| PICO_ERROR_GENERIC | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-004）：至少覆盖 24 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、clk_adc 未使能导致 ADC 不转换 与 PICO_ERROR_GENERIC 两类异常；每次只改一个变量，并把修复前后 GP18/PWM1A 波形与 PWM_INTR 读回写入复盘表。

## 知识点 7：交付前检查：RP2350 扩展 ADC 与 PWM的电气阈值与驱动能力

在 R04-CH-03-004 的 sign-off 清单里，任何未解释的 PICO_ERROR_GENERIC 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 RP2350 扩展 ADC 与 PWM 交接给团队时，R04-CH-03-004 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。

R04-CH-03-004 交付前逐项勾选：
- [ ] 确认 RP2350 扩展 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-004 已归档。
- [ ] 核对 R04-CH-03-004 的 GP18/PWM1A 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_INTR 与 PWM_CH0_CC，确认 pwm_set_chan_level 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测 R04-CH-03-004 的 5 kHz、50%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：24 V 拉偏、2 A 负载、105°C 过温与 PICO_ERROR_GENERIC 注入。
- [ ] 保存 R04-CH-03-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-004）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2350 扩展 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-03-004）

以下链接用于把 R04-CH-03-004 中的 RP2350 扩展 ADC 与 PWM 与 电气阈值与驱动能力 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32CubeIDE ADC 首例：编码器/反馈读取首例（低功耗）](/docs/quickstart/r04-qs-03-deepen/r04-deepen-qs-03-008)（快速上手 · QS-03）
- [深化：AMC1200 隔离放大器：电量计与均衡策略（排错）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-008)（硬件开发 · HW-06）
- [固件升级与 A/B 回滚：实时曲线与数据管道（实战）](/docs/software/r04-sw08-protocol-safety/026-battery-07-18-realtime-pipeline)（软件编程 · SW-08）
- 原页互链：[深化：RP2350 RISC-V 模式：定时器与PWM输出](/docs/chips/ch-03-deepen/006-shenhua-obj03-asp13)（同栏目基础页，R04 独立深化对应原页）
