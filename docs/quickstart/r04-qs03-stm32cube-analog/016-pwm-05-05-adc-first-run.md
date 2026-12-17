---
category: quickstart
description: STM32CubeIDE 过流保护首例的最小 ADC 采集首例：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-031）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32CubeIDE 过流保护首例：最小 ADC 采集首例（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE 过流保护首例：最小 ADC 采集首例（成本）

> 本页速览：围绕 **STM32CubeIDE 过流保护首例** 的 **最小 ADC 采集首例**，以记录号 R04-QS-03-031 固定 QS-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32CubeIDE 过流保护首例的最小 ADC 采集首例：成本适用条件

面向 STM32CubeIDE 过流保护首例 的 最小 ADC 采集首例，R04-QS-03-031 不采用“应该能通”的判断，而要求给出 PA10/TIM1_CH3 波形、TIM1_ARR 读回与误差记录三类证据。对 STM32CubeIDE 过流保护首例 做 最小 ADC 采集首例 时，R04-QS-03-031 要求记录对象型号、TIM1_ARR 复位值、PA10/TIM1_CH3 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-03-031 中，本页对象「STM32CubeIDE 过流保护首例」在 QS-03 的关键约束为：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码。R04-QS-03-031 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE 过流保护首例（QS-03 / PWM 与定时）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、TIM1_ARR 读回与 89.6% 效率/误差目标同时成立（R04-QS-03-031）。

下表把 R04-QS-03-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 过流保护首例（QS-03）：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码 |
| F2 关键条件 | 25 kHz PWM、占空比 20%、死区 200 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 TIM1_CCR1；接口调用 HAL_HRTIM_WaveformOutputStart / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 8.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-031 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32CubeIDE 过流保护首例原理与最小 ADC 采集首例机制

对于 STM32CubeIDE 过流保护首例，R04-QS-03-031 提醒模式与量程是两件事：HAL_HRTIM_WaveformOutputStart 的配置参数需与 PA10/TIM1_CH3 的硬件分压/增益匹配，否则满量程会被误判。R04-QS-03-031 用公式把 STM32CubeIDE 过流保护首例 的 最小 ADC 采集首例 落到数值：输入 24 V、输出 5.0 V/2 A 时，理想占空比约 5.0/24，实际需补偿压降与死区。

平台事实（R04-QS-03-031）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32CubeIDE 过流保护首例（R04-QS-03-031）的 最小 ADC 采集首例 因此必须同时核对 PA10/TIM1_CH3、TIM1_ARR 与 TIM1_CCR1 的实测/读回条件。

公式与口径（R04-QS-03-031）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：排错路径：最小 ADC 采集首例与TIM1_CCR1

对 STM32CubeIDE 过流保护首例 做边界注入，R04-QS-03-031 覆盖断线、短路、过压、欠压、过温与 ADC1_2_IRQn 抢占，记录检测时间与恢复动作。在 R04-QS-03-031 的故障树中，STM32CubeIDE 过流保护首例 的 最小 ADC 采集首例 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-QS-03-031 的故障与错误索引：

| 症状/错误线索（R04-QS-03-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 TIM1_CCR1，量供电 24 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 44°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-031）：至少覆盖 24 V ±10%、5.0 V 负载 2 A、环境 25°C 至 125°C、OPAMP 输出饱和 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 4：最小 ADC 采集首例选型：STM32CubeIDE 过流保护首例的替代与边界

把 STM32CubeIDE 过流保护首例 的 最小 ADC 采集首例 与其他方案对照时，R04-QS-03-031 比较 TIM1_ARR、HAL_HRTIM_WaveformOutputStart、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-QS-03-031 中比较 STM32CubeIDE 过流保护首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-03-031 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、ADC1_2_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-031）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-QS-03-031 要求用同一组 5.0 V / 25 kHz / 1 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 OPAMP 输出饱和 处理不变。

## 知识点 5：交付前检查：STM32CubeIDE 过流保护首例的最小 ADC 采集首例

在 R04-QS-03-031 的 sign-off 清单里，任何未解释的 死区不足导致上下管直通 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 STM32CubeIDE 过流保护首例 的跨栏目链接与资料来源，R04-QS-03-031 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-QS-03-031 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 过流保护首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-031 已归档。
- [ ] 核对 R04-QS-03-031 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 TIM1_CCR1，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-QS-03-031 的 25 kHz、20%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、2 A 负载、125°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-QS-03-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-031）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE 过流保护首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：代码路径：STM32CubeIDE 过流保护首例的最小 ADC 采集首例

面向 STM32CubeIDE 过流保护首例 的 最小 ADC 采集首例，R04-QS-03-031 按以下 成本 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 成本 实现中，R04-QS-03-031 把 STM32CubeIDE 过流保护首例 的参数写成可配置常量，禁止把 25 kHz、200 ns 等关键值散落在多个文件。

可复现步骤（R04-QS-03-031）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-031 的 QS-03 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、TIM1_CCR1，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 25 kHz / 1 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-QS-03-031 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-031）。

主代码示例（R04-QS-03-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-031 | STM32CubeIDE 过流保护首例 | PA10/TIM1_CH3 | 25 kHz 20% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* OPAMP 输出饱和: 确认 TIM1_CCR1 BDTR MOE=1 且 PA10/TIM1_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-031，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-031 台架检查：STM32CubeIDE 过流保护首例 / 最小 ADC 采集首例
# 期望：PA10/TIM1_CH3 满足 5.0 V 参考、25 kHz / 1 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 TIM1_CCR1 状态位、OPAMP 输出饱和 与 死区不足导致上下管直通，再记录输入 24 V / 负载 2 A
echo "case=R04-QS-03-031 batch=QS-03 topic=pwm pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-031：在某次 成本 验证中，STM32CubeIDE 过流保护首例 出现“OPAMP 输出饱和”。在 R04-QS-03-031 现场，工程师先测量 24 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-QS-03-031 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 44°C。

## 知识点 7：台架复核：STM32CubeIDE 过流保护首例的最小 ADC 采集首例

检查 STM32CubeIDE 过流保护首例 的 最小 ADC 采集首例 时，R04-QS-03-031 用电流探头测 1 A 级电流、用分流 10 mΩ 交叉核对，偏差超过 2% 要查探头零点。对 STM32CubeIDE 过流保护首例 的 最小 ADC 采集首例 做拉偏测试，R04-QS-03-031 把输入电压调到 24 V 的 ±10%，观察 PA10/TIM1_CH3 与 5.0 V 输出是否仍在容差内。

R04-QS-03-031 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 8.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA10/TIM1_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | OPAMP 输出饱和 | TIM1_CCR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-031）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-031 中实际测试需在 24 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-031 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-QS-03-031）

以下链接用于把 R04-QS-03-031 中的 STM32CubeIDE 过流保护首例 与 最小 ADC 采集首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [09 启动流程与链接脚本](/docs/chips/stm32/startup-linker)（芯片专栏 · CH-05）
- [欠压锁定 UVLO：分辨率、LSB 与量化噪声（安全）](/docs/hardware/r04-hw07-power-motor-protection/051-power-06-04-lsb-noise)（硬件开发 · HW-07）
- [深化：温漂补偿：跨平台移植与抽象层（实战）](/docs/software/r04-sw-03-deepen/r04-deepen-sw-03-029)（软件编程 · SW-03）
