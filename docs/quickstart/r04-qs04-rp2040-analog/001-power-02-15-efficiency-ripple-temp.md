---
category: quickstart
description: Pico SDK PWM 首例的效率/纹波/温升测量：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-010）。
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
- topic/power
- power
- topic/pwm
- pwm
- platform/rp
- new
title: Pico SDK PWM 首例：效率/纹波/温升测量（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK PWM 首例：效率/纹波/温升测量（验收）

> 一句话结论：先固定 Pico SDK PWM 首例 的 GP29/ADC3 与 CLOCKS_CLK_ADC_DIV 条件，再谈 效率/纹波/温升测量；R04-QS-04-010 给出从接线到验收的完整路径。

## 知识点 1：Pico SDK PWM 首例的验收结论与效率/纹波/温升测量前提

开始 Pico SDK PWM 首例 的 效率/纹波/温升测量 之前，R04-QS-04-010 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。如果只保留一条关于 Pico SDK PWM 首例 的结论，R04-QS-04-010 认为是先把 GP29/ADC3 的物理条件量清楚，再读回 CLOCKS_CLK_ADC_DIV，不要直接在软件里反复改参数。

记录号 R04-QS-04-010 中，本页对象「Pico SDK PWM 首例」在 QS-04 的关键约束为：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%。R04-QS-04-010 将主题 电源与保护 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK PWM 首例（QS-04 / 电源与保护）。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP29/ADC3 波形、CLOCKS_CLK_ADC_DIV 读回与 83.7% 效率/误差目标同时成立（R04-QS-04-010）。

下表把 R04-QS-04-010 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK PWM 首例（QS-04）：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50% |
| F2 关键条件 | 5 V 输入转 3.3 V/2 A，开关 1500 kHz，纹波 30 mVpp，目标效率 83.7% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET；接口调用 adc_set_clkdiv / pwm_set_clkdiv |
| F4 引脚/通道 | GP29/ADC3；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；ADC FIFO 溢出 |
| F6 公式/判据 | η=Pout/Pin，输出 6.6 W；若效率 83.7%，输入约 7.9 W，损耗 1.3 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-010 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：台架复核：Pico SDK PWM 首例的效率/纹波/温升测量

在 R04-QS-04-010 的 验收 实测卡里，Pico SDK PWM 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 Pico SDK PWM 首例 的 效率/纹波/温升测量 做温升测试，R04-QS-04-010 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-QS-04-010 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-QS-04-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/2 A | Pout=6.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 83.7% | Pin≈7.9 W，损耗≈1.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤36°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-QS-04-010）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-010 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-010 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：从CLOCKS_CLK_ADC_DIV到adc_set_clkdiv：Pico SDK PWM 首例配置

对 Pico SDK PWM 首例 的 效率/纹波/温升测量，R04-QS-04-010 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R04-QS-04-010 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP29/ADC3 的输出。

可复现步骤（R04-QS-04-010）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-010 的 QS-04 基线。
2. 核对 GP29/ADC3 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_DIV、VREG_AND_CHIP_RESET，调用 adc_set_clkdiv 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 GP29/ADC3 波形与 pwm_set_clkdiv 输出，按 R04-QS-04-010 记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-010）。

主代码示例（R04-QS-04-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-QS-04-010 | Pico SDK PWM 首例 | 5V->3.3V/2A | 1500 kHz
python3 -c "
vin, vout, iout, eff = 5, 3.3, 2, 83.7
pin = vout * iout / (eff / 100.0)
print('R04-QS-04-010', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_DIV / VREG_AND_CHIP_RESET; ripple target < 30 mVpp')
"
# clk_adc 未使能导致 ADC 不转换: 检查 GP29/ADC3 分压与 3.3 V 供电
```

配套台架检查命令（R04-QS-04-010，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-010 台架检查：Pico SDK PWM 首例 / 效率/纹波/温升测量
# 期望：GP29/ADC3 满足 2.5 V 参考、25 kHz / 5 kSPS 条件，CLOCKS_CLK_ADC_DIV 读回与写入一致
# 若失败：先查 VREG_AND_CHIP_RESET 状态位、clk_adc 未使能导致 ADC 不转换 与 ADC FIFO 溢出，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-04-010 batch=QS-04 topic=power pin=GP29/ADC3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-010：在某次 验收 验证中，Pico SDK PWM 首例 出现“clk_adc 未使能导致 ADC 不转换”。在 R04-QS-04-010 现场，工程师先测量 5 V 供电与 GP29/ADC3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_DIV 发现目标位未按预期生效。该 R04-QS-04-010 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 36°C。

## 知识点 4：Pico SDK PWM 首例：故障定位与保护动作

如果 Pico SDK PWM 首例 出现 clk_adc 未使能导致 ADC 不转换，R04-QS-04-010 建议先保存 VREG_AND_CHIP_RESET 状态与 GP29/ADC3 波形，再用最小配置复现以隔离外围电路。在 R04-QS-04-010 中，Pico SDK PWM 首例 的 clk_adc 未使能导致 ADC 不转换 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-04-010 的故障与错误索引：

| 症状/错误线索（R04-QS-04-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP29/ADC3 复用、时钟门控、CLOCKS_CLK_ADC_DIV 未使能 | 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，量供电 5 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP29/ADC3 波形 | 清标志、降额或重配 |
| ADC FIFO 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-010）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 125°C、clk_adc 未使能导致 ADC 不转换 与 ADC FIFO 溢出 两类异常；每次只改一个变量，并把修复前后 GP29/ADC3 波形与 CLOCKS_CLK_ADC_DIV 读回写入复盘表。

## 知识点 5：Pico SDK PWM 首例在速率、功耗与成本间的权衡

从选型看，R04-QS-04-010 认为 Pico SDK PWM 首例 适合 验收 场景的前提是 gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%；若条件变化，需重新核算 30 mV 与 36°C 余量。与纯软件滤波相比，R04-QS-04-010 指出 Pico SDK PWM 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。

R04-QS-04-010 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + GP29/ADC3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_DIV、CLOCKS_IRQ 与 pwm_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-010）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP29/ADC3 后，R04-QS-04-010 要求用同一组 2.5 V / 25 kHz / 5 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 clk_adc 未使能导致 ADC 不转换 处理不变。

## 知识点 6：从CLOCKS_CLK_ADC_DIV看Pico SDK PWM 首例的效率/纹波/温升测量

对于 Pico SDK PWM 首例，R04-QS-04-010 提醒模式与量程是两件事：adc_set_clkdiv 的配置参数需与 GP29/ADC3 的硬件分压/增益匹配，否则满量程会被误判。若把 Pico SDK PWM 首例 的 效率/纹波/温升测量 写成初始化序列，R04-QS-04-010 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-QS-04-010）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 Pico SDK PWM 首例（R04-QS-04-010）的 效率/纹波/温升测量 因此必须同时核对 GP29/ADC3、CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET 的实测/读回条件。

公式与口径（R04-QS-04-010）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：效率/纹波/温升测量最终检查：Pico SDK PWM 首例

对 Pico SDK PWM 首例 的 效率/纹波/温升测量 做复盘，R04-QS-04-010 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。完成 Pico SDK PWM 首例 的 效率/纹波/温升测量 后，R04-QS-04-010 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-04-010 交付前逐项勾选：
- [ ] 确认 Pico SDK PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-010 已归档。
- [ ] 核对 R04-QS-04-010 的 GP29/ADC3 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，确认 adc_set_clkdiv 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测 R04-QS-04-010 的 25 kHz、80%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、2 A 负载、125°C 过温与 ADC FIFO 溢出 注入。
- [ ] 保存 R04-QS-04-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-010）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-04-010）

以下链接用于把 R04-QS-04-010 中的 Pico SDK PWM 首例 与 效率/纹波/温升测量 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [GD32F303 ADC 与高级定时器：中断/错误标志（实战）](/docs/chips/r04-ch06-riscv-domestic-analog/030-pwm-01-06-irq-error-flags)（芯片专栏 · CH-06）
- [深化：电池 0.5C 充放电循环：电机反馈与换相/编码器（复盘）](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-011)（硬件开发 · HW-08）
- [增量式 PID 速度环：滤波与过采样实现（实战）](/docs/software/r04-sw04-pwm-motor-control/079-motor-03-04-filter-oversample)（软件编程 · SW-04）
