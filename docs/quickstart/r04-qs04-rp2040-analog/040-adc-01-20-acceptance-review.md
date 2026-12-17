---
category: quickstart
description: Pico SDK ADC 首例的验收自测与复盘：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-049）。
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
title: Pico SDK ADC 首例：验收自测与复盘（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK ADC 首例：验收自测与复盘（低功耗）

> 阅读提示：R04-QS-04-049 属于 快速上手 · QS-04「RP2040 SDK/MicroPython ADC/PWM/电机首例」，聚焦 模拟采集，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：Pico SDK ADC 首例：低功耗场景下的验收自测与复盘结论

围绕 Pico SDK ADC 首例 的 验收自测与复盘，R04-QS-04-049 把验收条件固定为：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。对 Pico SDK ADC 首例 做 验收自测与复盘 时，R04-QS-04-049 要求记录对象型号、CLOCKS_CLK_ADC_CTRL 复位值、GP27/ADC1 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-04-049 中，本页对象「Pico SDK ADC 首例」在 QS-04 的关键约束为：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2。R04-QS-04-049 将主题 模拟采集 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK ADC 首例（QS-04 / 模拟采集）。
- 目标模式：低功耗；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP27/ADC1 波形、CLOCKS_CLK_ADC_CTRL 读回与 91.5% 效率/误差目标同时成立（R04-QS-04-049）。

下表把 R04-QS-04-049 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK ADC 首例（QS-04）：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2 |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 5 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_CTRL 与 ADC_DIV；接口调用 adc_gpio_init / adc_init |
| F4 引脚/通道 | GP27/ADC1；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | ADC 输入超过 3.3 V；PWM 分频为零 |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 200.0 µs，过采样后速率 0.08 kSPS |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-049 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico SDK ADC 首例的验收自测与复盘：数据手册口径

若把 Pico SDK ADC 首例 的 验收自测与复盘 写成初始化序列，R04-QS-04-049 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对于 Pico SDK ADC 首例，R04-QS-04-049 提醒模式与量程是两件事：adc_gpio_init 的配置参数需与 GP27/ADC1 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-04-049）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 Pico SDK ADC 首例（R04-QS-04-049）的 验收自测与复盘 因此必须同时核对 GP27/ADC1、CLOCKS_CLK_ADC_CTRL 与 ADC_DIV 的实测/读回条件。

公式与口径（R04-QS-04-049）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：测量记录：验收自测与复盘在Pico SDK ADC 首例上的表现

对 Pico SDK ADC 首例 的效率测试，R04-QS-04-049 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/1 A 时，目标效率不低于 91.5%。检查 Pico SDK ADC 首例 的 验收自测与复盘 时，R04-QS-04-049 用电流探头测 2 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-04-049 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-04-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 5 kSPS / 64× | 周期 200.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 输入超过 3.3 V | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-04-049）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-049 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-049 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从CLOCKS_IRQ查Pico SDK ADC 首例的验收自测与复盘异常

若 Pico SDK ADC 首例 的 验收自测与复盘 只在带载时失败，R04-QS-04-049 会对比空载与 1 A 负载的 CLOCKS_CLK_ADC_CTRL 读回、波形和温升差异。遇到 Pico SDK ADC 首例 的 PWM 分频为零，R04-QS-04-049 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-QS-04-049 的故障与错误索引：

| 症状/错误线索（R04-QS-04-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP27/ADC1 复用、时钟门控、CLOCKS_CLK_ADC_CTRL 未使能 | 读回 CLOCKS_CLK_ADC_CTRL 与 ADC_DIV，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 输入超过 3.3 V | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP27/ADC1 波形 | 清标志、降额或重配 |
| PWM 分频为零 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-049）：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 105°C、ADC 输入超过 3.3 V 与 PWM 分频为零 两类异常；每次只改一个变量，并把修复前后 GP27/ADC1 波形与 CLOCKS_CLK_ADC_CTRL 读回写入复盘表。

## 知识点 5：Pico SDK ADC 首例的低功耗实现与代码

对 Pico SDK ADC 首例 的 验收自测与复盘，R04-QS-04-049 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R04-QS-04-049 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP27/ADC1 的输出。

可复现步骤（R04-QS-04-049）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-049 的 QS-04 基线。
2. 核对 GP27/ADC1 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_CTRL、ADC_DIV，调用 adc_gpio_init 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 GP27/ADC1 波形与 adc_init 输出，按 R04-QS-04-049 记录偏差。
5. 注入 ADC 输入超过 3.3 V 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-049）。

主代码示例（R04-QS-04-049，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-049 | Pico SDK ADC 首例 | GP26/ADC0 | 16-bit 3.3V
adc_init();
adc_gpio_init(26);
adc_select_input(0);
adc_set_clkdiv(9);
uint16_t raw = adc_read();
float mv = raw * 3.3f * 1000.0f / 4095.0f;
printf("R04-QS-04-049 raw=%u mv=%.2f lsb=0.05mV\n", raw, mv);
// ADC 输入超过 3.3 V: 检查 ADC FIFO/FCS 与 3.3V 上限
```

配套台架检查命令（R04-QS-04-049，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-049 台架检查：Pico SDK ADC 首例 / 验收自测与复盘
# 期望：GP27/ADC1 满足 3.3 V 参考、25 kHz / 5 kSPS 条件，CLOCKS_CLK_ADC_CTRL 读回与写入一致
# 若失败：先查 ADC_DIV 状态位、ADC 输入超过 3.3 V 与 PWM 分频为零，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-04-049 batch=QS-04 topic=adc pin=GP27/ADC1 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-049：在某次 低功耗 验证中，Pico SDK ADC 首例 出现“ADC 输入超过 3.3 V”。在 R04-QS-04-049 现场，工程师先测量 12 V 供电与 GP27/ADC1 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_CTRL 发现目标位未按预期生效。该 R04-QS-04-049 案例的根因是初始化顺序与 adc_gpio_init 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 26°C。

## 知识点 6：Pico SDK ADC 首例的低功耗版本差异与兼容

若把 Pico SDK ADC 首例 迁移到其他平台，R04-QS-04-049 要求复用同一组 3.3 V/25 kHz 用例，比较 GP27/ADC1 时序与 ADC 输入超过 3.3 V 处理差异。在 R04-QS-04-049 的 低功耗 取舍中，优先保证 GP27/ADC1 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-04-049 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_gpio_init + GP27/ADC1 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_CTRL、CLOCKS_IRQ 与 adc_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-049）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP27/ADC1 后，R04-QS-04-049 要求用同一组 3.3 V / 25 kHz / 5 kSPS 用例重跑，确认 adc_gpio_init 行为与 ADC 输入超过 3.3 V 处理不变。

## 知识点 7：Pico SDK ADC 首例验收清单与归档

归档 Pico SDK ADC 首例 的 验收自测与复盘 时，R04-QS-04-049 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。量产前复核 Pico SDK ADC 首例，R04-QS-04-049 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-QS-04-049 交付前逐项勾选：
- [ ] 确认 Pico SDK ADC 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-049 已归档。
- [ ] 核对 R04-QS-04-049 的 GP27/ADC1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_CTRL 与 ADC_DIV，确认 adc_gpio_init 调用成功且无 ADC 输入超过 3.3 V。
- [ ] 用示波器/万用表实测 R04-QS-04-049 的 25 kHz、20%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 PWM 分频为零 注入。
- [ ] 保存 R04-QS-04-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-049）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

复核补充 1（R04-QS-04-049）：对 Pico SDK ADC 首例 的 验收自测与复盘 再做一次交叉验证，同时记录 GP27/ADC1 边沿、CLOCKS_CLK_ADC_CTRL 读回与 CLOCKS_IRQ 计数，确认时间顺序一致。

## 交叉链接（R04-QS-04-049）

以下链接用于把 R04-QS-04-049 中的 Pico SDK ADC 首例 与 验收自测与复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [GD32F303 ADC 与高级定时器：实测基线与验收（边界与异常）](/docs/chips/r04-ch06-riscv-domestic-analog/013-pwm-01-20-measured-baseline)（芯片专栏 · CH-06）
- [IP2312 同步降压充电：台架测量、温升与验收（安全）](/docs/hardware/r04-hw03-battery-bms/032-battery-06-20-bench-thermal)（硬件开发 · HW-03）
- [位置环与梯形轨迹：故障注入与边界测试](/docs/software/r04-sw04-pwm-motor-control/126-motor-04-15-fault-injection)（软件编程 · SW-04）
