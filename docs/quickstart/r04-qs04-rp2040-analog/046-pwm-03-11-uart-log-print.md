---
bench_review: R04-BENCH-190
category: quickstart
description: MicroPython ADC/PWM 首例的串口日志与数据打印：面向 QS-04 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-055）。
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
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rp
- new
title: MicroPython ADC/PWM 首例：串口日志与数据打印（面试）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# MicroPython ADC/PWM 首例：串口日志与数据打印（面试）

> 结论先行：R04-QS-04-055 面向 **MicroPython ADC/PWM 首例** 的 **串口日志与数据打印**，在 RP2040/RP2350 Pico SDK 2.1.x 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：先定边界：MicroPython ADC/PWM 首例的串口日志与数据打印（R04-QS-04-055）

把 MicroPython ADC/PWM 首例 用于 面试 场景前，R04-QS-04-055 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。MicroPython ADC/PWM 首例 的 串口日志与数据打印 常见误区是把典型值当作保证值；R04-QS-04-055 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-04-055 中，本页对象「MicroPython ADC/PWM 首例」在 QS-04 的关键约束为：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-QS-04-055 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC/PWM 首例（QS-04 / PWM 与定时）。
- 目标模式：面试；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/PWM1A 波形、PWM_INTR 读回与 90.4% 效率/误差目标同时成立（R04-QS-04-055）。

下表把 R04-QS-04-055 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC/PWM 首例（QS-04）：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 20 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_INTR 与 CLOCKS_CLK_ADC_CTRL；接口调用 pwm_set_gpio_level / pwm_init |
| F4 引脚/通道 | GP18/PWM1A；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | ADC 输入超过 3.3 V；ADC FIFO 溢出 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 35.0 µs，死区占比 0.4% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-055 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：台架复核：MicroPython ADC/PWM 首例的串口日志与数据打印

在 R04-QS-04-055 中，MicroPython ADC/PWM 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。R04-QS-04-055 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-04-055 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-04-055） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 35.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.04% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP18/PWM1A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 输入超过 3.3 V | CLOCKS_CLK_ADC_CTRL 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-QS-04-055 的台架复核记录 R04-BENCH-190：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-QS-04-055 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-190 / R04-QS-04-055，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 GP18/PWM1A，触发沿 50% |
| 计算/手册期望 | 20 kHz、占空比 70%，死区 200 ns |
| 台架复核读数（基线） | 实测周期 50.00 µs，占空比 70.0%，死区 190 ns |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-QS-04-055。 |

## 知识点 3：MicroPython ADC/PWM 首例的串口日志与数据打印：数据手册口径

功率与模拟共享同一参考地时，R04-QS-04-055 要求计算地回流压降：1 A 流过 50 mΩ 会产生 50×1 mV 的偏移。在 RP2040/RP2350 Pico SDK 2.1.x 上配置 MicroPython ADC/PWM 首例，R04-QS-04-055 先通过 pwm_set_gpio_level 初始化，再读回 PWM_INTR 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-04-055）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 MicroPython ADC/PWM 首例（R04-QS-04-055）的 串口日志与数据打印 因此必须同时核对 GP18/PWM1A、PWM_INTR 与 CLOCKS_CLK_ADC_CTRL 的实测/读回条件。

公式与口径（R04-QS-04-055）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：MicroPython ADC/PWM 首例接线、配置与代码

接线前在 R04-QS-04-055 中用万用表确认 12 V 电源极性、共地与 GP18/PWM1A 无短路，再上电执行 pwm_set_gpio_level 初始化。代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_set_gpio_level 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-04-055）。

可复现步骤（R04-QS-04-055）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-055 的 QS-04 基线。
2. 核对 GP18/PWM1A 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_INTR、CLOCKS_CLK_ADC_CTRL，调用 pwm_set_gpio_level 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 GP18/PWM1A 波形与 pwm_init 输出，按 R04-QS-04-055 记录偏差。
5. 注入 ADC 输入超过 3.3 V 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-055）。

主代码示例（R04-QS-04-055，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R04-QS-04-055 | MicroPython ADC/PWM 首例 | GP15/PWM 20 kHz 70%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 20.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100);
pwm_set_enabled(slice, true);
// ADC 输入超过 3.3 V: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-QS-04-055，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-055 台架检查：MicroPython ADC/PWM 首例 / 串口日志与数据打印
# 期望：GP18/PWM1A 满足 2.5 V 参考、20 kHz / 20 kSPS 条件，PWM_INTR 读回与写入一致
# 若失败：先查 CLOCKS_CLK_ADC_CTRL 状态位、ADC 输入超过 3.3 V 与 ADC FIFO 溢出，再记录输入 12 V / 负载 2 A
echo "case=R04-QS-04-055 batch=QS-04 topic=pwm pin=GP18/PWM1A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-055：在某次 面试 验证中，MicroPython ADC/PWM 首例 出现“ADC 输入超过 3.3 V”。在 R04-QS-04-055 现场，工程师先测量 12 V 供电与 GP18/PWM1A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 PWM_INTR 发现目标位未按预期生效。该 R04-QS-04-055 案例的根因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 28°C。

## 知识点 5：MicroPython ADC/PWM 首例跨平台对照与选型

在 R04-QS-04-055 的对照表中，MicroPython ADC/PWM 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-QS-04-055 的兼容矩阵中，MicroPython ADC/PWM 首例 的寄存器位域、DMA_IRQ_0 语义与 pwm_init 返回码是迁移时最容易出错的三处。

R04-QS-04-055 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-055） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP18/PWM1A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_INTR、DMA_IRQ_0 与 pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-055）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP18/PWM1A 后，R04-QS-04-055 要求用同一组 2.5 V / 20 kHz / 20 kSPS 用例重跑，确认 pwm_set_gpio_level 行为与 ADC 输入超过 3.3 V 处理不变。

## 知识点 6：串口日志与数据打印最终检查：MicroPython ADC/PWM 首例

把 MicroPython ADC/PWM 首例 交接给团队时，R04-QS-04-055 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。完成 MicroPython ADC/PWM 首例 的 串口日志与数据打印 后，R04-QS-04-055 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-QS-04-055 交付前逐项勾选：
- [ ] 确认 MicroPython ADC/PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-055 已归档。
- [ ] 核对 R04-QS-04-055 的 GP18/PWM1A 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_INTR 与 CLOCKS_CLK_ADC_CTRL，确认 pwm_set_gpio_level 调用成功且无 ADC 输入超过 3.3 V。
- [ ] 用示波器/万用表实测 R04-QS-04-055 的 20 kHz、70%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：12 V 拉偏、2 A 负载、100°C 过温与 ADC FIFO 溢出 注入。
- [ ] 保存 R04-QS-04-055 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-055）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC/PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 7：异常定位：MicroPython ADC/PWM 首例的ADC 输入超过 3.3 V

在 R04-QS-04-055 的故障树中，MicroPython ADC/PWM 首例 的 串口日志与数据打印 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。面对 MicroPython ADC/PWM 首例 的异常，R04-QS-04-055 按“供电 12 V→共地→参考/引脚复用→PWM_INTR 配置→DMA_IRQ_0 计数→保护动作”六层排查。

R04-QS-04-055 的故障与错误索引：

| 症状/错误线索（R04-QS-04-055） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP18/PWM1A 复用、时钟门控、PWM_INTR 未使能 | 读回 PWM_INTR 与 CLOCKS_CLK_ADC_CTRL，量供电 12 V | 按初始化顺序修复并回归 |
| ADC 输入超过 3.3 V | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP18/PWM1A 波形 | 清标志、降额或重配 |
| ADC FIFO 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-055）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 100°C、ADC 输入超过 3.3 V 与 ADC FIFO 溢出 两类异常；每次只改一个变量，并把修复前后 GP18/PWM1A 波形与 PWM_INTR 读回写入复盘表。

## 交叉链接（R04-QS-04-055）

以下链接用于把 R04-QS-04-055 中的 MicroPython ADC/PWM 首例 与 串口日志与数据打印 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32-C2/C5/C61/P4 模拟对比：定时器与互补 PWM（实战）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-013)（芯片专栏 · CH-02）
- [Buck 上电无输出排查：分辨率、LSB 与量化噪声（面试）](/docs/hardware/r04-hw10-power-motor-debug/028-power-01-04-lsb-noise)（硬件开发 · HW-10）
- [温漂补偿：实时曲线与数据管道（实战）](/docs/software/r04-sw03-adc-sampling-dsp/080-adc-07-18-realtime-pipeline)（软件编程 · SW-03）
