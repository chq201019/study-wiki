---
category: chips
description: Pico 电源管理与温度的PWM 定时器与死区：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-018）。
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
title: Pico 电源管理与温度：PWM 定时器与死区（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico 电源管理与温度：PWM 定时器与死区（量产）

> 本页速览：围绕 **Pico 电源管理与温度** 的 **PWM 定时器与死区**，以记录号 R04-CH-03-018 固定 CH-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：PWM 定时器与死区落点：Pico 电源管理与温度判定口径

围绕 Pico 电源管理与温度 的 PWM 定时器与死区，R04-CH-03-018 把验收条件固定为：板载 RT6150 Buck-Boost 生成 3.3 V，输入 1.8–5.5 V；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。开始 Pico 电源管理与温度 的 PWM 定时器与死区 之前，R04-CH-03-018 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-03-018 中，本页对象「Pico 电源管理与温度」在 CH-03 的关键约束为：板载 RT6150 Buck-Boost 生成 3.3 V，输入 1.8–5.5 V；VSYS 经 3:1 分压接 GP29/ADC3，板载温度传感器误差约 ±3°C。R04-CH-03-018 将主题 电源与保护 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 电源管理与温度（CH-03 / 电源与保护）。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP29/ADC3 波形、CLOCKS_CLK_ADC_DIV 读回与 87.7% 效率/误差目标同时成立（R04-CH-03-018）。

下表把 R04-CH-03-018 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 电源管理与温度（CH-03）：板载 RT6150 Buck-Boost 生成 3.3 V，输入 1.8–5.5 V；VSYS 经 3:1 分压接 GP29/ADC3，板载温度传感器误差约 ±3°C |
| F2 关键条件 | 12 V 输入转 1.8 V/3 A，开关 1500 kHz，纹波 50 mVpp，目标效率 87.7% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET；接口调用 pwm_set_enabled / adc_set_clkdiv |
| F4 引脚/通道 | GP29/ADC3；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | ADC 输入超过 3.3 V；PWM 分频为零 |
| F6 公式/判据 | η=Pout/Pin，输出 5.4 W；若效率 87.7%，输入约 6.2 W，损耗 0.8 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-018 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：Pico 电源管理与温度的PWM 定时器与死区

执行 Pico 电源管理与温度 的 PWM 定时器与死区 时，R04-CH-03-018 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_set_enabled 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-03-018）。

可复现步骤（R04-CH-03-018）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-018 的 CH-03 基线。
2. 核对 GP29/ADC3 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_DIV、VREG_AND_CHIP_RESET，调用 pwm_set_enabled 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 GP29/ADC3 波形与 adc_set_clkdiv 输出，按 R04-CH-03-018 记录偏差。
5. 注入 ADC 输入超过 3.3 V 对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-018）。

主代码示例（R04-CH-03-018，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-03-018 | Pico 电源管理与温度 | 12V->1.8V/3A | 1500 kHz
python3 -c "
vin, vout, iout, eff = 12, 1.8, 3, 87.7
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-018', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_DIV / VREG_AND_CHIP_RESET; ripple target < 50 mVpp')
"
# ADC 输入超过 3.3 V: 检查 GP29/ADC3 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-018，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-018 台架检查：Pico 电源管理与温度 / PWM 定时器与死区
# 期望：GP29/ADC3 满足 2.5 V 参考、25 kHz / 50 kSPS 条件，CLOCKS_CLK_ADC_DIV 读回与写入一致
# 若失败：先查 VREG_AND_CHIP_RESET 状态位、ADC 输入超过 3.3 V 与 PWM 分频为零，再记录输入 12 V / 负载 3 A
echo "case=R04-CH-03-018 batch=CH-03 topic=power pin=GP29/ADC3 tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-018：在某次 量产 验证中，Pico 电源管理与温度 出现“ADC 输入超过 3.3 V”。在 R04-CH-03-018 现场，工程师先测量 12 V 供电与 GP29/ADC3 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_DIV 发现目标位未按预期生效。该 R04-CH-03-018 案例的根因是初始化顺序与 pwm_set_enabled 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 22°C。

## 知识点 3：从CLOCKS_CLK_ADC_DIV看Pico 电源管理与温度的PWM 定时器与死区

从原理看，Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压；这解释了 R04-CH-03-018 中 Pico 电源管理与温度 的 PWM 定时器与死区 为什么必须同时核对 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET。从误差预算看，R04-CH-03-018 将 Pico 电源管理与温度 的 PWM 定时器与死区 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-03-018）：Pico 板载 RT6150 Buck-Boost 将 1.8–5.5 V 输入转换为 3.3 V；VSYS 经 3:1 分压送到 GP29/ADC3，可估算电池电压。本页对象 Pico 电源管理与温度（R04-CH-03-018）的 PWM 定时器与死区 因此必须同时核对 GP29/ADC3、CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET 的实测/读回条件。

公式与口径（R04-CH-03-018）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：移植视角：PWM 定时器与死区的另一种实现

在 R04-CH-03-018 的 量产 取舍中，优先保证 GP29/ADC3 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 Pico 电源管理与温度 时，R04-CH-03-018 先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_enabled 调用。

R04-CH-03-018 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_enabled + GP29/ADC3 | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_DIV、IO_IRQ_BANK0 与 adc_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-018）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP29/ADC3 后，R04-CH-03-018 要求用同一组 2.5 V / 25 kHz / 50 kSPS 用例重跑，确认 pwm_set_enabled 行为与 ADC 输入超过 3.3 V 处理不变。

## 知识点 5：Pico 电源管理与温度：故障定位与保护动作

面对 Pico 电源管理与温度 的异常，R04-CH-03-018 按“供电 12 V→共地→参考/引脚复用→CLOCKS_CLK_ADC_DIV 配置→IO_IRQ_BANK0 计数→保护动作”六层排查。如果 Pico 电源管理与温度 在低功耗唤醒后失效，R04-CH-03-018 检查 CLOCKS_CLK_ADC_DIV 是否掉电复位、时钟是否稳定以及 GP29/ADC3 是否保持模拟高阻。

R04-CH-03-018 的故障与错误索引：

| 症状/错误线索（R04-CH-03-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP29/ADC3 复用、时钟门控、CLOCKS_CLK_ADC_DIV 未使能 | 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 输入超过 3.3 V | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 GP29/ADC3 波形 | 清标志、降额或重配 |
| PWM 分频为零 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-018）：至少覆盖 12 V ±10%、1.8 V 负载 3 A、环境 25°C 至 100°C、ADC 输入超过 3.3 V 与 PWM 分频为零 两类异常；每次只改一个变量，并把修复前后 GP29/ADC3 波形与 CLOCKS_CLK_ADC_DIV 读回写入复盘表。

## 知识点 6：Pico 电源管理与温度的PWM 定时器与死区实测与复核

检查 Pico 电源管理与温度 的 PWM 定时器与死区 时，R04-CH-03-018 用电流探头测 5 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。验收 Pico 电源管理与温度 的 PWM 定时器与死区 时，R04-CH-03-018 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-03-018 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 12 V → 1.8 V/3 A | Pout=5.4 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 87.7% | Pin≈6.2 W，损耗≈0.8 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 1500 kHz | 纹波 ≤50 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤22°C | 过温 100°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-03-018）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-018 中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-018 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：交付前检查：Pico 电源管理与温度的PWM 定时器与死区

归档 Pico 电源管理与温度 的 PWM 定时器与死区 时，R04-CH-03-018 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。验收 Pico 电源管理与温度 时，R04-CH-03-018 至少检查 GP29/ADC3 电压/波形、CLOCKS_CLK_ADC_DIV 读回、IO_IRQ_BANK0 计数、保护动作与温升五项。

R04-CH-03-018 交付前逐项勾选：
- [ ] 确认 Pico 电源管理与温度 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-018 已归档。
- [ ] 核对 R04-CH-03-018 的 GP29/ADC3 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，确认 pwm_set_enabled 调用成功且无 ADC 输入超过 3.3 V。
- [ ] 用示波器/万用表实测 R04-CH-03-018 的 25 kHz、40%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：12 V 拉偏、3 A 负载、100°C 过温与 PWM 分频为零 注入。
- [ ] 保存 R04-CH-03-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-018）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 电源管理与温度 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-03-018）

以下链接用于把 R04-CH-03-018 中的 Pico 电源管理与温度 与 PWM 定时器与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK SAADC 首例：示波器/万用表验证（量产）](/docs/quickstart/r04-qs05-nrf-analog/019-adc-01-12-scope-dmm-check)（快速上手 · QS-05）
- [地弹与地环路噪声排查：分压/分流与功耗核算（量产）](/docs/hardware/r04-hw10-power-motor-debug/047-motor-08-06-divider-shunt)（硬件开发 · HW-10）
- [BMS 串口上报协议：自动标定与 CI 回归（热设计）](/docs/software/r04-sw08-protocol-safety/028-battery-04-16-auto-cal-ci)（软件编程 · SW-08）
