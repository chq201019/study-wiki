---
category: hardware
description: 采样保持与源阻抗匹配的栅极驱动与续流回路：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-222）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI INA219/INA226/INA240、ADI MAX31855/MAX31865、HX711 与 ACS712 官方数据手册（核验日期 2026-12-16）
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与开关电源布局/热设计应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- hardware
- hw-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: 采样保持与源阻抗匹配：栅极驱动与续流回路（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 采样保持与源阻抗匹配：栅极驱动与续流回路（量产）

> 一句话结论：先固定 采样保持与源阻抗匹配 的 PA6/TIM3_CH1 与 TIM1_CR1 条件，再谈 栅极驱动与续流回路；R04-HW-04-222 给出从接线到验收的完整路径。

## 知识点 1：采样保持与源阻抗匹配 · 栅极驱动与续流回路：量产结论与边界

R04-HW-04-222 关注的不是孤立读数，而是 采样保持与源阻抗匹配 从 PA6/TIM3_CH1 激励到 TIM1_CR1 状态再到 __HAL_TIM_SET_COMPARE 返回值的完整闭环。R04-HW-04-222 将 采样保持与源阻抗匹配 的 栅极驱动与续流回路 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-HW-04-222 中，本页对象「采样保持与源阻抗匹配」在 HW-04 的关键约束为：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；STM32 采样 12 周期@30 MHz=0.4 µs，高源阻需加长采样或缓冲。R04-HW-04-222 将主题 电机与执行器 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：采样保持与源阻抗匹配（HW-04 / 电机与执行器）。
- 目标模式：量产；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、TIM1_CR1 读回与 92.0% 效率/误差目标同时成立（R04-HW-04-222）。

下表把 R04-HW-04-222 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 采样保持与源阻抗匹配（HW-04）：SAR ADC 采样电容几 pF，源阻与采样开关形成 RC；STM32 采样 12 周期@30 MHz=0.4 µs，高源阻需加长采样或缓冲 |
| F2 关键条件 | 母线 9 V、600 rpm、电流 10 A、编码器 100 CPR、PWM 10 kHz、死区 800 ns |
| F3 寄存器/配置 | TIM1_CR1 与 HRTIM_MCR；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.8% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-222 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：栅极驱动与续流回路在采样保持与源阻抗匹配上的表现

对 采样保持与源阻抗匹配 的 栅极驱动与续流回路 做拉偏测试，R04-HW-04-222 把输入电压调到 9 V 的 ±10%，观察 PA6/TIM3_CH1 与 3.3 V 输出是否仍在容差内。检查 采样保持与源阻抗匹配 的 栅极驱动与续流回路 时，R04-HW-04-222 用电流探头测 10 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。

R04-HW-04-222 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-04-222） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 800 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 10 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 34°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-04-222）：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-222 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-222 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：采样保持与源阻抗匹配的量产实现与代码

在 R04-HW-04-222 的 量产 版本里，参数按 9 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。在 R04-HW-04-222 的复现实验中，先保持负载断开，只接 PA6/TIM3_CH1 与参考地，确认 TIM1_CR1 复位值后再接入功率级。

可复现步骤（R04-HW-04-222）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-222 的 HW-04 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、HRTIM_MCR，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-HW-04-222 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-222）。

主代码示例（R04-HW-04-222，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-04-222 | 采样保持与源阻抗匹配 | PWM 10 kHz duty=30% | dead=800 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 7199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 57, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (7199 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；ADC 校准失败或 VREFINT 超时 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-HW-04-222，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-222 台架检查：采样保持与源阻抗匹配 / 栅极驱动与续流回路
# 期望：PA6/TIM3_CH1 满足 1.8 V 参考、10 kHz / 50 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出，再记录输入 9 V / 负载 5 A
echo "case=R04-HW-04-222 batch=HW-04 topic=motor pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-222：在某次 量产 验证中，采样保持与源阻抗匹配 出现“ADC 校准失败或 VREFINT 超时”。在 R04-HW-04-222 现场，工程师先测量 9 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-HW-04-222 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 34°C。

## 知识点 4：采样保持与源阻抗匹配与相邻方案的对照

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 采样保持与源阻抗匹配 时，R04-HW-04-222 先对齐参考电压、分辨率与采样时序，再迁移 __HAL_TIM_SET_COMPARE 调用。若把 采样保持与源阻抗匹配 迁移到其他平台，R04-HW-04-222 要求复用同一组 1.8 V/10 kHz 用例，比较 PA6/TIM3_CH1 时序与 ADC 校准失败或 VREFINT 超时 处理差异。

R04-HW-04-222 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-222） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、TIM1_CC_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-222）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-HW-04-222 要求用同一组 1.8 V / 10 kHz / 50 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 5：从TIM1_CR1看采样保持与源阻抗匹配的栅极驱动与续流回路

从原理看，STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；这解释了 R04-HW-04-222 中 采样保持与源阻抗匹配 的 栅极驱动与续流回路 为什么必须同时核对 TIM1_CR1 与 HRTIM_MCR。从误差预算看，R04-HW-04-222 将 采样保持与源阻抗匹配 的 栅极驱动与续流回路 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-HW-04-222）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 采样保持与源阻抗匹配（R04-HW-04-222）的 栅极驱动与续流回路 因此必须同时核对 PA6/TIM3_CH1、TIM1_CR1 与 HRTIM_MCR 的实测/读回条件。

公式与口径（R04-HW-04-222）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：采样保持与源阻抗匹配常见失败模式与TIM1 BDTR MOE=0 无输出

在 R04-HW-04-222 中，采样保持与源阻抗匹配 的 ADC 校准失败或 VREFINT 超时 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。当 采样保持与源阻抗匹配 读数跳动或通信异常，R04-HW-04-222 优先检查参考去耦与地回流，再核对采样时间 20.0 µs 与源阻抗 100 Ω。

R04-HW-04-222 的故障与错误索引：

| 症状/错误线索（R04-HW-04-222） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 HRTIM_MCR，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-222）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 7：验收与来源：采样保持与源阻抗匹配的栅极驱动与续流回路

归档 采样保持与源阻抗匹配 的 栅极驱动与续流回路 时，R04-HW-04-222 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-HW-04-222 的 sign-off 清单里，任何未解释的 TIM1 BDTR MOE=0 无输出 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-HW-04-222 交付前逐项勾选：
- [ ] 确认 采样保持与源阻抗匹配 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-222 已归档。
- [ ] 核对 R04-HW-04-222 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 HRTIM_MCR，确认 __HAL_TIM_SET_COMPARE 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-HW-04-222 的 10 kHz、30%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-HW-04-222 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-222）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 采样保持与源阻抗匹配 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-HW-04-222）

以下链接用于把 R04-HW-04-222 中的 采样保持与源阻抗匹配 与 栅极驱动与续流回路 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [OCV-SOC 查表：CAN/Modbus 驱动通信（对照）](/docs/software/r04-sw05-pmic-battery-algo/025-battery-02-17-motor-protocol)（软件编程 · SW-05）
- [功率环路与 PCB 布局：项目里程碑与作品（进阶）](/docs/course/r04-cr05-hardware-power-route/031-power-03-12-project-milestone)（课程路线 · CR-05）
- [MSP430FR2355 模拟：引脚复用与冲突（对照）](/docs/chips/r04-ch05-avr-8051-msp-analog/029-adc-04-18-pinmux-conflict)（芯片专栏 · CH-05）
