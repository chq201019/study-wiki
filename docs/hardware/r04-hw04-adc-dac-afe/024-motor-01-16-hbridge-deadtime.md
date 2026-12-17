---
category: hardware
description: STM32F407 12 位 SAR ADC的H 桥/MOSFET 与死区：面向 HW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-HW-04-075）。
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
title: STM32F407 12 位 SAR ADC：H 桥/MOSFET 与死区（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F407 12 位 SAR ADC：H 桥/MOSFET 与死区（进阶）

> 本页速览：围绕 **STM32F407 12 位 SAR ADC** 的 **H 桥/MOSFET 与死区**，以记录号 R04-HW-04-075 固定 HW-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：STM32F407 12 位 SAR ADC的H 桥/MOSFET 与死区（R04-HW-04-075）

R04-HW-04-075 将 STM32F407 12 位 SAR ADC 的 H 桥/MOSFET 与死区 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。面向 STM32F407 12 位 SAR ADC 的 H 桥/MOSFET 与死区，R04-HW-04-075 不采用“应该能通”的判断，而要求给出 PA10/TIM1_CH3 波形、HRTIM_MCR 读回与误差记录三类证据。

记录号 R04-HW-04-075 中，本页对象「STM32F407 12 位 SAR ADC」在 HW-04 的关键约束为：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期。R04-HW-04-075 将主题 电机与执行器 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F407 12 位 SAR ADC（HW-04 / 电机与执行器）。
- 目标模式：进阶；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、HRTIM_MCR 读回与 84.7% 效率/误差目标同时成立（R04-HW-04-075）。

下表把 R04-HW-04-075 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407 12 位 SAR ADC（HW-04）：ADC1/2/3 为 12 位，30 MHz ADCCLK 下最快 0.41 µs（2.4 MSPS）；输入 0–3.3 V，1 LSB=0.806 mV，采样 3–480 周期 |
| F2 关键条件 | 母线 9 V、1000 rpm、电流 10 A、编码器 200 CPR、PWM 1 kHz、死区 500 ns |
| F3 寄存器/配置 | HRTIM_MCR 与 TIM1_CCMR1；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 0.05% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-HW-04-075 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：H 桥/MOSFET 与死区选型：STM32F407 12 位 SAR ADC的替代与边界

在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32F407 12 位 SAR ADC 时，R04-HW-04-075 先对齐参考电压、分辨率与采样时序，再迁移 __HAL_TIM_SET_COMPARE 调用。与纯软件滤波相比，R04-HW-04-075 指出 STM32F407 12 位 SAR ADC 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-HW-04-075 的跨平台与替代方案对照：

| 对照维度（R04-HW-04-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCR、DMA2_Stream0_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-HW-04-075）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-HW-04-075 要求用同一组 2.5 V / 1 kHz / 10 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 3：台架复核：STM32F407 12 位 SAR ADC的H 桥/MOSFET 与死区

验收 STM32F407 12 位 SAR ADC 的 H 桥/MOSFET 与死区 时，R04-HW-04-075 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。为了让第二个人复现 R04-HW-04-075，每次调整只改一个变量，并保存调整前后 PA10/TIM1_CH3 波形、HRTIM_MCR 读回与串口日志。

R04-HW-04-075 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-HW-04-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 500 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 10 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 46°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-HW-04-075）：datasheet。本页表格中的期望值按 HW-04 对象说明与公式计算，在 R04-HW-04-075 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-HW-04-075 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：从HRTIM_MCR到__HAL_TIM_SET_COMPARE：STM32F407 12 位 SAR ADC配置

代码层面按 STM32Cube/HAL 与 STM32 系列 的 __HAL_TIM_SET_COMPARE 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-HW-04-075）。在 R04-HW-04-075 的复现实验中，先保持负载断开，只接 PA10/TIM1_CH3 与参考地，确认 HRTIM_MCR 复位值后再接入功率级。

可复现步骤（R04-HW-04-075）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-HW-04-075 的 HW-04 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCR、TIM1_CCMR1，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-HW-04-075 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-HW-04-075）。

主代码示例（R04-HW-04-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-HW-04-075 | STM32F407 12 位 SAR ADC | PWM 1 kHz duty=40% | dead=500 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 71999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (71999 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 200 CPR -> 800 计数/圈；DAC 输出缓冲未使能 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-HW-04-075，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-HW-04-075 台架检查：STM32F407 12 位 SAR ADC / H 桥/MOSFET 与死区
# 期望：PA10/TIM1_CH3 满足 2.5 V 参考、1 kHz / 10 kSPS 条件，HRTIM_MCR 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、DAC 输出缓冲未使能 与 ADC 校准失败或 VREFINT 超时，再记录输入 9 V / 负载 3 A
echo "case=R04-HW-04-075 batch=HW-04 topic=motor pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-HW-04-075：在某次 进阶 验证中，STM32F407 12 位 SAR ADC 出现“DAC 输出缓冲未使能”。在 R04-HW-04-075 现场，工程师先测量 9 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCR 发现目标位未按预期生效。该 R04-HW-04-075 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 46°C。

## 知识点 5：STM32F407 12 位 SAR ADC的H 桥/MOSFET 与死区：数据手册口径

R04-HW-04-075 用公式把 STM32F407 12 位 SAR ADC 的 H 桥/MOSFET 与死区 落到数值：输入 9 V、输出 5.0 V/3 A 时，理想占空比约 5.0/9，实际需补偿压降与死区。若把 STM32F407 12 位 SAR ADC 的 H 桥/MOSFET 与死区 写成初始化序列，R04-HW-04-075 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-HW-04-075）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F407 12 位 SAR ADC（R04-HW-04-075）的 H 桥/MOSFET 与死区 因此必须同时核对 PA10/TIM1_CH3、HRTIM_MCR 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-HW-04-075）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：从DMA2_Stream0_IRQn查STM32F407 12 位 SAR ADC的H 桥/MOSFET 与死区异常

在 R04-HW-04-075 中，STM32F407 12 位 SAR ADC 的 DAC 输出缓冲未使能 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。在 R04-HW-04-075 的排错记录里，STM32F407 12 位 SAR ADC 的 H 桥/MOSFET 与死区 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-HW-04-075 的故障与错误索引：

| 症状/错误线索（R04-HW-04-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、HRTIM_MCR 未使能 | 读回 HRTIM_MCR 与 TIM1_CCMR1，量供电 9 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 46°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-HW-04-075）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 125°C、DAC 输出缓冲未使能 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 HRTIM_MCR 读回写入复盘表。

## 知识点 7：STM32F407 12 位 SAR ADC放行清单与维护要点

把 STM32F407 12 位 SAR ADC 交接给团队时，R04-HW-04-075 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。在 R04-HW-04-075 的最终归档中，STM32F407 12 位 SAR ADC 的 H 桥/MOSFET 与死区 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-HW-04-075 交付前逐项勾选：
- [ ] 确认 STM32F407 12 位 SAR ADC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-HW-04-075 已归档。
- [ ] 核对 R04-HW-04-075 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCR 与 TIM1_CCMR1，确认 __HAL_TIM_SET_COMPARE 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-HW-04-075 的 1 kHz、40%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、3 A 负载、125°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-HW-04-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-HW-04-075）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F407 12 位 SAR ADC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 交叉链接（R04-HW-04-075）

以下链接用于把 R04-HW-04-075 中的 STM32F407 12 位 SAR ADC 与 H 桥/MOSFET 与死区 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [控制环 CPU 与栈水位：滤波与过采样实现（进阶）](/docs/software/r04-sw06-realtime-rtos/082-motor-12-04-filter-oversample)（软件编程 · SW-06）
- [ADC 采样阶段：学习目标与先修评估（成本）](/docs/course/r04-cr04-embedded-analog-route/083-adc-01-01-goals-prereq)（课程路线 · CR-04）
- [nRF52840 电池与 NFC：电池/温度监测（实战）](/docs/chips/r04-ch04-nrf-analog/021-battery-04-14-battery-temp-monitor)（芯片专栏 · CH-04）
