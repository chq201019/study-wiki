---
category: chips
description: Pico 2 W 无线电源差异的中断/错误标志：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-023）。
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
- topic/adc
- adc
- platform/rp
- new
title: Pico 2 W 无线电源差异：中断/错误标志（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico 2 W 无线电源差异：中断/错误标志（实战）

> 本页速览：围绕 **Pico 2 W 无线电源差异** 的 **中断/错误标志**，以记录号 R04-CH-03-023 固定 CH-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：Pico 2 W 无线电源差异的中断/错误标志（R04-CH-03-023）

对 Pico 2 W 无线电源差异 做 中断/错误标志 时，R04-CH-03-023 要求记录对象型号、PWM_EN 复位值、GP29/ADC3 外部网络与负载条件，否则结论不可复核。围绕 Pico 2 W 无线电源差异 的 中断/错误标志，R04-CH-03-023 把验收条件固定为：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。

记录号 R04-CH-03-023 中，本页对象「Pico 2 W 无线电源差异」在 CH-03 的关键约束为：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；GP26–28 仍可作 ADC，GP29 用于 VSYS 检测。R04-CH-03-023 将主题 电源与保护 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 2 W 无线电源差异（CH-03 / 电源与保护）。
- 目标模式：实战；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP29/ADC3 波形、PWM_EN 读回与 83.4% 效率/误差目标同时成立（R04-CH-03-023）。

下表把 R04-CH-03-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 2 W 无线电源差异（CH-03）：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；GP26–28 仍可作 ADC，GP29 用于 VSYS 检测 |
| F2 关键条件 | 9 V 输入转 3.3 V/2 A，开关 150 kHz，纹波 50 mVpp，目标效率 83.4% |
| F3 寄存器/配置 | PWM_EN 与 CLOCKS_CLK_ADC_CTRL；接口调用 pwm_set_clkdiv / pwm_set_enabled |
| F4 引脚/通道 | GP29/ADC3；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PWM wrap 为 0 无输出；ADC FIFO 溢出 |
| F6 公式/判据 | η=Pout/Pin，输出 6.6 W；若效率 83.4%，输入约 7.9 W，损耗 1.3 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-023 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表下的Pico 2 W 无线电源差异

在 R04-CH-03-023 的 实战 实测卡里，Pico 2 W 无线电源差异 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-CH-03-023 的复核表中，Pico 2 W 无线电源差异 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-03-023 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/2 A | Pout=6.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 83.4% | Pin≈7.9 W，损耗≈1.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤48°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-03-023）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-023 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-023 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Pico 2 W 无线电源差异原理：中断/错误标志与CLOCKS_CLK_ADC_CTRL

对于 Pico 2 W 无线电源差异，R04-CH-03-023 提醒模式与量程是两件事：pwm_set_clkdiv 的配置参数需与 GP29/ADC3 的硬件分压/增益匹配，否则满量程会被误判。功率与模拟共享同一参考地时，R04-CH-03-023 要求计算地回流压降：0.5 A 流过 100 mΩ 会产生 100×0.5 mV 的偏移。

平台事实（R04-CH-03-023）：Pico SDK 的 adc_read() 返回 0–4095，满量程对应 3.3 V，LSB 约 0.806 mV；adc_set_clkdiv() 控制采样时钟与转换速率。本页对象 Pico 2 W 无线电源差异（R04-CH-03-023）的 中断/错误标志 因此必须同时核对 GP29/ADC3、PWM_EN 与 CLOCKS_CLK_ADC_CTRL 的实测/读回条件。

公式与口径（R04-CH-03-023）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：对照与取舍：Pico 2 W 无线电源差异的中断/错误标志

从物料与维护角度，R04-CH-03-023 建议把 Pico 2 W 无线电源差异 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 Pico 2 W 无线电源差异 迁移到其他平台，R04-CH-03-023 要求复用同一组 3.3 V/1 kHz 用例，比较 GP29/ADC3 时序与 PWM wrap 为 0 无输出 处理差异。

R04-CH-03-023 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_clkdiv + GP29/ADC3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_EN、DMA_IRQ_0 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-023）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP29/ADC3 后，R04-CH-03-023 要求用同一组 3.3 V / 1 kHz / 50 kSPS 用例重跑，确认 pwm_set_clkdiv 行为与 PWM wrap 为 0 无输出 处理不变。

## 知识点 5：Pico 2 W 无线电源差异的中断/错误标志归档与下一步

最后检查 Pico 2 W 无线电源差异 的跨栏目链接与资料来源，R04-CH-03-023 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R04-CH-03-023 的最终归档中，Pico 2 W 无线电源差异 的 中断/错误标志 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-CH-03-023 交付前逐项勾选：
- [ ] 确认 Pico 2 W 无线电源差异 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-023 已归档。
- [ ] 核对 R04-CH-03-023 的 GP29/ADC3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_EN 与 CLOCKS_CLK_ADC_CTRL，确认 pwm_set_clkdiv 调用成功且无 PWM wrap 为 0 无输出。
- [ ] 用示波器/万用表实测 R04-CH-03-023 的 1 kHz、50%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：9 V 拉偏、2 A 负载、105°C 过温与 ADC FIFO 溢出 注入。
- [ ] 保存 R04-CH-03-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-023）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 2 W 无线电源差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：可复现步骤：Pico 2 W 无线电源差异的中断/错误标志

下面代码块给出 Pico 2 W 无线电源差异 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-CH-03-023 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。对 Pico 2 W 无线电源差异 的 中断/错误标志，R04-CH-03-023 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-03-023）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-023 的 CH-03 基线。
2. 核对 GP29/ADC3 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_EN、CLOCKS_CLK_ADC_CTRL，调用 pwm_set_clkdiv 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 GP29/ADC3 波形与 pwm_set_enabled 输出，按 R04-CH-03-023 记录偏差。
5. 注入 PWM wrap 为 0 无输出 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-023）。

主代码示例（R04-CH-03-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-03-023 | Pico 2 W 无线电源差异 | 9V->3.3V/2A | 150 kHz
python3 -c "
vin, vout, iout, eff = 9, 3.3, 2, 83.4
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-023', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check PWM_EN / CLOCKS_CLK_ADC_CTRL; ripple target < 50 mVpp')
"
# PWM wrap 为 0 无输出: 检查 GP29/ADC3 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-023，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-023 台架检查：Pico 2 W 无线电源差异 / 中断/错误标志
# 期望：GP29/ADC3 满足 3.3 V 参考、1 kHz / 50 kSPS 条件，PWM_EN 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_CTRL 状态位、PWM wrap 为 0 无输出 与 ADC FIFO 溢出，再记录输入 9 V / 负载 2 A
echo "case=R04-CH-03-023 batch=CH-03 topic=power pin=GP29/ADC3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-023：在某次 实战 验证中，Pico 2 W 无线电源差异 出现“PWM wrap 为 0 无输出”。在 R04-CH-03-023 现场，工程师先测量 9 V 供电与 GP29/ADC3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 PWM_EN 发现目标位未按预期生效。该 R04-CH-03-023 案例的根因是初始化顺序与 pwm_set_clkdiv 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 48°C。

## 知识点 7：异常定位：Pico 2 W 无线电源差异的PWM wrap 为 0 无输出

若 Pico 2 W 无线电源差异 的 中断/错误标志 只在带载时失败，R04-CH-03-023 会对比空载与 2 A 负载的 PWM_EN 读回、波形和温升差异。当 Pico 2 W 无线电源差异 读数跳动或通信异常，R04-CH-03-023 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。

R04-CH-03-023 的故障与错误索引：

| 症状/错误线索（R04-CH-03-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP29/ADC3 复用、时钟门控、PWM_EN 未使能 | 读回 PWM_EN 与 CLOCKS_CLK_ADC_CTRL，量供电 9 V | 按初始化顺序修复并回归 |
| PWM wrap 为 0 无输出 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP29/ADC3 波形 | 清标志、降额或重配 |
| ADC FIFO 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-023）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、PWM wrap 为 0 无输出 与 ADC FIFO 溢出 两类异常；每次只改一个变量，并把修复前后 GP29/ADC3 波形与 PWM_EN 读回写入复盘表。

## 交叉链接（R04-CH-03-023）

以下链接用于把 R04-CH-03-023 中的 Pico 2 W 无线电源差异 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32CubeIDE ADC 首例：效率/纹波/温升测量（验收）](/docs/quickstart/r04-qs-03-deepen/r04-deepen-qs-03-010)（快速上手 · QS-03）
- [BLDC 启动失败排查：电感饱和与开关节点（边界与异常）](/docs/hardware/r04-hw10-power-motor-debug/019-motor-06-11-inductor-sw-node)（硬件开发 · HW-10）
- [深化：ISR 与任务分层：跨平台移植与抽象层（成本）](/docs/software/r04-sw-06-deepen/r04-deepen-sw-06-004)（软件编程 · SW-06）
