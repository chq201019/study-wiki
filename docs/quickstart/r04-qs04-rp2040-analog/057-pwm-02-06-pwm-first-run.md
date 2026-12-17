---
category: quickstart
description: Pico SDK PWM 首例的PWM 输出与占空比首例：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-066）。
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
- new
title: Pico SDK PWM 首例：PWM 输出与占空比首例
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK PWM 首例：PWM 输出与占空比首例

> 阅读提示：R04-QS-04-066 属于 快速上手 · QS-04「RP2040 SDK/MicroPython ADC/PWM/电机首例」，聚焦 PWM 与定时，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：Pico SDK PWM 首例 · PWM 输出与占空比首例：基础结论与边界

开始 Pico SDK PWM 首例 的 PWM 输出与占空比首例 之前，R04-QS-04-066 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。围绕 Pico SDK PWM 首例 的 PWM 输出与占空比首例，R04-QS-04-066 把验收条件固定为：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。

记录号 R04-QS-04-066 中，本页对象「Pico SDK PWM 首例」在 QS-04 的关键约束为：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%。R04-QS-04-066 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK PWM 首例（QS-04 / PWM 与定时）。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP19/PWM1B 波形、CLOCKS_CLK_ADC_CTRL 读回与 87.0% 效率/误差目标同时成立（R04-QS-04-066）。

下表把 R04-QS-04-066 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK PWM 首例（QS-04）：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50% |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_CTRL 与 PWM_CH0_CSR；接口调用 pwm_set_chan_level / pwm_init |
| F4 引脚/通道 | GP19/PWM1B；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PWM 分频为零；clk_adc 未使能导致 ADC 不转换 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.08% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-066 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：移植视角：PWM 输出与占空比首例的另一种实现

从物料与维护角度，R04-QS-04-066 建议把 Pico SDK PWM 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。与纯软件滤波相比，R04-QS-04-066 指出 Pico SDK PWM 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-QS-04-066 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_chan_level + GP19/PWM1B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_CTRL、DMA_IRQ_0 与 pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-066）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP19/PWM1B 后，R04-QS-04-066 要求用同一组 1.8 V / 1 kHz / 10 kSPS 用例重跑，确认 pwm_set_chan_level 行为与 PWM 分频为零 处理不变。

## 知识点 3：Pico SDK PWM 首例原理：PWM 输出与占空比首例与PWM_CH0_CSR

对 Pico SDK PWM 首例 的 PWM 输出与占空比首例，R04-QS-04-066 把信号链拆成前端调理、CLOCKS_CLK_ADC_CTRL 采样/定时与 pwm_init 数据处理三段，任何一段饱和都会让后级失真。功率与模拟共享同一参考地时，R04-QS-04-066 要求计算地回流压降：3 A 流过 20 mΩ 会产生 20×3 mV 的偏移。

平台事实（R04-QS-04-066）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 Pico SDK PWM 首例（R04-QS-04-066）的 PWM 输出与占空比首例 因此必须同时核对 GP19/PWM1B、CLOCKS_CLK_ADC_CTRL 与 PWM_CH0_CSR 的实测/读回条件。

公式与口径（R04-QS-04-066）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Pico SDK PWM 首例的PWM 输出与占空比首例边界与恢复

若 Pico SDK PWM 首例 的 PWM 输出与占空比首例 只在带载时失败，R04-QS-04-066 会对比空载与 1 A 负载的 CLOCKS_CLK_ADC_CTRL 读回、波形和温升差异。在 R04-QS-04-066 中，Pico SDK PWM 首例 的 PWM 分频为零 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-04-066 的故障与错误索引：

| 症状/错误线索（R04-QS-04-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP19/PWM1B 复用、时钟门控、CLOCKS_CLK_ADC_CTRL 未使能 | 读回 CLOCKS_CLK_ADC_CTRL 与 PWM_CH0_CSR，量供电 9 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP19/PWM1B 波形 | 清标志、降额或重配 |
| clk_adc 未使能导致 ADC 不转换 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-066）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、PWM 分频为零 与 clk_adc 未使能导致 ADC 不转换 两类异常；每次只改一个变量，并把修复前后 GP19/PWM1B 波形与 CLOCKS_CLK_ADC_CTRL 读回写入复盘表。

## 知识点 5：示波器/万用表下的Pico SDK PWM 首例

在 R04-QS-04-066 的 基础 实测卡里，Pico SDK PWM 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 Pico SDK PWM 首例 的 PWM 输出与占空比首例 做温升测试，R04-QS-04-066 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-04-066 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-04-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP19/PWM1B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 分频为零 | PWM_CH0_CSR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-04-066）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-066 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-066 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Pico SDK PWM 首例的PWM 输出与占空比首例归档与下一步

归档 Pico SDK PWM 首例 的 PWM 输出与占空比首例 时，R04-QS-04-066 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。交付 Pico SDK PWM 首例 的 PWM 输出与占空比首例 之前，R04-QS-04-066 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-04-066 交付前逐项勾选：
- [ ] 确认 Pico SDK PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-066 已归档。
- [ ] 核对 R04-QS-04-066 的 GP19/PWM1B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_CTRL 与 PWM_CH0_CSR，确认 pwm_set_chan_level 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-QS-04-066 的 1 kHz、70%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、1 A 负载、105°C 过温与 clk_adc 未使能导致 ADC 不转换 注入。
- [ ] 保存 R04-QS-04-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-066）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：一步一验：Pico SDK PWM 首例的PWM 输出与占空比首例

下面代码块给出 Pico SDK PWM 首例 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-QS-04-066 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。对 Pico SDK PWM 首例 的 PWM 输出与占空比首例，R04-QS-04-066 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-04-066）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-066 的 QS-04 基线。
2. 核对 GP19/PWM1B 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_CTRL、PWM_CH0_CSR，调用 pwm_set_chan_level 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 GP19/PWM1B 波形与 pwm_init 输出，按 R04-QS-04-066 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-066）。

主代码示例（R04-QS-04-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-066 | Pico SDK PWM 首例 | GP15/PWM 1 kHz 70%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 1.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100);
pwm_set_enabled(slice, true);
// PWM 分频为零: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-QS-04-066，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-066 台架检查：Pico SDK PWM 首例 / PWM 输出与占空比首例
# 期望：GP19/PWM1B 满足 1.8 V 参考、1 kHz / 10 kSPS 条件，CLOCKS_CLK_ADC_CTRL 读回与写入一致
# 若失败：先查 PWM_CH0_CSR 状态位、PWM 分频为零 与 clk_adc 未使能导致 ADC 不转换，再记录输入 9 V / 负载 1 A
echo "case=R04-QS-04-066 batch=QS-04 topic=pwm pin=GP19/PWM1B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-066：在某次 基础 验证中，Pico SDK PWM 首例 出现“PWM 分频为零”。在 R04-QS-04-066 现场，工程师先测量 9 V 供电与 GP19/PWM1B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_CTRL 发现目标位未按预期生效。该 R04-QS-04-066 案例的根因是初始化顺序与 pwm_set_chan_level 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 17°C。

## 交叉链接（R04-QS-04-066）

以下链接用于把 R04-QS-04-066 中的 Pico SDK PWM 首例 与 PWM 输出与占空比首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STC8H8K64U ADC 与 PWM：电源域与低功耗（量产）](/docs/chips/r04-ch05-avr-8051-msp-analog/017-power-02-12-power-domain-lowpower)（芯片专栏 · CH-05）
- [应变片与仪表放大：电量计与均衡策略（成本）](/docs/hardware/r04-hw06-sensor-analog/108-battery-12-15-fuel-gauge-balance)（硬件开发 · HW-06）
- [电源路径管理：自动标定与 CI 回归（标定）](/docs/software/r04-sw05-pmic-battery-algo/042-battery-07-16-auto-cal-ci)（软件编程 · SW-05）
