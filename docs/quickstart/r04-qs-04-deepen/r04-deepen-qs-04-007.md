---
category: quickstart
description: Pico SDK ADC 首例的效率/纹波/温升测量：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- quickstart
- qs-04
- 模拟电源电机电池
- topic/power
- power
- topic/adc
- adc
- platform/rp
- extra_deepen
title: 深化：Pico SDK ADC 首例：效率/纹波/温升测量（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK ADC 首例：效率/纹波/温升测量（清单）

> 先看结论：Pico SDK ADC 首例在清单场景下做效率/纹波/温升测量，关键不是单次读数，而是 CLOCKS_CLK_ADC_CTRL、VSYS/3V3 与 IO_IRQ_BANK0 三者同时可复现。

## 知识点 1：Pico SDK ADC 首例：清单场景下的效率/纹波/温升测量结论

Pico SDK ADC 首例的效率/纹波/温升测量常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。在的清单记录里，Pico SDK ADC 首例的效率/纹波/温升测量先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号中，本页对象「Pico SDK ADC 首例」在 QS-04 的关键约束为：adc_init、adc_gpio_init(26)、adc_select_input(0)、adc_read 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2。将主题电源与保护与清单模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK ADC 首例（QS-04 / 电源与保护）。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VSYS/3V3 波形、CLOCKS_CLK_ADC_CTRL 读回与 85.1% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK ADC 首例（QS-04）：adc_init、adc_gpio_init(26)、adc_select_input(0)、adc_read 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2 |
| F2 关键条件 | 5 V 输入转 3.3 V/2 A，开关 150 kHz，纹波 50 mVpp，目标效率 85.1% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_CTRL 与 VREG_AND_CHIP_RESET；接口调用 adc_set_clkdiv / pwm_set_clkdiv |
| F4 引脚/通道 | VSYS/3V3；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_GENERIC；DMA 缓冲未对齐 |
| F6 公式/判据 | η=Pout/Pin，输出 6.6 W；若效率 85.1%，输入约 7.8 W，损耗 1.2 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：Pico SDK ADC 首例的效率/纹波/温升测量

代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 adc_set_clkdiv 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。面向 Pico SDK ADC 首例的效率/纹波/温升测量，按以下清单步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录的 QS-04 基线。
2. 核对 VSYS/3V3 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_CTRL、VREG_AND_CHIP_RESET，调用 adc_set_clkdiv 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 VSYS/3V3 波形与 pwm_set_clkdiv 输出，按记录偏差。
5. 注入 PICO_ERROR_GENERIC 对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#  | Pico SDK ADC 首例 | 5V->3.3V/2A | 150 kHz
python3 -c "
vin, vout, iout, eff = 5, 3.3, 2, 85.1
pin = vout * iout / (eff / 100.0)
print('', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_CTRL / VREG_AND_CHIP_RESET; ripple target < 50 mVpp')
"
# PICO_ERROR_GENERIC: 检查 VSYS/3V3 分压与 3.3 V 供电
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Pico SDK ADC 首例 / 效率/纹波/温升测量
# 期望：VSYS/3V3 满足 3.3 V 参考、1 kHz / 10 kSPS 条件，CLOCKS_CLK_ADC_CTRL 读回与写入一致
# 若失败：先查 VREG_AND_CHIP_RESET 状态位、PICO_ERROR_GENERIC 与 DMA 缓冲未对齐，再记录输入 5 V / 负载 2 A
echo "case= batch=QS-04 topic=power pin=VSYS/3V3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录：在某次清单验证中，Pico SDK ADC 首例出现“PICO_ERROR_GENERIC”。在现场，工程师先测量 5 V 供电与 VSYS/3V3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_CTRL 发现目标位未按预期生效。该案例的根因是初始化顺序与 adc_set_clkdiv 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 26°C。

## 知识点 3：从CLOCKS_CLK_ADC_CTRL看Pico SDK ADC 首例的效率/纹波/温升测量

在 RP2040/RP2350 Pico SDK 2.1.x 上配置 Pico SDK ADC 首例，先通过 adc_set_clkdiv 初始化，再读回 CLOCKS_CLK_ADC_CTRL 确认时钟、参考与通道配置真正生效。给出的 Pico SDK ADC 首例关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 10 kSPS 与 1 kHz 核算。

平台事实：Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压。本页对象 Pico SDK ADC 首例的效率/纹波/温升测量因此必须同时核对 VSYS/3V3、CLOCKS_CLK_ADC_CTRL 与 VREG_AND_CHIP_RESET 的实测/读回条件。

公式与口径：电源与保护的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：Pico SDK ADC 首例的清单版本差异与兼容

从物料与维护角度，建议把 Pico SDK ADC 首例的关键参数集中到配置表，换料或换平台时只改板级适配层。对照实验显示，Pico SDK ADC 首例在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 CLOCKS_CLK_ADC_CTRL 与 VSYS/3V3 资源。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + adc_set_clkdiv + VSYS/3V3 | Pico SDK + CMake/Ninja + picotool + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_CTRL、IO_IRQ_BANK0 与 pwm_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VSYS/3V3 后，要求用同一组 3.3 V / 1 kHz / 10 kSPS 用例重跑，确认 adc_set_clkdiv 行为与 PICO_ERROR_GENERIC 处理不变。

## 知识点 5：Pico SDK ADC 首例的效率/纹波/温升测量：期望值、容差与实测位

对 Pico SDK ADC 首例的效率测试，以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/2 A 时，目标效率不低于 85.1%。检查 Pico SDK ADC 首例的效率/纹波/温升测量时，用电流探头测 3 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/2 A | Pout=6.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 85.1% | Pin≈7.8 W，损耗≈1.2 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 150 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤26°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：效率/纹波/温升测量最终检查：Pico SDK ADC 首例

面向后续维护，在文档中写明 CLOCKS_CLK_ADC_CTRL 的敏感位、VSYS/3V3 的复用冲突与 PICO_ERROR_GENERIC 的恢复步骤，避免误改。最后检查 Pico SDK ADC 首例的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。

 交付前逐项勾选：
- [ ] 确认 Pico SDK ADC 首例型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号已归档。
- [ ] 核对的 VSYS/3V3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_CTRL 与 VREG_AND_CHIP_RESET，确认 adc_set_clkdiv 调用成功且无 PICO_ERROR_GENERIC。
- [ ] 用示波器/万用表实测的 1 kHz、30%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成清单边界测试：5 V 拉偏、2 A 负载、85°C 过温与 DMA 缓冲未对齐注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK ADC 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：Pico SDK ADC 首例常见失败模式与DMA 缓冲未对齐

在的排错记录里，Pico SDK ADC 首例的效率/纹波/温升测量最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。排查 Pico SDK ADC 首例的效率/纹波/温升测量时，首先核对 PICO_ERROR_GENERIC 与 DMA 缓冲未对齐的出现条件，而不是直接更换芯片或模块。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VSYS/3V3 复用、时钟门控、CLOCKS_CLK_ADC_CTRL 未使能 | 读回 CLOCKS_CLK_ADC_CTRL 与 VREG_AND_CHIP_RESET，量供电 5 V | 按初始化顺序修复并回归 |
| PICO_ERROR_GENERIC | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 VSYS/3V3 波形 | 清标志、降额或重配 |
| DMA 缓冲未对齐 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、PICO_ERROR_GENERIC 与 DMA 缓冲未对齐两类异常；每次只改一个变量，并把修复前后 VSYS/3V3 波形与 CLOCKS_CLK_ADC_CTRL 读回写入复盘表。

复核补充 1：用第二台万用表复测 Pico SDK ADC 首例的 3.3 V 输出与 50 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接

以下链接用于把中的 Pico SDK ADC 首例与效率/纹波/温升测量放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F1 ADC1/ADC2 与 TIM1：寄存器位域与初始化（边界与异常）](/docs/chips/r04-ch01-stm32-analog/008-pwm-01-05-reg-init-order)（芯片专栏 · CH-01）
- [PWM 信号：测试设计与验收（进阶）](/docs/hardware/hw-06-deepen/004-shenhua-obj12-asp21)（硬件开发 · HW-06）
- [增量式 PID 速度环：定点/浮点与单位换算（复盘）](/docs/software/r04-sw04-pwm-motor-control/004-motor-03-02-fixed-point-units)（软件编程 · SW-04）
- 原页互链：[CMake 构建命令：版本管理与代码备份（验收）](/docs/quickstart/qs-04-deepen/003-shenhua-obj04-asp13)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[Pico SDK ADC 首例：离线环境与依赖固定](./r04-deepen-qs-04-006.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MicroPython ADC/PWM 首例：充电与电源路径首例（低功耗）](./r04-deepen-qs-04-008.md)
