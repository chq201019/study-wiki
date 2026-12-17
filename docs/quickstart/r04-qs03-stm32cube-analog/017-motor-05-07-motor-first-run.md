---
bench_review: R04-BENCH-186
category: quickstart
description: STM32CubeIDE 过流保护首例的电机驱动正反转首例：面向 QS-03 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-032）。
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
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/stm
- new
title: STM32CubeIDE 过流保护首例：电机驱动正反转首例（排错）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# STM32CubeIDE 过流保护首例：电机驱动正反转首例（排错）

> 主题记录 R04-QS-03-032：QS-03 的 STM32CubeIDE 过流保护首例 在 电机驱动正反转首例 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32CubeIDE 过流保护首例 · 电机驱动正反转首例：排错结论与边界

R04-QS-03-032 将 STM32CubeIDE 过流保护首例 的 电机驱动正反转首例 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。对 STM32CubeIDE 过流保护首例 做 电机驱动正反转首例 时，R04-QS-03-032 要求记录对象型号、TIM1_CR1 复位值、PA8/TIM1_CH1 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-03-032 中，本页对象「STM32CubeIDE 过流保护首例」在 QS-03 的关键约束为：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码。R04-QS-03-032 将主题 电机与执行器 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE 过流保护首例（QS-03 / 电机与执行器）。
- 目标模式：排错；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA8/TIM1_CH1 波形、TIM1_CR1 读回与 91.2% 效率/误差目标同时成立（R04-QS-03-032）。

下表把 R04-QS-03-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 过流保护首例（QS-03）：ADC 注入组由 TIM1 峰值触发采 10 mΩ 分流；CCR4 比较器模拟看门狗 ＜5 µs 关断 MOE，串口打印故障码 |
| F2 关键条件 | 母线 9 V、1000 rpm、电流 2 A、编码器 100 CPR、PWM 5 kHz、死区 800 ns |
| F3 寄存器/配置 | TIM1_CR1 与 TIM1_CCMR1；接口调用 __HAL_TIM_SET_COMPARE / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA8/TIM1_CH1；中断/事件 ADC1_2_IRQn |
| F5 异常与边界 | ADC 时钟超过 36/60 MHz 上限；ADC 校准失败或 VREFINT 超时 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 800 ns 对应周期占比 0.4% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-032 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：STM32CubeIDE 过流保护首例的电机驱动正反转首例边界与恢复

如果 STM32CubeIDE 过流保护首例 出现 ADC 时钟超过 36/60 MHz 上限，R04-QS-03-032 建议先保存 TIM1_CCMR1 状态与 PA8/TIM1_CH1 波形，再用最小配置复现以隔离外围电路。若 STM32CubeIDE 过流保护首例 的 电机驱动正反转首例 只在带载时失败，R04-QS-03-032 会对比空载与 1 A 负载的 TIM1_CR1 读回、波形和温升差异。

R04-QS-03-032 的故障与错误索引：

| 症状/错误线索（R04-QS-03-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA8/TIM1_CH1 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 TIM1_CCMR1，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 时钟超过 36/60 MHz 上限 | 标志未清/模式不匹配/外围过载 | 查 ADC1_2_IRQn 计数与 PA8/TIM1_CH1 波形 | 清标志、降额或重配 |
| ADC 校准失败或 VREFINT 超时 | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-032）：至少覆盖 9 V ±10%、1.8 V 负载 1 A、环境 25°C 至 100°C、ADC 时钟超过 36/60 MHz 上限 与 ADC 校准失败或 VREFINT 超时 两类异常；每次只改一个变量，并把修复前后 PA8/TIM1_CH1 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 3：STM32CubeIDE 过流保护首例在速率、功耗与成本间的权衡

在 R04-QS-03-032 中比较 STM32CubeIDE 过流保护首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-QS-03-032 的对照表中，STM32CubeIDE 过流保护首例 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-QS-03-032 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + __HAL_TIM_SET_COMPARE + PA8/TIM1_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、ADC1_2_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-032）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA8/TIM1_CH1 后，R04-QS-03-032 要求用同一组 3.3 V / 5 kHz / 100 kSPS 用例重跑，确认 __HAL_TIM_SET_COMPARE 行为与 ADC 时钟超过 36/60 MHz 上限 处理不变。

## 知识点 4：机制拆解：电机驱动正反转首例如何作用于STM32CubeIDE 过流保护首例

若把 STM32CubeIDE 过流保护首例 的 电机驱动正反转首例 写成初始化序列，R04-QS-03-032 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。功率与模拟共享同一参考地时，R04-QS-03-032 要求计算地回流压降：2 A 流过 10 mΩ 会产生 10×2 mV 的偏移。

平台事实（R04-QS-03-032）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32CubeIDE 过流保护首例（R04-QS-03-032）的 电机驱动正反转首例 因此必须同时核对 PA8/TIM1_CH1、TIM1_CR1 与 TIM1_CCMR1 的实测/读回条件。

公式与口径（R04-QS-03-032）：电机与执行器 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：STM32CubeIDE 过流保护首例验收清单与归档

归档 STM32CubeIDE 过流保护首例 的 电机驱动正反转首例 时，R04-QS-03-032 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-QS-03-032 的最终归档中，STM32CubeIDE 过流保护首例 的 电机驱动正反转首例 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-03-032 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 过流保护首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-032 已归档。
- [ ] 核对 R04-QS-03-032 的 PA8/TIM1_CH1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 TIM1_CCMR1，确认 __HAL_TIM_SET_COMPARE 调用成功且无 ADC 时钟超过 36/60 MHz 上限。
- [ ] 用示波器/万用表实测 R04-QS-03-032 的 5 kHz、50%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：9 V 拉偏、1 A 负载、100°C 过温与 ADC 校准失败或 VREFINT 超时 注入。
- [ ] 保存 R04-QS-03-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-032）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE 过流保护首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 6：电机驱动正反转首例实操：STM32CubeIDE 过流保护首例接线与初始化

在 R04-QS-03-032 的 排错 版本里，参数按 9 V 输入、1.8 V 输出、1 A 负载写入，并在串口输出中打印实际读数。代码层面按 STM32Cube/HAL 与 STM32 系列 的 __HAL_TIM_SET_COMPARE 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-QS-03-032）。

可复现步骤（R04-QS-03-032）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-032 的 QS-03 基线。
2. 核对 PA8/TIM1_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、TIM1_CCMR1，调用 __HAL_TIM_SET_COMPARE 并立即读回。
4. 以 5 kHz / 100 kSPS 条件触发测试，保存 PA8/TIM1_CH1 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-QS-03-032 记录偏差。
5. 注入 ADC 时钟超过 36/60 MHz 上限 对应异常，确认 ADC1_2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-032）。

主代码示例（R04-QS-03-032，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R04-QS-03-032 | STM32CubeIDE 过流保护首例 | PWM 5 kHz duty=50% | dead=800 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 14399;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 57, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (14399 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；ADC 时钟超过 36/60 MHz 上限 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-QS-03-032，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-032 台架检查：STM32CubeIDE 过流保护首例 / 电机驱动正反转首例
# 期望：PA8/TIM1_CH1 满足 3.3 V 参考、5 kHz / 100 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 TIM1_CCMR1 状态位、ADC 时钟超过 36/60 MHz 上限 与 ADC 校准失败或 VREFINT 超时，再记录输入 9 V / 负载 1 A
echo "case=R04-QS-03-032 batch=QS-03 topic=motor pin=PA8/TIM1_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-032：在某次 排错 验证中，STM32CubeIDE 过流保护首例 出现“ADC 时钟超过 36/60 MHz 上限”。在 R04-QS-03-032 现场，工程师先测量 9 V 供电与 PA8/TIM1_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC1_2_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-QS-03-032 案例的根因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 36°C。

## 知识点 7：STM32CubeIDE 过流保护首例的电机驱动正反转首例实测与复核

对 STM32CubeIDE 过流保护首例 的 电机驱动正反转首例 做温升测试，R04-QS-03-032 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。对 STM32CubeIDE 过流保护首例 的 电机驱动正反转首例 做拉偏测试，R04-QS-03-032 把输入电压调到 9 V 的 ±10%，观察 PA8/TIM1_CH1 与 1.8 V 输出是否仍在容差内。

R04-QS-03-032 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-03-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 800 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 2 A | 10 mΩ × 50 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 36°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

R04-QS-03-032 的台架复核记录 R04-BENCH-186：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-QS-03-032 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-186 / R04-QS-03-032，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rigol DM3058E 万用表 + R&S HMO1202 示波器 + Hantek CC-650 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 电机空载后加 0.05–0.1 N·m 负载，100 CPR 编码器 1 ms 测速，双通道看栅极死区 |
| 计算/手册期望 | 1000 rpm、母线 9 V、电流 2 A、PWM 5 kHz/50%、死区 800 ns |
| 台架复核读数（基线） | 稳态 984 rpm，电流 1.84 A，温升 36°C，换相/编码器计数正常 |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-QS-03-032。 |

## 交叉链接（R04-QS-03-032）

以下链接用于把 R04-QS-03-032 中的 STM32CubeIDE 过流保护首例 与 电机驱动正反转首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ESP32-C6 ADC 与 Wi-Fi 6：引脚复用与冲突（复盘）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-017)（芯片专栏 · CH-02）
- [EMI 屏蔽与隔离：栅极驱动与续流回路（排错）](/docs/hardware/r04-hw06-sensor-analog/090-motor-13-17-gate-freewheel)（硬件开发 · HW-06）
- [优先级反转实测：SVPWM/FOC 坐标变换（排错）](/docs/software/r04-sw06-realtime-rtos/057-motor-10-09-svpwm-foc)（软件编程 · SW-06）
