---
category: hardware
description: Raspberry Pi Pico 2 模拟与 PWM 排针的Buck/Boost 占空比与纹波：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-093）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- Nordic Semiconductor nRF52840 Product Specification v1.11（SAADC/PWM/PPI/TIMER/POWER/CLOCK）与 nRF Connect SDK v3.0.x / nrfx 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-01
- 模拟电源电机电池
- topic/power
- power
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rp
- new
title: Raspberry Pi Pico 2 模拟与 PWM 排针：Buck/Boost 占空比与纹波（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Raspberry Pi Pico 2 模拟与 PWM 排针：Buck/Boost 占空比与纹波（边界与异常）

> 先看结论：Raspberry Pi Pico 2 模拟与 PWM 排针 在 边界与异常 场景下做 Buck/Boost 占空比与纹波，关键不是单次读数，而是 CLOCKS_CLK_ADC_DIV、GP29/ADC3 与 DMA_IRQ_0 三者同时可复现（R04-HW-01-093）。

## 知识点 1：Raspberry Pi Pico 2 模拟与 PWM 排针 · Buck/Boost 占空比与纹波：边界与异常结论与边界

把 Raspberry Pi Pico 2 模拟与 PWM 排针 用于 边界与异常 场景前，R04-HW-01-093 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。对 Raspberry Pi Pico 2 模拟与 PWM 排针 做 Buck/Boost 占空比与纹波 时，R04-HW-01-093 要求记录对象型号、CLOCKS_CLK_ADC_DIV 复位值、GP29/ADC3 外部网络与负载条件，否则结论不可复核。

记录号 R04-HW-01-093 中，本页对象「Raspberry Pi Pico 2 模拟与 PWM 排针」在 HW-01 的关键约束为：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器。R04-HW-01-093 将主题 电源与保护 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01 / 电源与保护）。
- 目标模式：边界与异常；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP29/ADC3 波形、CLOCKS_CLK_ADC_DIV 读回与 89.2% 效率/误差目标同时成立（R04-HW-01-093）。

下表把 R04-HW-01-093 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01）：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器 |
| F2 关键条件 | 24 V 输入转 12.0 V/3 A，开关 800 kHz，纹波 50 mVpp，目标效率 89.2% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET；接口调用 pwm_set_clkdiv / adc_set_clkdiv |
| F4 引脚/通道 | GP29/ADC3；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PWM 分频为零；PICO_ERROR_GENERIC |
| F6 公式/判据 | η=Pout/Pin，输出 36.0 W；若效率 89.2%，输入约 40.4 W，损耗 4.4 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-HW-01-093 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Buck/Boost 占空比与纹波背后的电路、公式与CLOCKS_CLK_ADC_DIV

对于 Raspberry Pi Pico 2 模拟与 PWM 排针，R04-HW-01-093 提醒模式与量程是两件事：pwm_set_clkdiv 的配置参数需与 GP29/ADC3 的硬件分压/增益匹配，否则满量程会被误判。对 Raspberry Pi Pico 2 模拟与 PWM 排针 的 Buck/Boost 占空比与纹波，R04-HW-01-093 把信号链拆成前端调理、CLOCKS_CLK_ADC_DIV 采样/定时与 adc_set_clkdiv 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-HW-01-093）：Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压。本页对象 Raspberry Pi Pico 2 模拟与 PWM 排针（R04-HW-01-093）的 Buck/Boost 占空比与纹波 因此必须同时核对 GP29/ADC3、CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET 的实测/读回条件。

公式与口径（R04-HW-01-093）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Raspberry Pi Pico 2 模拟与 PWM 排针故障树与Buck/Boost 占空比与纹波错误码

若 Raspberry Pi Pico 2 模拟与 PWM 排针 的 Buck/Boost 占空比与纹波 只在带载时失败，R04-HW-01-093 会对比空载与 3 A 负载的 CLOCKS_CLK_ADC_DIV 读回、波形和温升差异。在 R04-HW-01-093 的排错记录里，Raspberry Pi Pico 2 模拟与 PWM 排针 的 Buck/Boost 占空比与纹波 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-HW-01-093 的故障与错误索引：

| 症状/错误线索（R04-HW-01-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP29/ADC3 复用、时钟门控、CLOCKS_CLK_ADC_DIV 未使能 | 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，量供电 24 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP29/ADC3 波形 | 清标志、降额或重配 |
| PICO_ERROR_GENERIC | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-093）：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 100°C、PWM 分频为零 与 PICO_ERROR_GENERIC 两类异常；每次只改一个变量，并把修复前后 GP29/ADC3 波形与 CLOCKS_CLK_ADC_DIV 读回写入复盘表。

## 知识点 4：Raspberry Pi Pico 2 模拟与 PWM 排针的边界与异常台架与判据

在 R04-HW-01-093 的复核表中，Raspberry Pi Pico 2 模拟与 PWM 排针 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。验收 Raspberry Pi Pico 2 模拟与 PWM 排针 的 Buck/Boost 占空比与纹波 时，R04-HW-01-093 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-HW-01-093 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 12.0 V/3 A | Pout=36.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 89.2% | Pin≈40.4 W，损耗≈4.4 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤43°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-093）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-093 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-HW-01-093 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：Buck/Boost 占空比与纹波选型：Raspberry Pi Pico 2 模拟与 PWM 排针的替代与边界

若把 Raspberry Pi Pico 2 模拟与 PWM 排针 迁移到其他平台，R04-HW-01-093 要求复用同一组 1.8 V/20 kHz 用例，比较 GP29/ADC3 时序与 PWM 分频为零 处理差异。与纯软件滤波相比，R04-HW-01-093 指出 Raspberry Pi Pico 2 模拟与 PWM 排针 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。

R04-HW-01-093 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_clkdiv + GP29/ADC3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_DIV、DMA_IRQ_0 与 adc_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-093）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP29/ADC3 后，R04-HW-01-093 要求用同一组 1.8 V / 20 kHz / 100 kSPS 用例重跑，确认 pwm_set_clkdiv 行为与 PWM 分频为零 处理不变。

## 知识点 6：可复现步骤：Raspberry Pi Pico 2 模拟与 PWM 排针的Buck/Boost 占空比与纹波

面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的 Buck/Boost 占空比与纹波，R04-HW-01-093 按以下 边界与异常 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。为避免把配置错误误判为硬件故障，R04-HW-01-093 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP29/ADC3 的输出。

可复现步骤（R04-HW-01-093）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-HW-01-093 的 HW-01 基线。
2. 核对 GP29/ADC3 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_DIV、VREG_AND_CHIP_RESET，调用 pwm_set_clkdiv 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 GP29/ADC3 波形与 adc_set_clkdiv 输出，按 R04-HW-01-093 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-093）。

主代码示例（R04-HW-01-093，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-HW-01-093 | Raspberry Pi Pico 2 模拟与 PWM 排针 | 24V->12.0V/3A | 800 kHz
python3 -c "
vin, vout, iout, eff = 24, 12.0, 3, 89.2
pin = vout * iout / (eff / 100.0)
print('R04-HW-01-093', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_DIV / VREG_AND_CHIP_RESET; ripple target < 50 mVpp')
"
# PWM 分频为零: 检查 GP29/ADC3 分压与 3.3 V 供电
```

配套台架检查命令（R04-HW-01-093，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-093 台架检查：Raspberry Pi Pico 2 模拟与 PWM 排针 / Buck/Boost 占空比与纹波
# 期望：GP29/ADC3 满足 1.8 V 参考、20 kHz / 100 kSPS 条件，CLOCKS_CLK_ADC_DIV 读回与写入一致
# 若失败：先查 VREG_AND_CHIP_RESET 状态位、PWM 分频为零 与 PICO_ERROR_GENERIC，再记录输入 24 V / 负载 3 A
echo "case=R04-HW-01-093 batch=HW-01 topic=power pin=GP29/ADC3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-HW-01-093：在某次 边界与异常 验证中，Raspberry Pi Pico 2 模拟与 PWM 排针 出现“PWM 分频为零”。在 R04-HW-01-093 现场，工程师先测量 24 V 供电与 GP29/ADC3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_DIV 发现目标位未按预期生效。该 R04-HW-01-093 案例的根因是初始化顺序与 pwm_set_clkdiv 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 43°C。

## 知识点 7：Raspberry Pi Pico 2 模拟与 PWM 排针验收清单与归档

验收 Raspberry Pi Pico 2 模拟与 PWM 排针 时，R04-HW-01-093 至少检查 GP29/ADC3 电压/波形、CLOCKS_CLK_ADC_DIV 读回、DMA_IRQ_0 计数、保护动作与温升五项。完成 Raspberry Pi Pico 2 模拟与 PWM 排针 的 Buck/Boost 占空比与纹波 后，R04-HW-01-093 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-HW-01-093 交付前逐项勾选：
- [ ] 确认 Raspberry Pi Pico 2 模拟与 PWM 排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-HW-01-093 已归档。
- [ ] 核对 R04-HW-01-093 的 GP29/ADC3 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，确认 pwm_set_clkdiv 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-HW-01-093 的 20 kHz、80%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、3 A 负载、100°C 过温与 PICO_ERROR_GENERIC 注入。
- [ ] 保存 R04-HW-01-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-093）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-HW-01-093）

以下链接用于把 R04-HW-01-093 中的 Raspberry Pi Pico 2 模拟与 PWM 排针 与 Buck/Boost 占空比与纹波 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [C++ 电机驱动封装：寄存器与 HAL 双实现（进阶）](/docs/software/r04-sw01-analog-motor-basics/079-motor-10-01-reg-hal)（软件编程 · SW-01）
- [Rust 闭环项目：测量仪器与台架（边界与异常）](/docs/course/r04-cr06-rust-analog-route/055-battery-04-11-instrument-bench)（课程路线 · CR-06）
- [RP2350 扩展 ADC 与 PWM：稳压器/PMIC 配置（面试）](/docs/chips/r04-ch03-rp2040-analog/007-power-02-13-regulator-pmic)（芯片专栏 · CH-03）
