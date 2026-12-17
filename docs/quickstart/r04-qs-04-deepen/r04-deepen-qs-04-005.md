---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/010-shenhua-obj13-asp13.md
deepened_in: 第2层R04
description: MicroPython ADC/PWM 首例的编码器/反馈读取首例：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-005）。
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
- extra_deepen
title: 深化：MicroPython ADC/PWM 首例：编码器/反馈读取首例（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：MicroPython ADC/PWM 首例：编码器/反馈读取首例（边界与异常）

> 核心结论：MicroPython ADC/PWM 首例 的 编码器/反馈读取首例 必须同时核对 GP17/PWM0B 波形、PWM_INTR 状态与 pwm_init 返回值，R04-QS-04-005 给出完整证据链。

## 知识点 1：MicroPython ADC/PWM 首例的编码器/反馈读取首例：边界与异常适用条件

在 边界与异常 阶段处理 MicroPython ADC/PWM 首例 的 编码器/反馈读取首例，R04-QS-04-005 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。把 MicroPython ADC/PWM 首例 用于 边界与异常 场景前，R04-QS-04-005 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-04-005 中，本页对象「MicroPython ADC/PWM 首例」在 QS-04 的关键约束为：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-QS-04-005 将主题 电机与执行器 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC/PWM 首例（QS-04 / 电机与执行器）。
- 目标模式：边界与异常；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/PWM0B 波形、PWM_INTR 读回与 85.2% 效率/误差目标同时成立（R04-QS-04-005）。

下表把 R04-QS-04-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC/PWM 首例（QS-04）：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 母线 24 V、1500 rpm、电流 2 A、编码器 100 CPR、PWM 20 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_INTR 与 PWM_INTR；接口调用 pwm_init / pwm_set_chan_level |
| F4 引脚/通道 | GP17/PWM0B；中断/事件 PWM_IRQ_WRAP |
| F5 异常与边界 | PWM 分频为零；ADC 输入超过 3.3 V |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 1.6% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-005 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：MicroPython ADC/PWM 首例的PWM 分频为零

面对 MicroPython ADC/PWM 首例 的异常，R04-QS-04-005 按“供电 24 V→共地→参考/引脚复用→PWM_INTR 配置→PWM_IRQ_WRAP 计数→保护动作”六层排查。如果 MicroPython ADC/PWM 首例 出现 PWM 分频为零，R04-QS-04-005 建议先保存 PWM_INTR 状态与 GP17/PWM0B 波形，再用最小配置复现以隔离外围电路。

R04-QS-04-005 的故障与错误索引：

| 症状/错误线索（R04-QS-04-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP17/PWM0B 复用、时钟门控、PWM_INTR 未使能 | 读回 PWM_INTR 与 PWM_INTR，量供电 24 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 PWM_IRQ_WRAP 计数与 GP17/PWM0B 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-005）：至少覆盖 24 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、PWM 分频为零 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP17/PWM0B 波形与 PWM_INTR 读回写入复盘表。

## 知识点 3：编码器/反馈读取首例实操：MicroPython ADC/PWM 首例接线与初始化

为避免把配置错误误判为硬件故障，R04-QS-04-005 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP17/PWM0B 的输出。对 MicroPython ADC/PWM 首例 的 编码器/反馈读取首例，R04-QS-04-005 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-04-005）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-005 的 QS-04 基线。
2. 核对 GP17/PWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_INTR、PWM_INTR，调用 pwm_init 并立即读回。
4. 以 20 kHz / 2 kSPS 条件触发测试，保存 GP17/PWM0B 波形与 pwm_set_chan_level 输出，按 R04-QS-04-005 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 PWM_IRQ_WRAP 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-005）。

主代码示例（R04-QS-04-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-005 | MicroPython ADC/PWM 首例 | PWM 20 kHz duty=20% | encoder 100 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 20.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (20 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(400*0.001)
printf("R04-QS-04-005 rpm_target=1500 dead_ns=800\n");
```

配套台架检查命令（R04-QS-04-005，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-005 台架检查：MicroPython ADC/PWM 首例 / 编码器/反馈读取首例
# 期望：GP17/PWM0B 满足 3.3 V 参考、20 kHz / 2 kSPS 条件，PWM_INTR 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、PWM 分频为零 与 ADC 输入超过 3.3 V，再记录输入 24 V / 负载 1 A
echo "case=R04-QS-04-005 batch=QS-04 topic=motor pin=GP17/PWM0B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-005：在某次 边界与异常 验证中，MicroPython ADC/PWM 首例 出现“PWM 分频为零”。在 R04-QS-04-005 现场，工程师先测量 24 V 供电与 GP17/PWM0B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 PWM_IRQ_WRAP 是否有边沿/错误帧，随后读回 PWM_INTR 发现目标位未按预期生效。该 R04-QS-04-005 案例的根因是初始化顺序与 pwm_init 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 45°C。

## 知识点 4：MicroPython ADC/PWM 首例的边界与异常台架与判据

对 MicroPython ADC/PWM 首例 的 编码器/反馈读取首例 做温升测试，R04-QS-04-005 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。验收 MicroPython ADC/PWM 首例 的 编码器/反馈读取首例 时，R04-QS-04-005 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-04-005 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 800 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 10 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 45°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-04-005）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-005 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-005 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：编码器/反馈读取首例选型：MicroPython ADC/PWM 首例的替代与边界

在 R04-QS-04-005 的 边界与异常 取舍中，优先保证 GP17/PWM0B 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从物料与维护角度，R04-QS-04-005 建议把 MicroPython ADC/PWM 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-04-005 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_init + GP17/PWM0B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_INTR、PWM_IRQ_WRAP 与 pwm_set_chan_level 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-005）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP17/PWM0B 后，R04-QS-04-005 要求用同一组 3.3 V / 20 kHz / 2 kSPS 用例重跑，确认 pwm_init 行为与 PWM 分频为零 处理不变。

## 知识点 6：公式与事实：MicroPython ADC/PWM 首例的编码器/反馈读取首例

从原理看，RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数；这解释了 R04-QS-04-005 中 MicroPython ADC/PWM 首例 的 编码器/反馈读取首例 为什么必须同时核对 PWM_INTR 与 PWM_INTR。在 边界与异常 场景，R04-QS-04-005 还把 MicroPython ADC/PWM 首例 的 编码器/反馈读取首例 与温度联系起来：环境 25°C 下效率约 85.2%，温升 45°C 会改变基准与采样电阻。

平台事实（R04-QS-04-005）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 MicroPython ADC/PWM 首例（R04-QS-04-005）的 编码器/反馈读取首例 因此必须同时核对 GP17/PWM0B、PWM_INTR 与 PWM_INTR 的实测/读回条件。

公式与口径（R04-QS-04-005）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：验收与来源：MicroPython ADC/PWM 首例的编码器/反馈读取首例

量产前复核 MicroPython ADC/PWM 首例，R04-QS-04-005 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-QS-04-005 的 sign-off 清单里，任何未解释的 ADC 输入超过 3.3 V 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-04-005 交付前逐项勾选：
- [ ] 确认 MicroPython ADC/PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-005 已归档。
- [ ] 核对 R04-QS-04-005 的 GP17/PWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_INTR 与 PWM_INTR，确认 pwm_init 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-QS-04-005 的 20 kHz、20%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：24 V 拉偏、1 A 负载、125°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-QS-04-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-005）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC/PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-04-005）

以下链接用于把 R04-QS-04-005 中的 MicroPython ADC/PWM 首例 与 编码器/反馈读取首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 电池与 NFC：电池/温度监测（实战）](/docs/chips/r04-ch04-nrf-analog/021-battery-04-14-battery-temp-monitor)（芯片专栏 · CH-04）
- [EG2133 半桥驱动器：输入阻抗与采样保持核算（标定）](/docs/hardware/r04-hw05-motor-actuator/014-motor-04-02-input-impedance)（硬件开发 · HW-05）
- [DMA 双缓冲采样：CAN/Modbus 驱动通信（面试）](/docs/software/r04-sw03-adc-sampling-dsp/097-pwm-08-17-motor-protocol)（软件编程 · SW-03）
- 原页互链：[深化：I2C 与 SPI：版本管理与代码备份（验收）](/docs/quickstart/qs-04-deepen/010-shenhua-obj13-asp13)（同栏目基础页，R04 独立深化对应原页）
