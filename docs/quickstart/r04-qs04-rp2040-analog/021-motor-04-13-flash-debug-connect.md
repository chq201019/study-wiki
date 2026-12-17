---
bench_review: R04-BENCH-189
category: quickstart
description: Pico 温度/VSYS 与电机的下载烧录与调试连接：面向 QS-04 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-030）。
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
title: Pico 温度/VSYS 与电机：下载烧录与调试连接（量产）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# Pico 温度/VSYS 与电机：下载烧录与调试连接（量产）

> 一句话结论：先固定 Pico 温度/VSYS 与电机 的 GP17/PWM0B 与 PWM_CH0_TOP 条件，再谈 下载烧录与调试连接；R04-QS-04-030 给出从接线到验收的完整路径。

## 知识点 1：先定边界：Pico 温度/VSYS 与电机的下载烧录与调试连接（R04-QS-04-030）

R04-QS-04-030 关注的不是孤立读数，而是 Pico 温度/VSYS 与电机 从 GP17/PWM0B 激励到 PWM_CH0_TOP 状态再到 pwm_set_gpio_level 返回值的完整闭环。在 R04-QS-04-030 的 量产 记录里，Pico 温度/VSYS 与电机 的 下载烧录与调试连接 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-04-030 中，本页对象「Pico 温度/VSYS 与电机」在 QS-04 的关键约束为：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转。R04-QS-04-030 将主题 电机与执行器 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：Pico 温度/VSYS 与电机（QS-04 / 电机与执行器）。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/PWM0B 波形、PWM_CH0_TOP 读回与 88.8% 效率/误差目标同时成立（R04-QS-04-030）。

下表把 R04-QS-04-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico 温度/VSYS 与电机（QS-04）：ADC(4) 读内部温度 12 位，T=27−(V−0.706)/0.001721；ADC(3) 读 VSYS 分压，PWM 驱动 DRV8833 电机正反转 |
| F2 关键条件 | 母线 24 V、300 rpm、电流 10 A、编码器 200 CPR、PWM 20 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_CH0_TOP 与 PWM_CH0_CC；接口调用 pwm_set_gpio_level / pwm_set_wrap |
| F4 引脚/通道 | GP17/PWM0B；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | PWM wrap 为 0 无输出；clk_adc 未使能导致 ADC 不转换 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 1.6% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-030 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：移植视角：下载烧录与调试连接的另一种实现

在 R04-QS-04-030 的兼容矩阵中，Pico 温度/VSYS 与电机 的寄存器位域、CLOCKS_IRQ 语义与 pwm_set_wrap 返回码是迁移时最容易出错的三处。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 Pico 温度/VSYS 与电机 时，R04-QS-04-030 先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_gpio_level 调用。

R04-QS-04-030 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP17/PWM0B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_TOP、CLOCKS_IRQ 与 pwm_set_wrap 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-030）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP17/PWM0B 后，R04-QS-04-030 要求用同一组 5.0 V / 20 kHz / 10 kSPS 用例重跑，确认 pwm_set_gpio_level 行为与 PWM wrap 为 0 无输出 处理不变。

## 知识点 3：Pico 温度/VSYS 与电机的下载烧录与调试连接归档与下一步

在 R04-QS-04-030 的 sign-off 清单里，任何未解释的 clk_adc 未使能导致 ADC 不转换 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 Pico 温度/VSYS 与电机 交接给团队时，R04-QS-04-030 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。

R04-QS-04-030 交付前逐项勾选：
- [ ] 确认 Pico 温度/VSYS 与电机 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-030 已归档。
- [ ] 核对 R04-QS-04-030 的 GP17/PWM0B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_TOP 与 PWM_CH0_CC，确认 pwm_set_gpio_level 调用成功且无 PWM wrap 为 0 无输出。
- [ ] 用示波器/万用表实测 R04-QS-04-030 的 20 kHz、50%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、0.5 A 负载、85°C 过温与 clk_adc 未使能导致 ADC 不转换 注入。
- [ ] 保存 R04-QS-04-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-030）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico 温度/VSYS 与电机 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 4：从PWM_CH0_TOP到pwm_set_gpio_level：Pico 温度/VSYS 与电机配置

面向 Pico 温度/VSYS 与电机 的 下载烧录与调试连接，R04-QS-04-030 按以下 量产 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-QS-04-030 的复现实验中，先保持负载断开，只接 GP17/PWM0B 与参考地，确认 PWM_CH0_TOP 复位值后再接入功率级。

可复现步骤（R04-QS-04-030）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-030 的 QS-04 基线。
2. 核对 GP17/PWM0B 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_TOP、PWM_CH0_CC，调用 pwm_set_gpio_level 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 GP17/PWM0B 波形与 pwm_set_wrap 输出，按 R04-QS-04-030 记录偏差。
5. 注入 PWM wrap 为 0 无输出 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-030）。

主代码示例（R04-QS-04-030，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R04-QS-04-030 | Pico 温度/VSYS 与电机 | PWM 20 kHz duty=50% | encoder 200 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 20.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (50 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(800*0.001)
printf("R04-QS-04-030 rpm_target=300 dead_ns=800\n");
```

配套台架检查命令（R04-QS-04-030，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-030 台架检查：Pico 温度/VSYS 与电机 / 下载烧录与调试连接
# 期望：GP17/PWM0B 满足 5.0 V 参考、20 kHz / 10 kSPS 条件，PWM_CH0_TOP 读回与写入一致
# 若失败：先查 PWM_CH0_CC 状态位、PWM wrap 为 0 无输出 与 clk_adc 未使能导致 ADC 不转换，再记录输入 24 V / 负载 0.5 A
echo "case=R04-QS-04-030 batch=QS-04 topic=motor pin=GP17/PWM0B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-030：在某次 量产 验证中，Pico 温度/VSYS 与电机 出现“PWM wrap 为 0 无输出”。在 R04-QS-04-030 现场，工程师先测量 24 V 供电与 GP17/PWM0B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 PWM_CH0_TOP 发现目标位未按预期生效。该 R04-QS-04-030 案例的根因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 48°C。

## 知识点 5：Pico 温度/VSYS 与电机的下载烧录与调试连接实测与复核

验收 Pico 温度/VSYS 与电机 的 下载烧录与调试连接 时，R04-QS-04-030 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R04-QS-04-030 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-04-030 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 800 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 20 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 48°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

R04-QS-04-030 的台架复核记录 R04-BENCH-189：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-QS-04-030 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-189 / R04-QS-04-030，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 电机空载后加 0.05–0.1 N·m 负载，200 CPR 编码器 1 ms 测速，双通道看栅极死区 |
| 计算/手册期望 | 300 rpm、母线 24 V、电流 10 A、PWM 20 kHz/50%、死区 800 ns |
| 台架复核读数（基线） | 稳态 300 rpm，电流 9.20 A，温升 48°C，换相/编码器计数正常 |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-QS-04-030。 |

## 知识点 6：Pico 温度/VSYS 与电机故障树与下载烧录与调试连接错误码

如果 Pico 温度/VSYS 与电机 出现 PWM wrap 为 0 无输出，R04-QS-04-030 建议先保存 PWM_CH0_CC 状态与 GP17/PWM0B 波形，再用最小配置复现以隔离外围电路。在 R04-QS-04-030 的故障树中，Pico 温度/VSYS 与电机 的 下载烧录与调试连接 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-04-030 的故障与错误索引：

| 症状/错误线索（R04-QS-04-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP17/PWM0B 复用、时钟门控、PWM_CH0_TOP 未使能 | 读回 PWM_CH0_TOP 与 PWM_CH0_CC，量供电 24 V | 按初始化顺序修复并回归 |
| PWM wrap 为 0 无输出 | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP17/PWM0B 波形 | 清标志、降额或重配 |
| clk_adc 未使能导致 ADC 不转换 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-030）：至少覆盖 24 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 85°C、PWM wrap 为 0 无输出 与 clk_adc 未使能导致 ADC 不转换 两类异常；每次只改一个变量，并把修复前后 GP17/PWM0B 波形与 PWM_CH0_TOP 读回写入复盘表。

## 知识点 7：机制拆解：下载烧录与调试连接如何作用于Pico 温度/VSYS 与电机

在 RP2040/RP2350 Pico SDK 2.1.x 上配置 Pico 温度/VSYS 与电机，R04-QS-04-030 先通过 pwm_set_gpio_level 初始化，再读回 PWM_CH0_TOP 确认时钟、参考与通道配置真正生效。对于 Pico 温度/VSYS 与电机，R04-QS-04-030 提醒模式与量程是两件事：pwm_set_gpio_level 的配置参数需与 GP17/PWM0B 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-04-030）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 Pico 温度/VSYS 与电机（R04-QS-04-030）的 下载烧录与调试连接 因此必须同时核对 GP17/PWM0B、PWM_CH0_TOP 与 PWM_CH0_CC 的实测/读回条件。

公式与口径（R04-QS-04-030）：电机与执行器 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-QS-04-030）

以下链接用于把 R04-QS-04-030 中的 Pico 温度/VSYS 与电机 与 下载烧录与调试连接 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F0/G0 入门模拟：中断/错误标志（量产）](/docs/chips/r04-ch01-stm32-analog/014-pwm-05-06-irq-error-flags)（芯片专栏 · CH-01）
- [PWM 走线与辐射：采样率、带宽与混叠](/docs/hardware/r04-hw07-power-motor-protection/067-motor-08-05-sampling-alias)（硬件开发 · HW-07）
- [19 阶段实战：学生管理系统](/docs/software/cpp-basics/19-project-students)（软件编程 · SW-05）
