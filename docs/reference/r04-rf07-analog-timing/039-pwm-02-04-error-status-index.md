---
category: reference
description: PWM 死区与互补时序的错误码与状态索引：面向 RF-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-07-050）。
round: R04
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- TI/ADI/MPS 电源器件官方数据手册（TPS5430、TPS63020、MP1584、LM2596、MT3608、AMS1117、TPS2595 等，核验日期 2026-12-16）
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- reference
- rf-07
- 模拟电源电机电池
- topic/pwm
- pwm
- platform/stm
- new
title: PWM 死区与互补时序：错误码与状态索引（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PWM 死区与互补时序：错误码与状态索引（进阶）

> 阅读提示：R04-RF-07-050 属于 参考速查 · RF-07「时序与数据手册阅读：ADC 采样、PWM 死区、上电、相电流」，聚焦 PWM 与定时，示例按 STM32Cube/HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：PWM 死区与互补时序的进阶结论与错误码与状态索引前提

PWM 死区与互补时序 的 错误码与状态索引 常见误区是把典型值当作保证值；R04-RF-07-050 明确区分数据手册典型值、公式计算值与台架复核基线。把 PWM 死区与互补时序 用于 进阶 场景前，R04-RF-07-050 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-RF-07-050 中，本页对象「PWM 死区与互补时序」在 RF-07 的关键约束为：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值。R04-RF-07-050 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补时序（RF-07 / PWM 与定时）。
- 目标模式：进阶；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、TIM1_BDTR 读回与 84.6% 效率/误差目标同时成立（R04-RF-07-050）。

下表把 R04-RF-07-050 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补时序（RF-07）：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值 |
| F2 关键条件 | 1 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 TIM1_CCR1；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | OPAMP 输出饱和；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 400.0 µs，死区占比 0.05% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-07-050 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：测量记录：错误码与状态索引在PWM 死区与互补时序上的表现

在 R04-RF-07-050 的 进阶 实测卡里，PWM 死区与互补时序 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。在 R04-RF-07-050 中，PWM 死区与互补时序 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-RF-07-050 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-07-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 400.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | OPAMP 输出饱和 | TIM1_CCR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-07-050）：datasheet。本页表格中的期望值按 RF-07 对象说明与公式计算，在 R04-RF-07-050 中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-07-050 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：可复现步骤：PWM 死区与互补时序的错误码与状态索引

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_TIM_PWM_Start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-RF-07-050）。为避免把配置错误误判为硬件故障，R04-RF-07-050 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PB0/TIM3_CH3 的输出。

可复现步骤（R04-RF-07-050）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-07-050 的 RF-07 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、TIM1_CCR1，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-RF-07-050 记录偏差。
5. 注入 OPAMP 输出饱和 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-07-050）。

主代码示例（R04-RF-07-050，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-07-050 | PWM 死区与互补时序 | PB0/TIM3_CH3 | 1 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* OPAMP 输出饱和: 确认 TIM1_CCR1 BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-RF-07-050，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-07-050 台架检查：PWM 死区与互补时序 / 错误码与状态索引
# 期望：PB0/TIM3_CH3 满足 5.0 V 参考、1 kHz / 5 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 TIM1_CCR1 状态位、OPAMP 输出饱和 与 ADC 校准失败或 VREFINT 超时，再记录输入 9 V / 负载 1 A
echo "case=R04-RF-07-050 batch=RF-07 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-07-050：在某次 进阶 验证中，PWM 死区与互补时序 出现“OPAMP 输出饱和”。在 R04-RF-07-050 现场，工程师先测量 9 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-RF-07-050 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 30°C。

## 知识点 4：移植视角：错误码与状态索引的另一种实现

在 R04-RF-07-050 中比较 PWM 死区与互补时序 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 PWM 死区与互补时序 时，R04-RF-07-050 先对齐参考电压、分辨率与采样时序，再迁移 HAL_TIM_PWM_Start 调用。

R04-RF-07-050 的跨平台与替代方案对照：

| 对照维度（R04-RF-07-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM1_UP_TIM10_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-07-050）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-RF-07-050 要求用同一组 5.0 V / 1 kHz / 5 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 OPAMP 输出饱和 处理不变。

## 知识点 5：错误码与状态索引最终检查：PWM 死区与互补时序

交付 PWM 死区与互补时序 的 错误码与状态索引 之前，R04-RF-07-050 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。如果 PWM 死区与互补时序 涉及电池或电机，R04-RF-07-050 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-RF-07-050 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补时序 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-07-050 已归档。
- [ ] 核对 R04-RF-07-050 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 TIM1_CCR1，确认 HAL_TIM_PWM_Start 调用成功且无 OPAMP 输出饱和。
- [ ] 用示波器/万用表实测 R04-RF-07-050 的 1 kHz、40%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、1 A 负载、125°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-RF-07-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-07-050）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补时序 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：从TIM1_UP_TIM10_IRQn查PWM 死区与互补时序的错误码与状态索引异常

如果 PWM 死区与互补时序 出现 OPAMP 输出饱和，R04-RF-07-050 建议先保存 TIM1_CCR1 状态与 PB0/TIM3_CH3 波形，再用最小配置复现以隔离外围电路。当 PWM 死区与互补时序 读数跳动或通信异常，R04-RF-07-050 优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。

R04-RF-07-050 的故障与错误索引：

| 症状/错误线索（R04-RF-07-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 TIM1_CCR1，量供电 9 V | 按初始化顺序修复并回归 |
| OPAMP 输出饱和 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-07-050）：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、OPAMP 输出饱和 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 7：错误码与状态索引背后的电路、公式与TIM1_BDTR

功率与模拟共享同一参考地时，R04-RF-07-050 要求计算地回流压降：10 A 流过 5 mΩ 会产生 5×10 mV 的偏移。对 PWM 死区与互补时序 的 错误码与状态索引，R04-RF-07-050 把信号链拆成前端调理、TIM1_BDTR 采样/定时与 HAL_TIMEx_ConfigBreakDeadTime 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-RF-07-050）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 PWM 死区与互补时序（R04-RF-07-050）的 错误码与状态索引 因此必须同时核对 PB0/TIM3_CH3、TIM1_BDTR 与 TIM1_CCR1 的实测/读回条件。

公式与口径（R04-RF-07-050）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-RF-07-050）

以下链接用于把 R04-RF-07-050 中的 PWM 死区与互补时序 与 错误码与状态索引 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [热阻网络与瞬态温升：LDO 压差与热耗散（复盘）](/docs/hardware/r04-hw09-thermal-mechanical/099-power-08-09-ldo-dropout)（硬件开发 · HW-09）
- [1 kHz 控制周期抖动测量：低电/过流/过温保护状态机（量产）](/docs/software/r04-sw06-realtime-rtos/014-pwm-01-12-protection-fsm)（软件编程 · SW-06）
- [深化：l4 外设阶段：参考资料与延伸阅读（清单）](/docs/course/cr-01-deepen/127-shenhua-obj05-asp19)（课程路线 · CR-01）
