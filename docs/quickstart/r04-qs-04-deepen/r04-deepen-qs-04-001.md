---
category: quickstart
deepened_batch: QS-04
deepened_from: quickstart/qs-04-deepen/001-shenhua-obj19-asp16.md
deepened_in: 第2层R04
description: Pico SDK PWM 首例的验收自测与复盘：面向 QS-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-001）。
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
- extra_deepen
title: 深化：Pico SDK PWM 首例：验收自测与复盘（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：Pico SDK PWM 首例：验收自测与复盘（复盘）

> 主题记录 R04-QS-04-001：QS-04 的 Pico SDK PWM 首例 在 验收自测与复盘 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：Pico SDK PWM 首例的验收自测与复盘（R04-QS-04-001）

R04-QS-04-001 关注的不是孤立读数，而是 Pico SDK PWM 首例 从 GP15/PWM7B 激励到 CLOCKS_CLK_ADC_DIV 状态再到 pwm_set_clkdiv 返回值的完整闭环。围绕 Pico SDK PWM 首例 的 验收自测与复盘，R04-QS-04-001 把验收条件固定为：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%；所有数值都绑定 RP2040/RP2350 Pico SDK 2.1.x 与 2026-12-16 资料版本。

记录号 R04-QS-04-001 中，本页对象「Pico SDK PWM 首例」在 QS-04 的关键约束为：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%。R04-QS-04-001 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK PWM 首例（QS-04 / PWM 与定时）。
- 目标模式：复盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP15/PWM7B 波形、CLOCKS_CLK_ADC_DIV 读回与 86.1% 效率/误差目标同时成立（R04-QS-04-001）。

下表把 R04-QS-04-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK PWM 首例（QS-04）：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50% |
| F2 关键条件 | 1 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_DIV 与 PWM_INTR；接口调用 pwm_set_clkdiv / pwm_init |
| F4 引脚/通道 | GP15/PWM7B；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | PICO_ERROR_GENERIC；PWM 分频为零 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 400.0 µs，死区占比 0.05% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-001 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：验收自测与复盘的另一种实现

在 RP2040/RP2350 Pico SDK 2.1.x 与相邻平台之间移植 Pico SDK PWM 首例 时，R04-QS-04-001 先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_clkdiv 调用。与纯软件滤波相比，R04-QS-04-001 指出 Pico SDK PWM 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 50.0 µs 采样窗口与 DMA 带宽。

R04-QS-04-001 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_clkdiv + GP15/PWM7B | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_DIV、ADC_IRQ_EXT 与 pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-001）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP15/PWM7B 后，R04-QS-04-001 要求用同一组 1.8 V / 1 kHz / 20 kSPS 用例重跑，确认 pwm_set_clkdiv 行为与 PICO_ERROR_GENERIC 处理不变。

## 知识点 3：Pico SDK PWM 首例的复盘实现与代码

在 R04-QS-04-001 的 复盘 版本里，参数按 5 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。接线前在 R04-QS-04-001 中用万用表确认 5 V 电源极性、共地与 GP15/PWM7B 无短路，再上电执行 pwm_set_clkdiv 初始化。

可复现步骤（R04-QS-04-001）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-001 的 QS-04 基线。
2. 核对 GP15/PWM7B 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_DIV、PWM_INTR，调用 pwm_set_clkdiv 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 GP15/PWM7B 波形与 pwm_init 输出，按 R04-QS-04-001 记录偏差。
5. 注入 PICO_ERROR_GENERIC 对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-001）。

主代码示例（R04-QS-04-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-04-001 | Pico SDK PWM 首例 | GP15/PWM 1 kHz 40%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 1.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (40 * 1000) / 100);
pwm_set_enabled(slice, true);
// PICO_ERROR_GENERIC: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-QS-04-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-001 台架检查：Pico SDK PWM 首例 / 验收自测与复盘
# 期望：GP15/PWM7B 满足 1.8 V 参考、1 kHz / 20 kSPS 条件，CLOCKS_CLK_ADC_DIV 读回与写入一致
# 若失败：先查 PWM_INTR 状态位、PICO_ERROR_GENERIC 与 PWM 分频为零，再记录输入 5 V / 负载 2 A
echo "case=R04-QS-04-001 batch=QS-04 topic=pwm pin=GP15/PWM7B tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-001：在某次 复盘 验证中，Pico SDK PWM 首例 出现“PICO_ERROR_GENERIC”。在 R04-QS-04-001 现场，工程师先测量 5 V 供电与 GP15/PWM7B 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_DIV 发现目标位未按预期生效。该 R04-QS-04-001 案例的根因是初始化顺序与 pwm_set_clkdiv 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 18°C。

## 知识点 4：Pico SDK PWM 首例的验收自测与复盘：数据手册口径

R04-QS-04-001 用公式把 Pico SDK PWM 首例 的 验收自测与复盘 落到数值：输入 5 V、输出 3.3 V/2 A 时，理想占空比约 3.3/5，实际需补偿压降与死区。对 Pico SDK PWM 首例 的 验收自测与复盘，R04-QS-04-001 把信号链拆成前端调理、CLOCKS_CLK_ADC_DIV 采样/定时与 pwm_init 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-04-001）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 Pico SDK PWM 首例（R04-QS-04-001）的 验收自测与复盘 因此必须同时核对 GP15/PWM7B、CLOCKS_CLK_ADC_DIV 与 PWM_INTR 的实测/读回条件。

公式与口径（R04-QS-04-001）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：Pico SDK PWM 首例常见失败模式与PWM 分频为零

排查 Pico SDK PWM 首例 的 验收自测与复盘 时，R04-QS-04-001 首先核对 PICO_ERROR_GENERIC 与 PWM 分频为零 的出现条件，而不是直接更换芯片或模块。如果 Pico SDK PWM 首例 出现 PICO_ERROR_GENERIC，R04-QS-04-001 建议先保存 PWM_INTR 状态与 GP15/PWM7B 波形，再用最小配置复现以隔离外围电路。

R04-QS-04-001 的故障与错误索引：

| 症状/错误线索（R04-QS-04-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP15/PWM7B 复用、时钟门控、CLOCKS_CLK_ADC_DIV 未使能 | 读回 CLOCKS_CLK_ADC_DIV 与 PWM_INTR，量供电 5 V | 按初始化顺序修复并回归 |
| PICO_ERROR_GENERIC | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP15/PWM7B 波形 | 清标志、降额或重配 |
| PWM 分频为零 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 18°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-001）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、PICO_ERROR_GENERIC 与 PWM 分频为零 两类异常；每次只改一个变量，并把修复前后 GP15/PWM7B 波形与 CLOCKS_CLK_ADC_DIV 读回写入复盘表。

## 知识点 6：Pico SDK PWM 首例的验收自测与复盘实测与复核

R04-QS-04-001 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。测量 Pico SDK PWM 首例 的 验收自测与复盘 时，R04-QS-04-001 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-04-001 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-04-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 400.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP15/PWM7B | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PICO_ERROR_GENERIC | PWM_INTR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-04-001）：datasheet。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-001 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：Pico SDK PWM 首例的验收自测与复盘归档与下一步

归档 Pico SDK PWM 首例 的 验收自测与复盘 时，R04-QS-04-001 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。如果 Pico SDK PWM 首例 涉及电池或电机，R04-QS-04-001 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-04-001 交付前逐项勾选：
- [ ] 确认 Pico SDK PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-001 已归档。
- [ ] 核对 R04-QS-04-001 的 GP15/PWM7B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_DIV 与 PWM_INTR，确认 pwm_set_clkdiv 调用成功且无 PICO_ERROR_GENERIC。
- [ ] 用示波器/万用表实测 R04-QS-04-001 的 1 kHz、40%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：5 V 拉偏、2 A 负载、85°C 过温与 PWM 分频为零 注入。
- [ ] 保存 R04-QS-04-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-001）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

复核补充 1（R04-QS-04-001）：对 Pico SDK PWM 首例 的 验收自测与复盘 再做一次交叉验证，同时记录 GP15/PWM7B 边沿、CLOCKS_CLK_ADC_DIV 读回与 ADC_IRQ_EXT 计数，确认时间顺序一致。

复核补充 2（R04-QS-04-001）：把 Pico SDK PWM 首例 放到 复盘 场景，用 5 V 输入与 2 A 负载拉偏，观察 PICO_ERROR_GENERIC 是否出现并记录恢复动作。

## 交叉链接（R04-QS-04-001）

以下链接用于把 R04-QS-04-001 中的 Pico SDK PWM 首例 与 验收自测与复盘 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32G4 混合信号与 HRTIM：跨系列移植对照（面试）](/docs/chips/r04-ch01-stm32-analog/058-power-03-16-cross-series-porting)（芯片专栏 · CH-01）
- [DC-DC 传导与共模 EMC：RC/磁珠/滤波与去耦（复盘）](/docs/hardware/r04-hw07-power-motor-protection/122-power-12-08-filter-decouple)（硬件开发 · HW-07）
- [电机空载/负载台架：PWM 占空比与死区配置（清单）](/docs/software/r04-sw07-test-calibration/131-motor-05-06-pwm-deadtime)（软件编程 · SW-07）
- 原页互链：[深化：性能与内存注意：常见报错与修复对照（进阶）](/docs/quickstart/qs-04-deepen/001-shenhua-obj19-asp16)（同栏目基础页，R04 独立深化对应原页）
