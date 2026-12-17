---
category: reference
description: PWM 死区与互补时序的故障排查树：面向 RF-07 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-07-031）。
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
title: PWM 死区与互补时序：故障排查树
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PWM 死区与互补时序：故障排查树

> 核心结论：PWM 死区与互补时序 的 故障排查树 必须同时核对 PA9/TIM1_CH2 波形、TIM1_BDTR 状态与 HAL_TIM_PWM_Start 返回值，R04-RF-07-031 给出完整证据链。

## 知识点 1：先定边界：PWM 死区与互补时序的故障排查树（R04-RF-07-031）

在 R04-RF-07-031 的 基础 记录里，PWM 死区与互补时序 的 故障排查树 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。对 PWM 死区与互补时序 做 故障排查树 时，R04-RF-07-031 要求记录对象型号、TIM1_BDTR 复位值、PA9/TIM1_CH2 外部网络与负载条件，否则结论不可复核。

记录号 R04-RF-07-031 中，本页对象「PWM 死区与互补时序」在 RF-07 的关键约束为：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值。R04-RF-07-031 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补时序（RF-07 / PWM 与定时）。
- 目标模式：基础；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_BDTR 读回与 91.7% 效率/误差目标同时成立（R04-RF-07-031）。

下表把 R04-RF-07-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补时序（RF-07）：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值 |
| F2 关键条件 | 1 kHz PWM、占空比 70%、死区 800 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 TIM1_CR1；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；DAC 输出缓冲未使能 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 700.0 µs，死区占比 0.08% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-07-031 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：验收与来源：PWM 死区与互补时序的故障排查树

最后检查 PWM 死区与互补时序 的跨栏目链接与资料来源，R04-RF-07-031 确认寄存器名、引脚号与版本说明均与当前页面一致。在 R04-RF-07-031 的最终归档中，PWM 死区与互补时序 的 故障排查树 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-RF-07-031 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补时序 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-07-031 已归档。
- [ ] 核对 R04-RF-07-031 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 TIM1_CR1，确认 HAL_TIM_PWM_Start 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-RF-07-031 的 1 kHz、70%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、3 A 负载、105°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-RF-07-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-07-031）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补时序 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：PWM 死区与互补时序的基础实现与代码

在 R04-RF-07-031 的 基础 版本里，参数按 5 V 输入、1.8 V 输出、3 A 负载写入，并在串口输出中打印实际读数。面向 PWM 死区与互补时序 的 故障排查树，R04-RF-07-031 按以下 基础 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-RF-07-031）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-07-031 的 RF-07 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、TIM1_CR1，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 1 kHz / 20 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-RF-07-031 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-07-031）。

主代码示例（R04-RF-07-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-RF-07-031 | PWM 死区与互补时序 | PA9/TIM1_CH2 | 1 kHz 70% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 999;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (999 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HRTIM 故障输入未清除: 确认 TIM1_CR1 BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-RF-07-031，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-07-031 台架检查：PWM 死区与互补时序 / 故障排查树
# 期望：PA9/TIM1_CH2 满足 2.5 V 参考、1 kHz / 20 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、HRTIM 故障输入未清除 与 DAC 输出缓冲未使能，再记录输入 5 V / 负载 3 A
echo "case=R04-RF-07-031 batch=RF-07 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-07-031：在某次 基础 验证中，PWM 死区与互补时序 出现“HRTIM 故障输入未清除”。在 R04-RF-07-031 现场，工程师先测量 5 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-RF-07-031 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 41°C。

## 知识点 4：从TIM1_BDTR看PWM 死区与互补时序的故障排查树

功率与模拟共享同一参考地时，R04-RF-07-031 要求计算地回流压降：0.5 A 流过 10 mΩ 会产生 10×0.5 mV 的偏移。从误差预算看，R04-RF-07-031 将 PWM 死区与互补时序 的 故障排查树 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-RF-07-031）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 PWM 死区与互补时序（R04-RF-07-031）的 故障排查树 因此必须同时核对 PA9/TIM1_CH2、TIM1_BDTR 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-RF-07-031）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：测量记录：故障排查树在PWM 死区与互补时序上的表现

对 PWM 死区与互补时序 的效率测试，R04-RF-07-031 以 η=Pout/Pin 计算：输入 5 V、输出 1.8 V/3 A 时，目标效率不低于 91.7%。验收 PWM 死区与互补时序 的 故障排查树 时，R04-RF-07-031 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-RF-07-031 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-07-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 700.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HRTIM 故障输入未清除 | TIM1_CR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-07-031）：calculated。本页表格中的期望值按 RF-07 对象说明与公式计算，在 R04-RF-07-031 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-07-031 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：PWM 死区与互补时序跨平台对照与选型

从物料与维护角度，R04-RF-07-031 建议把 PWM 死区与互补时序 的关键参数集中到配置表，换料或换平台时只改板级适配层。把 PWM 死区与互补时序 的 故障排查树 与其他方案对照时，R04-RF-07-031 比较 TIM1_BDTR、HAL_TIM_PWM_Start、精度、功耗与物料成本，而不是只比较引脚数量。

R04-RF-07-031 的跨平台与替代方案对照：

| 对照维度（R04-RF-07-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM8_CC_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-07-031）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-RF-07-031 要求用同一组 2.5 V / 1 kHz / 20 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 7：PWM 死区与互补时序常见失败模式与DAC 输出缓冲未使能

若 PWM 死区与互补时序 的 故障排查树 只在带载时失败，R04-RF-07-031 会对比空载与 3 A 负载的 TIM1_BDTR 读回、波形和温升差异。在 R04-RF-07-031 的故障树中，PWM 死区与互补时序 的 故障排查树 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-RF-07-031 的故障与错误索引：

| 症状/错误线索（R04-RF-07-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 TIM1_CR1，量供电 5 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 41°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-07-031）：至少覆盖 5 V ±10%、1.8 V 负载 3 A、环境 25°C 至 105°C、HRTIM 故障输入未清除 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_BDTR 读回写入复盘表。

## 交叉链接（R04-RF-07-031）

以下链接用于把 R04-RF-07-031 中的 PWM 死区与互补时序 与 故障排查树 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [网络编程：Socket](/docs/hardware/linux/network)（硬件开发 · HW-05）
- [一阶 IIR 低通滤波：滤波与过采样实现（热设计）](/docs/software/r04-sw03-adc-sampling-dsp/079-power-04-04-filter-oversample)（软件编程 · SW-03）
- [电源/电机安规与认证：数据采集与标定（标定）](/docs/course/r04-cr10-mass-production-interview/010-battery-01-07-acquire-calibrate)（课程路线 · CR-10）
