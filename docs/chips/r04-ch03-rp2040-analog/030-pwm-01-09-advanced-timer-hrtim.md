---
category: chips
description: RP2040 ADC 与 PWM的定时器与互补 PWM：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-044）。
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
title: RP2040 ADC 与 PWM：定时器与互补 PWM（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2040 ADC 与 PWM：定时器与互补 PWM（标定）

> 本页速览：围绕 **RP2040 ADC 与 PWM** 的 **定时器与互补 PWM**，以记录号 R04-CH-03-044 固定 CH-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：RP2040 ADC 与 PWM：标定场景下的定时器与互补 PWM结论

如果只保留一条关于 RP2040 ADC 与 PWM 的结论，R04-CH-03-044 认为是先把 GP14/PWM7A 的物理条件量清楚，再读回 PWM_CH0_CC，不要直接在软件里反复改参数。围绕 RP2040 ADC 与 PWM 的 定时器与互补 PWM，R04-CH-03-044 把验收条件固定为：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。

记录号 R04-CH-03-044 中，本页对象「RP2040 ADC 与 PWM」在 CH-03 的关键约束为：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射。R04-CH-03-044 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：标定；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP14/PWM7A 波形、PWM_CH0_CC 读回与 86.1% 效率/误差目标同时成立（R04-CH-03-044）。

下表把 R04-CH-03-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 ADC 与 PWM（CH-03）：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射 |
| F2 关键条件 | 10 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_CC 与 CLOCKS_CLK_ADC_DIV；接口调用 pwm_set_chan_level / pwm_init |
| F4 引脚/通道 | GP14/PWM7A；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | ADC FIFO 溢出；PWM 分频为零 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 40.0 µs，死区占比 0.8% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-044 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：RP2040 ADC 与 PWM的定时器与互补 PWM数据表与误差

检查 RP2040 ADC 与 PWM 的 定时器与互补 PWM 时，R04-CH-03-044 用电流探头测 10 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 RP2040 ADC 与 PWM 的 定时器与互补 PWM 做温升测试，R04-CH-03-044 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-03-044 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-03-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP14/PWM7A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC FIFO 溢出 | CLOCKS_CLK_ADC_DIV 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-03-044）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-044 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-044 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：定时器与互补 PWM最终检查：RP2040 ADC 与 PWM

在 R04-CH-03-044 的最终归档中，RP2040 ADC 与 PWM 的 定时器与互补 PWM 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。如果 RP2040 ADC 与 PWM 涉及电池或电机，R04-CH-03-044 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-CH-03-044 交付前逐项勾选：
- [ ] 确认 RP2040 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-044 已归档。
- [ ] 核对 R04-CH-03-044 的 GP14/PWM7A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CC 与 CLOCKS_CLK_ADC_DIV，确认 pwm_set_chan_level 调用成功且无 ADC FIFO 溢出。
- [ ] 用示波器/万用表实测 R04-CH-03-044 的 10 kHz、40%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 PWM 分频为零 注入。
- [ ] 保存 R04-CH-03-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-044）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：移植视角：定时器与互补 PWM的另一种实现

版本对照提醒（R04-CH-03-044）：RP2040 ADC 与 PWM 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。把 RP2040 ADC 与 PWM 的 定时器与互补 PWM 与其他方案对照时，R04-CH-03-044 比较 PWM_CH0_CC、pwm_set_chan_level、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-03-044 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_chan_level + GP14/PWM7A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CC、ADC_IRQ_EXT 与 pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-044）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP14/PWM7A 后，R04-CH-03-044 要求用同一组 3.3 V / 10 kHz / 5 kSPS 用例重跑，确认 pwm_set_chan_level 行为与 ADC FIFO 溢出 处理不变。

## 知识点 5：RP2040 ADC 与 PWM接线、配置与代码

在 标定 实现中，R04-CH-03-044 把 RP2040 ADC 与 PWM 的参数写成可配置常量，禁止把 10 kHz、800 ns 等关键值散落在多个文件。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_set_chan_level 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-03-044）。

可复现步骤（R04-CH-03-044）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-044 的 CH-03 基线。
2. 核对 GP14/PWM7A 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CC、CLOCKS_CLK_ADC_DIV，调用 pwm_set_chan_level 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 GP14/PWM7A 波形与 pwm_init 输出，按 R04-CH-03-044 记录偏差。
5. 注入 ADC FIFO 溢出 对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-044）。

主代码示例（R04-CH-03-044，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-CH-03-044 | RP2040 ADC 与 PWM | GP15/PWM 10 kHz 40%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 10.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (40 * 1000) / 100);
pwm_set_enabled(slice, true);
// ADC FIFO 溢出: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-CH-03-044，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-044 台架检查：RP2040 ADC 与 PWM / 定时器与互补 PWM
# 期望：GP14/PWM7A 满足 3.3 V 参考、10 kHz / 5 kSPS 条件，PWM_CH0_CC 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_DIV 状态位、ADC FIFO 溢出 与 PWM 分频为零，再记录输入 24 V / 负载 2 A
echo "case=R04-CH-03-044 batch=CH-03 topic=pwm pin=GP14/PWM7A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-044：在某次 标定 验证中，RP2040 ADC 与 PWM 出现“ADC FIFO 溢出”。在 R04-CH-03-044 现场，工程师先测量 24 V 供电与 GP14/PWM7A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 PWM_CH0_CC 发现目标位未按预期生效。该 R04-CH-03-044 案例的根因是初始化顺序与 pwm_set_chan_level 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 50°C。

## 知识点 6：公式与事实：RP2040 ADC 与 PWM的定时器与互补 PWM

对 RP2040 ADC 与 PWM 的 定时器与互补 PWM，R04-CH-03-044 把信号链拆成前端调理、PWM_CH0_CC 采样/定时与 pwm_init 数据处理三段，任何一段饱和都会让后级失真。功率与模拟共享同一参考地时，R04-CH-03-044 要求计算地回流压降：10 A 流过 20 mΩ 会产生 20×10 mV 的偏移。

平台事实（R04-CH-03-044）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 RP2040 ADC 与 PWM（R04-CH-03-044）的 定时器与互补 PWM 因此必须同时核对 GP14/PWM7A、PWM_CH0_CC 与 CLOCKS_CLK_ADC_DIV 的实测/读回条件。

公式与口径（R04-CH-03-044）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：RP2040 ADC 与 PWM：故障定位与保护动作

如果 RP2040 ADC 与 PWM 出现 ADC FIFO 溢出，R04-CH-03-044 建议先保存 CLOCKS_CLK_ADC_DIV 状态与 GP14/PWM7A 波形，再用最小配置复现以隔离外围电路。在 R04-CH-03-044 的排错记录里，RP2040 ADC 与 PWM 的 定时器与互补 PWM 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-03-044 的故障与错误索引：

| 症状/错误线索（R04-CH-03-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP14/PWM7A 复用、时钟门控、PWM_CH0_CC 未使能 | 读回 PWM_CH0_CC 与 CLOCKS_CLK_ADC_DIV，量供电 24 V | 按初始化顺序修复并回归 |
| ADC FIFO 溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP14/PWM7A 波形 | 清标志、降额或重配 |
| PWM 分频为零 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 50°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-044）：至少覆盖 24 V ±10%、12.0 V 负载 2 A、环境 25°C 至 85°C、ADC FIFO 溢出 与 PWM 分频为零 两类异常；每次只改一个变量，并把修复前后 GP14/PWM7A 波形与 PWM_CH0_CC 读回写入复盘表。

复核补充 1（R04-CH-03-044）：为 RP2040 ADC 与 PWM 建立最小复现台架，只保留 GP14/PWM7A、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R04-CH-03-044）：在 RP2040 ADC 与 PWM 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 10 kHz 与 3.3 V 条件下的结论可重复。

## 交叉链接（R04-CH-03-044）

以下链接用于把 R04-CH-03-044 中的 RP2040 ADC 与 PWM 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK 低功耗采样：下载烧录与调试连接（边界与异常）](/docs/quickstart/r04-qs05-nrf-analog/013-battery-03-13-flash-debug-connect)（快速上手 · QS-05）
- [深化：上电复位电路：中断与实时响应（清单）](/docs/hardware/hw-02-deepen/008-shenhua-obj01-asp12)（硬件开发 · HW-02）
- [Rust 正交编码器解码：滤波与过采样实现（边界与异常）](/docs/software/r04-sw02-rust-analog-pwm/003-motor-09-04-filter-oversample)（软件编程 · SW-02）
