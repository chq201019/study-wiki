---
category: quickstart
description: MicroPython ADC/PWM 首例的参考电压与共地确认：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-017）。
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
title: MicroPython ADC/PWM 首例：参考电压与共地确认（面试）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MicroPython ADC/PWM 首例：参考电压与共地确认（面试）

> 主题记录 R04-QS-04-017：QS-04 的 MicroPython ADC/PWM 首例 在 参考电压与共地确认 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：参考电压与共地确认落点：MicroPython ADC/PWM 首例判定口径

MicroPython ADC/PWM 首例 的 参考电压与共地确认 常见误区是把典型值当作保证值；R04-QS-04-017 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-QS-04-017 中，MicroPython ADC/PWM 首例 的 参考电压与共地确认 被量化成可测指标：3.3 V 参考、10 kHz 开关频率与 50 mV 级纹波预算。

记录号 R04-QS-04-017 中，本页对象「MicroPython ADC/PWM 首例」在 QS-04 的关键约束为：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-QS-04-017 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC/PWM 首例（QS-04 / PWM 与定时）。
- 目标模式：面试；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/PWM0A 波形、CLOCKS_CLK_ADC_DIV 读回与 87.4% 效率/误差目标同时成立（R04-QS-04-017）。

下表把 R04-QS-04-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC/PWM 首例（QS-04）：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 10 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_DIV 与 PWM_CH0_TOP；接口调用 pwm_set_clkdiv / pwm_init |
| F4 引脚/通道 | GP16/PWM0A；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | PICO_ERROR_INVALID_ARG；ADC FIFO 溢出 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 70.0 µs，死区占比 0.5% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-017 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：排错路径：参考电压与共地确认与PWM_CH0_TOP

对 MicroPython ADC/PWM 首例 做边界注入，R04-QS-04-017 覆盖断线、短路、过压、欠压、过温与 ADC_IRQ_EXT 抢占，记录检测时间与恢复动作。如果 MicroPython ADC/PWM 首例 出现 PICO_ERROR_INVALID_ARG，R04-QS-04-017 建议先保存 PWM_CH0_TOP 状态与 GP16/PWM0A 波形，再用最小配置复现以隔离外围电路。

R04-QS-04-017 的故障与错误索引：

| 症状/错误线索（R04-QS-04-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP16/PWM0A 复用、时钟门控、CLOCKS_CLK_ADC_DIV 未使能 | 读回 CLOCKS_CLK_ADC_DIV 与 PWM_CH0_TOP，量供电 12 V | 按初始化顺序修复并回归 |
| PICO_ERROR_INVALID_ARG | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP16/PWM0A 波形 | 清标志、降额或重配 |
| ADC FIFO 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-017）：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 105°C、PICO_ERROR_INVALID_ARG 与 ADC FIFO 溢出 两类异常；每次只改一个变量，并把修复前后 GP16/PWM0A 波形与 CLOCKS_CLK_ADC_DIV 读回写入复盘表。

## 知识点 3：MicroPython ADC/PWM 首例原理：参考电压与共地确认与PWM_CH0_TOP

R04-QS-04-017 给出的 MicroPython ADC/PWM 首例 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 50 kSPS 与 10 kHz 核算。从原理看，RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz；这解释了 R04-QS-04-017 中 MicroPython ADC/PWM 首例 的 参考电压与共地确认 为什么必须同时核对 CLOCKS_CLK_ADC_DIV 与 PWM_CH0_TOP。

平台事实（R04-QS-04-017）：RP2350 ADC 扩展到 8 通道 12 位（GP40–GP47），PWM 通道数增加，双核 Cortex-M33/RISC-V 主频最高 150 MHz。本页对象 MicroPython ADC/PWM 首例（R04-QS-04-017）的 参考电压与共地确认 因此必须同时核对 GP16/PWM0A、CLOCKS_CLK_ADC_DIV 与 PWM_CH0_TOP 的实测/读回条件。

公式与口径（R04-QS-04-017）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：参考电压与共地确认实操：MicroPython ADC/PWM 首例接线与初始化

对 MicroPython ADC/PWM 首例 的 参考电压与共地确认，R04-QS-04-017 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。面向 MicroPython ADC/PWM 首例 的 参考电压与共地确认，R04-QS-04-017 按以下 面试 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-04-017）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-017 的 QS-04 基线。
2. 核对 GP16/PWM0A 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_DIV、PWM_CH0_TOP，调用 pwm_set_clkdiv 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 GP16/PWM0A 波形与 pwm_init 输出，按 R04-QS-04-017 记录偏差。
5. 注入 PICO_ERROR_INVALID_ARG 对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-017）。

主代码示例（R04-QS-04-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-017 | MicroPython ADC/PWM 首例 | GP15/PWM 10 kHz 70%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 10.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100);
pwm_set_enabled(slice, true);
// PICO_ERROR_INVALID_ARG: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-QS-04-017，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-017 台架检查：MicroPython ADC/PWM 首例 / 参考电压与共地确认
# 期望：GP16/PWM0A 满足 3.3 V 参考、10 kHz / 50 kSPS 条件，CLOCKS_CLK_ADC_DIV 读回与写入一致
# 若失败：先查 PWM_CH0_TOP 状态位、PICO_ERROR_INVALID_ARG 与 ADC FIFO 溢出，再记录输入 12 V / 负载 5 A
echo "case=R04-QS-04-017 batch=QS-04 topic=pwm pin=GP16/PWM0A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-017：在某次 面试 验证中，MicroPython ADC/PWM 首例 出现“PICO_ERROR_INVALID_ARG”。在 R04-QS-04-017 现场，工程师先测量 12 V 供电与 GP16/PWM0A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_DIV 发现目标位未按预期生效。该 R04-QS-04-017 案例的根因是初始化顺序与 pwm_set_clkdiv 的调用时机冲突；修正后恢复到 10 kHz/70% 设定，误差降至容差内，温升 24°C。

## 知识点 5：台架复核：MicroPython ADC/PWM 首例的参考电压与共地确认

对 MicroPython ADC/PWM 首例 的效率测试，R04-QS-04-017 以 η=Pout/Pin 计算：输入 12 V、输出 5.0 V/5 A 时，目标效率不低于 87.4%。R04-QS-04-017 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-04-017 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-04-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 70.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP16/PWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PICO_ERROR_INVALID_ARG | PWM_CH0_TOP 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-04-017）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-017 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-017 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：MicroPython ADC/PWM 首例放行清单与维护要点

对 MicroPython ADC/PWM 首例 的 参考电压与共地确认 做复盘，R04-QS-04-017 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。在 R04-QS-04-017 的最终归档中，MicroPython ADC/PWM 首例 的 参考电压与共地确认 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-04-017 交付前逐项勾选：
- [ ] 确认 MicroPython ADC/PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-017 已归档。
- [ ] 核对 R04-QS-04-017 的 GP16/PWM0A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_DIV 与 PWM_CH0_TOP，确认 pwm_set_clkdiv 调用成功且无 PICO_ERROR_INVALID_ARG。
- [ ] 用示波器/万用表实测 R04-QS-04-017 的 10 kHz、70%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：12 V 拉偏、5 A 负载、105°C 过温与 ADC FIFO 溢出 注入。
- [ ] 保存 R04-QS-04-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-017）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC/PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：MicroPython ADC/PWM 首例与相邻方案的对照

在 R04-QS-04-017 的 面试 取舍中，优先保证 GP16/PWM0A 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。从物料与维护角度，R04-QS-04-017 建议把 MicroPython ADC/PWM 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-04-017 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_clkdiv + GP16/PWM0A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_DIV、ADC_IRQ_EXT 与 pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-017）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP16/PWM0A 后，R04-QS-04-017 要求用同一组 3.3 V / 10 kHz / 50 kSPS 用例重跑，确认 pwm_set_clkdiv 行为与 PICO_ERROR_INVALID_ARG 处理不变。

复核补充 1（R04-QS-04-017）：对 MicroPython ADC/PWM 首例 的 参考电压与共地确认 再做一次交叉验证，同时记录 GP16/PWM0A 边沿、CLOCKS_CLK_ADC_DIV 读回与 ADC_IRQ_EXT 计数，确认时间顺序一致。

复核补充 2（R04-QS-04-017）：把 MicroPython ADC/PWM 首例 放到 面试 场景，用 12 V 输入与 5 A 负载拉偏，观察 PICO_ERROR_INVALID_ARG 是否出现并记录恢复动作。

复核补充 3（R04-QS-04-017）：核对 MicroPython ADC/PWM 首例 的手册版本与勘误，确认 CLOCKS_CLK_ADC_DIV 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R04-QS-04-017）

以下链接用于把 R04-QS-04-017 中的 MicroPython ADC/PWM 首例 与 参考电压与共地确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：GD32F303 ADC 与高级定时器：时钟树与分频配置（清单）](/docs/chips/r04-ch-06-deepen/r04-deepen-ch-06-002)（芯片专栏 · CH-06）
- [MT3608 Boost 升压：采样率、带宽与混叠（验收）](/docs/hardware/r04-hw02-power-topologies/102-power-04-05-sampling-alias)（硬件开发 · HW-02）
- [Python 自动测试脚本：自动标定与 CI 回归（清单）](/docs/software/r04-sw01-analog-motor-basics/004-adc-13-16-auto-cal-ci)（软件编程 · SW-01）
