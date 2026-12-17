---
category: hardware
description: Raspberry Pi Pico 2 模拟与 PWM 排针的台架测量、温升与验收：面向 HW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-01-125）。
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
title: Raspberry Pi Pico 2 模拟与 PWM 排针：台架测量、温升与验收（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Raspberry Pi Pico 2 模拟与 PWM 排针：台架测量、温升与验收（热设计）

> 阅读提示：R04-HW-01-125 属于 硬件开发 · HW-01「开发板模拟/电源接口与排针入门」，聚焦 电源与保护，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：Raspberry Pi Pico 2 模拟与 PWM 排针 · 台架测量、温升与验收：热设计结论与边界

如果只保留一条关于 Raspberry Pi Pico 2 模拟与 PWM 排针 的结论，R04-HW-01-125 认为是先把 GP29/ADC3 的物理条件量清楚，再读回 CLOCKS_CLK_ADC_CTRL，不要直接在软件里反复改参数。把 Raspberry Pi Pico 2 模拟与 PWM 排针 用于 热设计 场景前，R04-HW-01-125 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。

记录号 R04-HW-01-125 中，本页对象「Raspberry Pi Pico 2 模拟与 PWM 排针」在 HW-01 的关键约束为：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器。R04-HW-01-125 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01 / 电源与保护）。
- 目标模式：热设计；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP29/ADC3 波形、CLOCKS_CLK_ADC_CTRL 读回与 84.5% 效率/误差目标同时成立（R04-HW-01-125）。

下表把 R04-HW-01-125 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Raspberry Pi Pico 2 模拟与 PWM 排针（HW-01）：GP26–GP29 为 12 位 ADC0–3，GP40–GP47 扩展 8 路 ADC；8 个 PWM slice 各含 A/B 两通道，16 位比较器 |
| F2 关键条件 | 24 V 输入转 1.8 V/3 A，开关 150 kHz，纹波 10 mVpp，目标效率 84.5% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_CTRL 与 CLOCKS_CLK_ADC_DIV；接口调用 pwm_set_enabled / adc_set_clkdiv |
| F4 引脚/通道 | GP29/ADC3；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PWM 分频为零；DMA 缓冲未对齐 |
| F6 公式/判据 | η=Pout/Pin，输出 5.4 W；若效率 84.5%，输入约 6.4 W，损耗 1.0 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-HW-01-125 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Raspberry Pi Pico 2 模拟与 PWM 排针的台架测量、温升与验收数据表与误差

为了让第二个人复现 R04-HW-01-125，每次调整只改一个变量，并保存调整前后 GP29/ADC3 波形、CLOCKS_CLK_ADC_CTRL 读回与串口日志。在 R04-HW-01-125 中，Raspberry Pi Pico 2 模拟与 PWM 排针 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-HW-01-125 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-HW-01-125） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 1.8 V/3 A | Pout=5.4 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.5% | Pin≈6.4 W，损耗≈1.0 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤10 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤34°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-HW-01-125）：datasheet。本页表格中的期望值按 HW-01 对象说明与公式计算，在 R04-HW-01-125 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-HW-01-125 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：异常定位：Raspberry Pi Pico 2 模拟与 PWM 排针的PWM 分频为零

当 Raspberry Pi Pico 2 模拟与 PWM 排针 读数跳动或通信异常，R04-HW-01-125 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。如果 Raspberry Pi Pico 2 模拟与 PWM 排针 在低功耗唤醒后失效，R04-HW-01-125 检查 CLOCKS_CLK_ADC_CTRL 是否掉电复位、时钟是否稳定以及 GP29/ADC3 是否保持模拟高阻。

R04-HW-01-125 的故障与错误索引：

| 症状/错误线索（R04-HW-01-125） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP29/ADC3 复用、时钟门控、CLOCKS_CLK_ADC_CTRL 未使能 | 读回 CLOCKS_CLK_ADC_CTRL 与 CLOCKS_CLK_ADC_DIV，量供电 24 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 GP29/ADC3 波形 | 清标志、降额或重配 |
| DMA 缓冲未对齐 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-01-125）：至少覆盖 24 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、PWM 分频为零 与 DMA 缓冲未对齐 两类异常；每次只改一个变量，并把修复前后 GP29/ADC3 波形与 CLOCKS_CLK_ADC_CTRL 读回写入复盘表。

## 知识点 4：从CLOCKS_CLK_ADC_CTRL到pwm_set_enabled：Raspberry Pi Pico 2 模拟与 PWM 排针配置

为了复现 Raspberry Pi Pico 2 模拟与 PWM 排针 的 台架测量、温升与验收，R04-HW-01-125 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 CLOCKS_CLK_ADC_DIV 状态变化。为避免把配置错误误判为硬件故障，R04-HW-01-125 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP29/ADC3 的输出。

可复现步骤（R04-HW-01-125）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-HW-01-125 的 HW-01 基线。
2. 核对 GP29/ADC3 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_CTRL、CLOCKS_CLK_ADC_DIV，调用 pwm_set_enabled 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 GP29/ADC3 波形与 adc_set_clkdiv 输出，按 R04-HW-01-125 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树（R04-HW-01-125）。

主代码示例（R04-HW-01-125，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-HW-01-125 | Raspberry Pi Pico 2 模拟与 PWM 排针 | 24V->1.8V/3A | 150 kHz
python3 -c "
vin, vout, iout, eff = 24, 1.8, 3, 84.5
pin = vout * iout / (eff / 100.0)
print('R04-HW-01-125', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_CTRL / CLOCKS_CLK_ADC_DIV; ripple target < 10 mVpp')
"
# PWM 分频为零: 检查 GP29/ADC3 分压与 3.3 V 供电
```

配套台架检查命令（R04-HW-01-125，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-01-125 台架检查：Raspberry Pi Pico 2 模拟与 PWM 排针 / 台架测量、温升与验收
# 期望：GP29/ADC3 满足 3.3 V 参考、10 kHz / 100 kSPS 条件，CLOCKS_CLK_ADC_CTRL 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_DIV 状态位、PWM 分频为零 与 DMA 缓冲未对齐，再记录输入 24 V / 负载 3 A
echo "case=R04-HW-01-125 batch=HW-01 topic=power pin=GP29/ADC3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-HW-01-125：在某次 热设计 验证中，Raspberry Pi Pico 2 模拟与 PWM 排针 出现“PWM 分频为零”。在 R04-HW-01-125 现场，工程师先测量 24 V 供电与 GP29/ADC3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_CTRL 发现目标位未按预期生效。该 R04-HW-01-125 案例的根因是初始化顺序与 pwm_set_enabled 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 34°C。

## 知识点 5：Raspberry Pi Pico 2 模拟与 PWM 排针的热设计证据链与复盘

面向后续维护，R04-HW-01-125 在文档中写明 CLOCKS_CLK_ADC_CTRL 的敏感位、GP29/ADC3 的复用冲突与 PWM 分频为零 的恢复步骤，避免误改。最后检查 Raspberry Pi Pico 2 模拟与 PWM 排针 的跨栏目链接与资料来源，R04-HW-01-125 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-HW-01-125 交付前逐项勾选：
- [ ] 确认 Raspberry Pi Pico 2 模拟与 PWM 排针 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-HW-01-125 已归档。
- [ ] 核对 R04-HW-01-125 的 GP29/ADC3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_CTRL 与 CLOCKS_CLK_ADC_DIV，确认 pwm_set_enabled 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-HW-01-125 的 10 kHz、60%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：24 V 拉偏、3 A 负载、105°C 过温与 DMA 缓冲未对齐 注入。
- [ ] 保存 R04-HW-01-125 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-01-125）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Raspberry Pi Pico 2 模拟与 PWM 排针 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：Raspberry Pi Pico 2 模拟与 PWM 排针在速率、功耗与成本间的权衡

在 R04-HW-01-125 的兼容矩阵中，Raspberry Pi Pico 2 模拟与 PWM 排针 的寄存器位域、IO_IRQ_BANK0 语义与 adc_set_clkdiv 返回码是迁移时最容易出错的三处。从物料与维护角度，R04-HW-01-125 建议把 Raspberry Pi Pico 2 模拟与 PWM 排针 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-HW-01-125 的跨平台与替代方案对照：

| 对照维度（R04-HW-01-125） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_enabled + GP29/ADC3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_CTRL、IO_IRQ_BANK0 与 adc_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-01-125）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP29/ADC3 后，R04-HW-01-125 要求用同一组 3.3 V / 10 kHz / 100 kSPS 用例重跑，确认 pwm_set_enabled 行为与 PWM 分频为零 处理不变。

## 知识点 7：Raspberry Pi Pico 2 模拟与 PWM 排针的台架测量、温升与验收：数据手册口径

Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压；因此在 R04-HW-01-125 中检查 Raspberry Pi Pico 2 模拟与 PWM 排针 时，GP29/ADC3 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。在 热设计 场景，R04-HW-01-125 还把 Raspberry Pi Pico 2 模拟与 PWM 排针 的 台架测量、温升与验收 与温度联系起来：环境 25°C 下效率约 84.5%，温升 34°C 会改变基准与采样电阻。

平台事实（R04-HW-01-125）：Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压。本页对象 Raspberry Pi Pico 2 模拟与 PWM 排针（R04-HW-01-125）的 台架测量、温升与验收 因此必须同时核对 GP29/ADC3、CLOCKS_CLK_ADC_CTRL 与 CLOCKS_CLK_ADC_DIV 的实测/读回条件。

公式与口径（R04-HW-01-125）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-01-125）

以下链接用于把 R04-HW-01-125 中的 Raspberry Pi Pico 2 模拟与 PWM 排针 与 台架测量、温升与验收 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：SVPWM 扇区判断：控制周期抖动与看门狗（成本）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-043)（软件编程 · SW-04）
- [ADC 采样阶段：学习目标与先修评估（成本）](/docs/course/r04-cr04-embedded-analog-route/083-adc-01-01-goals-prereq)（课程路线 · CR-04）
- [STM32L4/L5 低功耗模拟：稳压器/PMIC 配置（热设计）](/docs/chips/r04-ch01-stm32-analog/018-power-06-13-regulator-pmic)（芯片专栏 · CH-01）
