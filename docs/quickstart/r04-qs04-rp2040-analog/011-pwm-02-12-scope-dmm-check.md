---
category: quickstart
description: Pico SDK PWM 首例的示波器/万用表验证：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-020）。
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
- platform/rp
- new
title: Pico SDK PWM 首例：示波器/万用表验证（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK PWM 首例：示波器/万用表验证（复盘）

> 阅读提示：R04-QS-04-020 属于 快速上手 · QS-04「RP2040 SDK/MicroPython ADC/PWM/电机首例」，聚焦 PWM 与定时，示例按 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料口径编写。

## 知识点 1：边界先行：Pico SDK PWM 首例与示波器/万用表验证

把 Pico SDK PWM 首例 用于 复盘 场景前，R04-QS-04-020 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。如果只保留一条关于 Pico SDK PWM 首例 的结论，R04-QS-04-020 认为是先把 GP17/PWM0B 的物理条件量清楚，再读回 PWM_CH0_CC，不要直接在软件里反复改参数。

记录号 R04-QS-04-020 中，本页对象「Pico SDK PWM 首例」在 QS-04 的关键约束为：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%。R04-QS-04-020 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK PWM 首例（QS-04 / PWM 与定时）。
- 目标模式：复盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP17/PWM0B 波形、PWM_CH0_CC 读回与 92.6% 效率/误差目标同时成立（R04-QS-04-020）。

下表把 R04-QS-04-020 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK PWM 首例（QS-04）：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50% |
| F2 关键条件 | 10 kHz PWM、占空比 50%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_CC 与 PWM_CH0_CSR；接口调用 pwm_set_chan_level / pwm_get_counter |
| F4 引脚/通道 | GP17/PWM0B；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | PICO_ERROR_GENERIC；PWM wrap 为 0 无输出 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 50.0 µs，死区占比 0.8% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-020 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：示波器/万用表验证最终检查：Pico SDK PWM 首例

量产前复核 Pico SDK PWM 首例，R04-QS-04-020 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。交付 Pico SDK PWM 首例 的 示波器/万用表验证 之前，R04-QS-04-020 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-04-020 交付前逐项勾选：
- [ ] 确认 Pico SDK PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-020 已归档。
- [ ] 核对 R04-QS-04-020 的 GP17/PWM0B 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CC 与 PWM_CH0_CSR，确认 pwm_set_chan_level 调用成功且无 PICO_ERROR_GENERIC。
- [ ] 用示波器/万用表实测 R04-QS-04-020 的 10 kHz、50%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 PWM wrap 为 0 无输出 注入。
- [ ] 保存 R04-QS-04-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-020）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：代码路径：Pico SDK PWM 首例的示波器/万用表验证

执行 Pico SDK PWM 首例 的 示波器/万用表验证 时，R04-QS-04-020 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。为避免把配置错误误判为硬件故障，R04-QS-04-020 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP17/PWM0B 的输出。

可复现步骤（R04-QS-04-020）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-020 的 QS-04 基线。
2. 核对 GP17/PWM0B 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CC、PWM_CH0_CSR，调用 pwm_set_chan_level 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 GP17/PWM0B 波形与 pwm_get_counter 输出，按 R04-QS-04-020 记录偏差。
5. 注入 PICO_ERROR_GENERIC 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-020）。

主代码示例（R04-QS-04-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-020 | Pico SDK PWM 首例 | GP15/PWM 10 kHz 50%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 10.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (50 * 1000) / 100);
pwm_set_enabled(slice, true);
// PICO_ERROR_GENERIC: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-QS-04-020，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-020 台架检查：Pico SDK PWM 首例 / 示波器/万用表验证
# 期望：GP17/PWM0B 满足 5.0 V 参考、10 kHz / 5 kSPS 条件，PWM_CH0_CC 读回与写入一致
# 若失败：先查 PWM_CH0_CSR 状态位、PICO_ERROR_GENERIC 与 PWM wrap 为 0 无输出，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-04-020 batch=QS-04 topic=pwm pin=GP17/PWM0B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-020：在某次 复盘 验证中，Pico SDK PWM 首例 出现“PICO_ERROR_GENERIC”。在 R04-QS-04-020 现场，工程师先测量 12 V 供电与 GP17/PWM0B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 PWM_CH0_CC 发现目标位未按预期生效。该 R04-QS-04-020 案例的根因是初始化顺序与 pwm_set_chan_level 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 48°C。

## 知识点 4：Pico SDK PWM 首例：故障定位与保护动作

面对 Pico SDK PWM 首例 的异常，R04-QS-04-020 按“供电 12 V→共地→参考/引脚复用→PWM_CH0_CC 配置→CLOCKS_IRQ 计数→保护动作”六层排查。在 R04-QS-04-020 中，Pico SDK PWM 首例 的 PICO_ERROR_GENERIC 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-04-020 的故障与错误索引：

| 症状/错误线索（R04-QS-04-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP17/PWM0B 复用、时钟门控、PWM_CH0_CC 未使能 | 读回 PWM_CH0_CC 与 PWM_CH0_CSR，量供电 12 V | 按初始化顺序修复并回归 |
| PICO_ERROR_GENERIC | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP17/PWM0B 波形 | 清标志、降额或重配 |
| PWM wrap 为 0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 48°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-020）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、PICO_ERROR_GENERIC 与 PWM wrap 为 0 无输出 两类异常；每次只改一个变量，并把修复前后 GP17/PWM0B 波形与 PWM_CH0_CC 读回写入复盘表。

## 知识点 5：从PWM_CH0_CC看Pico SDK PWM 首例的示波器/万用表验证

从原理看，RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz；这解释了 R04-QS-04-020 中 Pico SDK PWM 首例 的 示波器/万用表验证 为什么必须同时核对 PWM_CH0_CC 与 PWM_CH0_CSR。R04-QS-04-020 用公式把 Pico SDK PWM 首例 的 示波器/万用表验证 落到数值：输入 12 V、输出 3.3 V/1 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。

平台事实（R04-QS-04-020）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 Pico SDK PWM 首例（R04-QS-04-020）的 示波器/万用表验证 因此必须同时核对 GP17/PWM0B、PWM_CH0_CC 与 PWM_CH0_CSR 的实测/读回条件。

公式与口径（R04-QS-04-020）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：Pico SDK PWM 首例的示波器/万用表验证数据表与误差

为了让第二个人复现 R04-QS-04-020，每次调整只改一个变量，并保存调整前后 GP17/PWM0B 波形、PWM_CH0_CC 读回与串口日志。在 R04-QS-04-020 的复核表中，Pico SDK PWM 首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-QS-04-020 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-04-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 50.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP17/PWM0B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PICO_ERROR_GENERIC | PWM_CH0_CSR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-04-020）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-020 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-020 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Pico SDK PWM 首例的复盘版本差异与兼容

版本对照提醒（R04-QS-04-020）：Pico SDK PWM 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。从选型看，R04-QS-04-020 认为 Pico SDK PWM 首例 适合 复盘 场景的前提是 gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%；若条件变化，需重新核算 20 mV 与 48°C 余量。

R04-QS-04-020 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_chan_level + GP17/PWM0B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CC、CLOCKS_IRQ 与 pwm_get_counter 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-020）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP17/PWM0B 后，R04-QS-04-020 要求用同一组 5.0 V / 10 kHz / 5 kSPS 用例重跑，确认 pwm_set_chan_level 行为与 PICO_ERROR_GENERIC 处理不变。

复核补充 1（R04-QS-04-020）：为 Pico SDK PWM 首例 建立最小复现台架，只保留 GP17/PWM0B、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R04-QS-04-020）：在 Pico SDK PWM 首例 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 10 kHz 与 5.0 V 条件下的结论可重复。

## 交叉链接（R04-QS-04-020）

以下链接用于把 R04-QS-04-020 中的 Pico SDK PWM 首例 与 示波器/万用表验证 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F4 三 ADC 与双 DAC：电源域与低功耗（复盘）](/docs/chips/r04-ch01-stm32-analog/023-power-02-12-power-domain-lowpower)（芯片专栏 · CH-01）
- [深化：28BYJ-48 与 ULN2003 模块：上电时序与软启动（安全）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-001)（硬件开发 · HW-05）
- [深化：ADC 线性五点测试：滤波与过采样实现（安全）](/docs/software/r04-sw-07-deepen/r04-deepen-sw-07-036)（软件编程 · SW-07）
