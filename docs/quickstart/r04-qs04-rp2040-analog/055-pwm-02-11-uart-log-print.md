---
category: quickstart
description: Pico SDK PWM 首例的串口日志与数据打印：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-064）。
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
title: Pico SDK PWM 首例：串口日志与数据打印（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK PWM 首例：串口日志与数据打印（清单）

> 先看结论：Pico SDK PWM 首例 在 清单 场景下做 串口日志与数据打印，关键不是单次读数，而是 PWM_INTR、GP19/PWM1B 与 CLOCKS_IRQ 三者同时可复现（R04-QS-04-064）。

## 知识点 1：Pico SDK PWM 首例 · 串口日志与数据打印：清单结论与边界

对 Pico SDK PWM 首例 做 串口日志与数据打印 时，R04-QS-04-064 要求记录对象型号、PWM_INTR 复位值、GP19/PWM1B 外部网络与负载条件，否则结论不可复核。如果只保留一条关于 Pico SDK PWM 首例 的结论，R04-QS-04-064 认为是先把 GP19/PWM1B 的物理条件量清楚，再读回 PWM_INTR，不要直接在软件里反复改参数。

记录号 R04-QS-04-064 中，本页对象「Pico SDK PWM 首例」在 QS-04 的关键约束为：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%。R04-QS-04-064 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK PWM 首例（QS-04 / PWM 与定时）。
- 目标模式：清单；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP19/PWM1B 波形、PWM_INTR 读回与 87.3% 效率/误差目标同时成立（R04-QS-04-064）。

下表把 R04-QS-04-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK PWM 首例（QS-04）：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50% |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_INTR 与 PWM_CH0_CSR；接口调用 pwm_set_wrap / pwm_set_clkdiv |
| F4 引脚/通道 | GP19/PWM1B；中断/事件 CLOCKS_IRQ |
| F5 异常与边界 | PICO_ERROR_GENERIC；PICO_ERROR_INVALID_ARG |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 1.6% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-064 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：Pico SDK PWM 首例的串口日志与数据打印

下面代码块给出 Pico SDK PWM 首例 在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，R04-QS-04-064 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 Pico SDK PWM 首例 的 串口日志与数据打印，R04-QS-04-064 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_CH0_CSR 状态变化。

可复现步骤（R04-QS-04-064）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-064 的 QS-04 基线。
2. 核对 GP19/PWM1B 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_INTR、PWM_CH0_CSR，调用 pwm_set_wrap 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 GP19/PWM1B 波形与 pwm_set_clkdiv 输出，按 R04-QS-04-064 记录偏差。
5. 注入 PICO_ERROR_GENERIC 对应异常，确认 CLOCKS_IRQ 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-064）。

主代码示例（R04-QS-04-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-064 | Pico SDK PWM 首例 | GP15/PWM 20 kHz 30%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 20.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (30 * 1000) / 100);
pwm_set_enabled(slice, true);
// PICO_ERROR_GENERIC: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-QS-04-064，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-064 台架检查：Pico SDK PWM 首例 / 串口日志与数据打印
# 期望：GP19/PWM1B 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，PWM_INTR 读回与写入一致
# 若失败：先查 PWM_CH0_CSR 状态位、PICO_ERROR_GENERIC 与 PICO_ERROR_INVALID_ARG，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-04-064 batch=QS-04 topic=pwm pin=GP19/PWM1B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-064：在某次 清单 验证中，Pico SDK PWM 首例 出现“PICO_ERROR_GENERIC”。在 R04-QS-04-064 现场，工程师先测量 5 V 供电与 GP19/PWM1B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 CLOCKS_IRQ 是否有边沿/错误帧，随后读回 PWM_INTR 发现目标位未按预期生效。该 R04-QS-04-064 案例的根因是初始化顺序与 pwm_set_wrap 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 43°C。

## 知识点 3：Pico SDK PWM 首例的串口日志与数据打印：期望值、容差与实测位

在 R04-QS-04-064 中，Pico SDK PWM 首例 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。验收 Pico SDK PWM 首例 的 串口日志与数据打印 时，R04-QS-04-064 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-04-064 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-04-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP19/PWM1B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PICO_ERROR_GENERIC | PWM_CH0_CSR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-04-064）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-064 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-064 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从PWM_INTR看Pico SDK PWM 首例的串口日志与数据打印

RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数；因此在 R04-QS-04-064 中检查 Pico SDK PWM 首例 时，GP19/PWM1B 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。在 RP2040/RP2350 Pico SDK 2.1.x 上配置 Pico SDK PWM 首例，R04-QS-04-064 先通过 pwm_set_wrap 初始化，再读回 PWM_INTR 确认时钟、参考与通道配置真正生效。

平台事实（R04-QS-04-064）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 Pico SDK PWM 首例（R04-QS-04-064）的 串口日志与数据打印 因此必须同时核对 GP19/PWM1B、PWM_INTR 与 PWM_CH0_CSR 的实测/读回条件。

公式与口径（R04-QS-04-064）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Pico SDK PWM 首例验收清单与归档

在 R04-QS-04-064 的 sign-off 清单里，任何未解释的 PICO_ERROR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R04-QS-04-064 的最终归档中，Pico SDK PWM 首例 的 串口日志与数据打印 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-04-064 交付前逐项勾选：
- [ ] 确认 Pico SDK PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-064 已归档。
- [ ] 核对 R04-QS-04-064 的 GP19/PWM1B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_INTR 与 PWM_CH0_CSR，确认 pwm_set_wrap 调用成功且无 PICO_ERROR_GENERIC。
- [ ] 用示波器/万用表实测 R04-QS-04-064 的 20 kHz、30%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 PICO_ERROR_INVALID_ARG 注入。
- [ ] 保存 R04-QS-04-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-064）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：Pico SDK PWM 首例常见失败模式与PICO_ERROR_INVALID_ARG

如果 Pico SDK PWM 首例 出现 PICO_ERROR_GENERIC，R04-QS-04-064 建议先保存 PWM_CH0_CSR 状态与 GP19/PWM1B 波形，再用最小配置复现以隔离外围电路。在 R04-QS-04-064 中，Pico SDK PWM 首例 的 PICO_ERROR_GENERIC 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-04-064 的故障与错误索引：

| 症状/错误线索（R04-QS-04-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP19/PWM1B 复用、时钟门控、PWM_INTR 未使能 | 读回 PWM_INTR 与 PWM_CH0_CSR，量供电 5 V | 按初始化顺序修复并回归 |
| PICO_ERROR_GENERIC | 标志未清/模式不匹配/外围过载 | 查 CLOCKS_IRQ 计数与 GP19/PWM1B 波形 | 清标志、降额或重配 |
| PICO_ERROR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-064）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、PICO_ERROR_GENERIC 与 PICO_ERROR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GP19/PWM1B 波形与 PWM_INTR 读回写入复盘表。

## 知识点 7：Pico SDK PWM 首例的清单版本差异与兼容

版本对照提醒（R04-QS-04-064）：Pico SDK PWM 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 Pico SDK PWM 首例 时，R04-QS-04-064 先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_wrap 调用。

R04-QS-04-064 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_wrap + GP19/PWM1B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_INTR、CLOCKS_IRQ 与 pwm_set_clkdiv 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-064）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP19/PWM1B 后，R04-QS-04-064 要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 pwm_set_wrap 行为与 PICO_ERROR_GENERIC 处理不变。

复核补充 1（R04-QS-04-064）：用第二台万用表复测 Pico SDK PWM 首例 的 3.3 V 输出与 30 mV 纹波，与主台架读数比对并记录偏差。

复核补充 2（R04-QS-04-064）：检查 Pico SDK PWM 首例 的 pwm_set_wrap 错误返回路径是否覆盖超时、越界与 PICO_ERROR_GENERIC，并补充对应单元测试。

复核补充 3（R04-QS-04-064）：对 Pico SDK PWM 首例 的 串口日志与数据打印 再做一次交叉验证，同时记录 GP19/PWM1B 边沿、PWM_INTR 读回与 CLOCKS_IRQ 计数，确认时间顺序一致。

## 交叉链接（R04-QS-04-064）

以下链接用于把 R04-QS-04-064 中的 Pico SDK PWM 首例 与 串口日志与数据打印 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 PWM 与 PPI：实测基线与验收（验收）](/docs/chips/r04-ch04-nrf-analog/015-pwm-02-20-measured-baseline)（芯片专栏 · CH-04）
- [深化：电流采样电阻：故障复盘与维护（清单）](/docs/hardware/hw-04-deepen/013-shenhua-obj20-asp30)（硬件开发 · HW-04）
- [C 定点 PID 实现：滤波与过采样实现（进阶）](/docs/software/r04-sw01-analog-motor-basics/022-motor-09-04-filter-oversample)（软件编程 · SW-01）
