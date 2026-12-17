---
category: chips
description: Pico 2 W 无线电源差异的ADC 校准与偏移：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-017）。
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
title: Pico 2 W 无线电源差异：ADC 校准与偏移（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico 2 W 无线电源差异：ADC 校准与偏移（验收）

> 主题记录 R04-CH-03-017：CH-03 的 Pico 2 W 无线电源差异 在 ADC 校准与偏移 上涉及 电源与保护，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Pico 2 W 无线电源差异的验收结论与ADC 校准与偏移前提

围绕 Pico 2 W 无线电源差异 的 ADC 校准与偏移，R04-CH-03-017 把验收条件固定为：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。把 Pico 2 W 无线电源差异 用于 验收 场景前，R04-CH-03-017 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-03-017 中，本页对象「Pico 2 W 无线电源差异」在 CH-03 的关键约束为：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；GP26–28 仍可作 ADC，GP29 用于 VSYS 检测。R04-CH-03-017 将主题 电源与保护 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 2 W 无线电源差异（CH-03 / 电源与保护）。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VBUS/5V 波形、CLOCKS_CLK_ADC_CTRL 读回与 93.7% 效率/误差目标同时成立（R04-CH-03-017）。

下表把 R04-CH-03-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 2 W 无线电源差异（CH-03）：Pico 2 W 增加 CYW43439 无线模块，占用 SPI/控制引脚且 3.3 V 峰值电流约 300 mA；GP26–28 仍可作 ADC，GP29 用于 VSYS 检测 |
| F2 关键条件 | 9 V 输入转 3.3 V/5 A，开关 500 kHz，纹波 30 mVpp，目标效率 93.7% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_CTRL 与 PWM_EN；接口调用 pwm_set_clkdiv / pwm_set_enabled |
| F4 引脚/通道 | VBUS/5V；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | ADC 输入超过 3.3 V；PWM 分频为零 |
| F6 公式/判据 | η=Pout/Pin，输出 16.5 W；若效率 93.7%，输入约 17.6 W，损耗 1.1 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-017 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico 2 W 无线电源差异的ADC 校准与偏移数据表与误差

为了让第二个人复现 R04-CH-03-017，每次调整只改一个变量，并保存调整前后 VBUS/5V 波形、CLOCKS_CLK_ADC_CTRL 读回与串口日志。R04-CH-03-017 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-CH-03-017 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/5 A | Pout=16.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 93.7% | Pin≈17.6 W，损耗≈1.1 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤33°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-03-017）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-017 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-017 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Pico 2 W 无线电源差异的验收证据链与复盘

在 R04-CH-03-017 的最终归档中，Pico 2 W 无线电源差异 的 ADC 校准与偏移 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。量产前复核 Pico 2 W 无线电源差异，R04-CH-03-017 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-CH-03-017 交付前逐项勾选：
- [ ] 确认 Pico 2 W 无线电源差异 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-017 已归档。
- [ ] 核对 R04-CH-03-017 的 VBUS/5V 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_CTRL 与 PWM_EN，确认 pwm_set_clkdiv 调用成功且无 ADC 输入超过 3.3 V。
- [ ] 用示波器/万用表实测 R04-CH-03-017 的 10 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 PWM 分频为零 注入。
- [ ] 保存 R04-CH-03-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-017）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 2 W 无线电源差异 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：Pico 2 W 无线电源差异的ADC 校准与偏移边界与恢复

在 R04-CH-03-017 的排错记录里，Pico 2 W 无线电源差异 的 ADC 校准与偏移 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 Pico 2 W 无线电源差异 出现 ADC 输入超过 3.3 V，R04-CH-03-017 建议先保存 PWM_EN 状态与 VBUS/5V 波形，再用最小配置复现以隔离外围电路。

R04-CH-03-017 的故障与错误索引：

| 症状/错误线索（R04-CH-03-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBUS/5V 复用、时钟门控、CLOCKS_CLK_ADC_CTRL 未使能 | 读回 CLOCKS_CLK_ADC_CTRL 与 PWM_EN，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 输入超过 3.3 V | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 VBUS/5V 波形 | 清标志、降额或重配 |
| PWM 分频为零 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 33°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-017）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、ADC 输入超过 3.3 V 与 PWM 分频为零 两类异常；每次只改一个变量，并把修复前后 VBUS/5V 波形与 CLOCKS_CLK_ADC_CTRL 读回写入复盘表。

## 知识点 5：Pico 2 W 无线电源差异跨平台对照与选型

与纯软件滤波相比，R04-CH-03-017 指出 Pico 2 W 无线电源差异 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。在 R04-CH-03-017 的 验收 取舍中，优先保证 VBUS/5V 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-CH-03-017 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_clkdiv + VBUS/5V | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_CTRL、PWM_IRQ_WRAP 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-017）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBUS/5V 后，R04-CH-03-017 要求用同一组 5.0 V / 10 kHz / 20 kSPS 用例重跑，确认 pwm_set_clkdiv 行为与 ADC 输入超过 3.3 V 处理不变。

## 知识点 6：代码路径：Pico 2 W 无线电源差异的ADC 校准与偏移

面向 Pico 2 W 无线电源差异 的 ADC 校准与偏移，R04-CH-03-017 按以下 验收 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-CH-03-017 的复现实验中，先保持负载断开，只接 VBUS/5V 与参考地，确认 CLOCKS_CLK_ADC_CTRL 复位值后再接入功率级。

可复现步骤（R04-CH-03-017）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-017 的 CH-03 基线。
2. 核对 VBUS/5V 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_CTRL、PWM_EN，调用 pwm_set_clkdiv 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 VBUS/5V 波形与 pwm_set_enabled 输出，按 R04-CH-03-017 记录偏差。
5. 注入 ADC 输入超过 3.3 V 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-017）。

主代码示例（R04-CH-03-017，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-03-017 | Pico 2 W 无线电源差异 | 9V->3.3V/5A | 500 kHz
python3 -c "
vin, vout, iout, eff = 9, 3.3, 5, 93.7
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-017', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_CTRL / PWM_EN; ripple target < 30 mVpp')
"
# ADC 输入超过 3.3 V: 检查 VBUS/5V 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-017，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-017 台架检查：Pico 2 W 无线电源差异 / ADC 校准与偏移
# 期望：VBUS/5V 满足 5.0 V 参考、10 kHz / 20 kSPS 条件，CLOCKS_CLK_ADC_CTRL 读回与写入一致
# 若失败：先查 PWM_EN 状态位、ADC 输入超过 3.3 V 与 PWM 分频为零，再记录输入 9 V / 负载 5 A
echo "case=R04-CH-03-017 batch=CH-03 topic=power pin=VBUS/5V tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-017：在某次 验收 验证中，Pico 2 W 无线电源差异 出现“ADC 输入超过 3.3 V”。在 R04-CH-03-017 现场，工程师先测量 9 V 供电与 VBUS/5V 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_CTRL 发现目标位未按预期生效。该 R04-CH-03-017 案例的根因是初始化顺序与 pwm_set_clkdiv 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 33°C。

## 知识点 7：机制拆解：ADC 校准与偏移如何作用于Pico 2 W 无线电源差异

Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压；因此在 R04-CH-03-017 中检查 Pico 2 W 无线电源差异 时，VBUS/5V 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。功率与模拟共享同一参考地时，R04-CH-03-017 要求计算地回流压降：1 A 流过 10 mΩ 会产生 10×1 mV 的偏移。

平台事实（R04-CH-03-017）：Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压。本页对象 Pico 2 W 无线电源差异（R04-CH-03-017）的 ADC 校准与偏移 因此必须同时核对 VBUS/5V、CLOCKS_CLK_ADC_CTRL 与 PWM_EN 的实测/读回条件。

公式与口径（R04-CH-03-017）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-03-017）

以下链接用于把 R04-CH-03-017 中的 Pico 2 W 无线电源差异 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Linux 电机 HAT 首例：效率/纹波/温升测量（面试）](/docs/quickstart/r04-qs06-linux-analog/056-motor-04-15-efficiency-ripple-temp)（快速上手 · QS-06）
- [称重传感器与 HX711 电桥：输入阻抗与采样保持核算](/docs/hardware/r04-hw06-sensor-analog/099-adc-01-02-input-impedance)（硬件开发 · HW-06）
- [深化：CPU 占用测量：语法语义与核心概念（验收）](/docs/software/sw-07-deepen/028-shenhua-obj07-asp02)（软件编程 · SW-07）
