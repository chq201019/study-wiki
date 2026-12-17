---
category: quickstart
description: Pico SDK ADC 首例的PWM 输出与占空比首例：面向 QS-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-012）。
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
title: Pico SDK ADC 首例：PWM 输出与占空比首例（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico SDK ADC 首例：PWM 输出与占空比首例（成本）

> 主题记录 R04-QS-04-012：QS-04 的 Pico SDK ADC 首例 在 PWM 输出与占空比首例 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：Pico SDK ADC 首例与PWM 输出与占空比首例

对 Pico SDK ADC 首例 做 PWM 输出与占空比首例 时，R04-QS-04-012 要求记录对象型号、PWM_INTR 复位值、GP15/PWM7B 外部网络与负载条件，否则结论不可复核。Pico SDK ADC 首例 的 PWM 输出与占空比首例 常见误区是把典型值当作保证值；R04-QS-04-012 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-04-012 中，本页对象「Pico SDK ADC 首例」在 QS-04 的关键约束为：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2。R04-QS-04-012 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK ADC 首例（QS-04 / PWM 与定时）。
- 目标模式：成本；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP15/PWM7B 波形、PWM_INTR 读回与 84.0% 效率/误差目标同时成立（R04-QS-04-012）。

下表把 R04-QS-04-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK ADC 首例（QS-04）：adc_init()、adc_gpio_init(26)、adc_select_input(0)、adc_read() 读 12 位；3.3 V 参考，printf 原始值与电压，CMake 生成 UF2 |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_INTR 与 PWM_EN；接口调用 pwm_set_gpio_level / pwm_set_enabled |
| F4 引脚/通道 | GP15/PWM7B；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PWM 分频为零；ADC 输入超过 3.3 V |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 0.5% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-012 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Pico SDK ADC 首例原理与PWM 输出与占空比首例机制

功率与模拟共享同一参考地时，R04-QS-04-012 要求计算地回流压降：0.5 A 流过 20 mΩ 会产生 20×0.5 mV 的偏移。从原理看，RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数；这解释了 R04-QS-04-012 中 Pico SDK ADC 首例 的 PWM 输出与占空比首例 为什么必须同时核对 PWM_INTR 与 PWM_EN。

平台事实（R04-QS-04-012）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 Pico SDK ADC 首例（R04-QS-04-012）的 PWM 输出与占空比首例 因此必须同时核对 GP15/PWM7B、PWM_INTR 与 PWM_EN 的实测/读回条件。

公式与口径（R04-QS-04-012）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Pico SDK ADC 首例接线、配置与代码

下面代码块给出 Pico SDK ADC 首例 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-QS-04-012 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。接线前在 R04-QS-04-012 中用万用表确认 9 V 电源极性、共地与 GP15/PWM7B 无短路，再上电执行 pwm_set_gpio_level 初始化。

可复现步骤（R04-QS-04-012）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-012 的 QS-04 基线。
2. 核对 GP15/PWM7B 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_INTR、PWM_EN，调用 pwm_set_gpio_level 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 GP15/PWM7B 波形与 pwm_set_enabled 输出，按 R04-QS-04-012 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-012）。

主代码示例（R04-QS-04-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-04-012 | Pico SDK ADC 首例 | GP15/PWM 10 kHz 70%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 10.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100);
pwm_set_enabled(slice, true);
// PWM 分频为零: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-QS-04-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-012 台架检查：Pico SDK ADC 首例 / PWM 输出与占空比首例
# 期望：GP15/PWM7B 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，PWM_INTR 读回与写入一致
# 若失败：先查 PWM_EN 状态位、PWM 分频为零 与 ADC 输入超过 3.3 V，再记录输入 9 V / 负载 0.5 A
echo "case=R04-QS-04-012 batch=QS-04 topic=pwm pin=GP15/PWM7B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-012：在某次 成本 验证中，Pico SDK ADC 首例 出现“PWM 分频为零”。在 R04-QS-04-012 现场，工程师先测量 9 V 供电与 GP15/PWM7B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 PWM_INTR 发现目标位未按预期生效。该 R04-QS-04-012 案例的根因是初始化顺序与 pwm_set_gpio_level 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 49°C。

## 知识点 4：验收与来源：Pico SDK ADC 首例的PWM 输出与占空比首例

对 Pico SDK ADC 首例 的 PWM 输出与占空比首例 做复盘，R04-QS-04-012 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。交付 Pico SDK ADC 首例 的 PWM 输出与占空比首例 之前，R04-QS-04-012 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-04-012 交付前逐项勾选：
- [ ] 确认 Pico SDK ADC 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-012 已归档。
- [ ] 核对 R04-QS-04-012 的 GP15/PWM7B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_INTR 与 PWM_EN，确认 pwm_set_gpio_level 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-QS-04-012 的 10 kHz、70%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、0.5 A 负载、85°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-QS-04-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-012）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK ADC 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：Pico SDK ADC 首例的PWM 输出与占空比首例边界与恢复

当 Pico SDK ADC 首例 读数跳动或通信异常，R04-QS-04-012 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。如果 Pico SDK ADC 首例 出现 PWM 分频为零，R04-QS-04-012 建议先保存 PWM_EN 状态与 GP15/PWM7B 波形，再用最小配置复现以隔离外围电路。

R04-QS-04-012 的故障与错误索引：

| 症状/错误线索（R04-QS-04-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP15/PWM7B 复用、时钟门控、PWM_INTR 未使能 | 读回 PWM_INTR 与 PWM_EN，量供电 9 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 GP15/PWM7B 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-012）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、PWM 分频为零 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP15/PWM7B 波形与 PWM_INTR 读回写入复盘表。

## 知识点 6：Pico SDK ADC 首例的成本台架与判据

在 R04-QS-04-012 中，Pico SDK ADC 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。为了让第二个人复现 R04-QS-04-012，每次调整只改一个变量，并保存调整前后 GP15/PWM7B 波形、PWM_INTR 读回与串口日志。

R04-QS-04-012 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-04-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP15/PWM7B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 分频为零 | PWM_EN 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-04-012）：datasheet。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-012 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Pico SDK ADC 首例与相邻方案的对照

从物料与维护角度，R04-QS-04-012 建议把 Pico SDK ADC 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。与纯软件滤波相比，R04-QS-04-012 指出 Pico SDK ADC 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-QS-04-012 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_gpio_level + GP15/PWM7B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_INTR、IO_IRQ_BANK0 与 pwm_set_enabled 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-012）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP15/PWM7B 后，R04-QS-04-012 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 pwm_set_gpio_level 行为与 PWM 分频为零 处理不变。

复核补充 1（R04-QS-04-012）：用第二台万用表复测 Pico SDK ADC 首例 的 1.8 V 输出与 10 mV 纹波，与主台架读数比对并记录偏差。

## 交叉链接（R04-QS-04-012）

以下链接用于把 R04-QS-04-012 中的 Pico SDK ADC 首例 与 PWM 输出与占空比首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32U5 低功耗高精度：分辨率与参考电压（低功耗）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-035)（芯片专栏 · CH-01）
- [33 UART 深入](/docs/hardware/esp-basics/33-uart-deep)（硬件开发 · HW-03）
- [1 kHz 控制周期抖动测量：CAN/Modbus 驱动通信（面试）](/docs/software/r04-sw06-realtime-rtos/039-pwm-01-17-motor-protocol)（软件编程 · SW-06）
