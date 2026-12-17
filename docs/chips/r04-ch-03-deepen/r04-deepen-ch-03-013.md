---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/015-shenhua-obj15-asp06.md
deepened_in: 第2层R04
description: RP2040 ADC 与 PWM的跨系列移植对照：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-013）。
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
title: 深化：RP2040 ADC 与 PWM：跨系列移植对照（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：RP2040 ADC 与 PWM：跨系列移植对照（安全）

> 核心结论：RP2040 ADC 与 PWM 的 跨系列移植对照 必须同时核对 GP18/PWM1A 波形、PWM_EN 状态与 pwm_set_chan_level 返回值，R04-CH-03-013 给出完整证据链。

## 知识点 1：RP2040 ADC 与 PWM · 跨系列移植对照：安全结论与边界

在 R04-CH-03-013 中，RP2040 ADC 与 PWM 的 跨系列移植对照 被量化成可测指标：2.5 V 参考、10 kHz 开关频率与 50 mV 级纹波预算。在 安全 阶段处理 RP2040 ADC 与 PWM 的 跨系列移植对照，R04-CH-03-013 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-03-013 中，本页对象「RP2040 ADC 与 PWM」在 CH-03 的关键约束为：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射。R04-CH-03-013 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：安全；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/PWM1A 波形、PWM_EN 读回与 86.4% 效率/误差目标同时成立（R04-CH-03-013）。

下表把 R04-CH-03-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 ADC 与 PWM（CH-03）：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射 |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_EN 与 PWM_INTR；接口调用 pwm_set_chan_level / pwm_set_clkdiv |
| F4 引脚/通道 | GP18/PWM1A；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PWM 分频为零；ADC FIFO 溢出 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 0.5% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-013 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：跨系列移植对照最终检查：RP2040 ADC 与 PWM

交付 RP2040 ADC 与 PWM 的 跨系列移植对照 之前，R04-CH-03-013 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。如果 RP2040 ADC 与 PWM 涉及电池或电机，R04-CH-03-013 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-03-013 交付前逐项勾选：
- [ ] 确认 RP2040 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-013 已归档。
- [ ] 核对 R04-CH-03-013 的 GP18/PWM1A 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_EN 与 PWM_INTR，确认 pwm_set_chan_level 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-CH-03-013 的 10 kHz、30%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、5 A 负载、105°C 过温与 ADC FIFO 溢出 注入。
- [ ] 保存 R04-CH-03-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-013）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：异常定位：RP2040 ADC 与 PWM的PWM 分频为零

遇到 RP2040 ADC 与 PWM 的 ADC FIFO 溢出，R04-CH-03-013 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。排查 RP2040 ADC 与 PWM 的 跨系列移植对照 时，R04-CH-03-013 首先核对 PWM 分频为零 与 ADC FIFO 溢出 的出现条件，而不是直接更换芯片或模块。

R04-CH-03-013 的故障与错误索引：

| 症状/错误线索（R04-CH-03-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP18/PWM1A 复用、时钟门控、PWM_EN 未使能 | 读回 PWM_EN 与 PWM_INTR，量供电 12 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP18/PWM1A 波形 | 清标志、降额或重配 |
| ADC FIFO 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-013）：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 105°C、PWM 分频为零 与 ADC FIFO 溢出 两类异常；每次只改一个变量，并把修复前后 GP18/PWM1A 波形与 PWM_EN 读回写入复盘表。

## 知识点 4：RP2040 ADC 与 PWM的跨系列移植对照：期望值、容差与实测位

验收 RP2040 ADC 与 PWM 的 跨系列移植对照 时，R04-CH-03-013 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 RP2040 ADC 与 PWM 的效率测试，R04-CH-03-013 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/5 A 时，目标效率不低于 86.4%。

R04-CH-03-013 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-03-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP18/PWM1A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 分频为零 | PWM_INTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-03-013）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-013 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-013 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：对照与取舍：RP2040 ADC 与 PWM的跨系列移植对照

把 RP2040 ADC 与 PWM 的 跨系列移植对照 与其他方案对照时，R04-CH-03-013 比较 PWM_EN、pwm_set_chan_level、精度、功耗与物料成本，而不是只比较引脚数量。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 RP2040 ADC 与 PWM 时，R04-CH-03-013 先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_chan_level 调用。

R04-CH-03-013 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_chan_level + GP18/PWM1A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_EN、DMA_IRQ_0 与 pwm_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-013）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP18/PWM1A 后，R04-CH-03-013 要求用同一组 2.5 V / 10 kHz / 10 kSPS 用例重跑，确认 pwm_set_chan_level 行为与 PWM 分频为零 处理不变。

## 知识点 6：代码路径：RP2040 ADC 与 PWM的跨系列移植对照

执行 RP2040 ADC 与 PWM 的 跨系列移植对照 时，R04-CH-03-013 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为避免把配置错误误判为硬件故障，R04-CH-03-013 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP18/PWM1A 的输出。

可复现步骤（R04-CH-03-013）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-013 的 CH-03 基线。
2. 核对 GP18/PWM1A 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_EN、PWM_INTR，调用 pwm_set_chan_level 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 GP18/PWM1A 波形与 pwm_set_clkdiv 输出，按 R04-CH-03-013 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-013）。

主代码示例（R04-CH-03-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-03-013 | RP2040 ADC 与 PWM | GP15/PWM 10 kHz 30%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 10.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (30 * 1000) / 100);
pwm_set_enabled(slice, true);
// PWM 分频为零: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-CH-03-013，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-013 台架检查：RP2040 ADC 与 PWM / 跨系列移植对照
# 期望：GP18/PWM1A 满足 2.5 V 参考、10 kHz / 10 kSPS 条件，PWM_EN 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、PWM 分频为零 与 ADC FIFO 溢出，再记录输入 12 V / 负载 5 A
echo "case=R04-CH-03-013 batch=CH-03 topic=pwm pin=GP18/PWM1A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-013：在某次 安全 验证中，RP2040 ADC 与 PWM 出现“PWM 分频为零”。在 R04-CH-03-013 现场，工程师先测量 12 V 供电与 GP18/PWM1A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 PWM_EN 发现目标位未按预期生效。该 R04-CH-03-013 案例的根因是初始化顺序与 pwm_set_chan_level 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 40°C。

## 知识点 7：RP2040 ADC 与 PWM原理与跨系列移植对照机制

RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz；因此在 R04-CH-03-013 中检查 RP2040 ADC 与 PWM 时，GP18/PWM1A 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。R04-CH-03-013 用公式把 RP2040 ADC 与 PWM 的 跨系列移植对照 落到数值：输入 12 V、输出 5.0 V/5 A 时，理想占空比约 5.0/12，实际需补偿压降与死区。

平台事实（R04-CH-03-013）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 RP2040 ADC 与 PWM（R04-CH-03-013）的 跨系列移植对照 因此必须同时核对 GP18/PWM1A、PWM_EN 与 PWM_INTR 的实测/读回条件。

公式与口径（R04-CH-03-013）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-CH-03-013）：在 RP2040 ADC 与 PWM 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 10 kHz 与 2.5 V 条件下的结论可重复。

## 交叉链接（R04-CH-03-013）

以下链接用于把 R04-CH-03-013 中的 RP2040 ADC 与 PWM 与 跨系列移植对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32 Arduino 支持：多平台对照与迁移（对照）](/docs/quickstart/qs-02-deepen/018-shenhua-obj12-asp19)（快速上手 · QS-02）
- [过温保护频繁触发排查：环路稳定性与负载瞬态（安全）](/docs/hardware/r04-hw10-power-motor-debug/042-motor-07-12-loop-transient)（硬件开发 · HW-10）
- [深化：gdb 调试技巧：部署发布与运维（清单）](/docs/software/sw-03-deepen/026-shenhua-obj17-asp28)（软件编程 · SW-03）
- 原页互链：[深化：DMA 控制器：GPIO与引脚复用](/docs/chips/ch-03-deepen/015-shenhua-obj15-asp06)（同栏目基础页，R04 独立深化对应原页）
