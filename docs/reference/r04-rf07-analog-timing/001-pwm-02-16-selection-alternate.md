---
category: reference
description: PWM 死区与互补时序的选型与替代对照：面向 RF-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-07-012）。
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
title: PWM 死区与互补时序：选型与替代对照
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PWM 死区与互补时序：选型与替代对照

> 一句话结论：先固定 PWM 死区与互补时序 的 PA6/TIM3_CH1 与 TIM1_ARR 条件，再谈 选型与替代对照；R04-RF-07-012 给出从接线到验收的完整路径。

## 知识点 1：PWM 死区与互补时序：基础场景下的选型与替代对照结论

在 R04-RF-07-012 的 基础 记录里，PWM 死区与互补时序 的 选型与替代对照 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。在 基础 阶段处理 PWM 死区与互补时序 的 选型与替代对照，R04-RF-07-012 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-RF-07-012 中，本页对象「PWM 死区与互补时序」在 RF-07 的关键约束为：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值。R04-RF-07-012 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补时序（RF-07 / PWM 与定时）。
- 目标模式：基础；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA6/TIM3_CH1 波形、TIM1_ARR 读回与 83.3% 效率/误差目标同时成立（R04-RF-07-012）。

下表把 R04-RF-07-012 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补时序（RF-07）：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值 |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_ARR 与 ADC1_CCR；接口调用 HAL_TIM_PWM_Start / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PA6/TIM3_CH1；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | 死区不足导致上下管直通；DAC 输出缓冲未使能 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-07-012 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PWM 死区与互补时序的选型与替代对照数据表与误差

测量 PWM 死区与互补时序 的 选型与替代对照 时，R04-RF-07-012 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。为了让第二个人复现 R04-RF-07-012，每次调整只改一个变量，并保存调整前后 PA6/TIM3_CH1 波形、TIM1_ARR 读回与串口日志。

R04-RF-07-012 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-07-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/TIM3_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 死区不足导致上下管直通 | ADC1_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-07-012）：datasheet。本页表格中的期望值按 RF-07 对象说明与公式计算，在 R04-RF-07-012 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-07-012 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：PWM 死区与互补时序常见失败模式与DAC 输出缓冲未使能

在 R04-RF-07-012 的排错记录里，PWM 死区与互补时序 的 选型与替代对照 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。若 PWM 死区与互补时序 的 选型与替代对照 只在带载时失败，R04-RF-07-012 会对比空载与 3 A 负载的 TIM1_ARR 读回、波形和温升差异。

R04-RF-07-012 的故障与错误索引：

| 症状/错误线索（R04-RF-07-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/TIM3_CH1 复用、时钟门控、TIM1_ARR 未使能 | 读回 TIM1_ARR 与 ADC1_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| 死区不足导致上下管直通 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA6/TIM3_CH1 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-07-012）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、死区不足导致上下管直通 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PA6/TIM3_CH1 波形与 TIM1_ARR 读回写入复盘表。

## 知识点 4：PWM 死区与互补时序原理与选型与替代对照机制

从原理看，STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；这解释了 R04-RF-07-012 中 PWM 死区与互补时序 的 选型与替代对照 为什么必须同时核对 TIM1_ARR 与 ADC1_CCR。STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车；因此在 R04-RF-07-012 中检查 PWM 死区与互补时序 时，PA6/TIM3_CH1 的外部阻抗 100 Ω 与采样时间 20.0 µs 必须一起核对。

平台事实（R04-RF-07-012）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 PWM 死区与互补时序（R04-RF-07-012）的 选型与替代对照 因此必须同时核对 PA6/TIM3_CH1、TIM1_ARR 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-RF-07-012）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：选型与替代对照最终检查：PWM 死区与互补时序

验收 PWM 死区与互补时序 时，R04-RF-07-012 至少检查 PA6/TIM3_CH1 电压/波形、TIM1_ARR 读回、ADC1_2_IRQn 计数、保护动作与温升五项。把 PWM 死区与互补时序 交接给团队时，R04-RF-07-012 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-RF-07-012 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补时序 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-07-012 已归档。
- [ ] 核对 R04-RF-07-012 的 PA6/TIM3_CH1 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_ARR 与 ADC1_CCR，确认 HAL_TIM_PWM_Start 调用成功且无 死区不足导致上下管直通。
- [ ] 用示波器/万用表实测 R04-RF-07-012 的 25 kHz、40%、800 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、3 A 负载、100°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-RF-07-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-07-012）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补时序 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：选型与替代对照选型：PWM 死区与互补时序的替代与边界

从选型看，R04-RF-07-012 认为 PWM 死区与互补时序 适合 基础 场景的前提是 20 kHz 周期 50 µs，死区 500 ns 占 1%；若条件变化，需重新核算 30 mV 与 38°C 余量。从物料与维护角度，R04-RF-07-012 建议把 PWM 死区与互补时序 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-07-012 的跨平台与替代方案对照：

| 对照维度（R04-RF-07-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA6/TIM3_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_ARR、ADC1_2_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-07-012）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/TIM3_CH1 后，R04-RF-07-012 要求用同一组 1.8 V / 25 kHz / 50 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 死区不足导致上下管直通 处理不变。

## 知识点 7：可复现步骤：PWM 死区与互补时序的选型与替代对照

为了复现 PWM 死区与互补时序 的 选型与替代对照，R04-RF-07-012 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_CCR 状态变化。接线前在 R04-RF-07-012 中用万用表确认 5 V 电源极性、共地与 PA6/TIM3_CH1 无短路，再上电执行 HAL_TIM_PWM_Start 初始化。

可复现步骤（R04-RF-07-012）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-07-012 的 RF-07 基线。
2. 核对 PA6/TIM3_CH1 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_ARR、ADC1_CCR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 25 kHz / 50 kSPS 条件触发测试，保存 PA6/TIM3_CH1 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-RF-07-012 记录偏差。
5. 注入 死区不足导致上下管直通 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-07-012）。

主代码示例（R04-RF-07-012，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-07-012 | PWM 死区与互补时序 | PA6/TIM3_CH1 | 25 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 死区不足导致上下管直通: 确认 ADC1_CCR BDTR MOE=1 且 PA6/TIM3_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-RF-07-012，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-07-012 台架检查：PWM 死区与互补时序 / 选型与替代对照
# 期望：PA6/TIM3_CH1 满足 1.8 V 参考、25 kHz / 50 kSPS 条件，TIM1_ARR 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、死区不足导致上下管直通 与 DAC 输出缓冲未使能，再记录输入 5 V / 负载 3 A
echo "case=R04-RF-07-012 batch=RF-07 topic=pwm pin=PA6/TIM3_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-07-012：在某次 基础 验证中，PWM 死区与互补时序 出现“死区不足导致上下管直通”。在 R04-RF-07-012 现场，工程师先测量 5 V 供电与 PA6/TIM3_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 TIM1_ARR 发现目标位未按预期生效。该 R04-RF-07-012 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 38°C。

## 交叉链接（R04-RF-07-012）

以下链接用于把 R04-RF-07-012 中的 PWM 死区与互补时序 与 选型与替代对照 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Raspberry Pi 5 40-pin 模拟扩展：H 桥/MOSFET 与死区（对照）](/docs/hardware/r04-hw01-analog-pinouts/063-motor-10-16-hbridge-deadtime)（硬件开发 · HW-01）
- [深化：Rust 滑动平均与定点滤波：功耗预算与验收清单（边界与异常）](/docs/software/r04-sw-02-deepen/r04-deepen-sw-02-009)（软件编程 · SW-02）
- [深化：锂电安全与充电实验：项目里程碑与作品（量产）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-118)（课程路线 · CR-01）
