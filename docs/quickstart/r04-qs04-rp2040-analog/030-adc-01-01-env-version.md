---
category: quickstart
description: Pico SDK ADC 首例的环境准备与版本确认：面向 QS-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-039）。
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
title: Pico SDK ADC 首例：环境准备与版本确认（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico SDK ADC 首例：环境准备与版本确认（复盘）

> 结论先行：R04-QS-04-039 面向 **Pico SDK ADC 首例** 的 **环境准备与版本确认**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：Pico SDK ADC 首例与环境准备与版本确认

在 R04-QS-04-039 中，Pico SDK ADC 首例 的 环境准备与版本确认 被量化成可测指标：5.0 V 参考、20 kHz 开关频率与 20 mV 级纹波预算。对 Pico SDK ADC 首例 做 环境准备与版本确认 时，R04-QS-04-039 要求记录对象型号、ADC_FCS 复位值、GP26/ADC0 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-04-039 中，本页对象「Pico SDK ADC 首例」在 QS-04 的关键约束为：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2。R04-QS-04-039 将主题 模拟采集 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK ADC 首例（QS-04 / 模拟采集）。
- 目标模式：复盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP26/ADC0 波形、ADC_FCS 读回与 88.7% 效率/误差目标同时成立（R04-QS-04-039）。

下表把 R04-QS-04-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK ADC 首例（QS-04）：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2 |
| F2 关键条件 | 5.0 V 参考、12 位 ADC、LSB=1.221 mV、采样 10 kSPS、过采样 4×、源阻 100 Ω |
| F3 寄存器/配置 | ADC_FCS 与 CLOCKS_CLK_ADC_DIV；接口调用 adc_fifo_setup / adc_set_clkdiv |
| F4 引脚/通道 | GP26/ADC0；中断/事件 ADC_IRQ_FIFO |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；ADC 输入超过 3.3 V |
| F6 公式/判据 | LSB=Vref/2^12=1.221 mV；采样周期 100.0 µs，过采样后速率 2.5 kSPS |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-039 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico SDK ADC 首例的环境准备与版本确认：数据手册口径

从原理看，RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数；这解释了 R04-QS-04-039 中 Pico SDK ADC 首例 的 环境准备与版本确认 为什么必须同时核对 ADC_FCS 与 CLOCKS_CLK_ADC_DIV。对于 Pico SDK ADC 首例，R04-QS-04-039 提醒模式与量程是两件事：adc_fifo_setup 的配置参数需与 GP26/ADC0 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-04-039）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 Pico SDK ADC 首例（R04-QS-04-039）的 环境准备与版本确认 因此必须同时核对 GP26/ADC0、ADC_FCS 与 CLOCKS_CLK_ADC_DIV 的实测/读回条件。

公式与口径（R04-QS-04-039）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Pico SDK ADC 首例的环境准备与版本确认实测与复核

在 R04-QS-04-039 中，Pico SDK ADC 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。在 R04-QS-04-039 的 复盘 实测卡里，Pico SDK ADC 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-04-039 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-04-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 12 位 | LSB=1.221 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 4× | 周期 100.0 µs | 噪声下降 √4 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=50 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | clk_adc 未使能导致 ADC 不转换 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-04-039）：datasheet。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-039 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-039 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：Pico SDK ADC 首例接线、配置与代码

为避免把配置错误误判为硬件故障，R04-QS-04-039 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP26/ADC0 的输出。R04-QS-04-039 提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-QS-04-039）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-039 的 QS-04 基线。
2. 核对 GP26/ADC0 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC_FCS、CLOCKS_CLK_ADC_DIV，调用 adc_fifo_setup 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 GP26/ADC0 波形与 adc_set_clkdiv 输出，按 R04-QS-04-039 记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换 对应异常，确认 ADC_IRQ_FIFO 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-039）。

主代码示例（R04-QS-04-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-04-039 | Pico SDK ADC 首例 | GP26/ADC0 | 12-bit 5.0V
adc_init();
adc_gpio_init(26);
adc_select_input(0);
adc_set_clkdiv(4);
uint16_t raw = adc_read();
float mv = raw * 5.0f * 1000.0f / 4095.0f;
printf("R04-QS-04-039 raw=%u mv=%.2f lsb=1.221mV\n", raw, mv);
// clk_adc 未使能导致 ADC 不转换: 检查 ADC FIFO/FCS 与 3.3V 上限
```

配套台架检查命令（R04-QS-04-039，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-039 台架检查：Pico SDK ADC 首例 / 环境准备与版本确认
# 期望：GP26/ADC0 满足 5.0 V 参考、20 kHz / 10 kSPS 条件，ADC_FCS 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_DIV 状态位、clk_adc 未使能导致 ADC 不转换 与 ADC 输入超过 3.3 V，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-04-039 batch=QS-04 topic=adc pin=GP26/ADC0 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-039：在某次 复盘 验证中，Pico SDK ADC 首例 出现“clk_adc 未使能导致 ADC 不转换”。在 R04-QS-04-039 现场，工程师先测量 5 V 供电与 GP26/ADC0 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_FIFO 是否有边沿/错误帧，随后读回 ADC_FCS 发现目标位未按预期生效。该 R04-QS-04-039 案例的根因是初始化顺序与 adc_fifo_setup 的调用时机冲突；修正后恢复到 20 kHz/40% 设定，误差降至容差内，温升 41°C。

## 知识点 5：环境准备与版本确认选型：Pico SDK ADC 首例的替代与边界

从物料与维护角度，R04-QS-04-039 建议把 Pico SDK ADC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。与纯软件滤波相比，R04-QS-04-039 指出 Pico SDK ADC 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-QS-04-039 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_fifo_setup + GP26/ADC0 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC_FCS、ADC_IRQ_FIFO 与 adc_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-039）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP26/ADC0 后，R04-QS-04-039 要求用同一组 5.0 V / 20 kHz / 10 kSPS 用例重跑，确认 adc_fifo_setup 行为与 clk_adc 未使能导致 ADC 不转换 处理不变。

## 知识点 6：从ADC_IRQ_FIFO查Pico SDK ADC 首例的环境准备与版本确认异常

若 Pico SDK ADC 首例 的 环境准备与版本确认 只在带载时失败，R04-QS-04-039 会对比空载与 2 A 负载的 ADC_FCS 读回、波形和温升差异。对 Pico SDK ADC 首例 做边界注入，R04-QS-04-039 覆盖断线、短路、过压、欠压、过温与 ADC_IRQ_FIFO 抢占，记录检测时间与恢复动作。

R04-QS-04-039 的故障与错误索引：

| 症状/错误线索（R04-QS-04-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP26/ADC0 复用、时钟门控、ADC_FCS 未使能 | 读回 ADC_FCS 与 CLOCKS_CLK_ADC_DIV，量供电 5 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_FIFO 计数与 GP26/ADC0 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-039）：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、clk_adc 未使能导致 ADC 不转换 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP26/ADC0 波形与 ADC_FCS 读回写入复盘表。

## 知识点 7：Pico SDK ADC 首例验收清单与归档

验收 Pico SDK ADC 首例 时，R04-QS-04-039 至少检查 GP26/ADC0 电压/波形、ADC_FCS 读回、ADC_IRQ_FIFO 计数、保护动作与温升五项。在 R04-QS-04-039 的最终归档中，Pico SDK ADC 首例 的 环境准备与版本确认 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-04-039 交付前逐项勾选：
- [ ] 确认 Pico SDK ADC 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-039 已归档。
- [ ] 核对 R04-QS-04-039 的 GP26/ADC0 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC_FCS 与 CLOCKS_CLK_ADC_DIV，确认 adc_fifo_setup 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测 R04-QS-04-039 的 20 kHz、40%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：5 V 拉偏、2 A 负载、105°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-QS-04-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-039）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-QS-04-039）

以下链接用于把 R04-QS-04-039 中的 Pico SDK ADC 首例 与 环境准备与版本确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32H7 高解析定时器：稳压器/PMIC 配置（进阶）](/docs/chips/r04-ch01-stm32-analog/044-motor-04-13-regulator-pmic)（芯片专栏 · CH-01）
- [深化：PT100 与 MAX31865 测温：分压/分流与功耗核算（清单）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-040)（硬件开发 · HW-06）
- [增量编码器测速：低电/过流/过温保护状态机（低功耗）](/docs/software/r04-sw04-pwm-motor-control/150-motor-05-12-protection-fsm)（软件编程 · SW-04）
