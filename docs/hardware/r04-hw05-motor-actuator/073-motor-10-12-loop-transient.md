---
category: hardware
description: 正交编码器测速反馈的环路稳定性与负载瞬态：面向 HW-05 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-05-110）。
round: R04
sources:
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与开关电源布局/热设计应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-05
- 模拟电源电机电池
- topic/motor
- motor
- topic/power
- topic/pwm
- power
- pwm
- platform/stm
- new
title: 正交编码器测速反馈：环路稳定性与负载瞬态（对照）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 正交编码器测速反馈：环路稳定性与负载瞬态（对照）

> 核心结论：正交编码器测速反馈 的 环路稳定性与负载瞬态 必须同时核对 PA8/TIM1_CH1 波形、TIM1_CCMR1 状态与 HAL_TIM_PWM_Start 返回值，R04-HW-05-110 给出完整证据链。

## 知识点 1：边界先行：正交编码器测速反馈与环路稳定性与负载瞬态

开始 正交编码器测速反馈 的 环路稳定性与负载瞬态 之前，R04-HW-05-110 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。如果只保留一条关于 正交编码器测速反馈 的结论，R04-HW-05-110 认为是先把 PA8/TIM1_CH1 的物理条件量清楚，再读回 TIM1_CCMR1，不要直接在软件里反复改参数。

记录号 R04-HW-05-110 中，本页对象「正交编码器测速反馈」在 HW-05 的关键约束为：增量编码器 100–1000 CPR，A/B 相差 90°；STM32 定时器编码器模式 4 倍频，1:30 减速后 3000 CPR 每圈 12000 计数。R04-HW-05-110 将主题 电机与执行器 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：正交编码器测速反馈（HW-05 / 电机与执行器）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_CCMR1 读回与 84.5% 效率/误差目标同时成立（R04-HW-05-110）。

下表把 R04-HW-05-110 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 正交编码器测速反馈（HW-05）：增量编码器 100–1000 CPR，A/B 相差 90°；STM32 定时器编码器模式 4 倍频，1:30 减速后 3000 CPR 每圈 12000 计数 |
| F2 关键条件 | 母线 24 V、1500 rpm、电流 5 A、编码器 100 CPR、PWM 10 kHz、死区 1000 ns |
| F3 寄存器/配置 | TIM1_CCMR1 与 HRTIM_MCMP1R；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；HRTIM 故障输入未清除 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 1.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-05-110 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：公式与事实：正交编码器测速反馈的环路稳定性与负载瞬态

对于 正交编码器测速反馈，R04-HW-05-110 提醒模式与量程是两件事：HAL_TIM_PWM_Start 的配置参数需与 PA8/TIM1_CH1 的硬件分压/增益匹配，否则满量程会被误判。从误差预算看，R04-HW-05-110 将 正交编码器测速反馈 的 环路稳定性与负载瞬态 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-HW-05-110）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 正交编码器测速反馈（R04-HW-05-110）的 环路稳定性与负载瞬态 因此必须同时核对 PA8/TIM1_CH1、TIM1_CCMR1 与 HRTIM_MCMP1R 的实测/读回条件。

公式与口径（R04-HW-05-110）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：示波器/万用表下的正交编码器测速反馈

在 R04-HW-05-110 的 对照 实测卡里，正交编码器测速反馈 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。为了让第二个人复现 R04-HW-05-110，每次调整只改一个变量，并保存调整前后 PA8/TIM1_CH1 波形、TIM1_CCMR1 读回与串口日志。

R04-HW-05-110 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-05-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 1000 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 20 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 52°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-05-110）：datasheet。本页表格中的期望值按 HW-05 对象说明与公式计算，在 R04-HW-05-110 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-05-110 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：验收与来源：正交编码器测速反馈的环路稳定性与负载瞬态

面向后续维护，R04-HW-05-110 在文档中写明 TIM1_CCMR1 的敏感位、PA8/TIM1_CH1 的复用冲突与 HAL_ADC_ERROR_OVR 过采样溢出 的恢复步骤，避免误改。如果 正交编码器测速反馈 涉及电池或电机，R04-HW-05-110 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-HW-05-110 交付前逐项勾选：
- [ ] 确认 正交编码器测速反馈 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-05-110 已归档。
- [ ] 核对 R04-HW-05-110 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCMR1 与 HRTIM_MCMP1R，确认 HAL_TIM_PWM_Start 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-HW-05-110 的 10 kHz、80%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-HW-05-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-05-110）：STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 正交编码器测速反馈 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：异常定位：正交编码器测速反馈的HAL_ADC_ERROR_OVR 过采样溢出

排查 正交编码器测速反馈 的 环路稳定性与负载瞬态 时，R04-HW-05-110 首先核对 HAL_ADC_ERROR_OVR 过采样溢出 与 HRTIM 故障输入未清除 的出现条件，而不是直接更换芯片或模块。当 正交编码器测速反馈 读数跳动或通信异常，R04-HW-05-110 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-HW-05-110 的故障与错误索引：

| 症状/错误线索（R04-HW-05-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_CCMR1 未使能 | 读回 TIM1_CCMR1 与 HRTIM_MCMP1R，量供电 24 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-05-110）：至少覆盖 24 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 100°C、HAL_ADC_ERROR_OVR 过采样溢出 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_CCMR1 读回写入复盘表。

## 知识点 6：从TIM1_CCMR1到HAL_TIM_PWM_Start：正交编码器测速反馈配置

下面代码块给出 正交编码器测速反馈 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-HW-05-110 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。为了复现 正交编码器测速反馈 的 环路稳定性与负载瞬态，R04-HW-05-110 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 HRTIM_MCMP1R 状态变化。

可复现步骤（R04-HW-05-110）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-05-110 的 HW-05 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCMR1、HRTIM_MCMP1R，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 10 kHz / 10 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-HW-05-110 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-05-110）。

主代码示例（R04-HW-05-110，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-05-110 | 正交编码器测速反馈 | PWM 10 kHz duty=80% | dead=1000 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 7199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 72, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (7199 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；HAL_ADC_ERROR_OVR 过采样溢出 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-HW-05-110，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-05-110 台架检查：正交编码器测速反馈 / 环路稳定性与负载瞬态
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、10 kHz / 10 kSPS 条件，TIM1_CCMR1 读回与写入一致
# 若失败：先查 HRTIM_MCMP1R 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 HRTIM 故障输入未清除，再记录输入 24 V / 负载 0.5 A
echo "case=R04-HW-05-110 batch=HW-05 topic=motor pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-05-110：在某次 对照 验证中，正交编码器测速反馈 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-HW-05-110 现场，工程师先测量 24 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCMR1 发现目标位未按预期生效。该 R04-HW-05-110 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 52°C。

## 知识点 7：移植视角：环路稳定性与负载瞬态的另一种实现

版本对照提醒（R04-HW-05-110）：正交编码器测速反馈 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 正交编码器测速反馈 时，R04-HW-05-110 先对齐参考电压、分辨率与采样时序，再迁移 HAL_TIM_PWM_Start 调用。

R04-HW-05-110 的跨平台与替代方案对照：

| 对照维度（R04-HW-05-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCMR1、ADC1_2_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-05-110）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-HW-05-110 要求用同一组 3.3 V / 10 kHz / 10 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 交叉链接（R04-HW-05-110）

以下链接用于把 R04-HW-05-110 中的 正交编码器测速反馈 与 环路稳定性与负载瞬态 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：Modbus RTU 驱动器通信：标定、线性化与温漂补偿（清单）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-032)（软件编程 · SW-08）
- [Rust 闭环项目：中英术语对照（低功耗）](/docs/course/r04-cr06-rust-analog-route/039-battery-04-15-bilingual-terms)（课程路线 · CR-06）
- [Pico 2 W 无线电源差异：电池/温度监测（安全）](/docs/chips/r04-ch03-rp2040-analog/018-battery-04-14-battery-temp-monitor)（芯片专栏 · CH-03）
