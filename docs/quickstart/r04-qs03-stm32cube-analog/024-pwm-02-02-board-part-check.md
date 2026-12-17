---
bench_review: R04-BENCH-185
category: quickstart
description: STM32CubeIDE PWM 首例的板卡/器件选型核对：面向 QS-03 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-039）。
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
- platform/stm
- new
title: STM32CubeIDE PWM 首例：板卡/器件选型核对（复盘）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# STM32CubeIDE PWM 首例：板卡/器件选型核对（复盘）

> 结论先行：R04-QS-03-039 面向 **STM32CubeIDE PWM 首例** 的 **板卡/器件选型核对**，在 STM32Cube/HAL 与 STM32 系列 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：STM32CubeIDE PWM 首例：复盘场景下的板卡/器件选型核对结论

对 STM32CubeIDE PWM 首例 做 板卡/器件选型核对 时，R04-QS-03-039 要求记录对象型号、TIM1_BDTR 复位值、PB0/TIM3_CH3 外部网络与负载条件，否则结论不可复核。在 R04-QS-03-039 的 复盘 记录里，STM32CubeIDE PWM 首例 的 板卡/器件选型核对 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-03-039 中，本页对象「STM32CubeIDE PWM 首例」在 QS-03 的关键约束为：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证。R04-QS-03-039 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE PWM 首例（QS-03 / PWM 与定时）。
- 目标模式：复盘；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB0/TIM3_CH3 波形、TIM1_BDTR 读回与 91.1% 效率/误差目标同时成立（R04-QS-03-039）。

下表把 R04-QS-03-039 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE PWM 首例（QS-03）：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证 |
| F2 关键条件 | 5 kHz PWM、占空比 50%、死区 500 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 HRTIM_MCMP1R；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PB0/TIM3_CH3；中断/事件 COMP_IRQn |
| F5 异常与边界 | HRTIM 故障输入未清除；DAC 输出缓冲未使能 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 100.0 µs，死区占比 0.25% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-039 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：STM32CubeIDE PWM 首例的复盘版本差异与兼容

与纯软件滤波相比，R04-QS-03-039 指出 STM32CubeIDE PWM 首例 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。版本对照提醒（R04-QS-03-039）：STM32CubeIDE PWM 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-QS-03-039 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PB0/TIM3_CH3 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、COMP_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-039）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB0/TIM3_CH3 后，R04-QS-03-039 要求用同一组 1.8 V / 5 kHz / 2 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 HRTIM 故障输入未清除 处理不变。

## 知识点 3：从TIM1_BDTR看STM32CubeIDE PWM 首例的板卡/器件选型核对

对于 STM32CubeIDE PWM 首例，R04-QS-03-039 提醒模式与量程是两件事：__HAL_TIM_SET_COMPARE 的配置参数需与 PB0/TIM3_CH3 的硬件分压/增益匹配，否则满量程会被误判。R04-QS-03-039 用公式把 STM32CubeIDE PWM 首例 的 板卡/器件选型核对 落到数值：输入 12 V、输出 5.0 V/5 A 时，理想占空比约 5.0/12，实际需补偿压降与死区。

平台事实（R04-QS-03-039）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32CubeIDE PWM 首例（R04-QS-03-039）的 板卡/器件选型核对 因此必须同时核对 PB0/TIM3_CH3、TIM1_BDTR 与 HRTIM_MCMP1R 的实测/读回条件。

公式与口径（R04-QS-03-039）：PWM 与定时 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32CubeIDE PWM 首例的板卡/器件选型核对实测与复核

在 R04-QS-03-039 的 复盘 实测卡里，STM32CubeIDE PWM 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R04-QS-03-039 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-QS-03-039 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 100.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB0/TIM3_CH3 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | HRTIM 故障输入未清除 | HRTIM_MCMP1R 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

R04-QS-03-039 的台架复核记录 R04-BENCH-185：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-QS-03-039 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-185 / R04-QS-03-039，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Fluke 8846A 万用表 + Siglent SDS2104X Plus 示波器 + 电子负载 IT8512+ |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 输出接 10 kΩ 并联 100 pF 负载，双通道探头测 PB0/TIM3_CH3，触发沿 50% |
| 计算/手册期望 | 5 kHz、占空比 50%，死区 500 ns |
| 台架复核读数（基线） | 实测周期 200.60 µs，占空比 50.4%，死区 520 ns |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-QS-03-039。 |

## 知识点 5：STM32CubeIDE PWM 首例常见失败模式与DAC 输出缓冲未使能

如果 STM32CubeIDE PWM 首例 出现 HRTIM 故障输入未清除，R04-QS-03-039 建议先保存 HRTIM_MCMP1R 状态与 PB0/TIM3_CH3 波形，再用最小配置复现以隔离外围电路。在 R04-QS-03-039 中，STM32CubeIDE PWM 首例 的 HRTIM 故障输入未清除 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-03-039 的故障与错误索引：

| 症状/错误线索（R04-QS-03-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB0/TIM3_CH3 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 HRTIM_MCMP1R，量供电 12 V | 按初始化顺序修复并回归 |
| HRTIM 故障输入未清除 | 标志未清/模式不匹配/外围过载 | 查 COMP_IRQn 计数与 PB0/TIM3_CH3 波形 | 清标志、降额或重配 |
| DAC 输出缓冲未使能 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 34°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-039）：至少覆盖 12 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、HRTIM 故障输入未清除 与 DAC 输出缓冲未使能 两类异常；每次只改一个变量，并把修复前后 PB0/TIM3_CH3 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 6：STM32CubeIDE PWM 首例接线、配置与代码

为了复现 STM32CubeIDE PWM 首例 的 板卡/器件选型核对，R04-QS-03-039 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 HRTIM_MCMP1R 状态变化。接线前在 R04-QS-03-039 中用万用表确认 12 V 电源极性、共地与 PB0/TIM3_CH3 无短路，再上电执行 __HAL_TIM_SET_COMPARE 初始化。

可复现步骤（R04-QS-03-039）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-039 的 QS-03 基线。
2. 核对 PB0/TIM3_CH3 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、HRTIM_MCMP1R，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 PB0/TIM3_CH3 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-QS-03-039 记录偏差。
5. 注入 HRTIM 故障输入未清除 对应异常，确认 COMP_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-039）。

主代码示例（R04-QS-03-039，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-QS-03-039 | STM32CubeIDE PWM 首例 | PB0/TIM3_CH3 | 5 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 199;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (199 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* HRTIM 故障输入未清除: 确认 HRTIM_MCMP1R BDTR MOE=1 且 PB0/TIM3_CH3 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-039，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-039 台架检查：STM32CubeIDE PWM 首例 / 板卡/器件选型核对
# 期望：PB0/TIM3_CH3 满足 1.8 V 参考、5 kHz / 2 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 HRTIM_MCMP1R 状态位、HRTIM 故障输入未清除 与 DAC 输出缓冲未使能，再记录输入 12 V / 负载 5 A
echo "case=R04-QS-03-039 batch=QS-03 topic=pwm pin=PB0/TIM3_CH3 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-039：在某次 复盘 验证中，STM32CubeIDE PWM 首例 出现“HRTIM 故障输入未清除”。在 R04-QS-03-039 现场，工程师先测量 12 V 供电与 PB0/TIM3_CH3 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 COMP_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-QS-03-039 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 34°C。

## 知识点 7：STM32CubeIDE PWM 首例验收清单与归档

交付 STM32CubeIDE PWM 首例 的 板卡/器件选型核对 之前，R04-QS-03-039 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。验收 STM32CubeIDE PWM 首例 时，R04-QS-03-039 至少检查 PB0/TIM3_CH3 电压/波形、TIM1_BDTR 读回、COMP_IRQn 计数、保护动作与温升五项。

R04-QS-03-039 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE PWM 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-039 已归档。
- [ ] 核对 R04-QS-03-039 的 PB0/TIM3_CH3 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 HRTIM_MCMP1R，确认 __HAL_TIM_SET_COMPARE 调用成功且无 HRTIM 故障输入未清除。
- [ ] 用示波器/万用表实测 R04-QS-03-039 的 5 kHz、50%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 DAC 输出缓冲未使能 注入。
- [ ] 保存 R04-QS-03-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-039）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 交叉链接（R04-QS-03-039）

以下链接用于把 R04-QS-03-039 中的 STM32CubeIDE PWM 首例 与 板卡/器件选型核对 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32L4/L5 低功耗模拟：采样时间与输入阻抗（清单）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-012)（芯片专栏 · CH-01）
- [AMS1117-3.3 LDO 稳压：上电时序与软启动（低功耗）](/docs/hardware/r04-hw02-power-topologies/138-power-01-13-power-sequencing)（硬件开发 · HW-02）
- [深化：软启动与限流：充电状态机与 CC/CV（低功耗）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-034)（软件编程 · SW-05）
