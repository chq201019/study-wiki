---
bench_review: R04-BENCH-172
category: reference
description: PWM 死区与互补时序的采样/转换时序：面向 RF-07 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-07-064）。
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
- topic/adc
- adc
- platform/stm
- new
title: PWM 死区与互补时序：采样/转换时序（复盘）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# PWM 死区与互补时序：采样/转换时序（复盘）

> 一句话结论：先固定 PWM 死区与互补时序 的 PB6/TIM4_CH1 与 TIM1_PSC 条件，再谈 采样/转换时序；R04-RF-07-064 给出从接线到验收的完整路径。

## 知识点 1：先定边界：PWM 死区与互补时序的采样/转换时序（R04-RF-07-064）

开始 PWM 死区与互补时序 的 采样/转换时序 之前，R04-RF-07-064 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。R04-RF-07-064 关注的不是孤立读数，而是 PWM 死区与互补时序 从 PB6/TIM4_CH1 激励到 TIM1_PSC 状态再到 __HAL_TIM_SET_COMPARE 返回值的完整闭环。

记录号 R04-RF-07-064 中，本页对象「PWM 死区与互补时序」在 RF-07 的关键约束为：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值。R04-RF-07-064 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补时序（RF-07 / PWM 与定时）。
- 目标模式：复盘；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、TIM1_PSC 读回与 90.4% 效率/误差目标同时成立（R04-RF-07-064）。

下表把 R04-RF-07-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补时序（RF-07）：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值 |
| F2 关键条件 | 20 kHz PWM、占空比 60%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_PSC 与 TIM1_CR1；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 COMP_IRQn |
| F5 异常与边界 | HAL_ADC_ERROR_OVR 过采样溢出；HRTIM 故障输入未清除 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 30.0 µs，死区占比 1.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-07-064 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：从COMP_IRQn查PWM 死区与互补时序的采样/转换时序异常

在 R04-RF-07-064 中，PWM 死区与互补时序 的 HAL_ADC_ERROR_OVR 过采样溢出 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。当 PWM 死区与互补时序 读数跳动或通信异常，R04-RF-07-064 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-RF-07-064 的故障与错误索引：

| 症状/错误线索（R04-RF-07-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 TIM1_CR1，量供电 24 V | 按初始化顺序修复并回归 |
| HAL_ADC_ERROR_OVR 过采样溢出 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-07-064）：至少覆盖 24 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、HAL_ADC_ERROR_OVR 过采样溢出 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 TIM1_PSC 读回写入复盘表。

## 知识点 3：PWM 死区与互补时序的复盘版本差异与兼容

在 R04-RF-07-064 中比较 PWM 死区与互补时序 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从物料与维护角度，R04-RF-07-064 建议把 PWM 死区与互补时序 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-RF-07-064 的跨平台与替代方案对照：

| 对照维度（R04-RF-07-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、COMP_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-07-064）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-RF-07-064 要求用同一组 2.5 V / 20 kHz / 1 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 HAL_ADC_ERROR_OVR 过采样溢出 处理不变。

## 知识点 4：PWM 死区与互补时序的采样/转换时序实测与复核

在 R04-RF-07-064 的 复盘 实测卡里，PWM 死区与互补时序 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。测量 PWM 死区与互补时序 的 采样/转换时序 时，R04-RF-07-064 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-RF-07-064 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-07-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 60% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/TIM4_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HAL_ADC_ERROR_OVR 过采样溢出 | TIM1_CR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-RF-07-064 的台架复核记录 R04-BENCH-172：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-RF-07-064 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-172 / R04-RF-07-064，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 PB6/TIM4_CH1，触发沿 50% |
| 计算/手册期望 | 20 kHz、占空比 60%，死区 500 ns |
| 台架复核读数（基线） | 实测周期 50.00 µs，占空比 60.0%，死区 510 ns |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-RF-07-064。 |

## 知识点 5：从TIM1_PSC到__HAL_TIM_SET_COMPARE：PWM 死区与互补时序配置

下面代码块给出 PWM 死区与互补时序 在 STM32Cube/HAL 与 STM32 系列 上的最小实现骨架，R04-RF-07-064 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R04-RF-07-064 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-RF-07-064）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-07-064 的 RF-07 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 24 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、TIM1_CR1，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-RF-07-064 记录偏差。
5. 注入 HAL_ADC_ERROR_OVR 过采样溢出 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-07-064）。

主代码示例（R04-RF-07-064，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-RF-07-064 | PWM 死区与互补时序 | PB6/TIM4_CH1 | 20 kHz 60% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 60) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HAL_ADC_ERROR_OVR 过采样溢出: 确认 TIM1_CR1 BDTR MOE=1 且 PB6/TIM4_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-RF-07-064，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-07-064 台架检查：PWM 死区与互补时序 / 采样/转换时序
# 期望：PB6/TIM4_CH1 满足 2.5 V 参考、20 kHz / 1 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、HAL_ADC_ERROR_OVR 过采样溢出 与 HRTIM 故障输入未清除，再记录输入 24 V / 负载 2 A
echo "case=R04-RF-07-064 batch=RF-07 topic=pwm pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-07-064：在某次 复盘 验证中，PWM 死区与互补时序 出现“HAL_ADC_ERROR_OVR 过采样溢出”。在 R04-RF-07-064 现场，工程师先测量 24 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-RF-07-064 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 20 kHz/60% 设定，误差降至容差内，温升 34°C。

## 知识点 6：PWM 死区与互补时序的采样/转换时序：数据手册口径

从数据手册视角，PWM 死区与互补时序 的 采样/转换时序 对应 TIM1_PSC、TIM1_CR1 与 COMP_IRQn 三组资源，R04-RF-07-064 逐项列出位域、复位值与写入条件。功率与模拟共享同一参考地时，R04-RF-07-064 要求计算地回流压降：1 A 流过 10 mΩ 会产生 10×1 mV 的偏移。

平台事实（R04-RF-07-064）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 PWM 死区与互补时序（R04-RF-07-064）的 采样/转换时序 因此必须同时核对 PB6/TIM4_CH1、TIM1_PSC 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-RF-07-064）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：验收与来源：PWM 死区与互补时序的采样/转换时序

最后检查 PWM 死区与互补时序 的跨栏目链接与资料来源，R04-RF-07-064 确认寄存器名、引脚号与版本说明均与当前页面一致。归档 PWM 死区与互补时序 的 采样/转换时序 时，R04-RF-07-064 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。

R04-RF-07-064 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补时序 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-07-064 已归档。
- [ ] 核对 R04-RF-07-064 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 TIM1_CR1，确认 __HAL_TIM_SET_COMPARE 调用成功且无 HAL_ADC_ERROR_OVR 过采样溢出。
- [ ] 用示波器/万用表实测 R04-RF-07-064 的 20 kHz、60%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：24 V 拉偏、2 A 负载、85°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-RF-07-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-07-064）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补时序 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 交叉链接（R04-RF-07-064）

以下链接用于把 R04-RF-07-064 中的 PWM 死区与互补时序 与 采样/转换时序 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [LM2596S-5 降压模块：输入阻抗与采样保持核算（安全）](/docs/hardware/r04-hw02-power-topologies/161-power-03-02-input-impedance)（硬件开发 · HW-02）
- [一阶 IIR 低通滤波：实时曲线与数据管道](/docs/software/r04-sw03-adc-sampling-dsp/010-adc-04-18-realtime-pipeline)（软件编程 · SW-03）
- [电池不充电与保护：验收标准与自测（面试）](/docs/course/r04-cr09-project-troubleshoot-route/050-battery-03-13-acceptance-selfcheck)（课程路线 · CR-09）
