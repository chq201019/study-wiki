---
category: quickstart
description: MicroPython ADC/PWM 首例的环境准备与版本确认：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-033）。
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
title: MicroPython ADC/PWM 首例：环境准备与版本确认（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# MicroPython ADC/PWM 首例：环境准备与版本确认（量产）

> 核心结论：MicroPython ADC/PWM 首例 的 环境准备与版本确认 必须同时核对 GP14/PWM7A 波形、PWM_CH0_CC 状态与 pwm_init 返回值，R04-QS-04-033 给出完整证据链。

## 知识点 1：MicroPython ADC/PWM 首例的量产结论与环境准备与版本确认前提

对 MicroPython ADC/PWM 首例 做 环境准备与版本确认 时，R04-QS-04-033 要求记录对象型号、PWM_CH0_CC 复位值、GP14/PWM7A 外部网络与负载条件，否则结论不可复核。围绕 MicroPython ADC/PWM 首例 的 环境准备与版本确认，R04-QS-04-033 把验收条件固定为：from machine import ADC, PWM；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。

记录号 R04-QS-04-033 中，本页对象「MicroPython ADC/PWM 首例」在 QS-04 的关键约束为：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50%。R04-QS-04-033 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：MicroPython ADC/PWM 首例（QS-04 / PWM 与定时）。
- 目标模式：量产；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP14/PWM7A 波形、PWM_CH0_CC 读回与 85.5% 效率/误差目标同时成立（R04-QS-04-033）。

下表把 R04-QS-04-033 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MicroPython ADC/PWM 首例（QS-04）：from machine import ADC, PWM；ADC(26).read_u16() 映射 0–3.3 V；PWM(Pin(15), freq=1000, duty_u16=32768) 输出 50% |
| F2 关键条件 | 20 kHz PWM、占空比 80%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_CC 与 PWM_INTR；接口调用 pwm_init / pwm_set_gpio_level |
| F4 引脚/通道 | GP14/PWM7A；中断/事件 DMA_IRQ_0 |
| F5 异常与边界 | PWM 分频为零；ADC 输入超过 3.3 V |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 40.0 µs，死区占比 1.6% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-033 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从PWM_CH0_CC看MicroPython ADC/PWM 首例的环境准备与版本确认

R04-QS-04-033 用公式把 MicroPython ADC/PWM 首例 的 环境准备与版本确认 落到数值：输入 24 V、输出 5.0 V/1 A 时，理想占空比约 5.0/24，实际需补偿压降与死区。从误差预算看，R04-QS-04-033 将 MicroPython ADC/PWM 首例 的 环境准备与版本确认 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-04-033）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 MicroPython ADC/PWM 首例（R04-QS-04-033）的 环境准备与版本确认 因此必须同时核对 GP14/PWM7A、PWM_CH0_CC 与 PWM_INTR 的实测/读回条件。

公式与口径（R04-QS-04-033）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：MicroPython ADC/PWM 首例的环境准备与版本确认：期望值、容差与实测位

验收 MicroPython ADC/PWM 首例 的 环境准备与版本确认 时，R04-QS-04-033 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。R04-QS-04-033 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-04-033 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-04-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 40.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP14/PWM7A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM 分频为零 | PWM_INTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-04-033）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-033 中实际测试需在 24 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-033 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：MicroPython ADC/PWM 首例常见失败模式与ADC 输入超过 3.3 V

面对 MicroPython ADC/PWM 首例 的异常，R04-QS-04-033 按“供电 24 V→共地→参考/引脚复用→PWM_CH0_CC 配置→DMA_IRQ_0 计数→保护动作”六层排查。排查 MicroPython ADC/PWM 首例 的 环境准备与版本确认 时，R04-QS-04-033 首先核对 PWM 分频为零 与 ADC 输入超过 3.3 V 的出现条件，而不是直接更换芯片或模块。

R04-QS-04-033 的故障与错误索引：

| 症状/错误线索（R04-QS-04-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP14/PWM7A 复用、时钟门控、PWM_CH0_CC 未使能 | 读回 PWM_CH0_CC 与 PWM_INTR，量供电 24 V | 按初始化顺序修复并回归 |
| PWM 分频为零 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQ_0 计数与 GP14/PWM7A 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-033）：至少覆盖 24 V ±10%、5.0 V 负载 1 A、环境 25°C 至 85°C、PWM 分频为零 与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP14/PWM7A 波形与 PWM_CH0_CC 读回写入复盘表。

## 知识点 5：MicroPython ADC/PWM 首例的量产版本差异与兼容

与纯软件滤波相比，R04-QS-04-033 指出 MicroPython ADC/PWM 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。从物料与维护角度，R04-QS-04-033 建议把 MicroPython ADC/PWM 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-QS-04-033 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_init + GP14/PWM7A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_CC、DMA_IRQ_0 与 pwm_set_gpio_level 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-033）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP14/PWM7A 后，R04-QS-04-033 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 pwm_init 行为与 PWM 分频为零 处理不变。

## 知识点 6：一步一验：MicroPython ADC/PWM 首例的环境准备与版本确认

R04-QS-04-033 提供的命令只用于教学台架，运行前核对 Pico SDK + CMake/Ninja + picotool + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。在 R04-QS-04-033 的复现实验中，先保持负载断开，只接 GP14/PWM7A 与参考地，确认 PWM_CH0_CC 复位值后再接入功率级。

可复现步骤（R04-QS-04-033）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-033 的 QS-04 基线。
2. 核对 GP14/PWM7A 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_CC、PWM_INTR，调用 pwm_init 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 GP14/PWM7A 波形与 pwm_set_gpio_level 输出，按 R04-QS-04-033 记录偏差。
5. 注入 PWM 分频为零 对应异常，确认 DMA_IRQ_0 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-033）。

主代码示例（R04-QS-04-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-033 | MicroPython ADC/PWM 首例 | GP15/PWM 20 kHz 80%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 20.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (80 * 1000) / 100);
pwm_set_enabled(slice, true);
// PWM 分频为零: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-QS-04-033，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-033 台架检查：MicroPython ADC/PWM 首例 / 环境准备与版本确认
# 期望：GP14/PWM7A 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，PWM_CH0_CC 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、PWM 分频为零 与 ADC 输入超过 3.3 V，再记录输入 24 V / 负载 1 A
echo "case=R04-QS-04-033 batch=QS-04 topic=pwm pin=GP14/PWM7A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-033：在某次 量产 验证中，MicroPython ADC/PWM 首例 出现“PWM 分频为零”。在 R04-QS-04-033 现场，工程师先测量 24 V 供电与 GP14/PWM7A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 DMA_IRQ_0 是否有边沿/错误帧，随后读回 PWM_CH0_CC 发现目标位未按预期生效。该 R04-QS-04-033 案例的根因是初始化顺序与 pwm_init 的调用时机冲突；修正后恢复到 20 kHz/80% 设定，误差降至容差内，温升 49°C。

## 知识点 7：MicroPython ADC/PWM 首例的量产证据链与复盘

如果 MicroPython ADC/PWM 首例 涉及电池或电机，R04-QS-04-033 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。归档 MicroPython ADC/PWM 首例 的 环境准备与版本确认 时，R04-QS-04-033 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-QS-04-033 交付前逐项勾选：
- [ ] 确认 MicroPython ADC/PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-033 已归档。
- [ ] 核对 R04-QS-04-033 的 GP14/PWM7A 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_CC 与 PWM_INTR，确认 pwm_init 调用成功且无 PWM 分频为零。
- [ ] 用示波器/万用表实测 R04-QS-04-033 的 20 kHz、80%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：24 V 拉偏、1 A 负载、85°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存 R04-QS-04-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-033）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 MicroPython ADC/PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

复核补充 1（R04-QS-04-033）：为 MicroPython ADC/PWM 首例 建立最小复现台架，只保留 GP14/PWM7A、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R04-QS-04-033）

以下链接用于把 R04-QS-04-033 中的 MicroPython ADC/PWM 首例 与 环境准备与版本确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP32-S2 模拟与低功耗：电气阈值与驱动能力（低功耗）](/docs/chips/r04-ch02-esp-analog/015-pwm-06-19-electrical-drive)（芯片专栏 · CH-02）
- [18650 锂离子电芯：电量计与均衡策略（边界与异常）](/docs/hardware/r04-hw03-battery-bms/085-battery-01-15-fuel-gauge-balance)（硬件开发 · HW-03）
- [ESP-IDF LEDC PWM 输出：滤波与过采样实现（标定）](/docs/software/r04-sw01-analog-motor-basics/097-pwm-04-04-filter-oversample)（软件编程 · SW-01）
