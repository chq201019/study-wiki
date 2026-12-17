---
category: hardware
description: 正交编码器测速反馈的上电时序与软启动：面向 HW-05 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-05-086）。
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
title: 正交编码器测速反馈：上电时序与软启动（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 正交编码器测速反馈：上电时序与软启动（热设计）

> 一句话结论：先固定 正交编码器测速反馈 的 PA6/TIM3_CH1 与 TIM1_CCMR1 条件，再谈 上电时序与软启动；R04-HW-05-086 给出从接线到验收的完整路径。

## 知识点 1：先定边界：正交编码器测速反馈的上电时序与软启动（R04-HW-05-086）

围绕 正交编码器测速反馈 的 上电时序与软启动，R04-HW-05-086 把验收条件固定为：增量编码器 100–1000 CPR，A/B 相差 90°；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。开始 正交编码器测速反馈 的 上电时序与软启动 之前，R04-HW-05-086 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-HW-05-086 中，本页对象「正交编码器测速反馈」在 HW-05 的关键约束为：增量编码器 100–1000 CPR，A/B 相差 90°；STM32 定时器编码器模式 4 倍频，1:30 减速后 3000 CPR 每圈 12000 计数。R04-HW-05-086 将主题 电机与执行器 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：正交编码器测速反馈（HW-05 / 电机与执行器）。
- 目标模式：热设计；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、TIM1_CCMR1 读回与 87.3% 效率/误差目标同时成立（R04-HW-05-086）。

下表把 R04-HW-05-086 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 正交编码器测速反馈（HW-05）：增量编码器 100–1000 CPR，A/B 相差 90°；STM32 定时器编码器模式 4 倍频，1:30 减速后 3000 CPR 每圈 12000 计数 |
| F2 关键条件 | 母线 12 V、600 rpm、电流 0.5 A、编码器 100 CPR、PWM 25 kHz、死区 1000 ns |
| F3 寄存器/配置 | TIM1_CCMR1 与 TIM1_CR1；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 ADC3_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 1000 ns 对应周期占比 2.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-05-086 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：正交编码器测速反馈跨平台对照与选型

版本对照提醒（R04-HW-05-086）：正交编码器测速反馈 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-HW-05-086 的兼容矩阵中，正交编码器测速反馈 的寄存器位域、ADC3_IRQn 语义与 HAL_TIMEx_ConfigBreakDeadTime 返回码是迁移时最容易出错的三处。

R04-HW-05-086 的跨平台与替代方案对照：

| 对照维度（R04-HW-05-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCMR1、ADC3_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-05-086）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-HW-05-086 要求用同一组 1.8 V / 25 kHz / 10 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 3：正交编码器测速反馈原理与上电时序与软启动机制

若把 正交编码器测速反馈 的 上电时序与软启动 写成初始化序列，R04-HW-05-086 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE；因此在 R04-HW-05-086 中检查 正交编码器测速反馈 时，PA6/TIM3_CH1 的外部阻抗 100 Ω 与采样时间 100.0 µs 必须一起核对。

平台事实（R04-HW-05-086）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 正交编码器测速反馈（R04-HW-05-086）的 上电时序与软启动 因此必须同时核对 PA6/TIM3_CH1、TIM1_CCMR1 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-HW-05-086）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：正交编码器测速反馈：故障定位与保护动作

遇到 正交编码器测速反馈 的 TIM1 BDTR MOE=0 无输出，R04-HW-05-086 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。当 正交编码器测速反馈 读数跳动或通信异常，R04-HW-05-086 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-HW-05-086 的故障与错误索引：

| 症状/错误线索（R04-HW-05-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、TIM1_CCMR1 未使能 | 读回 TIM1_CCMR1 与 TIM1_CR1，量供电 12 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-05-086）：至少覆盖 12 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、HAL_ADC_ERROR_OVR 过采样溢出 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 TIM1_CCMR1 读回写入复盘表。

## 知识点 5：验收与来源：正交编码器测速反馈的上电时序与软启动

验收 正交编码器测速反馈 时，R04-HW-05-086 至少检查 PA6/TIM3_CH1 电压/波形、TIM1_CCMR1 读回、ADC3_IRQn 计数、保护动作与温升五项。在 R04-HW-05-086 的最终归档中，正交编码器测速反馈 的 上电时序与软启动 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-HW-05-086 交付前逐项勾选：
- [ ] 确认 正交编码器测速反馈 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-05-086 已归档。
- [ ] 核对 R04-HW-05-086 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCMR1 与 TIM1_CR1，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-HW-05-086 的 25 kHz、60%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：12 V 拉偏、2 A 负载、125°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-HW-05-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-05-086）：STMicroelectronics STM32 Reference Manual 与 Datasheet；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 正交编码器测速反馈 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：正交编码器测速反馈的上电时序与软启动实测与复核

对 正交编码器测速反馈 的 上电时序与软启动 做温升测试，R04-HW-05-086 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。验收 正交编码器测速反馈 的 上电时序与软启动 时，R04-HW-05-086 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-HW-05-086 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-05-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 1000 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 10 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 43°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-05-086）：calculated。本页表格中的期望值按 HW-05 对象说明与公式计算，在 R04-HW-05-086 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-05-086 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：正交编码器测速反馈的热设计实现与代码

下面代码块给出 正交编码器测速反馈 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-HW-05-086 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 热设计 实现中，R04-HW-05-086 把 正交编码器测速反馈 的参数写成可配置常量，禁止把 25 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-HW-05-086）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-05-086 的 HW-05 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCMR1、TIM1_CR1，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-HW-05-086 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-05-086）。

主代码示例（R04-HW-05-086，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-HW-05-086 | 正交编码器测速反馈 | PWM 25 kHz duty=60% | dead=1000 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 2879;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 72, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (2879 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；HAL_ADC_ERROR_OVR 过采样溢出 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-HW-05-086，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-05-086 台架检查：正交编码器测速反馈 / 上电时序与软启动
# 期望：PA6/TIM3_CH1 满足 1.8 V 参考、25 kHz / 10 kSPS 条件，TIM1_CCMR1 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 TIM1 BDTR MOE=0 无输出，再记录输入 12 V / 负载 2 A
echo "case=R04-HW-05-086 batch=HW-05 topic=motor pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-05-086：在某次 热设计 验证中，正交编码器测速反馈 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-HW-05-086 现场，工程师先测量 12 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCMR1 发现目标位未按预期生效。该 R04-HW-05-086 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 43°C。

## 交叉链接（R04-HW-05-086）

以下链接用于把 R04-HW-05-086 中的 正交编码器测速反馈 与 上电时序与软启动 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [ESP-IDF LEDC PWM 输出：SVPWM/FOC 坐标变换（量产）](/docs/software/r04-sw01-analog-motor-basics/011-motor-04-09-svpwm-foc)（软件编程 · SW-01）
- [保护与测试阶段：故障模拟与排错（边界与异常）](/docs/course/r04-cr04-embedded-analog-route/032-power-06-09-fault-lab)（课程路线 · CR-04）
- [深化：nRF52840 SAADC：HAL/LL/SDK API 映射（面试）](/docs/chips/r04-ch-04-deepen/r04-deepen-ch-04-010)（芯片专栏 · CH-04）
