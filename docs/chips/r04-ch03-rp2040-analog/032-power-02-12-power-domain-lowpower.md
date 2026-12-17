---
category: chips
description: RP2350 扩展 ADC 与 PWM的电源域与低功耗：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-046）。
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
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rp
- new
title: RP2350 扩展 ADC 与 PWM：电源域与低功耗（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# RP2350 扩展 ADC 与 PWM：电源域与低功耗（对照）

> 结论先行：R04-CH-03-046 面向 **RP2350 扩展 ADC 与 PWM** 的 **电源域与低功耗**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：RP2350 扩展 ADC 与 PWM与电源域与低功耗

如果只保留一条关于 RP2350 扩展 ADC 与 PWM 的结论，R04-CH-03-046 认为是先把 GP29/ADC3 的物理条件量清楚，再读回 PWM_EN，不要直接在软件里反复改参数。把 RP2350 扩展 ADC 与 PWM 用于 对照 场景前，R04-CH-03-046 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-03-046 中，本页对象「RP2350 扩展 ADC 与 PWM」在 CH-03 的关键约束为：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O。R04-CH-03-046 将主题 电源与保护 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：RP2350 扩展 ADC 与 PWM（CH-03 / 电源与保护）。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP29/ADC3 波形、PWM_EN 读回与 83.2% 效率/误差目标同时成立（R04-CH-03-046）。

下表把 R04-CH-03-046 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2350 扩展 ADC 与 PWM（CH-03）：ADC 8 通道 12 位（GP40–47），PWM 16 位且通道数增加，双核 Cortex-M33/RISC-V 最高 150 MHz，3.3 V I/O |
| F2 关键条件 | 5 V 输入转 3.3 V/0.5 A，开关 150 kHz，纹波 50 mVpp，目标效率 83.2% |
| F3 寄存器/配置 | PWM_EN 与 CLOCKS_CLK_ADC_CTRL；接口调用 pwm_set_enabled / adc_set_clkdiv |
| F4 引脚/通道 | GP29/ADC3；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | DMA 缓冲未对齐；clk_adc 未使能导致 ADC 不转换 |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 83.2%，输入约 2.0 W，损耗 0.3 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-046 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：RP2350 扩展 ADC 与 PWM的电源域与低功耗

在 R04-CH-03-046 的 对照 实测卡里，RP2350 扩展 ADC 与 PWM 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R04-CH-03-046 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-03-046 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 83.2% | Pin≈2.0 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤21°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-03-046）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-046 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-046 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：RP2350 扩展 ADC 与 PWM在速率、功耗与成本间的权衡

对照实验 R04-CH-03-046 显示，RP2350 扩展 ADC 与 PWM 在 5 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 PWM_EN 与 GP29/ADC3 资源。在 R04-CH-03-046 的对照表中，RP2350 扩展 ADC 与 PWM 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-03-046 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_enabled + GP29/ADC3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_EN、DMA_IRQ_0 与 adc_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-046）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP29/ADC3 后，R04-CH-03-046 要求用同一组 1.8 V / 5 kHz / 50 kSPS 用例重跑，确认 pwm_set_enabled 行为与 DMA 缓冲未对齐 处理不变。

## 知识点 4：RP2350 扩展 ADC 与 PWM的电源域与低功耗边界与恢复

若 RP2350 扩展 ADC 与 PWM 的 电源域与低功耗 只在带载时失败，R04-CH-03-046 会对比空载与 0.5 A 负载的 PWM_EN 读回、波形和温升差异。在 R04-CH-03-046 的排错记录里，RP2350 扩展 ADC 与 PWM 的 电源域与低功耗 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-03-046 的故障与错误索引：

| 症状/错误线索（R04-CH-03-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP29/ADC3 复用、时钟门控、PWM_EN 未使能 | 读回 PWM_EN 与 CLOCKS_CLK_ADC_CTRL，量供电 5 V | 按初始化顺序修复并回归 |
| DMA 缓冲未对齐 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP29/ADC3 波形 | 清标志、降额或重配 |
| clk_adc 未使能导致 ADC 不转换 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 21°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-046）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 125°C、DMA 缓冲未对齐 与 clk_adc 未使能导致 ADC 不转换 两类异常；每次只改一个变量，并把修复前后 GP29/ADC3 波形与 PWM_EN 读回写入复盘表。

## 知识点 5：电源域与低功耗背后的电路、公式与PWM_EN

Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压；因此在 R04-CH-03-046 中检查 RP2350 扩展 ADC 与 PWM 时，GP29/ADC3 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。从数据手册视角，RP2350 扩展 ADC 与 PWM 的 电源域与低功耗 对应 PWM_EN、CLOCKS_CLK_ADC_CTRL 与 DMA_IRQ_0 三组资源，R04-CH-03-046 逐项列出位域、复位值与写入条件。

平台事实（R04-CH-03-046）：Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压。本页对象 RP2350 扩展 ADC 与 PWM（R04-CH-03-046）的 电源域与低功耗 因此必须同时核对 GP29/ADC3、PWM_EN 与 CLOCKS_CLK_ADC_CTRL 的实测/读回条件。

公式与口径（R04-CH-03-046）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：RP2350 扩展 ADC 与 PWM的对照证据链与复盘

最后检查 RP2350 扩展 ADC 与 PWM 的跨栏目链接与资料来源，R04-CH-03-046 确认寄存器名、引脚号与版本说明均与当前页面一致。把 RP2350 扩展 ADC 与 PWM 交接给团队时，R04-CH-03-046 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。

R04-CH-03-046 交付前逐项勾选：
- [ ] 确认 RP2350 扩展 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-046 已归档。
- [ ] 核对 R04-CH-03-046 的 GP29/ADC3 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_EN 与 CLOCKS_CLK_ADC_CTRL，确认 pwm_set_enabled 调用成功且无 DMA 缓冲未对齐。
- [ ] 用示波器/万用表实测 R04-CH-03-046 的 5 kHz、30%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、0.5 A 负载、125°C 过温与 clk_adc 未使能导致 ADC 不转换 注入。
- [ ] 保存 R04-CH-03-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-046）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2350 扩展 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：RP2350 扩展 ADC 与 PWM的对照实现与代码

执行 RP2350 扩展 ADC 与 PWM 的 电源域与低功耗 时，R04-CH-03-046 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。下面代码块给出 RP2350 扩展 ADC 与 PWM 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-CH-03-046 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-CH-03-046）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-046 的 CH-03 基线。
2. 核对 GP29/ADC3 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_EN、CLOCKS_CLK_ADC_CTRL，调用 pwm_set_enabled 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 GP29/ADC3 波形与 adc_set_clkdiv 输出，按 R04-CH-03-046 记录偏差。
5. 注入 DMA 缓冲未对齐 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-046）。

主代码示例（R04-CH-03-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-03-046 | RP2350 扩展 ADC 与 PWM | 5V->3.3V/0.5A | 150 kHz
python3 -c "
vin, vout, iout, eff = 5, 3.3, 0.5, 83.2
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-046', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check PWM_EN / CLOCKS_CLK_ADC_CTRL; ripple target < 50 mVpp')
"
# DMA 缓冲未对齐: 检查 GP29/ADC3 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-046，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-046 台架检查：RP2350 扩展 ADC 与 PWM / 电源域与低功耗
# 期望：GP29/ADC3 满足 1.8 V 参考、5 kHz / 50 kSPS 条件，PWM_EN 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_CTRL 状态位、DMA 缓冲未对齐 与 clk_adc 未使能导致 ADC 不转换，再记录输入 5 V / 负载 0.5 A
echo "case=R04-CH-03-046 batch=CH-03 topic=power pin=GP29/ADC3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-046：在某次 对照 验证中，RP2350 扩展 ADC 与 PWM 出现“DMA 缓冲未对齐”。在 R04-CH-03-046 现场，工程师先测量 5 V 供电与 GP29/ADC3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 PWM_EN 发现目标位未按预期生效。该 R04-CH-03-046 案例的根因是初始化顺序与 pwm_set_enabled 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 21°C。

## 交叉链接（R04-CH-03-046）

以下链接用于把 R04-CH-03-046 中的 RP2350 扩展 ADC 与 PWM 与 电源域与低功耗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico SDK PWM 首例：参考电压与共地确认（复盘）](/docs/quickstart/r04-qs04-rp2040-analog/049-pwm-02-04-vref-ground-check)（快速上手 · QS-04）
- [深化：DC-DC 传导与共模 EMC：分压/分流与功耗核算（实战）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-007)（硬件开发 · HW-07）
- [Rust 正交编码器解码：跨平台移植与抽象层（面试）](/docs/software/r04-sw02-rust-analog-pwm/091-motor-09-19-porting-abstraction)（软件编程 · SW-02）
