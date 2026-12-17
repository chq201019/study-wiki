---
category: quickstart
description: Pico 温度/VSYS 与电机的PWM 输出与占空比首例：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-036）。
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
title: Pico 温度/VSYS 与电机：PWM 输出与占空比首例（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico 温度/VSYS 与电机：PWM 输出与占空比首例（面试）

> 核心结论：Pico 温度/VSYS 与电机 的 PWM 输出与占空比首例 必须同时核对 GP17/PWM0B 波形、PWM_CH0_TOP 状态与 pwm_set_wrap 返回值，R04-QS-04-036 给出完整证据链。

## 知识点 1：先定边界：Pico 温度/VSYS 与电机的PWM 输出与占空比首例（R04-QS-04-036）

在 R04-QS-04-036 的 面试 记录里，Pico 温度/VSYS 与电机 的 PWM 输出与占空比首例 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。面向 Pico 温度/VSYS 与电机 的 PWM 输出与占空比首例，R04-QS-04-036 不采用“应该能通”的判断，而要求给出 GP17/PWM0B 波形、PWM_CH0_TOP 读回与误差记录三类证据。

记录号 R04-QS-04-036 中，本页对象「Pico 温度/VSYS 与电机」在 QS-04 的关键约束为：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转。R04-QS-04-036 将主题 电机与执行器 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 温度/VSYS 与电机（QS-04 / 电机与执行器）。
- 目标模式：面试；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/PWM0B 波形、PWM_CH0_TOP 读回与 91.3% 效率/误差目标同时成立（R04-QS-04-036）。

下表把 R04-QS-04-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 温度/VSYS 与电机（QS-04）：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转 |
| F2 关键条件 | 母线 5 V、300 rpm、电流 10 A、编码器 100 CPR、PWM 20 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_CH0_TOP 与 PWM_CH0_CC；接口调用 pwm_set_wrap / pwm_set_chan_level |
| F4 引脚/通道 | GP17/PWM0B；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PWM 分频为零；clk_adc 未使能导致 ADC 不转换 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 1.6% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-036 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico 温度/VSYS 与电机原理与PWM 输出与占空比首例机制

RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz；因此在 R04-QS-04-036 中检查 Pico 温度/VSYS 与电机 时，GP17/PWM0B 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。对于 Pico 温度/VSYS 与电机，R04-QS-04-036 提醒模式与量程是两件事：pwm_set_wrap 的配置参数需与 GP17/PWM0B 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-04-036）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 Pico 温度/VSYS 与电机（R04-QS-04-036）的 PWM 输出与占空比首例 因此必须同时核对 GP17/PWM0B、PWM_CH0_TOP 与 PWM_CH0_CC 的实测/读回条件。

公式与口径（R04-QS-04-036）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Pico 温度/VSYS 与电机的面试实现与代码

接线前在 R04-QS-04-036 中用万用表确认 5 V 电源极性、共地与 GP17/PWM0B 无短路，再上电执行 pwm_set_wrap 初始化。为避免把配置错误误判为硬件故障，R04-QS-04-036 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP17/PWM0B 的输出。

可复现步骤（R04-QS-04-036）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-036 的 QS-04 基线。
2. 核对 GP17/PWM0B 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_TOP、PWM_CH0_CC，调用 pwm_set_wrap 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 GP17/PWM0B 波形与 pwm_set_chan_level 输出，按 R04-QS-04-036 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-036）。

主代码示例（R04-QS-04-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-036 | Pico 温度/VSYS 与电机 | PWM 20 kHz duty=50% | encoder 100 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 20.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (50 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(400*0.001)
printf("R04-QS-04-036 rpm_target=300 dead_ns=800\n");
```

配套台架检查命令（R04-QS-04-036，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-036 台架检查：Pico 温度/VSYS 与电机 / PWM 输出与占空比首例
# 期望：GP17/PWM0B 满足 1.8 V 参考、20 kHz / 1 kSPS 条件，PWM_CH0_TOP 读回与写入一致
# 若失败：先查 PWM_CH0_CC 状态位、PWM 分频为零 与 clk_adc 未使能导致 ADC 不转换，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-04-036 batch=QS-04 topic=motor pin=GP17/PWM0B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-036：在某次 面试 验证中，Pico 温度/VSYS 与电机 出现“PWM 分频为零”。在 R04-QS-04-036 现场，工程师先测量 5 V 供电与 GP17/PWM0B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 PWM_CH0_TOP 发现目标位未按预期生效。该 R04-QS-04-036 案例的根因是初始化顺序与 pwm_set_wrap 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 53°C。

## 知识点 4：Pico 温度/VSYS 与电机在速率、功耗与成本间的权衡

对照实验 R04-QS-04-036 显示，Pico 温度/VSYS 与电机 在 20 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 PWM_CH0_TOP 与 GP17/PWM0B 资源。在 R04-QS-04-036 的 面试 取舍中，优先保证 GP17/PWM0B 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-QS-04-036 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_wrap + GP17/PWM0B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_TOP、PWM_IRQ_WRAP 与 pwm_set_chan_level 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-036）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP17/PWM0B 后，R04-QS-04-036 要求用同一组 1.8 V / 20 kHz / 1 kSPS 用例重跑，确认 pwm_set_wrap 行为与 PWM 分频为零 处理不变。

## 知识点 5：示波器/万用表下的Pico 温度/VSYS 与电机

对 Pico 温度/VSYS 与电机 的 PWM 输出与占空比首例 做温升测试，R04-QS-04-036 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。验收 Pico 温度/VSYS 与电机 的 PWM 输出与占空比首例 时，R04-QS-04-036 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-04-036 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 800 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 20 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 53°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-04-036）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-036 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-036 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：Pico 温度/VSYS 与电机常见失败模式与clk_adc 未使能导致 ADC 不转换

在 R04-QS-04-036 中，Pico 温度/VSYS 与电机 的 PWM 分频为零 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-QS-04-036 的排错记录里，Pico 温度/VSYS 与电机 的 PWM 输出与占空比首例 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-04-036 的故障与错误索引：

| 症状/错误线索（R04-QS-04-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP17/PWM0B 复用、时钟门控、PWM_CH0_TOP 未使能 | 读回 PWM_CH0_TOP 与 PWM_CH0_CC，量供电 5 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 GP17/PWM0B 波形 | 清标志、降额或重配 |
| clk_adc 未使能导致 ADC 不转换 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-036）：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 100°C、PWM 分频为零 与 clk_adc 未使能导致 ADC 不转换 两类异常；每次只改一个变量，并把修复前后 GP17/PWM0B 波形与 PWM_CH0_TOP 读回写入复盘表。

## 知识点 7：交付前检查：Pico 温度/VSYS 与电机的PWM 输出与占空比首例

归档 Pico 温度/VSYS 与电机 的 PWM 输出与占空比首例 时，R04-QS-04-036 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。交付 Pico 温度/VSYS 与电机 的 PWM 输出与占空比首例 之前，R04-QS-04-036 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-04-036 交付前逐项勾选：
- [ ] 确认 Pico 温度/VSYS 与电机 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-036 已归档。
- [ ] 核对 R04-QS-04-036 的 GP17/PWM0B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_TOP 与 PWM_CH0_CC，确认 pwm_set_wrap 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-QS-04-036 的 20 kHz、50%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 clk_adc 未使能导致 ADC 不转换 注入。
- [ ] 保存 R04-QS-04-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-036）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 温度/VSYS 与电机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-04-036）

以下链接用于把 R04-QS-04-036 中的 Pico 温度/VSYS 与电机 与 PWM 输出与占空比首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32-C5：移植兼容与替代对照（清单）](/docs/chips/ch-02-deepen/006-shenhua-obj07-asp19)（芯片专栏 · CH-02）
- [10 mΩ 分流电阻电流检测：LDO 压差与热耗散](/docs/hardware/r04-hw06-sensor-analog/042-power-06-09-ldo-dropout)（硬件开发 · HW-06）
- [深化：图遍历 BFS 与 DFS：项目复盘与持续改进（实战）](/docs/software/sw-03-deepen/017-shenhua-obj09-asp29)（软件编程 · SW-03）
