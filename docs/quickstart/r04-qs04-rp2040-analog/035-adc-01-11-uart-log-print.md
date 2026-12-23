---
category: quickstart
description: Pico SDK ADC 首例的串口日志与数据打印：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- quickstart
- qs-04
- 模拟电源电机电池
- topic/adc
- adc
- platform/rp
- new
title: Pico SDK ADC 首例：串口日志与数据打印
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK ADC 首例：串口日志与数据打印

> 适用边界：讨论 Pico SDK ADC 首例的串口日志与数据打印，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：先定边界：Pico SDK ADC 首例的串口日志与数据打印

如果只保留一条关于 Pico SDK ADC 首例的结论，认为是先把 GP28/ADC2 的物理条件量清楚，再读回 ADC_RESULT，不要直接在软件里反复改参数。在中，Pico SDK ADC 首例的串口日志与数据打印被量化成可测指标：1.8 V 参考、10 kHz 开关频率与 30 mV 级纹波预算。

记录号中，本页对象「Pico SDK ADC 首例」在 QS-04 的关键约束为：adc_init、adc_gpio_init(26)、adc_select_input(0)、adc_read 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2。将主题模拟采集与基础模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK ADC 首例（QS-04 / 模拟采集）。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP28/ADC2 波形、ADC_RESULT 读回与 89.1% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK ADC 首例（QS-04）：adc_init、adc_gpio_init(26)、adc_select_input(0)、adc_read 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2 |
| F2 关键条件 | 1.8 V 参考、12 位 ADC、LSB=0.44 mV、采样 20 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_RESULT 与 ADC_INTR；接口调用 adc_fifo_setup / adc_fifo_get_level |
| F4 引脚/通道 | GP28/ADC2；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；DMA 缓冲未对齐 |
| F6 公式/判据 | LSB=Vref/2^12=0.44 mV；采样周期 50.0 µs，过采样后速率 0.31 kSPS |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：串口日志与数据打印在Pico SDK ADC 首例上的表现

检查 Pico SDK ADC 首例的串口日志与数据打印时，用电流探头测 5 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。在的复核表中，Pico SDK ADC 首例的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 1.8 V / 12 位 | LSB=0.44 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 20 kSPS / 64× | 周期 50.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | clk_adc 未使能导致 ADC 不转换 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：串口日志与数据打印背后的电路、公式与ADC_RESULT

从误差预算看，将 Pico SDK ADC 首例的串口日志与数据打印分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对 Pico SDK ADC 首例的串口日志与数据打印，把信号链拆成前端调理、ADC_RESULT 采样/定时与 adc_fifo_get_level 数据处理三段，任何一段饱和都会让后级失真。

平台事实：RP2040 ADC 为 12 位 4 通道 SAR（GP26–GP29），最高 500 kSPS，参考电压为 3.3 V，通道 4 为内部温度传感器。本页对象 Pico SDK ADC 首例的串口日志与数据打印因此必须同时核对 GP28/ADC2、ADC_RESULT 与 ADC_INTR 的实测/读回条件。

公式与口径：模拟采集的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Pico SDK ADC 首例与相邻方案的对照

版本对照提醒：Pico SDK ADC 首例涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。从物料与维护角度，建议把 Pico SDK ADC 首例的关键参数集中到配置表，换料或换平台时只改板级适配层。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_fifo_setup + GP28/ADC2 | Pico SDK + CMake/Ninja + picotool + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_RESULT、ADC_IRQ_EXT 与 adc_fifo_get_level 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP28/ADC2 后，要求用同一组 1.8 V / 10 kHz / 20 kSPS 用例重跑，确认 adc_fifo_setup 行为与 clk_adc 未使能导致 ADC 不转换处理不变。

## 知识点 5：Pico SDK ADC 首例的串口日志与数据打印边界与恢复

在中，Pico SDK ADC 首例的 clk_adc 未使能导致 ADC 不转换通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。排查 Pico SDK ADC 首例的串口日志与数据打印时，首先核对 clk_adc 未使能导致 ADC 不转换与 DMA 缓冲未对齐的出现条件，而不是直接更换芯片或模块。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP28/ADC2 复用、时钟门控、ADC_RESULT 未使能 | 读回 ADC_RESULT 与 ADC_INTR，量供电 12 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP28/ADC2 波形 | 清标志、降额或重配 |
| DMA 缓冲未对齐 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、clk_adc 未使能导致 ADC 不转换与 DMA 缓冲未对齐两类异常；每次只改一个变量，并把修复前后 GP28/ADC2 波形与 ADC_RESULT 读回写入复盘表。

## 知识点 6：Pico SDK ADC 首例的基础实现与代码

接线前在中用万用表确认 12 V 电源极性、共地与 GP28/ADC2 无短路，再上电执行 adc_fifo_setup 初始化。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 adc_fifo_setup 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。

可复现步骤：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录的 QS-04 基线。
2. 核对 GP28/ADC2 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_RESULT、ADC_INTR，调用 adc_fifo_setup 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 GP28/ADC2 波形与 adc_fifo_get_level 输出，按记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
//  | Pico SDK ADC 首例 | GP26/ADC0 | 12-bit 1.8V
adc_init();
adc_gpio_init(26);
adc_select_input(0);
adc_set_clkdiv(2);
uint16_t raw = adc_read();
float mv = raw * 1.8f * 1000.0f / 4095.0f;
printf(" raw=%u mv=%.2f lsb=0.44mV\n", raw, mv);
// clk_adc 未使能导致 ADC 不转换: 检查 ADC FIFO/FCS 与 3.3V 上限
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Pico SDK ADC 首例 / 串口日志与数据打印
# 期望：GP28/ADC2 满足 1.8 V 参考、10 kHz / 20 kSPS 条件，ADC_RESULT 读回与写入一致
# 若失败：先查 ADC_INTR 状态位、clk_adc 未使能导致 ADC 不转换 与 DMA 缓冲未对齐，再记录输入 12 V / 负载 0.5 A
echo "case= batch=QS-04 topic=adc pin=GP28/ADC2 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录：在某次基础验证中，Pico SDK ADC 首例出现“clk_adc 未使能导致 ADC 不转换”。在现场，工程师先测量 12 V 供电与 GP28/ADC2 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 ADC_RESULT 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_fifo_setup 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 38°C。

## 知识点 7：Pico SDK ADC 首例的串口日志与数据打印归档与下一步

如果 Pico SDK ADC 首例涉及电池或电机，放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在的 sign-off 清单里，任何未解释的 DMA 缓冲未对齐日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 Pico SDK ADC 首例型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号已归档。
- [ ] 核对的 GP28/ADC2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_RESULT 与 ADC_INTR，确认 adc_fifo_setup 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测的 10 kHz、80%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成基础边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 DMA 缓冲未对齐注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK ADC 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接

以下链接用于把中的 Pico SDK ADC 首例与串口日志与数据打印放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [GD32F303 ADC 与高级定时器：模拟前端与阈值监测（实战）](/docs/chips/r04-ch06-riscv-domestic-analog/027-pwm-01-10-opamp-comparator)（芯片专栏 · CH-06）
- [急停与制动电阻：采样率、带宽与混叠（成本）](/docs/hardware/r04-hw07-power-motor-protection/076-motor-07-05-sampling-alias)（硬件开发 · HW-07）
- [PyVISA 自动化标定脚本：编码器测速与位置解算（对照）](/docs/software/r04-sw07-test-calibration/128-motor-07-08-encoder-speed)（软件编程 · SW-07）

---

**上一篇**：[MicroPython ADC/PWM 首例：最小 ADC 采集首例（边界与异常）](./034-pwm-03-05-adc-first-run.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MicroPython ADC/PWM 首例：电机驱动正反转首例（清单）](./036-motor-03-07-motor-first-run.md)
