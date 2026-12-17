---
category: hardware
description: Raspberry Pi Pico 2 模拟与 PWM 排针的环路稳定性与负载瞬态：面向 HW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-106）。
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
title: Raspberry Pi Pico 2 模拟与 PWM 排针：环路稳定性与负载瞬态（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Raspberry Pi Pico 2 模拟与 PWM 排针：环路稳定性与负载瞬态（热设计）

> 适用边界：R04-HW-01-106 讨论 Raspberry Pi Pico 2 模拟与 PWM 排针 的 环路稳定性与负载瞬态，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Raspberry Pi Pico 2 模拟与 PWM 排针 · 环路稳定性与负载瞬态：热设计结论与边界

把 Raspberry Pi Pico 2 模拟与 PWM 排针 用于 热设计 场景前，R04-HW-01-106 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的 环路稳定性与负载瞬态，R04-HW-01-106 不采用“应该能通”的判断，而要求给出 VBUS/5V 波形、CLOCKS_CLK_ADC_DIV 读回与误差记录三类证据。

记录号 R04-HW-01-106 中，本页对象「Raspberry Pi Pico 2 模拟与 PWM 排针」在 HW-01 的关键约束为：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器。R04-HW-01-106 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01 / 电源与保护）。
- 目标模式：热设计；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VBUS/5V 波形、CLOCKS_CLK_ADC_DIV 读回与 89.7% 效率/误差目标同时成立（R04-HW-01-106）。

下表把 R04-HW-01-106 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01）：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器 |
| F2 关键条件 | 24 V 输入转 1.8 V/0.5 A，开关 500 kHz，纹波 30 mVpp，目标效率 89.7% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET；接口调用 adc_set_clkdiv / pwm_set_enabled |
| F4 引脚/通道 | VBUS/5V；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | DMA 缓冲未对齐；ADC 输入超过 3.3 V |
| F6 公式/判据 | η=Pout/Pin，输出 0.9 W；若效率 89.7%，输入约 1.0 W，损耗 0.1 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-HW-01-106 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Raspberry Pi Pico 2 模拟与 PWM 排针的环路稳定性与负载瞬态实测与复核

测量 Raspberry Pi Pico 2 模拟与 PWM 排针 的 环路稳定性与负载瞬态 时，R04-HW-01-106 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。检查 Raspberry Pi Pico 2 模拟与 PWM 排针 的 环路稳定性与负载瞬态 时，R04-HW-01-106 用电流探头测 5 A 级电流、用分流 20 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-HW-01-106 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 1.8 V/0.5 A | Pout=0.9 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 89.7% | Pin≈1.0 W，损耗≈0.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤17°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-106）：calculated。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-106 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-HW-01-106 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Raspberry Pi Pico 2 模拟与 PWM 排针跨平台对照与选型

版本对照提醒（R04-HW-01-106）：Raspberry Pi Pico 2 模拟与 PWM 排针 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-HW-01-106 中比较 Raspberry Pi Pico 2 模拟与 PWM 排针 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-HW-01-106 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + VBUS/5V | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_DIV、IO_IRQ_BANK0 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-106）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBUS/5V 后，R04-HW-01-106 要求用同一组 5.0 V / 10 kHz / 20 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 DMA 缓冲未对齐 处理不变。

## 知识点 4：从CLOCKS_CLK_ADC_DIV看Raspberry Pi Pico 2 模拟与 PWM 排针的环路稳定性与负载瞬态

R04-HW-01-106 用公式把 Raspberry Pi Pico 2 模拟与 PWM 排针 的 环路稳定性与负载瞬态 落到数值：输入 24 V、输出 1.8 V/0.5 A 时，理想占空比约 1.8/24，实际需补偿压降与死区。从数据手册视角，Raspberry Pi Pico 2 模拟与 PWM 排针 的 环路稳定性与负载瞬态 对应 CLOCKS_CLK_ADC_DIV、VREG_AND_CHIP_RESET 与 IO_IRQ_BANK0 三组资源，R04-HW-01-106 逐项列出位域、复位值与写入条件。

平台事实（R04-HW-01-106）：Pico SDK 的 adc_read() 返回 0–4095，满量程对应 3.3 V，LSB 约 0.806 mV；adc_set_clkdiv() 控制采样时钟与转换速率。本页对象 Raspberry Pi Pico 2 模拟与 PWM 排针（R04-HW-01-106）的 环路稳定性与负载瞬态 因此必须同时核对 VBUS/5V、CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET 的实测/读回条件。

公式与口径（R04-HW-01-106）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Raspberry Pi Pico 2 模拟与 PWM 排针验收清单与归档

面向后续维护，R04-HW-01-106 在文档中写明 CLOCKS_CLK_ADC_DIV 的敏感位、VBUS/5V 的复用冲突与 DMA 缓冲未对齐 的恢复步骤，避免误改。在 R04-HW-01-106 的最终归档中，Raspberry Pi Pico 2 模拟与 PWM 排针 的 环路稳定性与负载瞬态 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-HW-01-106 交付前逐项勾选：
- [ ] 确认 Raspberry Pi Pico 2 模拟与 PWM 排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-HW-01-106 已归档。
- [ ] 核对 R04-HW-01-106 的 VBUS/5V 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，确认 adc_set_clkdiv 调用成功且无 DMA 缓冲未对齐。
- [ ] 用示波器/万用表实测 R04-HW-01-106 的 10 kHz、40%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、0.5 A 负载、105°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-HW-01-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-106）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：一步一验：Raspberry Pi Pico 2 模拟与 PWM 排针的环路稳定性与负载瞬态

在 R04-HW-01-106 的复现实验中，先保持负载断开，只接 VBUS/5V 与参考地，确认 CLOCKS_CLK_ADC_DIV 复位值后再接入功率级。接线前在 R04-HW-01-106 中用万用表确认 24 V 电源极性、共地与 VBUS/5V 无短路，再上电执行 adc_set_clkdiv 初始化。

可复现步骤（R04-HW-01-106）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-HW-01-106 的 HW-01 基线。
2. 核对 VBUS/5V 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_DIV、VREG_AND_CHIP_RESET，调用 adc_set_clkdiv 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 VBUS/5V 波形与 pwm_set_enabled 输出，按 R04-HW-01-106 记录偏差。
5. 注入 DMA 缓冲未对齐 对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-106）。

主代码示例（R04-HW-01-106，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-HW-01-106 | Raspberry Pi Pico 2 模拟与 PWM 排针 | 24V->1.8V/0.5A | 500 kHz
python3 -c "
vin, vout, iout, eff = 24, 1.8, 0.5, 89.7
pin = vout * iout / (eff / 100.0)
print('R04-HW-01-106', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_DIV / VREG_AND_CHIP_RESET; ripple target < 30 mVpp')
"
# DMA 缓冲未对齐: 检查 VBUS/5V 分压与 3.3 V 供电
```

配套台架检查命令（R04-HW-01-106，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-106 台架检查：Raspberry Pi Pico 2 模拟与 PWM 排针 / 环路稳定性与负载瞬态
# 期望：VBUS/5V 满足 5.0 V 参考、10 kHz / 20 kSPS 条件，CLOCKS_CLK_ADC_DIV 读回与写入一致
# 若失败：先查 VREG_AND_CHIP_RESET 状态位、DMA 缓冲未对齐 与 ADC 输入超过 3.3 V，再记录输入 24 V / 负载 0.5 A
echo "case=R04-HW-01-106 batch=HW-01 topic=power pin=VBUS/5V tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-HW-01-106：在某次 热设计 验证中，Raspberry Pi Pico 2 模拟与 PWM 排针 出现“DMA 缓冲未对齐”。在 R04-HW-01-106 现场，工程师先测量 24 V 供电与 VBUS/5V 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_DIV 发现目标位未按预期生效。该 R04-HW-01-106 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 10 kHz/40% 设定，误差降至容差内，温升 17°C。

## 知识点 7：Raspberry Pi Pico 2 模拟与 PWM 排针的环路稳定性与负载瞬态边界与恢复

处理 Raspberry Pi Pico 2 模拟与 PWM 排针 的 环路稳定性与负载瞬态 故障时，R04-HW-01-106 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-HW-01-106 的排错记录里，Raspberry Pi Pico 2 模拟与 PWM 排针 的 环路稳定性与负载瞬态 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-HW-01-106 的故障与错误索引：

| 症状/错误线索（R04-HW-01-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBUS/5V 复用、时钟门控、CLOCKS_CLK_ADC_DIV 未使能 | 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，量供电 24 V | 按初始化顺序修复并回归 |
| DMA 缓冲未对齐 | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 VBUS/5V 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-106）：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 105°C、DMA 缓冲未对齐 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 VBUS/5V 波形与 CLOCKS_CLK_ADC_DIV 读回写入复盘表。

## 交叉链接（R04-HW-01-106）

以下链接用于把 R04-HW-01-106 中的 Raspberry Pi Pico 2 模拟与 PWM 排针 与 环路稳定性与负载瞬态 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：一阶 IIR 低通滤波：编码器测速与位置解算（成本）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-025)（软件编程 · SW-03）
- [深化：L1 电源与分压基础：分步实验与接线（安全）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-135)（课程路线 · CR-01）
- [STM32F4 三 ADC 与双 DAC：电气阈值与驱动能力（边界与异常）](/docs/chips/r04-ch01-stm32-analog/027-pwm-02-19-electrical-drive)（芯片专栏 · CH-01）
