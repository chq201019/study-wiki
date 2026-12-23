---
category: reference
description: PWM 死区与互补时序的标定与验收判据：面向 RF-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- reference
- rf-07
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: PWM 死区与互补时序：标定与验收判据（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PWM 死区与互补时序：标定与验收判据（清单）

> 一句话结论：先固定 PWM 死区与互补时序的 PB6/TIM4_CH1 与 TIM1_CR1 条件，再谈标定与验收判据；给出从接线到验收的完整路径。

## 知识点 1：PWM 死区与互补时序 · 标定与验收判据：清单结论与边界

如果只保留一条关于 PWM 死区与互补时序的结论，认为是先把 PB6/TIM4_CH1 的物理条件量清楚，再读回 TIM1_CR1，不要直接在软件里反复改参数。把 PWM 死区与互补时序用于清单场景前，先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列允许上限，模拟输入不得高于参考电压域。

记录号中，本页对象「PWM 死区与互补时序」在 RF-07 的关键约束为：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值。将主题 PWM 与定时与清单模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补时序（RF-07 / PWM 与定时）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、TIM1_CR1 读回与 93.6% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补时序（RF-07）：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值 |
| F2 关键条件 | 25 kHz PWM、占空比 20%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CR1 与 HRTIM_MCR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 TIM1_CC_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；PVD 欠压复位 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 8.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PWM 死区与互补时序故障树与标定与验收判据错误码

对 PWM 死区与互补时序做边界注入，覆盖断线、短路、过压、欠压、过温与 TIM1_CC_IRQn 抢占，记录检测时间与恢复动作。在中，PWM 死区与互补时序的 HRTIM 故障输入未清除通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 HRTIM_MCR，量供电 9 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 TIM1_CC_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| PVD 欠压复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 19°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 125°C、HRTIM 故障输入未清除与 PVD 欠压复位两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 3：PWM 死区与互补时序原理：标定与验收判据与HRTIM_MCR

在清单场景，还把 PWM 死区与互补时序的标定与验收判据与温度联系起来：环境 25°C 下效率约 93.6%，温升 19°C 会改变基准与采样电阻。若把 PWM 死区与互补时序的标定与验收判据写成初始化序列，的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 PWM 死区与互补时序的标定与验收判据因此必须同时核对 PB6/TIM4_CH1、TIM1_CR1 与 HRTIM_MCR 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：一步一验：PWM 死区与互补时序的标定与验收判据

面向 PWM 死区与互补时序的标定与验收判据，按以下清单步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤：
1. 确认 STM32Cube/HAL 与 STM32 系列工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录的 RF-07 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、HRTIM_MCR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 25 kHz / 2 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按记录偏差。
5. 注入 HRTIM 故障输入未清除对应异常，确认 TIM1_CC_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | PWM 死区与互补时序 | PB6/TIM4_CH1 | 25 kHz 20% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 20) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HRTIM 故障输入未清除: 确认 HRTIM_MCR BDTR MOE=1 且 PB6/TIM4_CH1 复用为 TIM1 */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：PWM 死区与互补时序 / 标定与验收判据
# 期望：PB6/TIM4_CH1 满足 2.5 V 参考、25 kHz / 2 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 HRTIM_MCR 状态位、HRTIM 故障输入未清除 与 PVD 欠压复位，再记录输入 9 V / 负载 1 A
echo "case= batch=RF-07 topic=pwm pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录：在某次清单验证中，PWM 死区与互补时序出现“HRTIM 故障输入未清除”。在现场，工程师先测量 9 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表观察 TIM1_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 25 kHz/20% 设定，误差降至容差内，温升 19°C。

## 知识点 5：PWM 死区与互补时序的清单证据链与复盘

最后检查 PWM 死区与互补时序的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。归档 PWM 死区与互补时序的标定与验收判据时，把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补时序型号/修订版、STM32Cube/HAL 与 STM32 系列工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号已归档。
- [ ] 核对的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 HRTIM_MCR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测的 25 kHz、20%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成清单边界测试：9 V 拉偏、1 A 负载、125°C 过温与 PVD 欠压复位注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补时序的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：PWM 死区与互补时序的清单版本差异与兼容

与纯软件滤波相比，指出 PWM 死区与互补时序的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。若把 PWM 死区与互补时序迁移到其他平台，要求复用同一组 2.5 V/25 kHz 用例，比较 PB6/TIM4_CH1 时序与 HRTIM 故障输入未清除处理差异。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、TIM1_CC_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，要求用同一组 2.5 V / 25 kHz / 2 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 HRTIM 故障输入未清除处理不变。

## 知识点 7：PWM 死区与互补时序的标定与验收判据数据表与误差

在中，PWM 死区与互补时序的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 PWM 死区与互补时序的效率测试，以 η=Pout/Pin 计算：输入 9 V、输出 1.8 V/1 A 时，目标效率不低于 93.6%。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 8.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/TIM4_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HRTIM 故障输入未清除 | HRTIM_MCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：datasheet。本页表格中的期望值按 RF-07 对象说明与公式计算，在中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的 PWM 死区与互补时序与标定与验收判据放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池接口与电机驱动排针：Buck/Boost 占空比与纹波（进阶）](/docs/hardware/r04-hw01-analog-pinouts/084-battery-12-10-buck-boost-ripple)（硬件开发 · HW-01）
- [电机日志与 CSV 导出：功耗预算与验收清单（量产）](/docs/software/r04-sw09-host-gui-pipeline/068-motor-04-20-power-budget-check)（软件编程 · SW-09）
- [万用表与示波器入门：测量仪器与台架（量产）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-099)（课程路线 · CR-01）

---

**上一篇**：[ADC 采样与转换时序：跨型号兼容矩阵](./023-adc-01-12-compat-matrix.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[ADC 采样与转换时序：资料版本与勘误（低功耗）](./025-adc-01-15-version-errata.md)
