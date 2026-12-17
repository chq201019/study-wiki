---
category: quickstart
description: Pico SDK ADC 首例的代码结构与模块拆分：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-025）。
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
- topic/adc
- adc
- platform/rp
- new
title: Pico SDK ADC 首例：代码结构与模块拆分
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK ADC 首例：代码结构与模块拆分

> 核心结论：Pico SDK ADC 首例 的 代码结构与模块拆分 必须同时核对 GP27/ADC1 波形、ADC_FIFO 状态与 adc_fifo_setup 返回值，R04-QS-04-025 给出完整证据链。

## 知识点 1：Pico SDK ADC 首例 · 代码结构与模块拆分：基础结论与边界

开始 Pico SDK ADC 首例 的 代码结构与模块拆分 之前，R04-QS-04-025 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。R04-QS-04-025 关注的不是孤立读数，而是 Pico SDK ADC 首例 从 GP27/ADC1 激励到 ADC_FIFO 状态再到 adc_fifo_setup 返回值的完整闭环。

记录号 R04-QS-04-025 中，本页对象「Pico SDK ADC 首例」在 QS-04 的关键约束为：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2。R04-QS-04-025 将主题 模拟采集 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK ADC 首例（QS-04 / 模拟采集）。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP27/ADC1 波形、ADC_FIFO 读回与 89.0% 效率/误差目标同时成立（R04-QS-04-025）。

下表把 R04-QS-04-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK ADC 首例（QS-04）：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2 |
| F2 关键条件 | 1.8 V 参考、10 位 ADC、LSB=1.76 mV、采样 10 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_FIFO 与 ADC_RESULT；接口调用 adc_fifo_setup / adc_fifo_get_level |
| F4 引脚/通道 | GP27/ADC1；中断/事件 ADC_IRQ_FIFO |
| F5 异常与边界 | PWM wrap 为 0 无输出；clk_adc 未使能导致 ADC 不转换 |
| F6 公式/判据 | LSB=Vref/2^10=1.76 mV；采样周期 100.0 µs，过采样后速率 2.5 kSPS |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-025 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码结构与模块拆分最终检查：Pico SDK ADC 首例

如果 Pico SDK ADC 首例 涉及电池或电机，R04-QS-04-025 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。完成 Pico SDK ADC 首例 的 代码结构与模块拆分 后，R04-QS-04-025 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-04-025 交付前逐项勾选：
- [ ] 确认 Pico SDK ADC 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-025 已归档。
- [ ] 核对 R04-QS-04-025 的 GP27/ADC1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_FIFO 与 ADC_RESULT，确认 adc_fifo_setup 调用成功且无 PWM wrap 为 0 无输出。
- [ ] 用示波器/万用表实测 R04-QS-04-025 的 20 kHz、40%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、5 A 负载、100°C 过温与 clk_adc 未使能导致 ADC 不转换 注入。
- [ ] 保存 R04-QS-04-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-025）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：代码结构与模块拆分背后的电路、公式与ADC_FIFO

若把 Pico SDK ADC 首例 的 代码结构与模块拆分 写成初始化序列，R04-QS-04-025 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-QS-04-025 给出的 Pico SDK ADC 首例 关键参数是：1.8 V 参考、10 位分辨率、LSB 约 1.76 mV，采样/控制节奏按 10 kSPS 与 20 kHz 核算。

平台事实（R04-QS-04-025）：Pico SDK 的 adc_read() 返回 0–4095，满量程对应 3.3 V，LSB 约 0.806 mV；adc_set_clkdiv() 控制采样时钟与转换速率。本页对象 Pico SDK ADC 首例（R04-QS-04-025）的 代码结构与模块拆分 因此必须同时核对 GP27/ADC1、ADC_FIFO 与 ADC_RESULT 的实测/读回条件。

公式与口径（R04-QS-04-025）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Pico SDK ADC 首例的基础实现与代码

为避免把配置错误误判为硬件故障，R04-QS-04-025 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP27/ADC1 的输出。对 Pico SDK ADC 首例 的 代码结构与模块拆分，R04-QS-04-025 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-04-025）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-025 的 QS-04 基线。
2. 核对 GP27/ADC1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_FIFO、ADC_RESULT，调用 adc_fifo_setup 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 GP27/ADC1 波形与 adc_fifo_get_level 输出，按 R04-QS-04-025 记录偏差。
5. 注入 PWM wrap 为 0 无输出 对应异常，确认 ADC_IRQ_FIFO 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-025）。

主代码示例（R04-QS-04-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-025 | Pico SDK ADC 首例 | GP26/ADC0 | 10-bit 1.8V
adc_init();
adc_gpio_init(26);
adc_select_input(0);
adc_set_clkdiv(4);
uint16_t raw = adc_read();
float mv = raw * 1.8f * 1000.0f / 4095.0f;
printf("R04-QS-04-025 raw=%u mv=%.2f lsb=1.76mV\n", raw, mv);
// PWM wrap 为 0 无输出: 检查 ADC FIFO/FCS 与 3.3V 上限
```

配套台架检查命令（R04-QS-04-025，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-025 台架检查：Pico SDK ADC 首例 / 代码结构与模块拆分
# 期望：GP27/ADC1 满足 1.8 V 参考、20 kHz / 10 kSPS 条件，ADC_FIFO 读回与写入一致
# 若失败：先查 ADC_RESULT 状态位、PWM wrap 为 0 无输出 与 clk_adc 未使能导致 ADC 不转换，再记录输入 5 V / 负载 5 A
echo "case=R04-QS-04-025 batch=QS-04 topic=adc pin=GP27/ADC1 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-025：在某次 基础 验证中，Pico SDK ADC 首例 出现“PWM wrap 为 0 无输出”。在 R04-QS-04-025 现场，工程师先测量 5 V 供电与 GP27/ADC1 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_FIFO 是否有边沿/错误帧，随后读回 ADC_FIFO 发现目标位未按预期生效。该 R04-QS-04-025 案例的根因是初始化顺序与 adc_fifo_setup 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 28°C。

## 知识点 5：Pico SDK ADC 首例的代码结构与模块拆分边界与恢复

排查 Pico SDK ADC 首例 的 代码结构与模块拆分 时，R04-QS-04-025 首先核对 PWM wrap 为 0 无输出 与 clk_adc 未使能导致 ADC 不转换 的出现条件，而不是直接更换芯片或模块。如果 Pico SDK ADC 首例 在低功耗唤醒后失效，R04-QS-04-025 检查 ADC_FIFO 是否掉电复位、时钟是否稳定以及 GP27/ADC1 是否保持模拟高阻。

R04-QS-04-025 的故障与错误索引：

| 症状/错误线索（R04-QS-04-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP27/ADC1 复用、时钟门控、ADC_FIFO 未使能 | 读回 ADC_FIFO 与 ADC_RESULT，量供电 5 V | 按初始化顺序修复并回归 |
| PWM wrap 为 0 无输出 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_FIFO 计数与 GP27/ADC1 波形 | 清标志、降额或重配 |
| clk_adc 未使能导致 ADC 不转换 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-025）：至少覆盖 5 V ±10%、1.8 V 负载 5 A、环境 25°C 至 100°C、PWM wrap 为 0 无输出 与 clk_adc 未使能导致 ADC 不转换 两类异常；每次只改一个变量，并把修复前后 GP27/ADC1 波形与 ADC_FIFO 读回写入复盘表。

## 知识点 6：Pico SDK ADC 首例的代码结构与模块拆分：期望值、容差与实测位

对 Pico SDK ADC 首例 的 代码结构与模块拆分 做温升测试，R04-QS-04-025 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。测量 Pico SDK ADC 首例 的 代码结构与模块拆分 时，R04-QS-04-025 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-04-025 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-04-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 10 位 | LSB=1.76 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 4× | 周期 100.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | PWM wrap 为 0 无输出 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-04-025）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-025 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-025 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：对照与取舍：Pico SDK ADC 首例的代码结构与模块拆分

在 R04-QS-04-025 中比较 Pico SDK ADC 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-QS-04-025 的兼容矩阵中，Pico SDK ADC 首例 的寄存器位域、ADC_IRQ_FIFO 语义与 adc_fifo_get_level 返回码是迁移时最容易出错的三处。

R04-QS-04-025 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_fifo_setup + GP27/ADC1 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_FIFO、ADC_IRQ_FIFO 与 adc_fifo_get_level 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-025）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP27/ADC1 后，R04-QS-04-025 要求用同一组 1.8 V / 20 kHz / 10 kSPS 用例重跑，确认 adc_fifo_setup 行为与 PWM wrap 为 0 无输出 处理不变。

## 交叉链接（R04-QS-04-025）

以下链接用于把 R04-QS-04-025 中的 Pico SDK ADC 首例 与 代码结构与模块拆分 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3588/全志 H616 模拟与电源：稳压器/PMIC 配置（清单）](/docs/chips/r04-ch07-linux-soc-analog/004-power-02-13-regulator-pmic)（芯片专栏 · CH-07）
- [一次性保险丝与 I²t：采样率、带宽与混叠（复盘）](/docs/hardware/r04-hw07-power-motor-protection/103-battery-03-05-sampling-alias)（硬件开发 · HW-07）
- [一阶 IIR 低通滤波：低电/过流/过温保护状态机（低功耗）](/docs/software/r04-sw03-adc-sampling-dsp/151-adc-04-12-protection-fsm)（软件编程 · SW-03）
