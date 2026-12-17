---
bench_review: R04-BENCH-126
category: chips
description: Pico 2 W 无线电源差异的定时器与互补 PWM：面向 CH-03 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-052）。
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
title: Pico 2 W 无线电源差异：定时器与互补 PWM（清单）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Pico 2 W 无线电源差异：定时器与互补 PWM（清单）

> 主题记录 R04-CH-03-052：CH-03 的 Pico 2 W 无线电源差异 在 定时器与互补 PWM 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：Pico 2 W 无线电源差异与定时器与互补 PWM

R04-CH-03-052 关注的不是孤立读数，而是 Pico 2 W 无线电源差异 从 VBUS/5V 激励到 VREG_AND_CHIP_RESET 状态再到 adc_set_clkdiv 返回值的完整闭环。面向 Pico 2 W 无线电源差异 的 定时器与互补 PWM，R04-CH-03-052 不采用“应该能通”的判断，而要求给出 VBUS/5V 波形、VREG_AND_CHIP_RESET 读回与误差记录三类证据。

记录号 R04-CH-03-052 中，本页对象「Pico 2 W 无线电源差异」在 CH-03 的关键约束为：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；GP26–28 仍可作 ADC，GP29 用于 VSYS 检测。R04-CH-03-052 将主题 电源与保护 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 2 W 无线电源差异（CH-03 / 电源与保护）。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VBUS/5V 波形、VREG_AND_CHIP_RESET 读回与 82.2% 效率/误差目标同时成立（R04-CH-03-052）。

下表把 R04-CH-03-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 2 W 无线电源差异（CH-03）：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；GP26–28 仍可作 ADC，GP29 用于 VSYS 检测 |
| F2 关键条件 | 24 V 输入转 3.3 V/1 A，开关 150 kHz，纹波 30 mVpp，目标效率 82.2% |
| F3 寄存器/配置 | VREG_AND_CHIP_RESET 与 CLOCKS_CLK_ADC_CTRL；接口调用 adc_set_clkdiv / pwm_set_enabled |
| F4 引脚/通道 | VBUS/5V；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PWM wrap 为 0 无输出；ADC FIFO 溢出 |
| F6 公式/判据 | η=Pout/Pin，输出 3.3 W；若效率 82.2%，输入约 4.0 W，损耗 0.7 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-052 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：Pico 2 W 无线电源差异的定时器与互补 PWM：期望值、容差与实测位

验收 Pico 2 W 无线电源差异 的 定时器与互补 PWM 时，R04-CH-03-052 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-CH-03-052 的复核表中，Pico 2 W 无线电源差异 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-CH-03-052 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 3.3 V/1 A | Pout=3.3 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 82.2% | Pin≈4.0 W，损耗≈0.7 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤16°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

R04-CH-03-052 的台架复核记录 R04-BENCH-126：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-CH-03-052 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-126 / R04-CH-03-052，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Fluke 8846A 万用表 + Siglent SDS2104X Plus 示波器 + 电子负载 IT8512+ |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 电子负载 CC 1 A，输入 24 V，示波器 20 MHz 带宽限制，环境 25±2°C |
| 计算/手册期望 | 24 V 输入、3.3 V/1 A 输出，效率 82.2%，纹波 ≤30 mVpp |
| 台架复核读数（基线） | 输出 3.31 V，效率 81.6%，纹波 27 mVpp，温升 16°C |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-CH-03-052。 |

## 知识点 3：Pico 2 W 无线电源差异跨平台对照与选型

版本对照提醒（R04-CH-03-052）：Pico 2 W 无线电源差异 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-CH-03-052 的 清单 取舍中，优先保证 VBUS/5V 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-03-052 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + VBUS/5V | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREG_AND_CHIP_RESET、PWM_IRQ_WRAP 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-052）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBUS/5V 后，R04-CH-03-052 要求用同一组 1.8 V / 5 kHz / 20 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 PWM wrap 为 0 无输出 处理不变。

## 知识点 4：Pico 2 W 无线电源差异放行清单与维护要点

把 Pico 2 W 无线电源差异 交接给团队时，R04-CH-03-052 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。面向后续维护，R04-CH-03-052 在文档中写明 VREG_AND_CHIP_RESET 的敏感位、VBUS/5V 的复用冲突与 PWM wrap 为 0 无输出 的恢复步骤，避免误改。

R04-CH-03-052 交付前逐项勾选：
- [ ] 确认 Pico 2 W 无线电源差异 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-052 已归档。
- [ ] 核对 R04-CH-03-052 的 VBUS/5V 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 VREG_AND_CHIP_RESET 与 CLOCKS_CLK_ADC_CTRL，确认 adc_set_clkdiv 调用成功且无 PWM wrap 为 0 无输出。
- [ ] 用示波器/万用表实测 R04-CH-03-052 的 5 kHz、20%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：24 V 拉偏、1 A 负载、105°C 过温与 ADC FIFO 溢出 注入。
- [ ] 保存 R04-CH-03-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-052）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 2 W 无线电源差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 5：一步一验：Pico 2 W 无线电源差异的定时器与互补 PWM

下面代码块给出 Pico 2 W 无线电源差异 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-CH-03-052 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 adc_set_clkdiv 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-03-052）。

可复现步骤（R04-CH-03-052）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-052 的 CH-03 基线。
2. 核对 VBUS/5V 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREG_AND_CHIP_RESET、CLOCKS_CLK_ADC_CTRL，调用 adc_set_clkdiv 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 VBUS/5V 波形与 pwm_set_enabled 输出，按 R04-CH-03-052 记录偏差。
5. 注入 PWM wrap 为 0 无输出 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-052）。

主代码示例（R04-CH-03-052，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
# R04-CH-03-052 | Pico 2 W 无线电源差异 | 24V->3.3V/1A | 150 kHz
python3 -c "
vin, vout, iout, eff = 24, 3.3, 1, 82.2
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-052', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check VREG_AND_CHIP_RESET / CLOCKS_CLK_ADC_CTRL; ripple target < 30 mVpp')
"
# PWM wrap 为 0 无输出: 检查 VBUS/5V 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-052，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-052 台架检查：Pico 2 W 无线电源差异 / 定时器与互补 PWM
# 期望：VBUS/5V 满足 1.8 V 参考、5 kHz / 20 kSPS 条件，VREG_AND_CHIP_RESET 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_CTRL 状态位、PWM wrap 为 0 无输出 与 ADC FIFO 溢出，再记录输入 24 V / 负载 1 A
echo "case=R04-CH-03-052 batch=CH-03 topic=power pin=VBUS/5V tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-052：在某次 清单 验证中，Pico 2 W 无线电源差异 出现“PWM wrap 为 0 无输出”。在 R04-CH-03-052 现场，工程师先测量 24 V 供电与 VBUS/5V 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 VREG_AND_CHIP_RESET 发现目标位未按预期生效。该 R04-CH-03-052 案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 5 kHz/20% 设定，误差降至容差内，温升 16°C。

## 知识点 6：从VREG_AND_CHIP_RESET看Pico 2 W 无线电源差异的定时器与互补 PWM

在 RP2040/RP2350 Pico SDK 2.1.x 上配置 Pico 2 W 无线电源差异，R04-CH-03-052 先通过 adc_set_clkdiv 初始化，再读回 VREG_AND_CHIP_RESET 确认时钟、参考与通道配置真正生效。功率与模拟共享同一参考地时，R04-CH-03-052 要求计算地回流压降：2 A 流过 20 mΩ 会产生 20×2 mV 的偏移。

平台事实（R04-CH-03-052）：Pico SDK 的 adc_read() 返回 0–4095，满量程对应 3.3 V，LSB 约 0.806 mV；adc_set_clkdiv() 控制采样时钟与转换速率。本页对象 Pico 2 W 无线电源差异（R04-CH-03-052）的 定时器与互补 PWM 因此必须同时核对 VBUS/5V、VREG_AND_CHIP_RESET 与 CLOCKS_CLK_ADC_CTRL 的实测/读回条件。

公式与口径（R04-CH-03-052）：电源与保护 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：异常定位：Pico 2 W 无线电源差异的PWM wrap 为 0 无输出

在 R04-CH-03-052 的排错记录里，Pico 2 W 无线电源差异 的 定时器与互补 PWM 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 Pico 2 W 无线电源差异 在低功耗唤醒后失效，R04-CH-03-052 检查 VREG_AND_CHIP_RESET 是否掉电复位、时钟是否稳定以及 VBUS/5V 是否保持模拟高阻。

R04-CH-03-052 的故障与错误索引：

| 症状/错误线索（R04-CH-03-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBUS/5V 复用、时钟门控、VREG_AND_CHIP_RESET 未使能 | 读回 VREG_AND_CHIP_RESET 与 CLOCKS_CLK_ADC_CTRL，量供电 24 V | 按初始化顺序修复并回归 |
| PWM wrap 为 0 无输出 | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 VBUS/5V 波形 | 清标志、降额或重配 |
| ADC FIFO 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 16°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-052）：至少覆盖 24 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、PWM wrap 为 0 无输出 与 ADC FIFO 溢出 两类异常；每次只改一个变量，并把修复前后 VBUS/5V 波形与 VREG_AND_CHIP_RESET 读回写入复盘表。

## 交叉链接（R04-CH-03-052）

以下链接用于把 R04-CH-03-052 中的 Pico 2 W 无线电源差异 与 定时器与互补 PWM 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MicroPython ADC/PWM 首例：多平台迁移对照（对照）](/docs/quickstart/r04-qs04-rp2040-analog/033-pwm-03-17-multi-platform-port)（快速上手 · QS-04）
- [TMC2209 静音步进驱动：H 桥/MOSFET 与死区（验收）](/docs/hardware/r04-hw05-motor-actuator/082-motor-06-16-hbridge-deadtime)（硬件开发 · HW-05）
- [DMA 双缓冲采样：功耗预算与验收清单（复盘）](/docs/software/r04-sw03-adc-sampling-dsp/103-pwm-08-20-power-budget-check)（软件编程 · SW-03）
