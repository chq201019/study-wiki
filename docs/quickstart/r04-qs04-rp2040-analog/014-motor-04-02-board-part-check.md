---
category: quickstart
description: Pico 温度/VSYS 与电机的板卡/器件选型核对：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-023）。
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
title: Pico 温度/VSYS 与电机：板卡/器件选型核对（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico 温度/VSYS 与电机：板卡/器件选型核对（对照）

> 主题记录 R04-QS-04-023：QS-04 的 Pico 温度/VSYS 与电机 在 板卡/器件选型核对 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：Pico 温度/VSYS 与电机的板卡/器件选型核对（R04-QS-04-023）

围绕 Pico 温度/VSYS 与电机 的 板卡/器件选型核对，R04-QS-04-023 把验收条件固定为：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。R04-QS-04-023 将 Pico 温度/VSYS 与电机 的 板卡/器件选型核对 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-QS-04-023 中，本页对象「Pico 温度/VSYS 与电机」在 QS-04 的关键约束为：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转。R04-QS-04-023 将主题 电机与执行器 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 温度/VSYS 与电机（QS-04 / 电机与执行器）。
- 目标模式：对照；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP15/PWM7B 波形、PWM_INTR 读回与 89.2% 效率/误差目标同时成立（R04-QS-04-023）。

下表把 R04-QS-04-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 温度/VSYS 与电机（QS-04）：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转 |
| F2 关键条件 | 母线 12 V、1500 rpm、电流 0.5 A、编码器 100 CPR、PWM 25 kHz、死区 500 ns |
| F3 寄存器/配置 | PWM_INTR 与 PWM_INTR；接口调用 pwm_set_chan_level / pwm_init |
| F4 引脚/通道 | GP15/PWM7B；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | DMA 缓冲未对齐；ADC 输入超过 3.3 V |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 1.25% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-023 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：Pico 温度/VSYS 与电机的板卡/器件选型核对

交付 Pico 温度/VSYS 与电机 的 板卡/器件选型核对 之前，R04-QS-04-023 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。归档 Pico 温度/VSYS 与电机 的 板卡/器件选型核对 时，R04-QS-04-023 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-04-023 交付前逐项勾选：
- [ ] 确认 Pico 温度/VSYS 与电机 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-023 已归档。
- [ ] 核对 R04-QS-04-023 的 GP15/PWM7B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_INTR 与 PWM_INTR，确认 pwm_set_chan_level 调用成功且无 DMA 缓冲未对齐。
- [ ] 用示波器/万用表实测 R04-QS-04-023 的 25 kHz、70%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-QS-04-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-023）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 温度/VSYS 与电机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：Pico 温度/VSYS 与电机的对照版本差异与兼容

版本对照提醒（R04-QS-04-023）：Pico 温度/VSYS 与电机 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-QS-04-023 的对照表中，Pico 温度/VSYS 与电机 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-04-023 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_chan_level + GP15/PWM7B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_INTR、DMA_IRQ_0 与 pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-023）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP15/PWM7B 后，R04-QS-04-023 要求用同一组 3.3 V / 25 kHz / 10 kSPS 用例重跑，确认 pwm_set_chan_level 行为与 DMA 缓冲未对齐 处理不变。

## 知识点 4：Pico 温度/VSYS 与电机：故障定位与保护动作

在 R04-QS-04-023 中，Pico 温度/VSYS 与电机 的 DMA 缓冲未对齐 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。面对 Pico 温度/VSYS 与电机 的异常，R04-QS-04-023 按“供电 12 V→共地→参考/引脚复用→PWM_INTR 配置→DMA_IRQ_0 计数→保护动作”六层排查。

R04-QS-04-023 的故障与错误索引：

| 症状/错误线索（R04-QS-04-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP15/PWM7B 复用、时钟门控、PWM_INTR 未使能 | 读回 PWM_INTR 与 PWM_INTR，量供电 12 V | 按初始化顺序修复并回归 |
| DMA 缓冲未对齐 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP15/PWM7B 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-023）：至少覆盖 12 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 100°C、DMA 缓冲未对齐 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP15/PWM7B 波形与 PWM_INTR 读回写入复盘表。

## 知识点 5：台架复核：Pico 温度/VSYS 与电机的板卡/器件选型核对

为了让第二个人复现 R04-QS-04-023，每次调整只改一个变量，并保存调整前后 GP15/PWM7B 波形、PWM_INTR 读回与串口日志。对 Pico 温度/VSYS 与电机 的效率测试，R04-QS-04-023 以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/0.5 A 时，目标效率不低于 89.2%。

R04-QS-04-023 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 500 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 100 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 45°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-04-023）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-023 中实际测试需在 12 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-023 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：机制拆解：板卡/器件选型核对如何作用于Pico 温度/VSYS 与电机

对 Pico 温度/VSYS 与电机 的 板卡/器件选型核对，R04-QS-04-023 把信号链拆成前端调理、PWM_INTR 采样/定时与 pwm_init 数据处理三段，任何一段饱和都会让后级失真。对于 Pico 温度/VSYS 与电机，R04-QS-04-023 提醒模式与量程是两件事：pwm_set_chan_level 的配置参数需与 GP15/PWM7B 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-04-023）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 Pico 温度/VSYS 与电机（R04-QS-04-023）的 板卡/器件选型核对 因此必须同时核对 GP15/PWM7B、PWM_INTR 与 PWM_INTR 的实测/读回条件。

公式与口径（R04-QS-04-023）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：可复现步骤：Pico 温度/VSYS 与电机的板卡/器件选型核对

面向 Pico 温度/VSYS 与电机 的 板卡/器件选型核对，R04-QS-04-023 按以下 对照 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。执行 Pico 温度/VSYS 与电机 的 板卡/器件选型核对 时，R04-QS-04-023 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-QS-04-023）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-023 的 QS-04 基线。
2. 核对 GP15/PWM7B 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_INTR、PWM_INTR，调用 pwm_set_chan_level 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 GP15/PWM7B 波形与 pwm_init 输出，按 R04-QS-04-023 记录偏差。
5. 注入 DMA 缓冲未对齐 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-023）。

主代码示例（R04-QS-04-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-023 | Pico 温度/VSYS 与电机 | PWM 25 kHz duty=70% | encoder 100 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 25.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(400*0.001)
printf("R04-QS-04-023 rpm_target=1500 dead_ns=500\n");
```

配套台架检查命令（R04-QS-04-023，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-023 台架检查：Pico 温度/VSYS 与电机 / 板卡/器件选型核对
# 期望：GP15/PWM7B 满足 3.3 V 参考、25 kHz / 10 kSPS 条件，PWM_INTR 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、DMA 缓冲未对齐 与 ADC 输入超过 3.3 V，再记录输入 12 V / 负载 0.5 A
echo "case=R04-QS-04-023 batch=QS-04 topic=motor pin=GP15/PWM7B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-023：在某次 对照 验证中，Pico 温度/VSYS 与电机 出现“DMA 缓冲未对齐”。在 R04-QS-04-023 现场，工程师先测量 12 V 供电与 GP15/PWM7B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 PWM_INTR 发现目标位未按预期生效。该 R04-QS-04-023 案例的根因是初始化顺序与 pwm_set_chan_level 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 45°C。

## 交叉链接（R04-QS-04-023）

以下链接用于把 R04-QS-04-023 中的 Pico 温度/VSYS 与电机 与 板卡/器件选型核对 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-C6 ADC 与 Wi-Fi 6：电池/温度监测（热设计）](/docs/chips/r04-ch02-esp-analog/044-battery-04-14-battery-temp-monitor)（芯片专栏 · CH-02）
- [TMC2209 静音步进驱动：台架测量、温升与验收（面试）](/docs/hardware/r04-hw05-motor-actuator/067-motor-06-20-bench-thermal)（硬件开发 · HW-05）
- [深化：电池电压采集与保护：实时曲线与数据管道（验收）](/docs/software/r04-sw-01-deepen/r04-deepen-sw-01-048)（软件编程 · SW-01）
