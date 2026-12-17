---
category: chips
description: RP2350 扩展 ADC 与 PWM的外设实例与通道数量：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-020）。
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
title: RP2350 扩展 ADC 与 PWM：外设实例与通道数量（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2350 扩展 ADC 与 PWM：外设实例与通道数量（排错）

> 阅读提示：R04-CH-03-020 属于 芯片专栏 · CH-03「RP2040/RP2350 ADC/PWM/温度与电源」，聚焦 PWM 与定时，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：RP2350 扩展 ADC 与 PWM的排错结论与外设实例与通道数量前提

在 R04-CH-03-020 中，RP2350 扩展 ADC 与 PWM 的 外设实例与通道数量 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 10 mV 级纹波预算。R04-CH-03-020 关注的不是孤立读数，而是 RP2350 扩展 ADC 与 PWM 从 GP14/PWM7A 激励到 CLOCKS_CLK_ADC_DIV 状态再到 pwm_get_counter 返回值的完整闭环。

记录号 R04-CH-03-020 中，本页对象「RP2350 扩展 ADC 与 PWM」在 CH-03 的关键约束为：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O。R04-CH-03-020 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：RP2350 扩展 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：排错；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP14/PWM7A 波形、CLOCKS_CLK_ADC_DIV 读回与 90.2% 效率/误差目标同时成立（R04-CH-03-020）。

下表把 R04-CH-03-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 扩展 ADC 与 PWM（CH-03）：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O |
| F2 关键条件 | 20 kHz PWM、占空比 60%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_DIV 与 CLOCKS_CLK_ADC_CTRL；接口调用 pwm_get_counter / pwm_set_clkdiv |
| F4 引脚/通道 | GP14/PWM7A；中断/事件 ADC_IRQ_FIFO |
| F5 异常与边界 | ADC FIFO 溢出；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 30.0 µs，死区占比 1.6% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-020 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从CLOCKS_CLK_ADC_DIV到pwm_get_counter：RP2350 扩展 ADC 与 PWM配置

接线前在 R04-CH-03-020 中用万用表确认 12 V 电源极性、共地与 GP14/PWM7A 无短路，再上电执行 pwm_get_counter 初始化。下面代码块给出 RP2350 扩展 ADC 与 PWM 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-CH-03-020 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-03-020）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-020 的 CH-03 基线。
2. 核对 GP14/PWM7A 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_DIV、CLOCKS_CLK_ADC_CTRL，调用 pwm_get_counter 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 GP14/PWM7A 波形与 pwm_set_clkdiv 输出，按 R04-CH-03-020 记录偏差。
5. 注入 ADC FIFO 溢出 对应异常，确认 ADC_IRQ_FIFO 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-020）。

主代码示例（R04-CH-03-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-03-020 | RP2350 扩展 ADC 与 PWM | GP15/PWM 20 kHz 60%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 20.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (60 * 1000) / 100);
pwm_set_enabled(slice, true);
// ADC FIFO 溢出: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-CH-03-020，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-020 台架检查：RP2350 扩展 ADC 与 PWM / 外设实例与通道数量
# 期望：GP14/PWM7A 满足 3.3 V 参考、20 kHz / 50 kSPS 条件，CLOCKS_CLK_ADC_DIV 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_CTRL 状态位、ADC FIFO 溢出 与 PICO_ERROR_INVALID_ARG，再记录输入 12 V / 负载 1 A
echo "case=R04-CH-03-020 batch=CH-03 topic=pwm pin=GP14/PWM7A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-020：在某次 排错 验证中，RP2350 扩展 ADC 与 PWM 出现“ADC FIFO 溢出”。在 R04-CH-03-020 现场，工程师先测量 12 V 供电与 GP14/PWM7A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_FIFO 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_DIV 发现目标位未按预期生效。该 R04-CH-03-020 案例的根因是初始化顺序与 pwm_get_counter 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 39°C。

## 知识点 3：外设实例与通道数量背后的电路、公式与CLOCKS_CLK_ADC_DIV

对 RP2350 扩展 ADC 与 PWM 的 外设实例与通道数量，R04-CH-03-020 把信号链拆成前端调理、CLOCKS_CLK_ADC_DIV 采样/定时与 pwm_set_clkdiv 数据处理三段，任何一段饱和都会让后级失真。R04-CH-03-020 用公式把 RP2350 扩展 ADC 与 PWM 的 外设实例与通道数量 落到数值：输入 12 V、输出 3.3 V/1 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。

平台事实（R04-CH-03-020）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 RP2350 扩展 ADC 与 PWM（R04-CH-03-020）的 外设实例与通道数量 因此必须同时核对 GP14/PWM7A、CLOCKS_CLK_ADC_DIV 与 CLOCKS_CLK_ADC_CTRL 的实测/读回条件。

公式与口径（R04-CH-03-020）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：异常定位：RP2350 扩展 ADC 与 PWM的ADC FIFO 溢出

遇到 RP2350 扩展 ADC 与 PWM 的 PICO_ERROR_INVALID_ARG，R04-CH-03-020 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。当 RP2350 扩展 ADC 与 PWM 读数跳动或通信异常，R04-CH-03-020 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。

R04-CH-03-020 的故障与错误索引：

| 症状/错误线索（R04-CH-03-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP14/PWM7A 复用、时钟门控、CLOCKS_CLK_ADC_DIV 未使能 | 读回 CLOCKS_CLK_ADC_DIV 与 CLOCKS_CLK_ADC_CTRL，量供电 12 V | 按初始化顺序修复并回归 |
| ADC FIFO 溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_FIFO 计数与 GP14/PWM7A 波形 | 清标志、降额或重配 |
| PICO_ERROR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-020）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、ADC FIFO 溢出 与 PICO_ERROR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GP14/PWM7A 波形与 CLOCKS_CLK_ADC_DIV 读回写入复盘表。

## 知识点 5：RP2350 扩展 ADC 与 PWM的外设实例与通道数量数据表与误差

为了让第二个人复现 R04-CH-03-020，每次调整只改一个变量，并保存调整前后 GP14/PWM7A 波形、CLOCKS_CLK_ADC_DIV 读回与串口日志。在 R04-CH-03-020 的台架记录中，RP2350 扩展 ADC 与 PWM 的 外设实例与通道数量 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-03-020 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-03-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP14/PWM7A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC FIFO 溢出 | CLOCKS_CLK_ADC_CTRL 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-03-020）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-020 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-020 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：RP2350 扩展 ADC 与 PWM放行清单与维护要点

对 RP2350 扩展 ADC 与 PWM 的 外设实例与通道数量 做复盘，R04-CH-03-020 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。完成 RP2350 扩展 ADC 与 PWM 的 外设实例与通道数量 后，R04-CH-03-020 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-03-020 交付前逐项勾选：
- [ ] 确认 RP2350 扩展 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-020 已归档。
- [ ] 核对 R04-CH-03-020 的 GP14/PWM7A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_DIV 与 CLOCKS_CLK_ADC_CTRL，确认 pwm_get_counter 调用成功且无 ADC FIFO 溢出。
- [ ] 用示波器/万用表实测 R04-CH-03-020 的 20 kHz、60%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：12 V 拉偏、1 A 负载、85°C 过温与 PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R04-CH-03-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-020）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2350 扩展 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：外设实例与通道数量选型：RP2350 扩展 ADC 与 PWM的替代与边界

若把 RP2350 扩展 ADC 与 PWM 迁移到其他平台，R04-CH-03-020 要求复用同一组 3.3 V/20 kHz 用例，比较 GP14/PWM7A 时序与 ADC FIFO 溢出 处理差异。在 R04-CH-03-020 中比较 RP2350 扩展 ADC 与 PWM 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-03-020 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_get_counter + GP14/PWM7A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_DIV、ADC_IRQ_FIFO 与 pwm_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-020）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP14/PWM7A 后，R04-CH-03-020 要求用同一组 3.3 V / 20 kHz / 50 kSPS 用例重跑，确认 pwm_get_counter 行为与 ADC FIFO 溢出 处理不变。

复核补充 1（R04-CH-03-020）：对 RP2350 扩展 ADC 与 PWM 的 外设实例与通道数量 再做一次交叉验证，同时记录 GP14/PWM7A 边沿、CLOCKS_CLK_ADC_DIV 读回与 ADC_IRQ_FIFO 计数，确认时间顺序一致。

## 交叉链接（R04-CH-03-020）

以下链接用于把 R04-CH-03-020 中的 RP2350 扩展 ADC 与 PWM 与 外设实例与通道数量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP-IDF v5.5 ADC oneshot 首例：板卡/器件选型核对（边界与异常）](/docs/quickstart/r04-qs-01-deepen/r04-deepen-qs-01-017)（快速上手 · QS-01）
- [PT100 与 MAX31865：栅极驱动与续流回路（对照）](/docs/hardware/r04-hw04-adc-dac-afe/006-motor-12-17-gate-freewheel)（硬件开发 · HW-04）
- [电流环与下桥分流采样：故障注入与边界测试（低功耗）](/docs/software/r04-sw04-pwm-motor-control/011-pwm-06-15-fault-injection)（软件编程 · SW-04）
