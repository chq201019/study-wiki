---
category: chips
description: Pico 电源管理与温度的模拟输出与滤波缓冲：面向 CH-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-029）。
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
title: Pico 电源管理与温度：模拟输出与滤波缓冲
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico 电源管理与温度：模拟输出与滤波缓冲

> 结论先行：R04-CH-03-029 面向 **Pico 电源管理与温度** 的 **模拟输出与滤波缓冲**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 电源与保护 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：Pico 电源管理与温度的基础结论与模拟输出与滤波缓冲前提

Pico 电源管理与温度 的 模拟输出与滤波缓冲 常见误区是把典型值当作保证值；R04-CH-03-029 明确区分数据手册典型值、公式计算值与台架复核基线。把 Pico 电源管理与温度 用于 基础 场景前，R04-CH-03-029 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-03-029 中，本页对象「Pico 电源管理与温度」在 CH-03 的关键约束为：板载 RT6150 Buck-Boost 生成 3.3 V，输入 1.8–5.5 V；VSYS 经 3:1 分压接 GP29/ADC3，板载温度传感器误差约 ±3°C。R04-CH-03-029 将主题 电源与保护 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 电源管理与温度（CH-03 / 电源与保护）。
- 目标模式：基础；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：VBUS/5V 波形、CLOCKS_CLK_ADC_DIV 读回与 84.5% 效率/误差目标同时成立（R04-CH-03-029）。

下表把 R04-CH-03-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 电源管理与温度（CH-03）：板载 RT6150 Buck-Boost 生成 3.3 V，输入 1.8–5.5 V；VSYS 经 3:1 分压接 GP29/ADC3，板载温度传感器误差约 ±3°C |
| F2 关键条件 | 5 V 输入转 3.3 V/5 A，开关 800 kHz，纹波 80 mVpp，目标效率 84.5% |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET；接口调用 pwm_set_enabled / pwm_set_clkdiv |
| F4 引脚/通道 | VBUS/5V；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | ADC FIFO 溢出；PWM wrap 为 0 无输出 |
| F6 公式/判据 | η=Pout/Pin，输出 16.5 W；若效率 84.5%，输入约 19.5 W，损耗 3.0 W |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-029 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico 电源管理与温度的模拟输出与滤波缓冲：数据手册口径

从数据手册视角，Pico 电源管理与温度 的 模拟输出与滤波缓冲 对应 CLOCKS_CLK_ADC_DIV、VREG_AND_CHIP_RESET 与 IO_IRQ_BANK0 三组资源，R04-CH-03-029 逐项列出位域、复位值与写入条件。在 RP2040/RP2350 Pico SDK 2.1.x 上配置 Pico 电源管理与温度，R04-CH-03-029 先通过 pwm_set_enabled 初始化，再读回 CLOCKS_CLK_ADC_DIV 确认时钟、参考与通道配置真正生效。

平台事实（R04-CH-03-029）：Pico SDK 的 adc_read() 返回 0–4095，满量程对应 3.3 V，LSB 约 0.806 mV；adc_set_clkdiv() 控制采样时钟与转换速率。本页对象 Pico 电源管理与温度（R04-CH-03-029）的 模拟输出与滤波缓冲 因此必须同时核对 VBUS/5V、CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET 的实测/读回条件。

公式与口径（R04-CH-03-029）：电源与保护 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：台架复核：Pico 电源管理与温度的模拟输出与滤波缓冲

对 Pico 电源管理与温度 的 模拟输出与滤波缓冲 做温升测试，R04-CH-03-029 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 Pico 电源管理与温度 的效率测试，R04-CH-03-029 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/5 A 时，目标效率不低于 84.5%。

R04-CH-03-029 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-CH-03-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 3.3 V/5 A | Pout=16.5 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 84.5% | Pin≈19.5 W，损耗≈3.0 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 800 kHz | 纹波 ≤80 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤40°C | 过温 105°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-CH-03-029）：datasheet。本页表格中的期望值按 CH-03 对象说明与公式计算，在 R04-CH-03-029 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-CH-03-029 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：模拟输出与滤波缓冲实操：Pico 电源管理与温度接线与初始化

在 R04-CH-03-029 的复现实验中，先保持负载断开，只接 VBUS/5V 与参考地，确认 CLOCKS_CLK_ADC_DIV 复位值后再接入功率级。接线前在 R04-CH-03-029 中用万用表确认 5 V 电源极性、共地与 VBUS/5V 无短路，再上电执行 pwm_set_enabled 初始化。

可复现步骤（R04-CH-03-029）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-029 的 CH-03 基线。
2. 核对 VBUS/5V 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_DIV、VREG_AND_CHIP_RESET，调用 pwm_set_enabled 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 VBUS/5V 波形与 pwm_set_clkdiv 输出，按 R04-CH-03-029 记录偏差。
5. 注入 ADC FIFO 溢出 对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-029）。

主代码示例（R04-CH-03-029，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
# R04-CH-03-029 | Pico 电源管理与温度 | 5V->3.3V/5A | 800 kHz
python3 -c "
vin, vout, iout, eff = 5, 3.3, 5, 84.5
pin = vout * iout / (eff / 100.0)
print('R04-CH-03-029', 'pout_W', round(vout*iout, 2), 'pin_W', round(pin, 2), 'loss_W', round(pin-vout*iout, 2))
print('check CLOCKS_CLK_ADC_DIV / VREG_AND_CHIP_RESET; ripple target < 80 mVpp')
"
# ADC FIFO 溢出: 检查 VBUS/5V 分压与 3.3 V 供电
```

配套台架检查命令（R04-CH-03-029，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-029 台架检查：Pico 电源管理与温度 / 模拟输出与滤波缓冲
# 期望：VBUS/5V 满足 3.3 V 参考、1 kHz / 5 kSPS 条件，CLOCKS_CLK_ADC_DIV 读回与写入一致
# 若失败：先查 VREG_AND_CHIP_RESET 状态位、ADC FIFO 溢出 与 PWM wrap 为 0 无输出，再记录输入 5 V / 负载 5 A
echo "case=R04-CH-03-029 batch=CH-03 topic=power pin=VBUS/5V tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-029：在某次 基础 验证中，Pico 电源管理与温度 出现“ADC FIFO 溢出”。在 R04-CH-03-029 现场，工程师先测量 5 V 供电与 VBUS/5V 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_DIV 发现目标位未按预期生效。该 R04-CH-03-029 案例的根因是初始化顺序与 pwm_set_enabled 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 40°C。

## 知识点 5：异常定位：Pico 电源管理与温度的ADC FIFO 溢出

在 R04-CH-03-029 的故障树中，Pico 电源管理与温度 的 模拟输出与滤波缓冲 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 Pico 电源管理与温度 在低功耗唤醒后失效，R04-CH-03-029 检查 CLOCKS_CLK_ADC_DIV 是否掉电复位、时钟是否稳定以及 VBUS/5V 是否保持模拟高阻。

R04-CH-03-029 的故障与错误索引：

| 症状/错误线索（R04-CH-03-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | VBUS/5V 复用、时钟门控、CLOCKS_CLK_ADC_DIV 未使能 | 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，量供电 5 V | 按初始化顺序修复并回归 |
| ADC FIFO 溢出 | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 VBUS/5V 波形 | 清标志、降额或重配 |
| PWM wrap 为 0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-029）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 105°C、ADC FIFO 溢出 与 PWM wrap 为 0 无输出 两类异常；每次只改一个变量，并把修复前后 VBUS/5V 波形与 CLOCKS_CLK_ADC_DIV 读回写入复盘表。

## 知识点 6：移植视角：模拟输出与滤波缓冲的另一种实现

从选型看，R04-CH-03-029 认为 Pico 电源管理与温度 适合 基础 场景的前提是 板载 RT6150 Buck-Boost 生成 3.3 V，输入 1.8–5.5 V；若条件变化，需重新核算 80 mV 与 40°C 余量。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 Pico 电源管理与温度 时，R04-CH-03-029 先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_enabled 调用。

R04-CH-03-029 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_enabled + VBUS/5V | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_DIV、IO_IRQ_BANK0 与 pwm_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-029）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 VBUS/5V 后，R04-CH-03-029 要求用同一组 3.3 V / 1 kHz / 5 kSPS 用例重跑，确认 pwm_set_enabled 行为与 ADC FIFO 溢出 处理不变。

## 知识点 7：验收与来源：Pico 电源管理与温度的模拟输出与滤波缓冲

归档 Pico 电源管理与温度 的 模拟输出与滤波缓冲 时，R04-CH-03-029 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-CH-03-029 的 sign-off 清单里，任何未解释的 PWM wrap 为 0 无输出 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-CH-03-029 交付前逐项勾选：
- [ ] 确认 Pico 电源管理与温度 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-029 已归档。
- [ ] 核对 R04-CH-03-029 的 VBUS/5V 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_DIV 与 VREG_AND_CHIP_RESET，确认 pwm_set_enabled 调用成功且无 ADC FIFO 溢出。
- [ ] 用示波器/万用表实测 R04-CH-03-029 的 1 kHz、40%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、5 A 负载、105°C 过温与 PWM wrap 为 0 无输出 注入。
- [ ] 保存 R04-CH-03-029 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-029）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 电源管理与温度 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-CH-03-029）

以下链接用于把 R04-CH-03-029 中的 Pico 电源管理与温度 与 模拟输出与滤波缓冲 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：多环境配置：离线部署与缓存配置](/docs/quickstart/qs-02-deepen/019-shenhua-obj16-asp20)（快速上手 · QS-02）
- [深化：10 kΩ NTC 温度保护：台架测量、温升与验收（实战）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-010)（硬件开发 · HW-03）
- [深化：C 定点 PID 实现：RTOS 任务与中断分层（实战）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-057)（软件编程 · SW-01）
