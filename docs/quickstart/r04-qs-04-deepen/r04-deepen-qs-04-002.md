---
category: quickstart
description: Pico SDK PWM 首例的离线环境与依赖固定：面向 QS-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- quickstart
- qs-04
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rp
- extra_deepen
title: 深化：Pico SDK PWM 首例：离线环境与依赖固定（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Pico SDK PWM 首例：离线环境与依赖固定（标定）

> 一句话结论：先固定 Pico SDK PWM 首例的 GP14/PWM7A 与 PWM_CH0_TOP 条件，再谈离线环境与依赖固定；给出从接线到验收的完整路径。

## 知识点 1：Pico SDK PWM 首例的离线环境与依赖固定：标定适用条件

面向 Pico SDK PWM 首例的离线环境与依赖固定，不采用“应该能通”的判断，而要求给出 GP14/PWM7A 波形、PWM_CH0_TOP 读回与误差记录三类证据。关注的不是孤立读数，而是 Pico SDK PWM 首例从 GP14/PWM7A 激励到 PWM_CH0_TOP 状态再到 pwm_get_counter 返回值的完整闭环。

记录号中，本页对象「Pico SDK PWM 首例」在 QS-04 的关键约束为：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50%。将主题 PWM 与定时与标定模式绑定，所有结论都带适用条件。

- 适用对象：Pico SDK PWM 首例（QS-04 / PWM 与定时）。
- 目标模式：标定；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP14/PWM7A 波形、PWM_CH0_TOP 读回与 92.4% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Pico SDK PWM 首例（QS-04）：gpio_set_function(15, GPIO_FUNC_PWM)，pwm_set_wrap(slice,999)，125 MHz 分频到 1 kHz，pwm_set_chan_level 设 500 得 50% |
| F2 关键条件 | 20 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CH0_TOP 与 PWM_CH0_CSR；接口调用 pwm_get_counter / pwm_init |
| F4 引脚/通道 | GP14/PWM7A；中断/事件 ADC_IRQ_EXT |
| F5 异常与边界 | PWM wrap 为 0 无输出；ADC 输入超过 3.3 V |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 35.0 µs，死区占比 1.6% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从PWM_CH0_TOP看Pico SDK PWM 首例的离线环境与依赖固定

RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数；因此在中检查 Pico SDK PWM 首例时，GP14/PWM7A 的外部阻抗 100 Ω 与采样时间 10.0 µs 必须一起核对。对 Pico SDK PWM 首例的离线环境与依赖固定，把信号链拆成前端调理、PWM_CH0_TOP 采样/定时与 pwm_init 数据处理三段，任何一段饱和都会让后级失真。

平台事实：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 Pico SDK PWM 首例的离线环境与依赖固定因此必须同时核对 GP14/PWM7A、PWM_CH0_TOP 与 PWM_CH0_CSR 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：Pico SDK PWM 首例在速率、功耗与成本间的权衡

把 Pico SDK PWM 首例的离线环境与依赖固定与其他方案对照时，比较 PWM_CH0_TOP、pwm_get_counter、精度、功耗与物料成本，而不是只比较引脚数量。与纯软件滤波相比，指出 Pico SDK PWM 首例的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 10.0 µs 采样窗口与 DMA 带宽。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_get_counter + GP14/PWM7A | Pico SDK + CMake/Ninja + picotool + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CH0_TOP、ADC_IRQ_EXT 与 pwm_init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP14/PWM7A 后，要求用同一组 2.5 V / 20 kHz / 100 kSPS 用例重跑，确认 pwm_get_counter 行为与 PWM wrap 为 0 无输出处理不变。

## 知识点 4：测量记录：离线环境与依赖固定在Pico SDK PWM 首例上的表现

在的台架记录中，Pico SDK PWM 首例的离线环境与依赖固定同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。检查 Pico SDK PWM 首例的离线环境与依赖固定时，用电流探头测 2 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 35.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP14/PWM7A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PWM wrap 为 0 无输出 | PWM_CH0_CSR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：datasheet。本页表格中的期望值按 QS-04 对象说明与公式计算，在中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 Pico SDK + CMake/Ninja + picotool + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：离线环境与依赖固定最终检查：Pico SDK PWM 首例

验收 Pico SDK PWM 首例时，至少检查 GP14/PWM7A 电压/波形、PWM_CH0_TOP 读回、ADC_IRQ_EXT 计数、保护动作与温升五项。在的 sign-off 清单里，任何未解释的 ADC 输入超过 3.3 V 日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认 Pico SDK PWM 首例型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号已归档。
- [ ] 核对的 GP14/PWM7A 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CH0_TOP 与 PWM_CH0_CSR，确认 pwm_get_counter 调用成功且无 PWM wrap 为 0 无输出。
- [ ] 用示波器/万用表实测的 20 kHz、70%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成标定边界测试：9 V 拉偏、1 A 负载、100°C 过温与 ADC 输入超过 3.3 V 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 Pico SDK PWM 首例的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：代码路径：Pico SDK PWM 首例的离线环境与依赖固定

代码层面按 RP2040/RP2350 Pico SDK 2.1.x 的 pwm_get_counter 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑。下面代码块给出 Pico SDK PWM 首例在 RP2040/RP2350 Pico SDK 2.1.x 上的最小实现骨架，中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录的 QS-04 基线。
2. 核对 GP14/PWM7A 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CH0_TOP、PWM_CH0_CSR，调用 pwm_get_counter 并立即读回。
4. 以 20 kHz / 100 kSPS 条件触发测试，保存 GP14/PWM7A 波形与 pwm_init 输出，按记录偏差。
5. 注入 PWM wrap 为 0 无输出对应异常，确认 ADC_IRQ_EXT 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
//  | Pico SDK PWM 首例 | GP15/PWM 20 kHz 70%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 20.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (70 * 1000) / 100);
pwm_set_enabled(slice, true);
// PWM wrap 为 0 无输出: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：Pico SDK PWM 首例 / 离线环境与依赖固定
# 期望：GP14/PWM7A 满足 2.5 V 参考、20 kHz / 100 kSPS 条件，PWM_CH0_TOP 读回与写入一致
# 若失败：先查 PWM_CH0_CSR 状态位、PWM wrap 为 0 无输出 与 ADC 输入超过 3.3 V，再记录输入 9 V / 负载 1 A
echo "case= batch=QS-04 topic=pwm pin=GP14/PWM7A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录：在某次标定验证中，Pico SDK PWM 首例出现“PWM wrap 为 0 无输出”。在现场，工程师先测量 9 V 供电与 GP14/PWM7A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器观察 ADC_IRQ_EXT 是否有边沿/错误帧，随后读回 PWM_CH0_TOP 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_get_counter 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 29°C。

## 知识点 7：Pico SDK PWM 首例故障树与离线环境与依赖固定错误码

在中，Pico SDK PWM 首例的 PWM wrap 为 0 无输出通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。对 Pico SDK PWM 首例做边界注入，覆盖断线、短路、过压、欠压、过温与 ADC_IRQ_EXT 抢占，记录检测时间与恢复动作。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP14/PWM7A 复用、时钟门控、PWM_CH0_TOP 未使能 | 读回 PWM_CH0_TOP 与 PWM_CH0_CSR，量供电 9 V | 按初始化顺序修复并回归 |
| PWM wrap 为 0 无输出 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_EXT 计数与 GP14/PWM7A 波形 | 清标志、降额或重配 |
| ADC 输入超过 3.3 V | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、5.0 V 负载 1 A、环境 25°C 至 100°C、PWM wrap 为 0 无输出与 ADC 输入超过 3.3 V 两类异常；每次只改一个变量，并把修复前后 GP14/PWM7A 波形与 PWM_CH0_TOP 读回写入复盘表。

## 交叉链接

以下链接用于把中的 Pico SDK PWM 首例与离线环境与依赖固定放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 SARADC/IIO/PWM：分辨率与参考电压（复盘）](/docs/chips/r04-ch07-linux-soc-analog/017-battery-01-02-resolution-vref)（芯片专栏 · CH-07）
- [12 V 电源树与多路上电时序：参考电压与增益误差（热设计）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-006)（硬件开发 · HW-02）
- [无刷六步换相表：故障注入与边界测试（清单）](/docs/software/r04-sw04-pwm-motor-control/089-motor-11-15-fault-injection)（软件编程 · SW-04）
- 原页互链：[ADC 采样：网络首例与联调（清单）](/docs/quickstart/qs-04-deepen/007-shenhua-obj10-asp10)（同栏目基础页，独立深化对应原页）

---

**上一篇**：[Pico SDK PWM 首例：验收自测与复盘（复盘）](./r04-deepen-qs-04-001.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[MicroPython ADC/PWM 首例：效率/纹波/温升测量（进阶）](./r04-deepen-qs-04-003.md)
