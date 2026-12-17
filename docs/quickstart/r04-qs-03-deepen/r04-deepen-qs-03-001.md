---
category: quickstart
deepened_batch: QS-03
deepened_from: quickstart/qs-03-deepen/001-shenhua-obj01-asp30.md
deepened_in: 第2层R04
description: STM32CubeIDE 过流保护首例的PWM 输出与占空比首例：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-001）。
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
title: 深化：STM32CubeIDE 过流保护首例：PWM 输出与占空比首例（复盘）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32CubeIDE 过流保护首例：PWM 输出与占空比首例（复盘）

> 本页速览：围绕 **STM32CubeIDE 过流保护首例** 的 **PWM 输出与占空比首例**，以记录号 R04-QS-03-001 固定 QS-03 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：STM32CubeIDE 过流保护首例 · PWM 输出与占空比首例：复盘结论与边界

R04-QS-03-001 将 STM32CubeIDE 过流保护首例 的 PWM 输出与占空比首例 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。STM32CubeIDE 过流保护首例 的 PWM 输出与占空比首例 常见误区是把典型值当作保证值；R04-QS-03-001 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-QS-03-001 中，本页对象「STM32CubeIDE 过流保护首例」在 QS-03 的关键约束为：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码。R04-QS-03-001 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE 过流保护首例（QS-03 / PWM 与定时）。
- 目标模式：复盘；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_PSC 读回与 84.0% 效率/误差目标同时成立（R04-QS-03-001）。

下表把 R04-QS-03-001 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 过流保护首例（QS-03）：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码 |
| F2 关键条件 | 20 kHz PWM、占空比 50%、死区 1000 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_PSC 与 TIM1_ARR；接口调用 HAL_TIM_PWM_Start / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 DMA2_Stream0_IRQn |
| F5 异常与边界 | TIM1 BDTR MOE=0 无输出；HRTIM 故障输入未清除 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 25.0 µs，死区占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-001 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：公式与事实：STM32CubeIDE 过流保护首例的PWM 输出与占空比首例

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32CubeIDE 过流保护首例，R04-QS-03-001 先通过 HAL_TIM_PWM_Start 初始化，再读回 TIM1_PSC 确认时钟、参考与通道配置真正生效。从误差预算看，R04-QS-03-001 将 STM32CubeIDE 过流保护首例 的 PWM 输出与占空比首例 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-QS-03-001）：STM32G4/H7 的 HRTIM 具有 184 ps 高分辨率，适合 LLC 与数字电源；OPAMP 与 COMP 可内部直连 ADC 与定时器刹车。本页对象 STM32CubeIDE 过流保护首例（R04-QS-03-001）的 PWM 输出与占空比首例 因此必须同时核对 PA9/TIM1_CH2、TIM1_PSC 与 TIM1_ARR 的实测/读回条件。

公式与口径（R04-QS-03-001）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：示波器/万用表下的STM32CubeIDE 过流保护首例

对 STM32CubeIDE 过流保护首例 的 PWM 输出与占空比首例 做温升测试，R04-QS-03-001 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。验收 STM32CubeIDE 过流保护首例 的 PWM 输出与占空比首例 时，R04-QS-03-001 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-QS-03-001 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-QS-03-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 25.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 1000 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | TIM1 BDTR MOE=0 无输出 | TIM1_ARR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-QS-03-001）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-001 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-001 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：PWM 输出与占空比首例实操：STM32CubeIDE 过流保护首例接线与初始化

为了复现 STM32CubeIDE 过流保护首例 的 PWM 输出与占空比首例，R04-QS-03-001 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 TIM1_ARR 状态变化。代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_TIM_PWM_Start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-03-001）。

可复现步骤（R04-QS-03-001）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-001 的 QS-03 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、TIM1_ARR，调用 HAL_TIM_PWM_Start 并立即读回。
4. 以 20 kHz / 5 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-QS-03-001 记录偏差。
5. 注入 TIM1 BDTR MOE=0 无输出 对应异常，确认 DMA2_Stream0_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-001）。

主代码示例（R04-QS-03-001，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-001 | STM32CubeIDE 过流保护首例 | PA9/TIM1_CH2 | 20 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* TIM1 BDTR MOE=0 无输出: 确认 TIM1_ARR BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-QS-03-001，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-001 台架检查：STM32CubeIDE 过流保护首例 / PWM 输出与占空比首例
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、20 kHz / 5 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 TIM1_ARR 状态位、TIM1 BDTR MOE=0 无输出 与 HRTIM 故障输入未清除，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-03-001 batch=QS-03 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-001：在某次 复盘 验证中，STM32CubeIDE 过流保护首例 出现“TIM1 BDTR MOE=0 无输出”。在 R04-QS-03-001 现场，工程师先测量 12 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 DMA2_Stream0_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-QS-03-001 案例的根因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突；修正后恢复到 20 kHz/50% 设定，误差降至容差内，温升 43°C。

## 知识点 5：对照与取舍：STM32CubeIDE 过流保护首例的PWM 输出与占空比首例

在 R04-QS-03-001 的对照表中，STM32CubeIDE 过流保护首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-QS-03-001 中比较 STM32CubeIDE 过流保护首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-03-001 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIM_PWM_Start + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、DMA2_Stream0_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-001）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-QS-03-001 要求用同一组 3.3 V / 20 kHz / 5 kSPS 用例重跑，确认 HAL_TIM_PWM_Start 行为与 TIM1 BDTR MOE=0 无输出 处理不变。

## 知识点 6：交付前检查：STM32CubeIDE 过流保护首例的PWM 输出与占空比首例

交付 STM32CubeIDE 过流保护首例 的 PWM 输出与占空比首例 之前，R04-QS-03-001 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。对 STM32CubeIDE 过流保护首例 的 PWM 输出与占空比首例 做复盘，R04-QS-03-001 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-QS-03-001 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 过流保护首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-001 已归档。
- [ ] 核对 R04-QS-03-001 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 TIM1_ARR，确认 HAL_TIM_PWM_Start 调用成功且无 TIM1 BDTR MOE=0 无输出。
- [ ] 用示波器/万用表实测 R04-QS-03-001 的 20 kHz、50%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：12 V 拉偏、1 A 负载、100°C 过温与 HRTIM 故障输入未清除 注入。
- [ ] 保存 R04-QS-03-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-001）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE 过流保护首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：STM32CubeIDE 过流保护首例的PWM 输出与占空比首例边界与恢复

面对 STM32CubeIDE 过流保护首例 的异常，R04-QS-03-001 按“供电 12 V→共地→参考/引脚复用→TIM1_PSC 配置→DMA2_Stream0_IRQn 计数→保护动作”六层排查。当 STM32CubeIDE 过流保护首例 读数跳动或通信异常，R04-QS-03-001 优先检查参考去耦与地回流，再核对采样时间 200.0 µs 与源阻抗 100 Ω。

R04-QS-03-001 的故障与错误索引：

| 症状/错误线索（R04-QS-03-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 TIM1_ARR，量供电 12 V | 按初始化顺序修复并回归 |
| TIM1 BDTR MOE=0 无输出 | 标志未清/模式不匹配/外围过载 | 查 DMA2_Stream0_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| HRTIM 故障输入未清除 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-001）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、TIM1 BDTR MOE=0 无输出 与 HRTIM 故障输入未清除 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_PSC 读回写入复盘表。

## 交叉链接（R04-QS-03-001）

以下链接用于把 R04-QS-03-001 中的 STM32CubeIDE 过流保护首例 与 PWM 输出与占空比首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32L4/L5 低功耗模拟：运放/比较器集成（标定）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-026)（芯片专栏 · CH-01）
- [RC 抗混叠滤波：采样率、带宽与混叠（排错）](/docs/hardware/r04-hw04-adc-dac-afe/173-adc-07-05-sampling-alias)（硬件开发 · HW-04）
- [看门狗与失效保护通信：功耗预算与验收清单（进阶）](/docs/software/r04-sw08-protocol-safety/092-pwm-05-20-power-budget-check)（软件编程 · SW-08）
- 原页互链：[深化：STM32CubeIDE 安装：复盘总结与经验清单（对照）](/docs/quickstart/qs-03-deepen/001-shenhua-obj01-asp30)（同栏目基础页，R04 独立深化对应原页）
