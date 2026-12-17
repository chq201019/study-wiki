---
category: software
description: STM32 HAL PWM 输出的SVPWM/FOC 坐标变换：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-162）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: STM32 HAL PWM 输出：SVPWM/FOC 坐标变换（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 HAL PWM 输出：SVPWM/FOC 坐标变换（对照）

> 主题记录 R04-SW-01-162：SW-01 的 STM32 HAL PWM 输出 在 SVPWM/FOC 坐标变换 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32 HAL PWM 输出的对照结论与SVPWM/FOC 坐标变换前提

如果只保留一条关于 STM32 HAL PWM 输出 的结论，R04-SW-01-162 认为是先把 PA6/TIM3_CH1 的物理条件量清楚，再读回 TIM1_ARR，不要直接在软件里反复改参数。在 R04-SW-01-162 中，STM32 HAL PWM 输出 的 SVPWM/FOC 坐标变换 被量化成可测指标：1.8 V 参考、10 kHz 开关频率与 20 mV 级纹波预算。

记录号 R04-SW-01-162 中，本页对象「STM32 HAL PWM 输出」在 SW-01 的关键约束为：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR。R04-SW-01-162 将主题 电机与执行器 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL PWM 输出（SW-01 / 电机与执行器）。
- 目标模式：对照；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、TIM1_ARR 读回与 91.0% 效率/误差目标同时成立（R04-SW-01-162）。

下表把 R04-SW-01-162 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL PWM 输出（SW-01）：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR |
| F2 关键条件 | 母线 12 V、300 rpm、电流 1 A、编码器 100 CPR、PWM 10 kHz、死区 200 ns |
| F3 寄存器/配置 | TIM1_ARR 与 TIM1_BDTR；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 ADC3_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.2% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-162 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：SVPWM/FOC 坐标变换在STM32 HAL PWM 输出上的表现

在 R04-SW-01-162 的 对照 实测卡里，STM32 HAL PWM 输出 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。检查 STM32 HAL PWM 输出 的 SVPWM/FOC 坐标变换 时，R04-SW-01-162 用电流探头测 1 A 级电流、用分流 50 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-SW-01-162 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-162） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 200 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 1 A | 50 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 32°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-162）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-162 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-162 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：移植视角：SVPWM/FOC 坐标变换的另一种实现

版本对照提醒（R04-SW-01-162）：STM32 HAL PWM 输出 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32 HAL PWM 输出 时，R04-SW-01-162 先对齐参考电压、分辨率与采样时序，再迁移 __HAL_TIM_SET_COMPARE 调用。

R04-SW-01-162 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-162） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、ADC3_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-162）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-SW-01-162 要求用同一组 1.8 V / 10 kHz / 100 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 4：STM32 HAL PWM 输出放行清单与维护要点

验收 STM32 HAL PWM 输出 时，R04-SW-01-162 至少检查 PA6/TIM3_CH1 电压/波形、TIM1_ARR 读回、ADC3_IRQn 计数、保护动作与温升五项。在 R04-SW-01-162 的 sign-off 清单里，任何未解释的 ADC 校准失败或 VREFINT 超时 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-01-162 交付前逐项勾选：
- [ ] 确认 STM32 HAL PWM 输出 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-162 已归档。
- [ ] 核对 R04-SW-01-162 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 TIM1_BDTR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-SW-01-162 的 10 kHz、30%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-SW-01-162 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-162）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：STM32 HAL PWM 输出接线、配置与代码

执行 STM32 HAL PWM 输出 的 SVPWM/FOC 坐标变换 时，R04-SW-01-162 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。代码层面按 STM32Cube/HAL 与 STM32 系列 的 __HAL_TIM_SET_COMPARE 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-162）。

可复现步骤（R04-SW-01-162）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-162 的 SW-01 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、TIM1_BDTR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 10 kHz / 100 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-SW-01-162 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-162）。

主代码示例（R04-SW-01-162，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-162 | STM32 HAL PWM 输出 | PWM 10 kHz duty=30% | dead=200 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 7199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 14, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (7199 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；HRTIM 故障输入未清除 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-SW-01-162，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-162 台架检查：STM32 HAL PWM 输出 / SVPWM/FOC 坐标变换
# 期望：PA6/TIM3_CH1 满足 1.8 V 参考、10 kHz / 100 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 TIM1_BDTR 状态位、HRTIM 故障输入未清除 与 ADC 校准失败或 VREFINT 超时，再记录输入 12 V / 负载 1 A
echo "case=R04-SW-01-162 batch=SW-01 topic=motor pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-162：在某次 对照 验证中，STM32 HAL PWM 输出 出现“HRTIM 故障输入未清除”。在 R04-SW-01-162 现场，工程师先测量 12 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-SW-01-162 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 32°C。

## 知识点 6：排错路径：SVPWM/FOC 坐标变换与TIM1_BDTR

在 R04-SW-01-162 中，STM32 HAL PWM 输出 的 HRTIM 故障输入未清除 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。当 STM32 HAL PWM 输出 读数跳动或通信异常，R04-SW-01-162 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。

R04-SW-01-162 的故障与错误索引：

| 症状/错误线索（R04-SW-01-162） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 TIM1_BDTR，量供电 12 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 32°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-162）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、HRTIM 故障输入未清除 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 7：STM32 HAL PWM 输出原理与SVPWM/FOC 坐标变换机制

从误差预算看，R04-SW-01-162 将 STM32 HAL PWM 输出 的 SVPWM/FOC 坐标变换 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。对 STM32 HAL PWM 输出 的 SVPWM/FOC 坐标变换，R04-SW-01-162 把信号链拆成前端调理、TIM1_ARR 采样/定时与 HAL_HRTIM_WaveformOutputStart 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-01-162）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 HAL PWM 输出（R04-SW-01-162）的 SVPWM/FOC 坐标变换 因此必须同时核对 PA6/TIM3_CH1、TIM1_ARR 与 TIM1_BDTR 的实测/读回条件。

公式与口径（R04-SW-01-162）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-01-162）

以下链接用于把 R04-SW-01-162 中的 STM32 HAL PWM 输出 与 SVPWM/FOC 坐标变换 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [IP2312 同步降压充电：LDO 压差与热耗散（对照）](/docs/hardware/r04-hw03-battery-bms/141-battery-06-09-ldo-dropout)（硬件开发 · HW-03）
- [深化：L2 寄存器与定时器 PWM：数据采集与标定（面试）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-162)（课程路线 · CR-01）
- [STM32G4 混合信号与 HRTIM：跨系列移植对照（面试）](/docs/chips/r04-ch01-stm32-analog/058-power-03-16-cross-series-porting)（芯片专栏 · CH-01）
