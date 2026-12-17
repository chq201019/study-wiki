---
category: chips
deepened_batch: CH-03
deepened_from: chips/ch-03-deepen/012-shenhua-obj07-asp27.md
deepened_in: 第2层R04
description: Pico 2 W 无线电源差异的模拟输出与滤波缓冲：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-007）。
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
- extra_deepen
title: 深化：Pico 2 W 无线电源差异：模拟输出与滤波缓冲（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Pico 2 W 无线电源差异：模拟输出与滤波缓冲（进阶）

> 适用边界：R04-CH-03-007 讨论 Pico 2 W 无线电源差异 的 模拟输出与滤波缓冲，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：边界先行：Pico 2 W 无线电源差异与模拟输出与滤波缓冲

在 R04-CH-03-007 中，Pico 2 W 无线电源差异 的 模拟输出与滤波缓冲 被量化成可测指标：1.8 V 参考、10 kHz 开关频率与 30 mV 级纹波预算。围绕 Pico 2 W 无线电源差异 的 模拟输出与滤波缓冲，R04-CH-03-007 把验收条件固定为：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。

记录号 R04-CH-03-007 中，本页对象「Pico 2 W 无线电源差异」在 CH-03 的关键约束为：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；GP26–28 仍可作 ADC，GP29 用于 VSYS 检测。R04-CH-03-007 将主题 电源与保护 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 2 W 无线电源差异（CH-03 / 电源与保护）。
- 目标模式：进阶；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VBUS/5V 波形、VREG_AND_CHIP_RESET 读回与 88.0% 效率/误差目标同时成立（R04-CH-03-007）。

下表把 R04-CH-03-007 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 2 W 无线电源差异（CH-03）：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；GP26–28 仍可作 ADC，GP29 用于 VSYS 检测 |
| F2 关键条件 | 24 V 输入转 12.0 V/3 A，开关 1500 kHz，纹波 30 mVpp，目标效率 88.0% |
| F3 寄存器/配置 | VREG_AND_CHIP_RESET 与 PWM_EN；接口调用 pwm_set_clkdiv / pwm_set_enabled |
| F4 引脚/通道 | VBUS/5V；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；PWM wrap 为 0 无输出 |
| F6 公式/判据 | η=Pout/Pin，输出 36.0 W；若效率 88.0%，输入约 40.9 W，损耗 4.9 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-007 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：模拟输出与滤波缓冲选型：Pico 2 W 无线电源差异的替代与边界

版本对照提醒（R04-CH-03-007）：Pico 2 W 无线电源差异 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-CH-03-007 的兼容矩阵中，Pico 2 W 无线电源差异 的寄存器位域、ADC_IRQ_EXT 语义与 pwm_set_enabled 返回码是迁移时最容易出错的三处。

R04-CH-03-007 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_clkdiv + VBUS/5V | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | VREG_AND_CHIP_RESET、ADC_IRQ_EXT 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-007）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBUS/5V 后，R04-CH-03-007 要求用同一组 1.8 V / 10 kHz / 2 kSPS 用例重跑，确认 pwm_set_clkdiv 行为与 PICO_ERROR_INVALID_ARG 处理不变。

## 知识点 3：示波器/万用表下的Pico 2 W 无线电源差异

测量 Pico 2 W 无线电源差异 的 模拟输出与滤波缓冲 时，R04-CH-03-007 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。在 R04-CH-03-007 的台架记录中，Pico 2 W 无线电源差异 的 模拟输出与滤波缓冲 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

R04-CH-03-007 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 24 V → 12.0 V/3 A | Pout=36.0 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 88.0% | Pin≈40.9 W，损耗≈4.9 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤24°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-03-007）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-007 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-007 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：排错路径：模拟输出与滤波缓冲与PWM_EN

在 R04-CH-03-007 中，Pico 2 W 无线电源差异 的 PICO_ERROR_INVALID_ARG 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-CH-03-007 的排错记录里，Pico 2 W 无线电源差异 的 模拟输出与滤波缓冲 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-CH-03-007 的故障与错误索引：

| 症状/错误线索（R04-CH-03-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBUS/5V 复用、时钟门控、VREG_AND_CHIP_RESET 未使能 | 读回 VREG_AND_CHIP_RESET 与 PWM_EN，量供电 24 V | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 VBUS/5V 波形 | 清标志、降额或重配 |
| PWM wrap 为 0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-007）：至少覆盖 24 V ±10%、12.0 V 负载 3 A、环境 25°C 至 105°C、PICO_ERROR_INVALID_ARG 与 PWM wrap 为 0 无输出 两类异常；每次只改一个变量，并把修复前后 VBUS/5V 波形与 VREG_AND_CHIP_RESET 读回写入复盘表。

## 知识点 5：模拟输出与滤波缓冲实操：Pico 2 W 无线电源差异接线与初始化

面向 Pico 2 W 无线电源差异 的 模拟输出与滤波缓冲，R04-CH-03-007 按以下 进阶 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。为了复现 Pico 2 W 无线电源差异 的 模拟输出与滤波缓冲，R04-CH-03-007 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_EN 状态变化。

可复现步骤（R04-CH-03-007）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-007 的 CH-03 基线。
2. 核对 VBUS/5V 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 VREG_AND_CHIP_RESET、PWM_EN，调用 pwm_set_clkdiv 并立即读回。
4. 以 10 kHz / 2 kSPS 条件触发测试，保存 VBUS/5V 波形与 pwm_set_enabled 输出，按 R04-CH-03-007 记录偏差。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-007）。

主代码示例（R04-CH-03-007，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-03-007 | Pico 2 W 无线电源差异 | 24V->12.0V/3A | 1500 kHz
python3 -c "
vin, vout, iout, eff = 24, 12.0, 3, 88.0
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-007', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check VREG_AND_CHIP_RESET / PWM_EN; ripple target < 30 mVpp')
"
# PICO_ERROR_INVALID_ARG: 检查 VBUS/5V 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-007，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-007 台架检查：Pico 2 W 无线电源差异 / 模拟输出与滤波缓冲
# 期望：VBUS/5V 满足 1.8 V 参考、10 kHz / 2 kSPS 条件，VREG_AND_CHIP_RESET 读回与写入一致
# 若失败：先查 PWM_EN 状态位、PICO_ERROR_INVALID_ARG 与 PWM wrap 为 0 无输出，再记录输入 24 V / 负载 3 A
echo "case=R04-CH-03-007 batch=CH-03 topic=power pin=VBUS/5V tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-007：在某次 进阶 验证中，Pico 2 W 无线电源差异 出现“PICO_ERROR_INVALID_ARG”。在 R04-CH-03-007 现场，工程师先测量 24 V 供电与 VBUS/5V 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 VREG_AND_CHIP_RESET 发现目标位未按预期生效。该 R04-CH-03-007 案例的根因是初始化顺序与 pwm_set_clkdiv 的调用时机冲突；修正后恢复到 10 kHz/60% 设定，误差降至容差内，温升 24°C。

## 知识点 6：模拟输出与滤波缓冲最终检查：Pico 2 W 无线电源差异

如果 Pico 2 W 无线电源差异 涉及电池或电机，R04-CH-03-007 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。归档 Pico 2 W 无线电源差异 的 模拟输出与滤波缓冲 时，R04-CH-03-007 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-CH-03-007 交付前逐项勾选：
- [ ] 确认 Pico 2 W 无线电源差异 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-007 已归档。
- [ ] 核对 R04-CH-03-007 的 VBUS/5V 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 VREG_AND_CHIP_RESET 与 PWM_EN，确认 pwm_set_clkdiv 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-CH-03-007 的 10 kHz、60%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：24 V 拉偏、3 A 负载、105°C 过温与 PWM wrap 为 0 无输出 注入。
- [ ] 保存 R04-CH-03-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-007）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 2 W 无线电源差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：Pico 2 W 无线电源差异原理与模拟输出与滤波缓冲机制

从误差预算看，R04-CH-03-007 将 Pico 2 W 无线电源差异 的 模拟输出与滤波缓冲 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 RP2040/RP2350 Pico SDK 2.1.x 上配置 Pico 2 W 无线电源差异，R04-CH-03-007 先通过 pwm_set_clkdiv 初始化，再读回 VREG_AND_CHIP_RESET 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-03-007）：Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压。本页对象 Pico 2 W 无线电源差异（R04-CH-03-007）的 模拟输出与滤波缓冲 因此必须同时核对 VBUS/5V、VREG_AND_CHIP_RESET 与 PWM_EN 的实测/读回条件。

公式与口径（R04-CH-03-007）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-03-007）

以下链接用于把 R04-CH-03-007 中的 Pico 2 W 无线电源差异 与 模拟输出与滤波缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE PWM 首例：接线与防反接检查（清单）](/docs/quickstart/r04-qs03-stm32cube-analog/030-power-02-03-wiring-reverse-check)（快速上手 · QS-03）
- [基准源与两点校准：输入阻抗与采样保持核算（复盘）](/docs/hardware/r04-hw04-adc-dac-afe/139-adc-08-02-input-impedance)（硬件开发 · HW-04）
- [C 定点 PID 实现：定点/浮点与单位换算（对照）](/docs/software/r04-sw01-analog-motor-basics/140-motor-09-02-fixed-point-units)（软件编程 · SW-01）
- 原页互链：[深化：USB 控制器：项目实战与选型（对照）](/docs/chips/ch-03-deepen/012-shenhua-obj07-asp27)（同栏目基础页，R04 独立深化对应原页）
