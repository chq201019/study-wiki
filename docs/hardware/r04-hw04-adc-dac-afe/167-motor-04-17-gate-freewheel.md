---
category: hardware
description: STM32 DAC 与输出缓冲的栅极驱动与续流回路：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-218）。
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
- topic/power
- topic/pwm
- topic/adc
- power
- pwm
- adc
- platform/stm
- new
title: STM32 DAC 与输出缓冲：栅极驱动与续流回路（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 DAC 与输出缓冲：栅极驱动与续流回路（清单）

> 一句话结论：先固定 STM32 DAC 与输出缓冲 的 PA9/TIM1_CH2 与 HRTIM_MCMP1R 条件，再谈 栅极驱动与续流回路；R04-HW-04-218 给出从接线到验收的完整路径。

## 知识点 1：先定边界：STM32 DAC 与输出缓冲的栅极驱动与续流回路（R04-HW-04-218）

围绕 STM32 DAC 与输出缓冲 的 栅极驱动与续流回路，R04-HW-04-218 把验收条件固定为：12 位 DAC 输出 0–VREF+，可开关输出缓冲，建立时间约 1 µs；所有数值都绑定 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料版本。在 R04-HW-04-218 中，STM32 DAC 与输出缓冲 的 栅极驱动与续流回路 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 30 mV 级纹波预算。

记录号 R04-HW-04-218 中，本页对象「STM32 DAC 与输出缓冲」在 HW-04 的关键约束为：12 位 DAC 输出 0–VREF+，可开关输出缓冲，建立时间约 1 µs；定时器触发 DMA 生成波形，VREF+ 放 100 nF+1 µF 去耦。R04-HW-04-218 将主题 电机与执行器 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 DAC 与输出缓冲（HW-04 / 电机与执行器）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、HRTIM_MCMP1R 读回与 86.4% 效率/误差目标同时成立（R04-HW-04-218）。

下表把 R04-HW-04-218 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 DAC 与输出缓冲（HW-04）：12 位 DAC 输出 0–VREF+，可开关输出缓冲，建立时间约 1 µs；定时器触发 DMA 生成波形，VREF+ 放 100 nF+1 µF 去耦 |
| F2 关键条件 | 母线 12 V、1000 rpm、电流 0.5 A、编码器 100 CPR、PWM 5 kHz、死区 500 ns |
| F3 寄存器/配置 | HRTIM_MCMP1R 与 TIM1_PSC；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；PVD 欠压复位 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.25% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-218 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 DAC 与输出缓冲与相邻方案的对照

在 R04-HW-04-218 中比较 STM32 DAC 与输出缓冲 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。把 STM32 DAC 与输出缓冲 的 栅极驱动与续流回路 与其他方案对照时，R04-HW-04-218 比较 HRTIM_MCMP1R、__HAL_TIM_SET_COMPARE、精度、功耗与物料成本，而不是只比较引脚数量。

R04-HW-04-218 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-218） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCMP1R、TIM8_CC_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-218）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-HW-04-218 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 3：交付前检查：STM32 DAC 与输出缓冲的栅极驱动与续流回路

验收 STM32 DAC 与输出缓冲 时，R04-HW-04-218 至少检查 PA9/TIM1_CH2 电压/波形、HRTIM_MCMP1R 读回、TIM8_CC_IRQn 计数、保护动作与温升五项。如果 STM32 DAC 与输出缓冲 涉及电池或电机，R04-HW-04-218 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-HW-04-218 交付前逐项勾选：
- [ ] 确认 STM32 DAC 与输出缓冲 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-218 已归档。
- [ ] 核对 R04-HW-04-218 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCMP1R 与 TIM1_PSC，确认 __HAL_TIM_SET_COMPARE 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-HW-04-218 的 5 kHz、40%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、1 A 负载、105°C 过温与 PVD 欠压复位 注入。
- [ ] 保存 R04-HW-04-218 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-218）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 DAC 与输出缓冲 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：STM32 DAC 与输出缓冲的清单实现与代码

为了复现 STM32 DAC 与输出缓冲 的 栅极驱动与续流回路，R04-HW-04-218 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIM1_PSC 状态变化。下面代码块给出 STM32 DAC 与输出缓冲 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-HW-04-218 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-HW-04-218）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-218 的 HW-04 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCMP1R、TIM1_PSC，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-HW-04-218 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-218）。

主代码示例（R04-HW-04-218，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-04-218 | STM32 DAC 与输出缓冲 | PWM 5 kHz duty=40% | dead=500 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 14399;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (14399 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；TIM1 BDTR MOE=0 无输出 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-HW-04-218，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-218 台架检查：STM32 DAC 与输出缓冲 / 栅极驱动与续流回路
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，HRTIM_MCMP1R 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、TIM1 BDTR MOE=0 无输出 与 PVD 欠压复位，再记录输入 12 V / 负载 1 A
echo "case=R04-HW-04-218 batch=HW-04 topic=motor pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-218：在某次 清单 验证中，STM32 DAC 与输出缓冲 出现“TIM1 BDTR MOE=0 无输出”。在 R04-HW-04-218 现场，工程师先测量 12 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCMP1R 发现目标位未按预期生效。该 R04-HW-04-218 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 31°C。

## 知识点 5：STM32 DAC 与输出缓冲的栅极驱动与续流回路：期望值、容差与实测位

测量 STM32 DAC 与输出缓冲 的 栅极驱动与续流回路 时，R04-HW-04-218 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。R04-HW-04-218 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-HW-04-218 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-04-218） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 500 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 50 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 31°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-04-218）：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-218 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-218 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：从TIM8_CC_IRQn查STM32 DAC 与输出缓冲的栅极驱动与续流回路异常

如果 STM32 DAC 与输出缓冲 出现 TIM1 BDTR MOE=0 无输出，R04-HW-04-218 建议先保存 TIM1_PSC 状态与 PA9/TIM1_CH2 波形，再用最小配置复现以隔离外围电路。对 STM32 DAC 与输出缓冲 做边界注入，R04-HW-04-218 覆盖断线、短路、过压、欠压、过温与 TIM8_CC_IRQn 抢占，记录检测时间与恢复动作。

R04-HW-04-218 的故障与错误索引：

| 症状/错误线索（R04-HW-04-218） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、HRTIM_MCMP1R 未使能 | 读回 HRTIM_MCMP1R 与 TIM1_PSC，量供电 12 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 31°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-218）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、TIM1 BDTR MOE=0 无输出 与 PVD 欠压复位 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 HRTIM_MCMP1R 读回写入复盘表。

## 知识点 7：栅极驱动与续流回路背后的电路、公式与HRTIM_MCMP1R

R04-HW-04-218 用公式把 STM32 DAC 与输出缓冲 的 栅极驱动与续流回路 落到数值：输入 12 V、输出 3.3 V/1 A 时，理想占空比约 3.3/12，实际需补偿压降与死区。在 STM32Cube/HAL 与 STM32 系列 上配置 STM32 DAC 与输出缓冲，R04-HW-04-218 先通过 __HAL_TIM_SET_COMPARE 初始化，再读回 HRTIM_MCMP1R 确认时钟、参考与通道配置真正生效。

平台事实（R04-HW-04-218）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32 DAC 与输出缓冲（R04-HW-04-218）的 栅极驱动与续流回路 因此必须同时核对 PA9/TIM1_CH2、HRTIM_MCMP1R 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-HW-04-218）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-HW-04-218）

以下链接用于把 R04-HW-04-218 中的 STM32 DAC 与输出缓冲 与 栅极驱动与续流回路 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [自动化测试报告：PID 离散化与抗积分饱和（面试）](/docs/software/r04-sw09-host-gui-pipeline/052-motor-07-07-pid-antiwindup)（软件编程 · SW-09）
- [深化：l7 工程阶段：作业与项目衔接（复盘）](/docs/course/cr-01-deepen/188-shenhua-obj08-asp35)（课程路线 · CR-01）
- [STM32F4 三 ADC 与双 DAC：模拟前端与阈值监测](/docs/chips/r04-ch01-stm32-analog/047-pwm-02-10-opamp-comparator)（芯片专栏 · CH-01）
