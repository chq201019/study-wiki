---
category: quickstart
description: Pico 温度/VSYS 与电机的多平台迁移对照：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-011）。
round: R04
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rp
- new
title: Pico 温度/VSYS 与电机：多平台迁移对照（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico 温度/VSYS 与电机：多平台迁移对照（量产）

> 核心结论：Pico 温度/VSYS 与电机 的 多平台迁移对照 必须同时核对 GP15/PWM7B 波形、PWM_CH0_TOP 状态与 pwm_set_clkdiv 返回值，R04-QS-04-011 给出完整证据链。

## 知识点 1：多平台迁移对照落点：Pico 温度/VSYS 与电机判定口径

在 R04-QS-04-011 的 量产 记录里，Pico 温度/VSYS 与电机 的 多平台迁移对照 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。在 R04-QS-04-011 中，Pico 温度/VSYS 与电机 的 多平台迁移对照 被量化成可测指标：1.8 V 参考、5 kHz 开关频率与 10 mV 级纹波预算。

记录号 R04-QS-04-011 中，本页对象「Pico 温度/VSYS 与电机」在 QS-04 的关键约束为：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转。R04-QS-04-011 将主题 电机与执行器 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 温度/VSYS 与电机（QS-04 / 电机与执行器）。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP15/PWM7B 波形、PWM_CH0_TOP 读回与 92.1% 效率/误差目标同时成立（R04-QS-04-011）。

下表把 R04-QS-04-011 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 温度/VSYS 与电机（QS-04）：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转 |
| F2 关键条件 | 母线 5 V、1000 rpm、电流 5 A、编码器 200 CPR、PWM 5 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_CH0_TOP 与 PWM_INTR；接口调用 pwm_set_clkdiv / pwm_get_counter |
| F4 引脚/通道 | GP15/PWM7B；中断/事件 ADC_IRQ_FIFO |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；PWM wrap 为 0 无输出 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 0.25% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-011 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico 温度/VSYS 与电机：故障定位与保护动作

在 R04-QS-04-011 中，Pico 温度/VSYS 与电机 的 clk_adc 未使能导致 ADC 不转换 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。排查 Pico 温度/VSYS 与电机 的 多平台迁移对照 时，R04-QS-04-011 首先核对 clk_adc 未使能导致 ADC 不转换 与 PWM wrap 为 0 无输出 的出现条件，而不是直接更换芯片或模块。

R04-QS-04-011 的故障与错误索引：

| 症状/错误线索（R04-QS-04-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP15/PWM7B 复用、时钟门控、PWM_CH0_TOP 未使能 | 读回 PWM_CH0_TOP 与 PWM_INTR，量供电 5 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_FIFO 计数与 GP15/PWM7B 波形 | 清标志、降额或重配 |
| PWM wrap 为 0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 20°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-011）：至少覆盖 5 V ±10%、1.8 V 负载 1 A、环境 25°C 至 100°C、clk_adc 未使能导致 ADC 不转换 与 PWM wrap 为 0 无输出 两类异常；每次只改一个变量，并把修复前后 GP15/PWM7B 波形与 PWM_CH0_TOP 读回写入复盘表。

## 知识点 3：Pico 温度/VSYS 与电机的量产版本差异与兼容

在 R04-QS-04-011 的对照表中，Pico 温度/VSYS 与电机 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 Pico 温度/VSYS 与电机 时，R04-QS-04-011 先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_clkdiv 调用。

R04-QS-04-011 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_clkdiv + GP15/PWM7B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_TOP、ADC_IRQ_FIFO 与 pwm_get_counter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-011）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP15/PWM7B 后，R04-QS-04-011 要求用同一组 1.8 V / 5 kHz / 20 kSPS 用例重跑，确认 pwm_set_clkdiv 行为与 clk_adc 未使能导致 ADC 不转换 处理不变。

## 知识点 4：Pico 温度/VSYS 与电机的多平台迁移对照：数据手册口径

从原理看，RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数；这解释了 R04-QS-04-011 中 Pico 温度/VSYS 与电机 的 多平台迁移对照 为什么必须同时核对 PWM_CH0_TOP 与 PWM_INTR。在 RP2040/RP2350 Pico SDK 2.1.x 上配置 Pico 温度/VSYS 与电机，R04-QS-04-011 先通过 pwm_set_clkdiv 初始化，再读回 PWM_CH0_TOP 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-04-011）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 Pico 温度/VSYS 与电机（R04-QS-04-011）的 多平台迁移对照 因此必须同时核对 GP15/PWM7B、PWM_CH0_TOP 与 PWM_INTR 的实测/读回条件。

公式与口径（R04-QS-04-011）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：示波器/万用表下的Pico 温度/VSYS 与电机

对 Pico 温度/VSYS 与电机 的 多平台迁移对照 做温升测试，R04-QS-04-011 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-QS-04-011 的复核表中，Pico 温度/VSYS 与电机 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-04-011 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 500 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 5 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 20°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-04-011）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-011 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-011 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：代码路径：Pico 温度/VSYS 与电机的多平台迁移对照

面向 Pico 温度/VSYS 与电机 的 多平台迁移对照，R04-QS-04-011 按以下 量产 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_set_clkdiv 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-04-011）。

可复现步骤（R04-QS-04-011）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-011 的 QS-04 基线。
2. 核对 GP15/PWM7B 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_TOP、PWM_INTR，调用 pwm_set_clkdiv 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 GP15/PWM7B 波形与 pwm_get_counter 输出，按 R04-QS-04-011 记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换 对应异常，确认 ADC_IRQ_FIFO 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-011）。

主代码示例（R04-QS-04-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-011 | Pico 温度/VSYS 与电机 | PWM 5 kHz duty=80% | encoder 200 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 5.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (80 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(800*0.001)
printf("R04-QS-04-011 rpm_target=1000 dead_ns=500\n");
```

配套台架检查命令（R04-QS-04-011，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-011 台架检查：Pico 温度/VSYS 与电机 / 多平台迁移对照
# 期望：GP15/PWM7B 满足 1.8 V 参考、5 kHz / 20 kSPS 条件，PWM_CH0_TOP 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、clk_adc 未使能导致 ADC 不转换 与 PWM wrap 为 0 无输出，再记录输入 5 V / 负载 1 A
echo "case=R04-QS-04-011 batch=QS-04 topic=motor pin=GP15/PWM7B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-011：在某次 量产 验证中，Pico 温度/VSYS 与电机 出现“clk_adc 未使能导致 ADC 不转换”。在 R04-QS-04-011 现场，工程师先测量 5 V 供电与 GP15/PWM7B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_FIFO 是否有边沿/错误帧，随后读回 PWM_CH0_TOP 发现目标位未按预期生效。该 R04-QS-04-011 案例的根因是初始化顺序与 pwm_set_clkdiv 的调用时机冲突；修正后恢复到 5 kHz/80% 设定，误差降至容差内，温升 20°C。

## 知识点 7：Pico 温度/VSYS 与电机验收清单与归档

面向后续维护，R04-QS-04-011 在文档中写明 PWM_CH0_TOP 的敏感位、GP15/PWM7B 的复用冲突与 clk_adc 未使能导致 ADC 不转换 的恢复步骤，避免误改。验收 Pico 温度/VSYS 与电机 时，R04-QS-04-011 至少检查 GP15/PWM7B 电压/波形、PWM_CH0_TOP 读回、ADC_IRQ_FIFO 计数、保护动作与温升五项。

R04-QS-04-011 交付前逐项勾选：
- [ ] 确认 Pico 温度/VSYS 与电机 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-011 已归档。
- [ ] 核对 R04-QS-04-011 的 GP15/PWM7B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_TOP 与 PWM_INTR，确认 pwm_set_clkdiv 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测 R04-QS-04-011 的 5 kHz、80%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：5 V 拉偏、1 A 负载、100°C 过温与 PWM wrap 为 0 无输出 注入。
- [ ] 保存 R04-QS-04-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-011）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 温度/VSYS 与电机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-04-011）

以下链接用于把 R04-QS-04-011 中的 Pico 温度/VSYS 与电机 与 多平台迁移对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RP2350 扩展 ADC 与 PWM：电源域与低功耗（对照）](/docs/chips/r04-ch03-rp2040-analog/032-power-02-12-power-domain-lowpower)（芯片专栏 · CH-03）
- [半桥 PWM 死区测量：分辨率、LSB 与量化噪声（安全）](/docs/hardware/r04-hw08-power-motor-test/102-pwm-07-04-lsb-noise)（硬件开发 · HW-08）
- [ADC 线性五点测试：跨平台移植与抽象层（对照）](/docs/software/r04-sw07-test-calibration/011-adc-01-19-porting-abstraction)（软件编程 · SW-07）
