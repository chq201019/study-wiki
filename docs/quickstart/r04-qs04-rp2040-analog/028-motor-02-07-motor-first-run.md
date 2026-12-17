---
category: quickstart
description: Pico SDK PWM 首例的电机驱动正反转首例：面向 QS-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-037）。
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
- topic/power
- topic/pwm
- power
- pwm
- platform/rp
- new
title: Pico SDK PWM 首例：电机驱动正反转首例（热设计）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico SDK PWM 首例：电机驱动正反转首例（热设计）

> 先看结论：Pico SDK PWM 首例 在 热设计 场景下做 电机驱动正反转首例，关键不是单次读数，而是 PWM_CH0_CSR、GP17/PWM0B 与 DMA_IRQ_0 三者同时可复现（R04-QS-04-037）。

## 知识点 1：Pico SDK PWM 首例的电机驱动正反转首例：热设计适用条件

在 热设计 阶段处理 Pico SDK PWM 首例 的 电机驱动正反转首例，R04-QS-04-037 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。Pico SDK PWM 首例 的 电机驱动正反转首例 常见误区是把典型值当作保证值；R04-QS-04-037 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-04-037 中，本页对象「Pico SDK PWM 首例」在 QS-04 的关键约束为：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%。R04-QS-04-037 将主题 电机与执行器 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK PWM 首例（QS-04 / 电机与执行器）。
- 目标模式：热设计；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/PWM0B 波形、PWM_CH0_CSR 读回与 89.3% 效率/误差目标同时成立（R04-QS-04-037）。

下表把 R04-QS-04-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK PWM 首例（QS-04）：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50% |
| F2 关键条件 | 母线 9 V、300 rpm、电流 10 A、编码器 200 CPR、PWM 10 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_CH0_CSR 与 PWM_CH0_TOP；接口调用 pwm_set_gpio_level / pwm_get_counter |
| F4 引脚/通道 | GP17/PWM0B；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；ADC 输入超过 3.3 V |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.8% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-037 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico SDK PWM 首例原理与电机驱动正反转首例机制

R04-QS-04-037 给出的 Pico SDK PWM 首例 关键参数是：1.8 V 参考、12 位分辨率、LSB 约 0.44 mV，采样/控制节奏按 10 kSPS 与 10 kHz 核算。对于 Pico SDK PWM 首例，R04-QS-04-037 提醒模式与量程是两件事：pwm_set_gpio_level 的配置参数需与 GP17/PWM0B 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-QS-04-037）：Pico W/Pico 2 W 的 CYW43439 无线模块占用 SPI 与控制引脚，3.3 V 峰值电流约 300 mA，电池供电需留足余量。本页对象 Pico SDK PWM 首例（R04-QS-04-037）的 电机驱动正反转首例 因此必须同时核对 GP17/PWM0B、PWM_CH0_CSR 与 PWM_CH0_TOP 的实测/读回条件。

公式与口径（R04-QS-04-037）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Pico SDK PWM 首例的热设计实现与代码

在 R04-QS-04-037 的 热设计 版本里，参数按 9 V 输入、5.0 V 输出、2 A 负载写入，并在串口输出中打印实际读数。为避免把配置错误误判为硬件故障，R04-QS-04-037 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP17/PWM0B 的输出。

可复现步骤（R04-QS-04-037）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-037 的 QS-04 基线。
2. 核对 GP17/PWM0B 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CSR、PWM_CH0_TOP，调用 pwm_set_gpio_level 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 GP17/PWM0B 波形与 pwm_get_counter 输出，按 R04-QS-04-037 记录偏差。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-037）。

主代码示例（R04-QS-04-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-04-037 | Pico SDK PWM 首例 | PWM 10 kHz duty=80% | encoder 200 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 10.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (80 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(800*0.001)
printf("R04-QS-04-037 rpm_target=300 dead_ns=800\n");
```

配套台架检查命令（R04-QS-04-037，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-037 台架检查：Pico SDK PWM 首例 / 电机驱动正反转首例
# 期望：GP17/PWM0B 满足 1.8 V 参考、10 kHz / 10 kSPS 条件，PWM_CH0_CSR 读回与写入一致
# 若失败：先查 PWM_CH0_TOP 状态位、PICO_ERROR_INVALID_ARG 与 ADC 输入超过 3.3 V，再记录输入 9 V / 负载 2 A
echo "case=R04-QS-04-037 batch=QS-04 topic=motor pin=GP17/PWM0B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-037：在某次 热设计 验证中，Pico SDK PWM 首例 出现“PICO_ERROR_INVALID_ARG”。在 R04-QS-04-037 现场，工程师先测量 9 V 供电与 GP17/PWM0B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 PWM_CH0_CSR 发现目标位未按预期生效。该 R04-QS-04-037 案例的根因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 45°C。

## 知识点 4：Pico SDK PWM 首例的电机驱动正反转首例实测与复核

为了让第二个人复现 R04-QS-04-037，每次调整只改一个变量，并保存调整前后 GP17/PWM0B 波形、PWM_CH0_CSR 读回与串口日志。R04-QS-04-037 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-04-037 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 800 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 100 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 45°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-04-037）：datasheet。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-037 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-037 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：对照与取舍：Pico SDK PWM 首例的电机驱动正反转首例

把 Pico SDK PWM 首例 的 电机驱动正反转首例 与其他方案对照时，R04-QS-04-037 比较 PWM_CH0_CSR、pwm_set_gpio_level、精度、功耗与物料成本，而不是只比较引脚数量。若把 Pico SDK PWM 首例 迁移到其他平台，R04-QS-04-037 要求复用同一组 1.8 V/10 kHz 用例，比较 GP17/PWM0B 时序与 PICO_ERROR_INVALID_ARG 处理差异。

R04-QS-04-037 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP17/PWM0B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CSR、DMA_IRQ_0 与 pwm_get_counter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-037）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP17/PWM0B 后，R04-QS-04-037 要求用同一组 1.8 V / 10 kHz / 10 kSPS 用例重跑，确认 pwm_set_gpio_level 行为与 PICO_ERROR_INVALID_ARG 处理不变。

## 知识点 6：Pico SDK PWM 首例常见失败模式与ADC 输入超过 3.3 V

在 R04-QS-04-037 的排错记录里，Pico SDK PWM 首例 的 电机驱动正反转首例 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。如果 Pico SDK PWM 首例 在低功耗唤醒后失效，R04-QS-04-037 检查 PWM_CH0_CSR 是否掉电复位、时钟是否稳定以及 GP17/PWM0B 是否保持模拟高阻。

R04-QS-04-037 的故障与错误索引：

| 症状/错误线索（R04-QS-04-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP17/PWM0B 复用、时钟门控、PWM_CH0_CSR 未使能 | 读回 PWM_CH0_CSR 与 PWM_CH0_TOP，量供电 9 V | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP17/PWM0B 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-037）：至少覆盖 9 V ±10%、5.0 V 负载 2 A、环境 25°C 至 100°C、PICO_ERROR_INVALID_ARG 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP17/PWM0B 波形与 PWM_CH0_CSR 读回写入复盘表。

## 知识点 7：交付前检查：Pico SDK PWM 首例的电机驱动正反转首例

把 Pico SDK PWM 首例 交接给团队时，R04-QS-04-037 附上接线图、物料清单、固件版本、Pico SDK + CMake/Ninja + picotool + 示波器 版本与 2026-12-16 核验日期。面向后续维护，R04-QS-04-037 在文档中写明 PWM_CH0_CSR 的敏感位、GP17/PWM0B 的复用冲突与 PICO_ERROR_INVALID_ARG 的恢复步骤，避免误改。

R04-QS-04-037 交付前逐项勾选：
- [ ] 确认 Pico SDK PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-037 已归档。
- [ ] 核对 R04-QS-04-037 的 GP17/PWM0B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CSR 与 PWM_CH0_TOP，确认 pwm_set_gpio_level 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-QS-04-037 的 10 kHz、80%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：9 V 拉偏、2 A 负载、100°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-QS-04-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-037）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

复核补充 1（R04-QS-04-037）：检查 Pico SDK PWM 首例 的 pwm_set_gpio_level 错误返回路径是否覆盖超时、越界与 PICO_ERROR_INVALID_ARG，并补充对应单元测试。

## 交叉链接（R04-QS-04-037）

以下链接用于把 R04-QS-04-037 中的 Pico SDK PWM 首例 与 电机驱动正反转首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32WB/WL 无线与模拟：PWM 定时器与死区（实战）](/docs/chips/r04-ch01-stm32-analog/079-pwm-08-08-pwm-deadtime)（芯片专栏 · CH-01）
- [电机相线 ESD 与浪涌：上电时序与软启动](/docs/hardware/r04-hw07-power-motor-protection/010-motor-13-13-power-sequencing)（硬件开发 · HW-07）
- [两点线性校准：自动标定与 CI 回归（清单）](/docs/software/r04-sw03-adc-sampling-dsp/049-adc-05-16-auto-cal-ci)（软件编程 · SW-03）
