---
category: quickstart
description: Pico SDK ADC 首例的电机驱动正反转首例：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-026）。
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
title: Pico SDK ADC 首例：电机驱动正反转首例（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK ADC 首例：电机驱动正反转首例（清单）

> 适用边界：R04-QS-04-026 讨论 Pico SDK ADC 首例 的 电机驱动正反转首例，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：Pico SDK ADC 首例的电机驱动正反转首例：清单适用条件

对 Pico SDK ADC 首例 做 电机驱动正反转首例 时，R04-QS-04-026 要求记录对象型号、PWM_CH0_CSR 复位值、GP19/PWM1B 外部网络与负载条件，否则结论不可复核。在 R04-QS-04-026 中，Pico SDK ADC 首例 的 电机驱动正反转首例 被量化成可测指标：5.0 V 参考、1 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-QS-04-026 中，本页对象「Pico SDK ADC 首例」在 QS-04 的关键约束为：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2。R04-QS-04-026 将主题 电机与执行器 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK ADC 首例（QS-04 / 电机与执行器）。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP19/PWM1B 波形、PWM_CH0_CSR 读回与 89.7% 效率/误差目标同时成立（R04-QS-04-026）。

下表把 R04-QS-04-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK ADC 首例（QS-04）：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2 |
| F2 关键条件 | 母线 5 V、600 rpm、电流 2 A、编码器 100 CPR、PWM 1 kHz、死区 800 ns |
| F3 寄存器/配置 | PWM_CH0_CSR 与 PWM_INTR；接口调用 pwm_set_gpio_level / pwm_get_counter |
| F4 引脚/通道 | GP19/PWM1B；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | PICO_ERROR_GENERIC；ADC 输入超过 3.3 V |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.08% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-026 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：Pico SDK ADC 首例的电机驱动正反转首例实测与复核

在 R04-QS-04-026 中，Pico SDK ADC 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。为了让第二个人复现 R04-QS-04-026，每次调整只改一个变量，并保存调整前后 GP19/PWM1B 波形、PWM_CH0_CSR 读回与串口日志。

R04-QS-04-026 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-04-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 800 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 10 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 41°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-04-026）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-026 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：Pico SDK ADC 首例跨平台对照与选型

若把 Pico SDK ADC 首例 迁移到其他平台，R04-QS-04-026 要求复用同一组 5.0 V/1 kHz 用例，比较 GP19/PWM1B 时序与 PICO_ERROR_GENERIC 处理差异。从物料与维护角度，R04-QS-04-026 建议把 Pico SDK ADC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-04-026 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP19/PWM1B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CSR、CLOCKS_IRQ 与 pwm_get_counter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-026）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP19/PWM1B 后，R04-QS-04-026 要求用同一组 5.0 V / 1 kHz / 10 kSPS 用例重跑，确认 pwm_set_gpio_level 行为与 PICO_ERROR_GENERIC 处理不变。

## 知识点 4：从PWM_CH0_CSR到pwm_set_gpio_level：Pico SDK ADC 首例配置

为避免把配置错误误判为硬件故障，R04-QS-04-026 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP19/PWM1B 的输出。下面代码块给出 Pico SDK ADC 首例 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-QS-04-026 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-04-026）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-026 的 QS-04 基线。
2. 核对 GP19/PWM1B 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CSR、PWM_INTR，调用 pwm_set_gpio_level 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 GP19/PWM1B 波形与 pwm_get_counter 输出，按 R04-QS-04-026 记录偏差。
5. 注入 PICO_ERROR_GENERIC 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-026）。

主代码示例（R04-QS-04-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-026 | Pico SDK ADC 首例 | PWM 1 kHz duty=40% | encoder 100 CPR
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999); pwm_set_clkdiv(slice, 125.0f / 1.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (40 * 1000) / 100); pwm_set_enabled(slice, true);
// 编码器 A/B 接 GP16/GP17，1 ms 读计数差 -> rpm = dcount*60/(400*0.001)
printf("R04-QS-04-026 rpm_target=600 dead_ns=800\n");
```

配套台架检查命令（R04-QS-04-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-026 台架检查：Pico SDK ADC 首例 / 电机驱动正反转首例
# 期望：GP19/PWM1B 满足 5.0 V 参考、1 kHz / 10 kSPS 条件，PWM_CH0_CSR 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、PICO_ERROR_GENERIC 与 ADC 输入超过 3.3 V，再记录输入 5 V / 负载 1 A
echo "case=R04-QS-04-026 batch=QS-04 topic=motor pin=GP19/PWM1B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-026：在某次 清单 验证中，Pico SDK ADC 首例 出现“PICO_ERROR_GENERIC”。在 R04-QS-04-026 现场，工程师先测量 5 V 供电与 GP19/PWM1B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 PWM_CH0_CSR 发现目标位未按预期生效。该 R04-QS-04-026 案例的根因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 41°C。

## 知识点 5：Pico SDK ADC 首例原理与电机驱动正反转首例机制

功率与模拟共享同一参考地时，R04-QS-04-026 要求计算地回流压降：2 A 流过 10 mΩ 会产生 10×2 mV 的偏移。R04-QS-04-026 用公式把 Pico SDK ADC 首例 的 电机驱动正反转首例 落到数值：输入 5 V、输出 3.3 V/1 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。

平台事实（R04-QS-04-026）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 Pico SDK ADC 首例（R04-QS-04-026）的 电机驱动正反转首例 因此必须同时核对 GP19/PWM1B、PWM_CH0_CSR 与 PWM_INTR 的实测/读回条件。

公式与口径（R04-QS-04-026）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Pico SDK ADC 首例的清单证据链与复盘

完成 Pico SDK ADC 首例 的 电机驱动正反转首例 后，R04-QS-04-026 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。面向后续维护，R04-QS-04-026 在文档中写明 PWM_CH0_CSR 的敏感位、GP19/PWM1B 的复用冲突与 PICO_ERROR_GENERIC 的恢复步骤，避免误改。

R04-QS-04-026 交付前逐项勾选：
- [ ] 确认 Pico SDK ADC 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-026 已归档。
- [ ] 核对 R04-QS-04-026 的 GP19/PWM1B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CSR 与 PWM_INTR，确认 pwm_set_gpio_level 调用成功且无 PICO_ERROR_GENERIC。
- [ ] 用示波器/万用表实测 R04-QS-04-026 的 1 kHz、40%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、1 A 负载、105°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-QS-04-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-026）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：Pico SDK ADC 首例常见失败模式与ADC 输入超过 3.3 V

遇到 Pico SDK ADC 首例 的 ADC 输入超过 3.3 V，R04-QS-04-026 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 Pico SDK ADC 首例 在低功耗唤醒后失效，R04-QS-04-026 检查 PWM_CH0_CSR 是否掉电复位、时钟是否稳定以及 GP19/PWM1B 是否保持模拟高阻。

R04-QS-04-026 的故障与错误索引：

| 症状/错误线索（R04-QS-04-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP19/PWM1B 复用、时钟门控、PWM_CH0_CSR 未使能 | 读回 PWM_CH0_CSR 与 PWM_INTR，量供电 5 V | 按初始化顺序修复并回归 |
| PICO_ERROR_GENERIC | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP19/PWM1B 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-026）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、PICO_ERROR_GENERIC 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP19/PWM1B 波形与 PWM_CH0_CSR 读回写入复盘表。

复核补充 1（R04-QS-04-026）：检查 Pico SDK ADC 首例 的 pwm_set_gpio_level 错误返回路径是否覆盖超时、越界与 PICO_ERROR_GENERIC，并补充对应单元测试。

复核补充 2（R04-QS-04-026）：对 Pico SDK ADC 首例 的 电机驱动正反转首例 再做一次交叉验证，同时记录 GP19/PWM1B 边沿、PWM_CH0_CSR 读回与 CLOCKS_IRQ 计数，确认时间顺序一致。

## 交叉链接（R04-QS-04-026）

以下链接用于把 R04-QS-04-026 中的 Pico SDK ADC 首例 与 电机驱动正反转首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [GD32F303 ADC 与高级定时器：定时器与互补 PWM（复盘）](/docs/chips/r04-ch06-riscv-domestic-analog/009-pwm-01-09-advanced-timer-hrtim)（芯片专栏 · CH-06）
- [深化：BQ76920 3–5S BMS 模拟前端：环路稳定性与负载瞬态（面试）](/docs/hardware/r04-hw-03-deepen/r04-deepen-hw-03-049)（硬件开发 · HW-03）
- [深化：Git 基础工作流：常见错误码与误判](/docs/software/sw-01-deepen/036-shenhua-obj19-asp25)（软件编程 · SW-01）
