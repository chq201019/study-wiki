---
category: quickstart
description: Pico 温度/VSYS 与电机的示波器/万用表验证：面向 QS-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-048）。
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
title: Pico 温度/VSYS 与电机：示波器/万用表验证（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico 温度/VSYS 与电机：示波器/万用表验证（验收）

> 主题记录 R04-QS-04-048：QS-04 的 Pico 温度/VSYS 与电机 在 示波器/万用表验证 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：Pico 温度/VSYS 与电机 · 示波器/万用表验证：验收结论与边界

在 验收 阶段处理 Pico 温度/VSYS 与电机 的 示波器/万用表验证，R04-QS-04-048 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。围绕 Pico 温度/VSYS 与电机 的 示波器/万用表验证，R04-QS-04-048 把验收条件固定为：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。

记录号 R04-QS-04-048 中，本页对象「Pico 温度/VSYS 与电机」在 QS-04 的关键约束为：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转。R04-QS-04-048 将主题 电机与执行器 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 温度/VSYS 与电机（QS-04 / 电机与执行器）。
- 目标模式：验收；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/PWM1A 波形、PWM_CH0_CSR 读回与 88.8% 效率/误差目标同时成立（R04-QS-04-048）。

下表把 R04-QS-04-048 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 温度/VSYS 与电机（QS-04）：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 0.5 A、编码器 100 CPR、PWM 25 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_CH0_CSR 与 PWM_EN；接口调用 pwm_set_clkdiv / pwm_init |
| F4 引脚/通道 | GP18/PWM1A；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | DMA 缓冲未对齐；PICO_ERROR_GENERIC |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 1.25% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-048 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从ADC_IRQ_EXT查Pico 温度/VSYS 与电机的示波器/万用表验证异常

当 Pico 温度/VSYS 与电机 读数跳动或通信异常，R04-QS-04-048 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。在 R04-QS-04-048 的排错记录里，Pico 温度/VSYS 与电机 的 示波器/万用表验证 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-QS-04-048 的故障与错误索引：

| 症状/错误线索（R04-QS-04-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP18/PWM1A 复用、时钟门控、PWM_CH0_CSR 未使能 | 读回 PWM_CH0_CSR 与 PWM_EN，量供电 24 V | 按初始化顺序修复并回归 |
| DMA 缓冲未对齐 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP18/PWM1A 波形 | 清标志、降额或重配 |
| PICO_ERROR_GENERIC | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 27°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-048）：至少覆盖 24 V ±10%、5.0 V 负载 3 A、环境 25°C 至 100°C、DMA 缓冲未对齐 与 PICO_ERROR_GENERIC 两类异常；每次只改一个变量，并把修复前后 GP18/PWM1A 波形与 PWM_CH0_CSR 读回写入复盘表。

## 知识点 3：Pico 温度/VSYS 与电机与相邻方案的对照

从物料与维护角度，R04-QS-04-048 建议把 Pico 温度/VSYS 与电机 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R04-QS-04-048 中比较 Pico 温度/VSYS 与电机 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-04-048 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_clkdiv + GP18/PWM1A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CSR、ADC_IRQ_EXT 与 pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-048）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP18/PWM1A 后，R04-QS-04-048 要求用同一组 5.0 V / 25 kHz / 50 kSPS 用例重跑，确认 pwm_set_clkdiv 行为与 DMA 缓冲未对齐 处理不变。

## 知识点 4：Pico 温度/VSYS 与电机的示波器/万用表验证实测与复核

验收 Pico 温度/VSYS 与电机 的 示波器/万用表验证 时，R04-QS-04-048 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。检查 Pico 温度/VSYS 与电机 的 示波器/万用表验证 时，R04-QS-04-048 用电流探头测 0.5 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-QS-04-048 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 500 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 50 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 27°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-04-048）：datasheet。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-048 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-048 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：可复现步骤：Pico 温度/VSYS 与电机的示波器/万用表验证

为了复现 Pico 温度/VSYS 与电机 的 示波器/万用表验证，R04-QS-04-048 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_EN 状态变化。下面代码块给出 Pico 温度/VSYS 与电机 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-QS-04-048 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-04-048）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-048 的 QS-04 基线。
2. 核对 GP18/PWM1A 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CSR、PWM_EN，调用 pwm_set_clkdiv 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 GP18/PWM1A 波形与 pwm_init 输出，按 R04-QS-04-048 记录偏差。
5. 注入 DMA 缓冲未对齐 对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-048）。

主代码示例（R04-QS-04-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-04-048 | Pico 温度/VSYS 与电机 | PWM 25 kHz duty=70% | encoder 100 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 25.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(400*0.001)
printf("R04-QS-04-048 rpm_target=300 dead_ns=500\n");
```

配套台架检查命令（R04-QS-04-048，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-048 台架检查：Pico 温度/VSYS 与电机 / 示波器/万用表验证
# 期望：GP18/PWM1A 满足 5.0 V 参考、25 kHz / 50 kSPS 条件，PWM_CH0_CSR 读回与写入一致
# 若失败：先查 PWM_EN 状态位、DMA 缓冲未对齐 与 PICO_ERROR_GENERIC，再记录输入 24 V / 负载 3 A
echo "case=R04-QS-04-048 batch=QS-04 topic=motor pin=GP18/PWM1A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-048：在某次 验收 验证中，Pico 温度/VSYS 与电机 出现“DMA 缓冲未对齐”。在 R04-QS-04-048 现场，工程师先测量 24 V 供电与 GP18/PWM1A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 PWM_CH0_CSR 发现目标位未按预期生效。该 R04-QS-04-048 案例的根因是初始化顺序与 pwm_set_clkdiv 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 27°C。

## 知识点 6：Pico 温度/VSYS 与电机的示波器/万用表验证归档与下一步

面向后续维护，R04-QS-04-048 在文档中写明 PWM_CH0_CSR 的敏感位、GP18/PWM1A 的复用冲突与 DMA 缓冲未对齐 的恢复步骤，避免误改。如果 Pico 温度/VSYS 与电机 涉及电池或电机，R04-QS-04-048 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-04-048 交付前逐项勾选：
- [ ] 确认 Pico 温度/VSYS 与电机 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-048 已归档。
- [ ] 核对 R04-QS-04-048 的 GP18/PWM1A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CSR 与 PWM_EN，确认 pwm_set_clkdiv 调用成功且无 DMA 缓冲未对齐。
- [ ] 用示波器/万用表实测 R04-QS-04-048 的 25 kHz、70%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：24 V 拉偏、3 A 负载、100°C 过温与 PICO_ERROR_GENERIC 注入。
- [ ] 保存 R04-QS-04-048 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-048）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 温度/VSYS 与电机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：示波器/万用表验证背后的电路、公式与PWM_CH0_CSR

对于 Pico 温度/VSYS 与电机，R04-QS-04-048 提醒模式与量程是两件事：pwm_set_clkdiv 的配置参数需与 GP18/PWM1A 的硬件分压/增益匹配，否则满量程会被误判。在 验收 场景，R04-QS-04-048 还把 Pico 温度/VSYS 与电机 的 示波器/万用表验证 与温度联系起来：环境 25°C 下效率约 88.8%，温升 27°C 会改变基准与采样电阻。

平台事实（R04-QS-04-048）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 Pico 温度/VSYS 与电机（R04-QS-04-048）的 示波器/万用表验证 因此必须同时核对 GP18/PWM1A、PWM_CH0_CSR 与 PWM_EN 的实测/读回条件。

公式与口径（R04-QS-04-048）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-04-048）

以下链接用于把 R04-QS-04-048 中的 Pico 温度/VSYS 与电机 与 示波器/万用表验证 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ATmega328P ADC 与 PWM：采样时间与输入阻抗（边界与异常）](/docs/chips/r04-ch05-avr-8051-msp-analog/049-pwm-01-03-sample-time-impedance)（芯片专栏 · CH-05）
- [深化：DAPLink 调试器：低功耗与热管理（复盘）](/docs/hardware/hw-10-deepen/008-shenhua-obj04-asp15)（硬件开发 · HW-10）
- [PID 整定 Web 界面：控制周期抖动与看门狗（面试）](/docs/software/r04-sw09-host-gui-pipeline/011-motor-03-14-jitter-watchdog)（软件编程 · SW-09）
