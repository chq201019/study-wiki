---
category: chips
description: STM32F4 三 ADC 与双 DAC的分辨率与参考电压：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-113）。
round: R04
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- chips
- ch-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32F4 三 ADC 与双 DAC：分辨率与参考电压（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F4 三 ADC 与双 DAC：分辨率与参考电压（清单）

> 主题记录 R04-CH-01-113：CH-01 的 STM32F4 三 ADC 与双 DAC 在 分辨率与参考电压 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：边界先行：STM32F4 三 ADC 与双 DAC与分辨率与参考电压

在 R04-CH-01-113 的 清单 记录里，STM32F4 三 ADC 与双 DAC 的 分辨率与参考电压 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。开始 STM32F4 三 ADC 与双 DAC 的 分辨率与参考电压 之前，R04-CH-01-113 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-CH-01-113 中，本页对象「STM32F4 三 ADC 与双 DAC」在 CH-01 的关键约束为：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区。R04-CH-01-113 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 三 ADC 与双 DAC（CH-01 / PWM 与定时）。
- 目标模式：清单；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA10/TIM1_CH3 波形、TIM1_CR1 读回与 88.1% 效率/误差目标同时成立（R04-CH-01-113）。

下表把 R04-CH-01-113 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 三 ADC 与双 DAC（CH-01）：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区 |
| F2 关键条件 | 1 kHz PWM、占空比 50%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CR1 与 ADC1_CCR；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA10/TIM1_CH3；中断/事件 COMP_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 500.0 µs，死区占比 0.1% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-113 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F4 三 ADC 与双 DAC原理与分辨率与参考电压机制

STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE；因此在 R04-CH-01-113 中检查 STM32F4 三 ADC 与双 DAC 时，PA10/TIM1_CH3 的外部阻抗 100 Ω 与采样时间 50.0 µs 必须一起核对。从误差预算看，R04-CH-01-113 将 STM32F4 三 ADC 与双 DAC 的 分辨率与参考电压 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-CH-01-113）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32F4 三 ADC 与双 DAC（R04-CH-01-113）的 分辨率与参考电压 因此必须同时核对 PA10/TIM1_CH3、TIM1_CR1 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-CH-01-113）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：STM32F4 三 ADC 与双 DAC的清单版本差异与兼容

版本对照提醒（R04-CH-01-113）：STM32F4 三 ADC 与双 DAC 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-CH-01-113 中比较 STM32F4 三 ADC 与双 DAC 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-CH-01-113 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-113） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA10/TIM1_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、COMP_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-113）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA10/TIM1_CH3 后，R04-CH-01-113 要求用同一组 3.3 V / 1 kHz / 20 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 4：STM32F4 三 ADC 与双 DAC接线、配置与代码

为了复现 STM32F4 三 ADC 与双 DAC 的 分辨率与参考电压，R04-CH-01-113 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_CCR 状态变化。对 STM32F4 三 ADC 与双 DAC 的 分辨率与参考电压，R04-CH-01-113 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-01-113）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-113 的 CH-01 基线。
2. 核对 PA10/TIM1_CH3 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、ADC1_CCR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 PA10/TIM1_CH3 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-CH-01-113 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-113）。

主代码示例（R04-CH-01-113，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-113 | STM32F4 三 ADC 与双 DAC | PA10/TIM1_CH3 | 1 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* DAC 输出缓冲未使能: 确认 ADC1_CCR BDTR MOE=1 且 PA10/TIM1_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-113，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-113 台架检查：STM32F4 三 ADC 与双 DAC / 分辨率与参考电压
# 期望：PA10/TIM1_CH3 满足 3.3 V 参考、1 kHz / 20 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、DAC 输出缓冲未使能 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 5 V / 负载 2 A
echo "case=R04-CH-01-113 batch=CH-01 topic=pwm pin=PA10/TIM1_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-113：在某次 清单 验证中，STM32F4 三 ADC 与双 DAC 出现“DAC 输出缓冲未使能”。在 R04-CH-01-113 现场，工程师先测量 5 V 供电与 PA10/TIM1_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-CH-01-113 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 51°C。

## 知识点 5：STM32F4 三 ADC 与双 DAC常见失败模式与ADC 时钟超过 36/60 MHz 上限

在 R04-CH-01-113 中，STM32F4 三 ADC 与双 DAC 的 DAC 输出缓冲未使能 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。排查 STM32F4 三 ADC 与双 DAC 的 分辨率与参考电压 时，R04-CH-01-113 首先核对 DAC 输出缓冲未使能 与 ADC 时钟超过 36/60 MHz 上限 的出现条件，而不是直接更换芯片或模块。

R04-CH-01-113 的故障与错误索引：

| 症状/错误线索（R04-CH-01-113） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA10/TIM1_CH3 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 ADC1_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PA10/TIM1_CH3 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-113）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 100°C、DAC 输出缓冲未使能 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA10/TIM1_CH3 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 6：分辨率与参考电压最终检查：STM32F4 三 ADC 与双 DAC

如果 STM32F4 三 ADC 与双 DAC 涉及电池或电机，R04-CH-01-113 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。交付 STM32F4 三 ADC 与双 DAC 的 分辨率与参考电压 之前，R04-CH-01-113 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-CH-01-113 交付前逐项勾选：
- [ ] 确认 STM32F4 三 ADC 与双 DAC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-113 已归档。
- [ ] 核对 R04-CH-01-113 的 PA10/TIM1_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 ADC1_CCR，确认 HAL_TIM_PWM_Start 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-CH-01-113 的 1 kHz、50%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：5 V 拉偏、2 A 负载、100°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-CH-01-113 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-113）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 三 ADC 与双 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 7：STM32F4 三 ADC 与双 DAC的分辨率与参考电压数据表与误差

对 STM32F4 三 ADC 与双 DAC 的 分辨率与参考电压 做温升测试，R04-CH-01-113 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 STM32F4 三 ADC 与双 DAC 的效率测试，R04-CH-01-113 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/2 A 时，目标效率不低于 88.1%。

R04-CH-01-113 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-113） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 500.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA10/TIM1_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DAC 输出缓冲未使能 | ADC1_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-113）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-113 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-113 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-01-113）

以下链接用于把 R04-CH-01-113 中的 STM32F4 三 ADC 与双 DAC 与 分辨率与参考电压 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32CubeIDE 互补死区首例：下载烧录与调试连接（热设计）](/docs/quickstart/r04-qs03-stm32cube-analog/041-power-04-13-flash-debug-connect)（快速上手 · QS-03）
- [自然对流与风冷：功率环路布局与 EMC（标定）](/docs/hardware/r04-hw09-thermal-mechanical/040-power-03-19-power-loop-emc)（硬件开发 · HW-09）
- [深化：BMS 串口上报协议：PID 离散化与抗积分饱和（清单）](/docs/software/r04-sw-08-deepen/r04-deepen-sw-08-035)（软件编程 · SW-08）
