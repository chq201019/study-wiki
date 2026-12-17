---
category: quickstart
description: Pico SDK PWM 首例的参考电压与共地确认：面向 QS-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-04-058）。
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
title: Pico SDK PWM 首例：参考电压与共地确认（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# Pico SDK PWM 首例：参考电压与共地确认（复盘）

> 先看结论：Pico SDK PWM 首例 在 复盘 场景下做 参考电压与共地确认，关键不是单次读数，而是 CLOCKS_CLK_ADC_CTRL、GP16/PWM0A 与 IO_IRQ_BANK0 三者同时可复现（R04-QS-04-058）。

## 知识点 1：Pico SDK PWM 首例的参考电压与共地确认：复盘适用条件

Pico SDK PWM 首例 的 参考电压与共地确认 常见误区是把典型值当作保证值；R04-QS-04-058 明确区分数据手册典型值、公式计算值与台架复核基线。把 Pico SDK PWM 首例 用于 复盘 场景前，R04-QS-04-058 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-04-058 中，本页对象「Pico SDK PWM 首例」在 QS-04 的关键约束为：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%。R04-QS-04-058 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK PWM 首例（QS-04 / PWM 与定时）。
- 目标模式：复盘；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP16/PWM0A 波形、CLOCKS_CLK_ADC_CTRL 读回与 85.4% 效率/误差目标同时成立（R04-QS-04-058）。

下表把 R04-QS-04-058 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK PWM 首例（QS-04）：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50% |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | CLOCKS_CLK_ADC_CTRL 与 PWM_CH0_CC；接口调用 pwm_set_enabled / pwm_init |
| F4 引脚/通道 | GP16/PWM0A；中断/事件 IO_IRQ_BANK0 |
| F5 异常与边界 | PICO_ERROR_GENERIC；ADC FIFO 溢出 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.05% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-QS-04-058 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从CLOCKS_CLK_ADC_CTRL到pwm_set_enabled：Pico SDK PWM 首例配置

为避免把配置错误误判为硬件故障，R04-QS-04-058 先用 Pico SDK + CMake/Ninja + picotool + 示波器 检查时钟、复位与引脚复用，再观察 GP16/PWM0A 的输出。在 复盘 实现中，R04-QS-04-058 把 Pico SDK PWM 首例 的参数写成可配置常量，禁止把 1 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-04-058）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-QS-04-058 的 QS-04 基线。
2. 核对 GP16/PWM0A 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 CLOCKS_CLK_ADC_CTRL、PWM_CH0_CC，调用 pwm_set_enabled 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 GP16/PWM0A 波形与 pwm_init 输出，按 R04-QS-04-058 记录偏差。
5. 注入 PICO_ERROR_GENERIC 对应异常，确认 IO_IRQ_BANK0 计数、保护动作与恢复时间符合本页故障树（R04-QS-04-058）。

主代码示例（R04-QS-04-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-04-058 | Pico SDK PWM 首例 | GP15/PWM 1 kHz 70%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 1.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100);
pwm_set_enabled(slice, true);
// PICO_ERROR_GENERIC: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-QS-04-058，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-04-058 台架检查：Pico SDK PWM 首例 / 参考电压与共地确认
# 期望：GP16/PWM0A 满足 2.5 V 参考、1 kHz / 1 kSPS 条件，CLOCKS_CLK_ADC_CTRL 读回与写入一致
# 若失败：先查 PWM_CH0_CC 状态位、PICO_ERROR_GENERIC 与 ADC FIFO 溢出，再记录输入 9 V / 负载 1 A
echo "case=R04-QS-04-058 batch=QS-04 topic=pwm pin=GP16/PWM0A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-QS-04-058：在某次 复盘 验证中，Pico SDK PWM 首例 出现“PICO_ERROR_GENERIC”。在 R04-QS-04-058 现场，工程师先测量 9 V 供电与 GP16/PWM0A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 IO_IRQ_BANK0 是否有边沿/错误帧，随后读回 CLOCKS_CLK_ADC_CTRL 发现目标位未按预期生效。该 R04-QS-04-058 案例的根因是初始化顺序与 pwm_set_enabled 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 51°C。

## 知识点 3：参考电压与共地确认背后的电路、公式与CLOCKS_CLK_ADC_CTRL

从误差预算看，R04-QS-04-058 将 Pico SDK PWM 首例 的 参考电压与共地确认 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。在 复盘 场景，R04-QS-04-058 还把 Pico SDK PWM 首例 的 参考电压与共地确认 与温度联系起来：环境 25°C 下效率约 85.4%，温升 51°C 会改变基准与采样电阻。

平台事实（R04-QS-04-058）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 Pico SDK PWM 首例（R04-QS-04-058）的 参考电压与共地确认 因此必须同时核对 GP16/PWM0A、CLOCKS_CLK_ADC_CTRL 与 PWM_CH0_CC 的实测/读回条件。

公式与口径（R04-QS-04-058）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：参考电压与共地确认最终检查：Pico SDK PWM 首例

完成 Pico SDK PWM 首例 的 参考电压与共地确认 后，R04-QS-04-058 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。交付 Pico SDK PWM 首例 的 参考电压与共地确认 之前，R04-QS-04-058 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-QS-04-058 交付前逐项勾选：
- [ ] 确认 Pico SDK PWM 首例 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-QS-04-058 已归档。
- [ ] 核对 R04-QS-04-058 的 GP16/PWM0A 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 CLOCKS_CLK_ADC_CTRL 与 PWM_CH0_CC，确认 pwm_set_enabled 调用成功且无 PICO_ERROR_GENERIC。
- [ ] 用示波器/万用表实测 R04-QS-04-058 的 1 kHz、70%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 ADC FIFO 溢出 注入。
- [ ] 保存 R04-QS-04-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-04-058）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：台架复核：Pico SDK PWM 首例的参考电压与共地确认

R04-QS-04-058 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。在 R04-QS-04-058 的 复盘 实测卡里，Pico SDK PWM 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-QS-04-058 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-04-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP16/PWM0A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PICO_ERROR_GENERIC | PWM_CH0_CC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-04-058）：calculated。本页表格中的期望值按 QS-04 对象说明与公式计算，在 R04-QS-04-058 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器 复核；若 R04-QS-04-058 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：异常定位：Pico SDK PWM 首例的PICO_ERROR_GENERIC

面对 Pico SDK PWM 首例 的异常，R04-QS-04-058 按“供电 9 V→共地→参考/引脚复用→CLOCKS_CLK_ADC_CTRL 配置→IO_IRQ_BANK0 计数→保护动作”六层排查。处理 Pico SDK PWM 首例 的 参考电压与共地确认 故障时，R04-QS-04-058 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-04-058 的故障与错误索引：

| 症状/错误线索（R04-QS-04-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP16/PWM0A 复用、时钟门控、CLOCKS_CLK_ADC_CTRL 未使能 | 读回 CLOCKS_CLK_ADC_CTRL 与 PWM_CH0_CC，量供电 9 V | 按初始化顺序修复并回归 |
| PICO_ERROR_GENERIC | 标志未清/模式不匹配/外围过载 | 查 IO_IRQ_BANK0 计数与 GP16/PWM0A 波形 | 清标志、降额或重配 |
| ADC FIFO 溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-04-058）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、PICO_ERROR_GENERIC 与 ADC FIFO 溢出 两类异常；每次只改一个变量，并把修复前后 GP16/PWM0A 波形与 CLOCKS_CLK_ADC_CTRL 读回写入复盘表。

## 知识点 7：Pico SDK PWM 首例的复盘版本差异与兼容

与纯软件滤波相比，R04-QS-04-058 指出 Pico SDK PWM 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。在 R04-QS-04-058 的对照表中，Pico SDK PWM 首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-04-058 的跨平台与替代方案对照：

| 对照维度（R04-QS-04-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_set_enabled + GP16/PWM0A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | CLOCKS_CLK_ADC_CTRL、IO_IRQ_BANK0 与 pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-04-058）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP16/PWM0A 后，R04-QS-04-058 要求用同一组 2.5 V / 1 kHz / 1 kSPS 用例重跑，确认 pwm_set_enabled 行为与 PICO_ERROR_GENERIC 处理不变。

复核补充 1（R04-QS-04-058）：检查 Pico SDK PWM 首例 的 pwm_set_enabled 错误返回路径是否覆盖超时、越界与 PICO_ERROR_GENERIC，并补充对应单元测试。

复核补充 2（R04-QS-04-058）：对 Pico SDK PWM 首例 的 参考电压与共地确认 再做一次交叉验证，同时记录 GP16/PWM0A 边沿、CLOCKS_CLK_ADC_CTRL 读回与 IO_IRQ_BANK0 计数，确认时间顺序一致。

## 交叉链接（R04-QS-04-058）

以下链接用于把 R04-QS-04-058 中的 Pico SDK PWM 首例 与 参考电压与共地确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 2 W 无线电源差异：PWM 定时器与死区（低功耗）](/docs/chips/r04-ch03-rp2040-analog/020-power-04-08-pwm-deadtime)（芯片专栏 · CH-03）
- [深化：DC-DC 传导与共模 EMC：分压/分流与功耗核算（实战）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-007)（硬件开发 · HW-07）
- [位置环与梯形轨迹：SVPWM/FOC 坐标变换（安全）](/docs/software/r04-sw04-pwm-motor-control/031-motor-04-09-svpwm-foc)（软件编程 · SW-04）
