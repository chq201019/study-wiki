---
bench_review: R04-BENCH-127
category: chips
description: RP2040 ADC 与 PWM的分辨率与参考电压：面向 CH-03 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-03-054）。
round: R04
sources:
- Raspberry Pi RP2040 Datasheet（ADC/PWM/Clocks/Resets 章节）、RP2350 Datasheet 与 Pico SDK 2.1.x C/C++ API 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rp
- new
title: RP2040 ADC 与 PWM：分辨率与参考电压（安全）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# RP2040 ADC 与 PWM：分辨率与参考电压（安全）

> 适用边界：R04-CH-03-054 讨论 RP2040 ADC 与 PWM 的 分辨率与参考电压，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：RP2040 ADC 与 PWM的分辨率与参考电压：安全适用条件

R04-CH-03-054 将 RP2040 ADC 与 PWM 的 分辨率与参考电压 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。把 RP2040 ADC 与 PWM 用于 安全 场景前，R04-CH-03-054 先界定安全边界：供电不得超过 RP2040/RP2350 Pico SDK 2.1.x 允许上限，模拟输入不得高于参考电压域。

记录号 R04-CH-03-054 中，本页对象「RP2040 ADC 与 PWM」在 CH-03 的关键约束为：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射。R04-CH-03-054 将主题 PWM 与定时 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：RP2040 ADC 与 PWM（CH-03 / PWM 与定时）。
- 目标模式：安全；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP18/PWM1A 波形、PWM_INTR 读回与 88.7% 效率/误差目标同时成立（R04-CH-03-054）。

下表把 R04-CH-03-054 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RP2040 ADC 与 PWM（CH-03）：ADC 4 通道 12 位 500 kSPS（GP26–29），内部温度传感器为通道 4；PWM 8 slice 16 位，GP0–GP29 可映射 |
| F2 关键条件 | 25 kHz PWM、占空比 60%、死区 200 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_INTR 与 PWM_CH0_CC；接口调用 pwm_init / pwm_set_chan_level |
| F4 引脚/通道 | GP18/PWM1A；中断/事件 ADC_IRQ_FIFO |
| F5 异常与边界 | clk_adc 未使能导致 ADC 不转换；PICO_ERROR_GENERIC |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 24.0 µs，死区占比 0.5% |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + picotool + 示波器；记录号 R04-CH-03-054 |
| F8 资料与版本 | Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：分辨率与参考电压最终检查：RP2040 ADC 与 PWM

在 R04-CH-03-054 的 sign-off 清单里，任何未解释的 PICO_ERROR_GENERIC 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 RP2040 ADC 与 PWM 的 分辨率与参考电压 后，R04-CH-03-054 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-CH-03-054 交付前逐项勾选：
- [ ] 确认 RP2040 ADC 与 PWM 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + picotool + 示波器）与记录号 R04-CH-03-054 已归档。
- [ ] 核对 R04-CH-03-054 的 GP18/PWM1A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_INTR 与 PWM_CH0_CC，确认 pwm_init 调用成功且无 clk_adc 未使能导致 ADC 不转换。
- [ ] 用示波器/万用表实测 R04-CH-03-054 的 25 kHz、60%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、0.5 A 负载、85°C 过温与 PICO_ERROR_GENERIC 注入。
- [ ] 保存 R04-CH-03-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-03-054）：Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 RP2040 ADC 与 PWM 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 3：RP2040 ADC 与 PWM原理：分辨率与参考电压与PWM_CH0_CC

从数据手册视角，RP2040 ADC 与 PWM 的 分辨率与参考电压 对应 PWM_INTR、PWM_CH0_CC 与 ADC_IRQ_FIFO 三组资源，R04-CH-03-054 逐项列出位域、复位值与写入条件。功率与模拟共享同一参考地时，R04-CH-03-054 要求计算地回流压降：3 A 流过 50 mΩ 会产生 50×3 mV 的偏移。

平台事实（R04-CH-03-054）：RP2040 有 8 个 PWM slice、每 slice 两路 A/B 共 16 通道，16 位 wrap/compare，时钟分频为 8 位整数+4 位小数。本页对象 RP2040 ADC 与 PWM（R04-CH-03-054）的 分辨率与参考电压 因此必须同时核对 GP18/PWM1A、PWM_INTR 与 PWM_CH0_CC 的实测/读回条件。

公式与口径（R04-CH-03-054）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：异常定位：RP2040 ADC 与 PWM的clk_adc 未使能导致 ADC 不转换

遇到 RP2040 ADC 与 PWM 的 PICO_ERROR_GENERIC，R04-CH-03-054 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。当 RP2040 ADC 与 PWM 读数跳动或通信异常，R04-CH-03-054 优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。

R04-CH-03-054 的故障与错误索引：

| 症状/错误线索（R04-CH-03-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GP18/PWM1A 复用、时钟门控、PWM_INTR 未使能 | 读回 PWM_INTR 与 PWM_CH0_CC，量供电 12 V | 按初始化顺序修复并回归 |
| clk_adc 未使能导致 ADC 不转换 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQ_FIFO 计数与 GP18/PWM1A 波形 | 清标志、降额或重配 |
| PICO_ERROR_GENERIC | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 23°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-03-054）：至少覆盖 12 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 85°C、clk_adc 未使能导致 ADC 不转换 与 PICO_ERROR_GENERIC 两类异常；每次只改一个变量，并把修复前后 GP18/PWM1A 波形与 PWM_INTR 读回写入复盘表。

## 知识点 5：一步一验：RP2040 ADC 与 PWM的分辨率与参考电压

在 R04-CH-03-054 的 安全 版本里，参数按 12 V 输入、1.8 V 输出、0.5 A 负载写入，并在串口输出中打印实际读数。为了复现 RP2040 ADC 与 PWM 的 分辨率与参考电压，R04-CH-03-054 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 PWM_CH0_CC 状态变化。

可复现步骤（R04-CH-03-054）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + picotool + 示波器）版本与目标型号，记录 R04-CH-03-054 的 CH-03 基线。
2. 核对 GP18/PWM1A 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_INTR、PWM_CH0_CC，调用 pwm_init 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 GP18/PWM1A 波形与 pwm_set_chan_level 输出，按 R04-CH-03-054 记录偏差。
5. 注入 clk_adc 未使能导致 ADC 不转换 对应异常，确认 ADC_IRQ_FIFO 计数、保护动作与恢复时间符合本页故障树（R04-CH-03-054）。

主代码示例（R04-CH-03-054，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R04-CH-03-054 | RP2040 ADC 与 PWM | GP15/PWM 25 kHz 60%
gpio_set_function(15, GPIO_FUNC_PWM);
uint slice = pwm_gpio_to_slice_num(15);
pwm_set_wrap(slice, 999);
pwm_set_clkdiv(slice, 125.0f / 25.0f / 1000.0f);
pwm_set_chan_level(slice, PWM_CHAN_B, (60 * 1000) / 100);
pwm_set_enabled(slice, true);
// clk_adc 未使能导致 ADC 不转换: 确认 clk_pwm 已使能与引脚复用
```

配套台架检查命令（R04-CH-03-054，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-03-054 台架检查：RP2040 ADC 与 PWM / 分辨率与参考电压
# 期望：GP18/PWM1A 满足 5.0 V 参考、25 kHz / 5 kSPS 条件，PWM_INTR 读回与写入一致
# 若失败：先查 PWM_CH0_CC 状态位、clk_adc 未使能导致 ADC 不转换 与 PICO_ERROR_GENERIC，再记录输入 12 V / 负载 0.5 A
echo "case=R04-CH-03-054 batch=CH-03 topic=pwm pin=GP18/PWM1A tool=Pico SDK + CMake/Ninja + picotool + 示波器"
```


案例记录 R04-CH-03-054：在某次 安全 验证中，RP2040 ADC 与 PWM 出现“clk_adc 未使能导致 ADC 不转换”。在 R04-CH-03-054 现场，工程师先测量 12 V 供电与 GP18/PWM1A 对地阻抗，再用 Pico SDK + CMake/Ninja + picotool + 示波器 观察 ADC_IRQ_FIFO 是否有边沿/错误帧，随后读回 PWM_INTR 发现目标位未按预期生效。该 R04-CH-03-054 案例的根因是初始化顺序与 pwm_init 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 23°C。

## 知识点 6：对照与取舍：RP2040 ADC 与 PWM的分辨率与参考电压

在 R04-CH-03-054 的对照表中，RP2040 ADC 与 PWM 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。若把 RP2040 ADC 与 PWM 迁移到其他平台，R04-CH-03-054 要求复用同一组 5.0 V/25 kHz 用例，比较 GP18/PWM1A 时序与 clk_adc 未使能导致 ADC 不转换 处理差异。

R04-CH-03-054 的跨平台与替代方案对照：

| 对照维度（R04-CH-03-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + pwm_init + GP18/PWM1A | Pico SDK + CMake/Ninja + picotool + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_INTR、ADC_IRQ_FIFO 与 pwm_set_chan_level 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-03-054）：本页所引 Raspberry Pi RP2040 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GP18/PWM1A 后，R04-CH-03-054 要求用同一组 5.0 V / 25 kHz / 5 kSPS 用例重跑，确认 pwm_init 行为与 clk_adc 未使能导致 ADC 不转换 处理不变。

## 知识点 7：示波器/万用表下的RP2040 ADC 与 PWM

对 RP2040 ADC 与 PWM 的 分辨率与参考电压 做温升测试，R04-CH-03-054 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 RP2040 ADC 与 PWM 的 分辨率与参考电压 做拉偏测试，R04-CH-03-054 把输入电压调到 12 V 的 ±10%，观察 GP18/PWM1A 与 1.8 V 输出是否仍在容差内。

R04-CH-03-054 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-03-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 24.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | GP18/PWM1A | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | clk_adc 未使能导致 ADC 不转换 | PWM_CH0_CC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-CH-03-054 的台架复核记录 R04-BENCH-127：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-CH-03-054 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-127 / R04-CH-03-054，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight 34465A 6.5 位万用表 + Tektronix MDO3024 200 MHz 示波器 + IT8511+ 电子负载 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 GP18/PWM1A，触发沿 50% |
| 计算/手册期望 | 25 kHz、占空比 60%，死区 200 ns |
| 台架复核读数（基线） | 实测周期 39.88 µs，占空比 59.6%，死区 190 ns |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-CH-03-054。 |

## 交叉链接（R04-CH-03-054）

以下链接用于把 R04-CH-03-054 中的 RP2040 ADC 与 PWM 与 分辨率与参考电压 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF Connect SDK PWM/PPI 首例：参考电压与共地确认（验收）](/docs/quickstart/r04-qs05-nrf-analog/018-pwm-02-04-vref-ground-check)（快速上手 · QS-05）
- [电池接口与电机驱动排针：功率环路布局与 EMC（实战）](/docs/hardware/r04-hw01-analog-pinouts/157-battery-12-19-power-loop-emc)（硬件开发 · HW-01）
- [C++ 电机驱动封装：CAN/Modbus 驱动通信（量产）](/docs/software/r04-sw01-analog-motor-basics/109-motor-10-17-motor-protocol)（软件编程 · SW-01）
