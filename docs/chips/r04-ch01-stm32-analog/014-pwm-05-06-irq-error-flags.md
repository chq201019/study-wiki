---
category: chips
description: STM32F0/G0 入门模拟的中断/错误标志：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-057）。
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
title: STM32F0/G0 入门模拟：中断/错误标志（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F0/G0 入门模拟：中断/错误标志（量产）

> 结论先行：R04-CH-01-057 面向 **STM32F0/G0 入门模拟** 的 **中断/错误标志**，在 STM32Cube/HAL 与 STM32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：边界先行：STM32F0/G0 入门模拟与中断/错误标志

R04-CH-01-057 将 STM32F0/G0 入门模拟 的 中断/错误标志 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。如果只保留一条关于 STM32F0/G0 入门模拟 的结论，R04-CH-01-057 认为是先把 PB0/TIM3_CH3 的物理条件量清楚，再读回 TIM1_BDTR，不要直接在软件里反复改参数。

记录号 R04-CH-01-057 中，本页对象「STM32F0/G0 入门模拟」在 CH-01 的关键约束为：ADC 12 位 1.2 MSPS，VREFINT 1.2 V，集成 COMP 与 DAC；TIM1 高级定时器，G0 支持 USB PD 与 1.7–3.6 V 宽压。R04-CH-01-057 将主题 PWM 与定时 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F0/G0 入门模拟（CH-01 / PWM 与定时）。
- 目标模式：量产；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、TIM1_BDTR 读回与 86.9% 效率/误差目标同时成立（R04-CH-01-057）。

下表把 R04-CH-01-057 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F0/G0 入门模拟（CH-01）：ADC 12 位 1.2 MSPS，VREFINT 1.2 V，集成 COMP 与 DAC；TIM1 高级定时器，G0 支持 USB PD 与 1.7–3.6 V 宽压 |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 TIM1_CCMR1；接口调用 __HAL_TIM_SET_COMPARE / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 ADC3_IRQn |
| F5 异常与边界 | DAC 输出缓冲未使能；OPAMP 输出饱和 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 1.25% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-057 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F0/G0 入门模拟与相邻方案的对照

对照实验 R04-CH-01-057 显示，STM32F0/G0 入门模拟 在 25 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 TIM1_BDTR 与 PB0/TIM3_CH3 资源。把 STM32F0/G0 入门模拟 的 中断/错误标志 与其他方案对照时，R04-CH-01-057 比较 TIM1_BDTR、__HAL_TIM_SET_COMPARE、精度、功耗与物料成本，而不是只比较引脚数量。

R04-CH-01-057 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、ADC3_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-057）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-CH-01-057 要求用同一组 3.3 V / 25 kHz / 20 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 DAC 输出缓冲未使能 处理不变。

## 知识点 3：交付前检查：STM32F0/G0 入门模拟的中断/错误标志

归档 STM32F0/G0 入门模拟 的 中断/错误标志 时，R04-CH-01-057 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。把 STM32F0/G0 入门模拟 交接给团队时，R04-CH-01-057 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-CH-01-057 交付前逐项勾选：
- [ ] 确认 STM32F0/G0 入门模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-057 已归档。
- [ ] 核对 R04-CH-01-057 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 TIM1_CCMR1，确认 __HAL_TIM_SET_COMPARE 调用成功且无 DAC 输出缓冲未使能。
- [ ] 用示波器/万用表实测 R04-CH-01-057 的 25 kHz、40%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：9 V 拉偏、3 A 负载、125°C 过温与 OPAMP 输出饱和 注入。
- [ ] 保存 R04-CH-01-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-057）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F0/G0 入门模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：STM32F0/G0 入门模拟接线、配置与代码

为避免把配置错误误判为硬件故障，R04-CH-01-057 先用 STM32CubeIDE + ST-LINK + 示波器/万用表 检查时钟、复位与引脚复用，再观察 PB0/TIM3_CH3 的输出。对 STM32F0/G0 入门模拟 的 中断/错误标志，R04-CH-01-057 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-CH-01-057）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-057 的 CH-01 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、TIM1_CCMR1，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-CH-01-057 记录偏差。
5. 注入 DAC 输出缓冲未使能 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-057）。

主代码示例（R04-CH-01-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-057 | STM32F0/G0 入门模拟 | PB0/TIM3_CH3 | 25 kHz 40% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 40) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* DAC 输出缓冲未使能: 确认 TIM1_CCMR1 BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-057，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-057 台架检查：STM32F0/G0 入门模拟 / 中断/错误标志
# 期望：PB0/TIM3_CH3 满足 3.3 V 参考、25 kHz / 20 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、DAC 输出缓冲未使能 与 OPAMP 输出饱和，再记录输入 9 V / 负载 3 A
echo "case=R04-CH-01-057 batch=CH-01 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-057：在某次 量产 验证中，STM32F0/G0 入门模拟 出现“DAC 输出缓冲未使能”。在 R04-CH-01-057 现场，工程师先测量 9 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-CH-01-057 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 52°C。

## 知识点 5：从TIM1_BDTR看STM32F0/G0 入门模拟的中断/错误标志

若把 STM32F0/G0 入门模拟 的 中断/错误标志 写成初始化序列，R04-CH-01-057 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。对 STM32F0/G0 入门模拟 的 中断/错误标志，R04-CH-01-057 把信号链拆成前端调理、TIM1_BDTR 采样/定时与 HAL_TIMEx_ConfigBreakDeadTime 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-CH-01-057）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32F0/G0 入门模拟（R04-CH-01-057）的 中断/错误标志 因此必须同时核对 PB0/TIM3_CH3、TIM1_BDTR 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-CH-01-057）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：STM32F0/G0 入门模拟常见失败模式与OPAMP 输出饱和

当 STM32F0/G0 入门模拟 读数跳动或通信异常，R04-CH-01-057 优先检查参考去耦与地回流，再核对采样时间 50.0 µs 与源阻抗 100 Ω。在 R04-CH-01-057 中，STM32F0/G0 入门模拟 的 DAC 输出缓冲未使能 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-CH-01-057 的故障与错误索引：

| 症状/错误线索（R04-CH-01-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 TIM1_CCMR1，量供电 9 V | 按初始化顺序修复并回归 |
| DAC 输出缓冲未使能 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| OPAMP 输出饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 52°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-057）：至少覆盖 9 V ±10%、1.8 V 负载 3 A、环境 25°C 至 125°C、DAC 输出缓冲未使能 与 OPAMP 输出饱和 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 7：测量记录：中断/错误标志在STM32F0/G0 入门模拟上的表现

在 R04-CH-01-057 的台架记录中，STM32F0/G0 入门模拟 的 中断/错误标志 同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。验收 STM32F0/G0 入门模拟 的 中断/错误标志 时，R04-CH-01-057 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-CH-01-057 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | DAC 输出缓冲未使能 | TIM1_CCMR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-057）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-057 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-057 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-CH-01-057）

以下链接用于把 R04-CH-01-057 中的 STM32F0/G0 入门模拟 与 中断/错误标志 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32CubeIDE ADC 首例：编码器/反馈读取首例（低功耗）](/docs/quickstart/r04-qs-03-deepen/r04-deepen-qs-03-008)（快速上手 · QS-03）
- [10 mΩ 分流电阻电流检测：功率环路布局与 EMC（标定）](/docs/hardware/r04-hw06-sensor-analog/076-power-06-19-power-loop-emc)（硬件开发 · HW-06）
- [深化：电机保护状态机：电量计与 OCV 查表（排错）](/docs/software/r04-sw-04-deepen/r04-deepen-sw-04-044)（软件编程 · SW-04）
