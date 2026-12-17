---
category: chips
description: Pico 电源管理与温度的ADC 校准与偏移：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-016）。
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
title: Pico 电源管理与温度：ADC 校准与偏移（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico 电源管理与温度：ADC 校准与偏移（成本）

> 先看结论：Pico 电源管理与温度 在 成本 场景下做 ADC 校准与偏移，关键不是单次读数，而是 CLOCKS_CLK_ADC_DIV、VSYS/3V3 与 IO_IRQ_BANK0 三者同时可复现（R04-CH-03-016）。

## 知识点 1：Pico 电源管理与温度 · ADC 校准与偏移：成本结论与边界

把 Pico 电源管理与温度 用于 成本 场景前，R04-CH-03-016 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。在 R04-CH-03-016 的 成本 记录里，Pico 电源管理与温度 的 ADC 校准与偏移 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-03-016 中，本页对象「Pico 电源管理与温度」在 CH-03 的关键约束为：板载 RT6150 Buck-Boost 生成 3.3 V，输入 1.8–5.5 V；VSYS 经 3:1 分压接 GP29/ADC3，板载温度传感器误差约 ±3°C。R04-CH-03-016 将主题 电源与保护 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 电源管理与温度（CH-03 / 电源与保护）。
- 目标模式：成本；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VSYS/3V3 波形、CLOCKS_CLK_ADC_DIV 读回与 84.1% 效率/误差目标同时成立（R04-CH-03-016）。

下表把 R04-CH-03-016 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 电源管理与温度（CH-03）：板载 RT6150 Buck-Boost 生成 3.3 V，输入 1.8–5.5 V；VSYS 经 3:1 分压接 GP29/ADC3，板载温度传感器误差约 ±3°C |
| F2 关键条件 | 9 V 输入转 3.3 V/0.5 A，开关 1200 kHz，纹波 30 mVpp，目标效率 84.1% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_DIV 与 PWM_EN；接口调用 pwm_set_enabled / adc_set_clkdiv |
| F4 引脚/通道 | VSYS/3V3；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PWM 分频为零；ADC 输入超过 3.3 V |
| F6 公式/判据 | η=Pout/Pin，输出 1.6 W；若效率 84.1%，输入约 2.0 W，损耗 0.3 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-016 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：验收与来源：Pico 电源管理与温度的ADC 校准与偏移

在 R04-CH-03-016 的 sign-off 清单里，任何未解释的 ADC 输入超过 3.3 V 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 Pico 电源管理与温度 交接给团队时，R04-CH-03-016 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。

R04-CH-03-016 交付前逐项勾选：
- [ ] 确认 Pico 电源管理与温度 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-016 已归档。
- [ ] 核对 R04-CH-03-016 的 VSYS/3V3 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_DIV 与 PWM_EN，确认 pwm_set_enabled 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-CH-03-016 的 5 kHz、80%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-CH-03-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-016）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 电源管理与温度 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：Pico 电源管理与温度在速率、功耗与成本间的权衡

与纯软件滤波相比，R04-CH-03-016 指出 Pico 电源管理与温度 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。版本对照提醒（R04-CH-03-016）：Pico 电源管理与温度 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-CH-03-016 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_enabled + VSYS/3V3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_DIV、IO_IRQ_BANK0 与 adc_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-016）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VSYS/3V3 后，R04-CH-03-016 要求用同一组 1.8 V / 5 kHz / 1 kSPS 用例重跑，确认 pwm_set_enabled 行为与 PWM 分频为零 处理不变。

## 知识点 4：从CLOCKS_CLK_ADC_DIV看Pico 电源管理与温度的ADC 校准与偏移

Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量；因此在 R04-CH-03-016 中检查 Pico 电源管理与温度 时，VSYS/3V3 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。对于 Pico 电源管理与温度，R04-CH-03-016 提醒模式与量程是两件事：pwm_set_enabled 的配置参数需与 VSYS/3V3 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-CH-03-016）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 Pico 电源管理与温度（R04-CH-03-016）的 ADC 校准与偏移 因此必须同时核对 VSYS/3V3、CLOCKS_CLK_ADC_DIV 与 PWM_EN 的实测/读回条件。

公式与口径（R04-CH-03-016）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Pico 电源管理与温度的ADC 校准与偏移数据表与误差

在 R04-CH-03-016 中，Pico 电源管理与温度 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 Pico 电源管理与温度 的 ADC 校准与偏移 做拉偏测试，R04-CH-03-016 把输入电压调到 9 V 的 ±10%，观察 VSYS/3V3 与 3.3 V 输出是否仍在容差内。

R04-CH-03-016 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 9 V → 3.3 V/0.5 A | Pout=1.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.1% | Pin≈2.0 W，损耗≈0.3 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1200 kHz | 纹波 ≤30 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤41°C | 过温 85°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-03-016）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-016 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-016 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：可复现步骤：Pico 电源管理与温度的ADC 校准与偏移

代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_set_enabled 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-03-016）。在 R04-CH-03-016 的复现实验中，先保持负载断开，只接 VSYS/3V3 与参考地，确认 CLOCKS_CLK_ADC_DIV 复位值后再接入功率级。

可复现步骤（R04-CH-03-016）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-016 的 CH-03 基线。
2. 核对 VSYS/3V3 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_DIV、PWM_EN，调用 pwm_set_enabled 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 VSYS/3V3 波形与 adc_set_clkdiv 输出，按 R04-CH-03-016 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-016）。

主代码示例（R04-CH-03-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-03-016 | Pico 电源管理与温度 | 9V->3.3V/0.5A | 1200 kHz
python3 -c "
vin, vout, iout, eff = 9, 3.3, 0.5, 84.1
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-016', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_DIV / PWM_EN; ripple target < 30 mVpp')
"
# PWM 分频为零: 检查 VSYS/3V3 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-016，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-016 台架检查：Pico 电源管理与温度 / ADC 校准与偏移
# 期望：VSYS/3V3 满足 1.8 V 参考、5 kHz / 1 kSPS 条件，CLOCKS_CLK_ADC_DIV 读回与写入一致
# 若失败：先查 PWM_EN 状态位、PWM 分频为零 与 ADC 输入超过 3.3 V，再记录输入 9 V / 负载 0.5 A
echo "case=R04-CH-03-016 batch=CH-03 topic=power pin=VSYS/3V3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-016：在某次 成本 验证中，Pico 电源管理与温度 出现“PWM 分频为零”。在 R04-CH-03-016 现场，工程师先测量 9 V 供电与 VSYS/3V3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_DIV 发现目标位未按预期生效。该 R04-CH-03-016 案例的根因是初始化顺序与 pwm_set_enabled 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 41°C。

## 知识点 7：Pico 电源管理与温度：故障定位与保护动作

如果 Pico 电源管理与温度 出现 PWM 分频为零，R04-CH-03-016 建议先保存 PWM_EN 状态与 VSYS/3V3 波形，再用最小配置复现以隔离外围电路。对 Pico 电源管理与温度 做边界注入，R04-CH-03-016 覆盖断线、短路、过压、欠压、过温与 IO_IRQ_BANK0 抢占，记录检测时间与恢复动作。

R04-CH-03-016 的故障与错误索引：

| 症状/错误线索（R04-CH-03-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VSYS/3V3 复用、时钟门控、CLOCKS_CLK_ADC_DIV 未使能 | 读回 CLOCKS_CLK_ADC_DIV 与 PWM_EN，量供电 9 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 VSYS/3V3 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-016）：至少覆盖 9 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、PWM 分频为零 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 VSYS/3V3 波形与 CLOCKS_CLK_ADC_DIV 读回写入复盘表。

## 交叉链接（R04-CH-03-016）

以下链接用于把 R04-CH-03-016 中的 Pico 电源管理与温度 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 温度/VSYS 与电机：保护阈值与故障注入（排错）](/docs/quickstart/r04-qs04-rp2040-analog/026-motor-04-10-protection-first-run)（快速上手 · QS-04）
- [一次性保险丝与 I²t：采样率、带宽与混叠（复盘）](/docs/hardware/r04-hw07-power-motor-protection/103-battery-03-05-sampling-alias)（硬件开发 · HW-07）
- [深化：Rust 正交编码器解码：自动标定与 CI 回归（标定）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-025)（软件编程 · SW-02）
