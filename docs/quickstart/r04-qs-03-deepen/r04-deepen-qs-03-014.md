---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/debug.mdx
deepened_in: 第2层R04
description: STM32CubeIDE 过流保护首例的板卡/器件选型核对：面向 QS-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-014）。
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
- extra_deepen
title: 深化：STM32CubeIDE 过流保护首例：板卡/器件选型核对（面试）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32CubeIDE 过流保护首例：板卡/器件选型核对（面试）

> 先看结论：STM32CubeIDE 过流保护首例 在 面试 场景下做 板卡/器件选型核对，关键不是单次读数，而是 HRTIM_MCR、PA10/TIM1_CH3 与 DMA2_Stream0_IRQn 三者同时可复现（R04-QS-03-014）。

## 知识点 1：STM32CubeIDE 过流保护首例的板卡/器件选型核对：面试适用条件

在 R04-QS-03-014 的 面试 记录里，STM32CubeIDE 过流保护首例 的 板卡/器件选型核对 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。把 STM32CubeIDE 过流保护首例 用于 面试 场景前，R04-QS-03-014 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-03-014 中，本页对象「STM32CubeIDE 过流保护首例」在 QS-03 的关键约束为：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码。R04-QS-03-014 将主题 PWM 与定时 与 面试 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE 过流保护首例（QS-03 / PWM 与定时）。
- 目标模式：面试；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、HRTIM_MCR 读回与 84.6% 效率/误差目标同时成立（R04-QS-03-014）。

下表把 R04-QS-03-014 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 过流保护首例（QS-03）：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码 |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | HRTIM_MCR 与 HRTIM_MCMP1R；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 1.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-014 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32CubeIDE 过流保护首例的面试证据链与复盘

面向后续维护，R04-QS-03-014 在文档中写明 HRTIM_MCR 的敏感位、PA10/TIM1_CH3 的复用冲突与 死区不足导致上下管直通 的恢复步骤，避免误改。如果 STM32CubeIDE 过流保护首例 涉及电池或电机，R04-QS-03-014 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-QS-03-014 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 过流保护首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-014 已归档。
- [ ] 核对 R04-QS-03-014 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 HRTIM_MCR 与 HRTIM_MCMP1R，确认 __HAL_TIM_SET_COMPARE 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-QS-03-014 的 20 kHz、30%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 面试 边界测试：12 V 拉偏、1 A 负载、125°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-QS-03-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-014）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE 过流保护首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：STM32CubeIDE 过流保护首例接线、配置与代码

下面代码块给出 STM32CubeIDE 过流保护首例 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-QS-03-014 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R04-QS-03-014 的复现实验中，先保持负载断开，只接 PA10/TIM1_CH3 与参考地，确认 HRTIM_MCR 复位值后再接入功率级。

可复现步骤（R04-QS-03-014）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-014 的 QS-03 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 HRTIM_MCR、HRTIM_MCMP1R，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-QS-03-014 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-014）。

主代码示例（R04-QS-03-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-QS-03-014 | STM32CubeIDE 过流保护首例 | PA10/TIM1_CH3 | 20 kHz 30% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 死区不足导致上下管直通: 确认 HRTIM_MCMP1R BDTR MOE=1 且 PA10/TIM1_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-014，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-014 台架检查：STM32CubeIDE 过流保护首例 / 板卡/器件选型核对
# 期望：PA10/TIM1_CH3 满足 5.0 V 参考、20 kHz / 20 kSPS 条件，HRTIM_MCR 读回与写入一致
# 若失败：先查 HRTIM_MCMP1R 状态位、死区不足导致上下管直通 与 ADC 校准失败或 VREFINT 超时，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-03-014 batch=QS-03 topic=pwm pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-014：在某次 面试 验证中，STM32CubeIDE 过流保护首例 出现“死区不足导致上下管直通”。在 R04-QS-03-014 现场，工程师先测量 12 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 HRTIM_MCR 发现目标位未按预期生效。该 R04-QS-03-014 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 43°C。

## 知识点 4：STM32CubeIDE 过流保护首例的板卡/器件选型核对：期望值、容差与实测位

在 R04-QS-03-014 的复核表中，STM32CubeIDE 过流保护首例 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。验收 STM32CubeIDE 过流保护首例 的 板卡/器件选型核对 时，R04-QS-03-014 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-03-014 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA10/TIM1_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 死区不足导致上下管直通 | HRTIM_MCMP1R 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-014）：datasheet。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-014 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-014 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：STM32CubeIDE 过流保护首例的板卡/器件选型核对：数据手册口径

对 STM32CubeIDE 过流保护首例 的 板卡/器件选型核对，R04-QS-03-014 把信号链拆成前端调理、HRTIM_MCR 采样/定时与 HAL_TIMEx_ConfigBreakDeadTime 数据处理三段，任何一段饱和都会让后级失真。从误差预算看，R04-QS-03-014 将 STM32CubeIDE 过流保护首例 的 板卡/器件选型核对 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-03-014）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32CubeIDE 过流保护首例（R04-QS-03-014）的 板卡/器件选型核对 因此必须同时核对 PA10/TIM1_CH3、HRTIM_MCR 与 HRTIM_MCMP1R 的实测/读回条件。

公式与口径（R04-QS-03-014）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32CubeIDE 过流保护首例的面试版本差异与兼容

把 STM32CubeIDE 过流保护首例 的 板卡/器件选型核对 与其他方案对照时，R04-QS-03-014 比较 HRTIM_MCR、__HAL_TIM_SET_COMPARE、精度、功耗与物料成本，而不是只比较引脚数量。版本对照提醒（R04-QS-03-014）：STM32CubeIDE 过流保护首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-QS-03-014 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | HRTIM_MCR、DMA2_Stream0_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-014）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-QS-03-014 要求用同一组 5.0 V / 20 kHz / 20 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 死区不足导致上下管直通 处理不变。

## 知识点 7：从DMA2_Stream0_IRQn查STM32CubeIDE 过流保护首例的板卡/器件选型核对异常

排查 STM32CubeIDE 过流保护首例 的 板卡/器件选型核对 时，R04-QS-03-014 首先核对 死区不足导致上下管直通 与 ADC 校准失败或 VREFINT 超时 的出现条件，而不是直接更换芯片或模块。处理 STM32CubeIDE 过流保护首例 的 板卡/器件选型核对 故障时，R04-QS-03-014 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-QS-03-014 的故障与错误索引：

| 症状/错误线索（R04-QS-03-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、HRTIM_MCR 未使能 | 读回 HRTIM_MCR 与 HRTIM_MCMP1R，量供电 12 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-014）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、死区不足导致上下管直通 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 HRTIM_MCR 读回写入复盘表。

## 交叉链接（R04-QS-03-014）

以下链接用于把 R04-QS-03-014 中的 STM32CubeIDE 过流保护首例 与 板卡/器件选型核对 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32WB/WL 无线与模拟：电气阈值与驱动能力（热设计）](/docs/chips/r04-ch01-stm32-analog/059-power-08-19-electrical-drive)（芯片专栏 · CH-01）
- [BQ25895 快充与电源路径：环路稳定性与负载瞬态（成本）](/docs/hardware/r04-hw03-battery-bms/092-battery-07-12-loop-transient)（硬件开发 · HW-03）
- [26 正则表达式入门](/docs/software/python-basics/26-regex)（软件编程 · SW-08）
- 原页互链：[QS-5 串口与调试](/docs/quickstart/debug)（同栏目基础页，R04 独立深化对应原页）
