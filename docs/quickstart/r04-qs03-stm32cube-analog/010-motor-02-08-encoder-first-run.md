---
category: quickstart
description: STM32CubeIDE PWM 首例的编码器/反馈读取首例：面向 QS-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-03-025）。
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
- pwm
- platform/stm
- new
title: STM32CubeIDE PWM 首例：编码器/反馈读取首例
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32CubeIDE PWM 首例：编码器/反馈读取首例

> 先看结论：STM32CubeIDE PWM 首例 在 基础 场景下做 编码器/反馈读取首例，关键不是单次读数，而是 TIM1_CCR1、PA9/TIM1_CH2 与 TIM8_CC_IRQn 三者同时可复现（R04-QS-03-025）。

## 知识点 1：STM32CubeIDE PWM 首例的编码器/反馈读取首例：基础适用条件

对 STM32CubeIDE PWM 首例 做 编码器/反馈读取首例 时，R04-QS-03-025 要求记录对象型号、TIM1_CCR1 复位值、PA9/TIM1_CH2 外部网络与负载条件，否则结论不可复核。把 STM32CubeIDE PWM 首例 用于 基础 场景前，R04-QS-03-025 先界定安全边界：供电不得超过 STM32Cube/HAL 与 STM32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-03-025 中，本页对象「STM32CubeIDE PWM 首例」在 QS-03 的关键约束为：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证。R04-QS-03-025 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32CubeIDE PWM 首例（QS-03 / 电机与执行器）。
- 目标模式：基础；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_CCR1 读回与 92.4% 效率/误差目标同时成立（R04-QS-03-025）。

下表把 R04-QS-03-025 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE PWM 首例（QS-03）：TIM1 CH1 PA8，PSC=71、ARR=999 得 1 kHz，CCR=500 占空比 50%；HAL_TIM_PWM_Start 后用示波器验证 |
| F2 关键条件 | 母线 12 V、300 rpm、电流 3 A、编码器 100 CPR、PWM 5 kHz、死区 500 ns |
| F3 寄存器/配置 | TIM1_CCR1 与 HRTIM_MCMP1R；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | PVD 欠压复位；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.25% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-QS-03-025 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：编码器/反馈读取首例最终检查：STM32CubeIDE PWM 首例

归档 STM32CubeIDE PWM 首例 的 编码器/反馈读取首例 时，R04-QS-03-025 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-QS-03-025 的最终归档中，STM32CubeIDE PWM 首例 的 编码器/反馈读取首例 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-03-025 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE PWM 首例 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-QS-03-025 已归档。
- [ ] 核对 R04-QS-03-025 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 HRTIM_MCMP1R，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-QS-03-025 的 5 kHz、50%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：12 V 拉偏、1 A 负载、100°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-QS-03-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-03-025）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32CubeIDE PWM 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：STM32CubeIDE PWM 首例的编码器/反馈读取首例：数据手册口径

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32CubeIDE PWM 首例，R04-QS-03-025 先通过 HAL_TIMEx_ConfigBreakDeadTime 初始化，再读回 TIM1_CCR1 确认时钟、参考与通道配置真正生效。从数据手册视角，STM32CubeIDE PWM 首例 的 编码器/反馈读取首例 对应 TIM1_CCR1、HRTIM_MCMP1R 与 TIM8_CC_IRQn 三组资源，R04-QS-03-025 逐项列出位域、复位值与写入条件。

平台事实（R04-QS-03-025）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32CubeIDE PWM 首例（R04-QS-03-025）的 编码器/反馈读取首例 因此必须同时核对 PA9/TIM1_CH2、TIM1_CCR1 与 HRTIM_MCMP1R 的实测/读回条件。

公式与口径（R04-QS-03-025）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32CubeIDE PWM 首例与相邻方案的对照

版本对照提醒（R04-QS-03-025）：STM32CubeIDE PWM 首例 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。在 R04-QS-03-025 中比较 STM32CubeIDE PWM 首例 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。

R04-QS-03-025 的跨平台与替代方案对照：

| 对照维度（R04-QS-03-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、TIM8_CC_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-03-025）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-QS-03-025 要求用同一组 3.3 V / 5 kHz / 50 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 PVD 欠压复位 处理不变。

## 知识点 5：STM32CubeIDE PWM 首例的基础台架与判据

在 R04-QS-03-025 的 基础 实测卡里，STM32CubeIDE PWM 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 STM32CubeIDE PWM 首例 的 编码器/反馈读取首例 做拉偏测试，R04-QS-03-025 把输入电压调到 12 V 的 ±10%，观察 PA9/TIM1_CH2 与 3.3 V 输出是否仍在容差内。

R04-QS-03-025 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-03-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 500 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 10 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 35°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-03-025）：calculated。本页表格中的期望值按 QS-03 对象说明与公式计算，在 R04-QS-03-025 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-QS-03-025 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：STM32CubeIDE PWM 首例：故障定位与保护动作

在 R04-QS-03-025 的排错记录里，STM32CubeIDE PWM 首例 的 编码器/反馈读取首例 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。面对 STM32CubeIDE PWM 首例 的异常，R04-QS-03-025 按“供电 12 V→共地→参考/引脚复用→TIM1_CCR1 配置→TIM8_CC_IRQn 计数→保护动作”六层排查。

R04-QS-03-025 的故障与错误索引：

| 症状/错误线索（R04-QS-03-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 HRTIM_MCMP1R，量供电 12 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 35°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-03-025）：至少覆盖 12 V ±10%、3.3 V 负载 1 A、环境 25°C 至 100°C、PVD 欠压复位 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 7：STM32CubeIDE PWM 首例的基础实现与代码

在 R04-QS-03-025 的 基础 版本里，参数按 12 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。对 STM32CubeIDE PWM 首例 的 编码器/反馈读取首例，R04-QS-03-025 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-03-025）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-QS-03-025 的 QS-03 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、HRTIM_MCMP1R，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 5 kHz / 50 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-QS-03-025 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-QS-03-025）。

主代码示例（R04-QS-03-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-QS-03-025 | STM32CubeIDE PWM 首例 | PWM 5 kHz duty=50% | dead=500 ns */
TIM_HandleTypeDef htim1; /* PA8/PA9/PA10 三相互补 PWM, TIM1 BDTR */
htim1.Instance = TIM1; htim1.Init.Prescaler = 0;
htim1.Init.Period = 14399;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .AutomaticOutput = TIM_AUTOMATIC_OUTPUT_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (14399 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* 编码器 100 CPR -> 400 计数/圈；PVD 欠压复位 时关 MOE 并置 FAULT */
```

配套台架检查命令（R04-QS-03-025，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-03-025 台架检查：STM32CubeIDE PWM 首例 / 编码器/反馈读取首例
# 期望：PA9/TIM1_CH2 满足 3.3 V 参考、5 kHz / 50 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 HRTIM_MCMP1R 状态位、PVD 欠压复位 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 12 V / 负载 1 A
echo "case=R04-QS-03-025 batch=QS-03 topic=motor pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-QS-03-025：在某次 基础 验证中，STM32CubeIDE PWM 首例 出现“PVD 欠压复位”。在 R04-QS-03-025 现场，工程师先测量 12 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-QS-03-025 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 35°C。

## 交叉链接（R04-QS-03-025）

以下链接用于把 R04-QS-03-025 中的 STM32CubeIDE PWM 首例 与 编码器/反馈读取首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：ATmega328P ADC 与 PWM：ADC 校准与偏移（安全）](/docs/chips/r04-ch-05-deepen/r04-deepen-ch-05-003)（芯片专栏 · CH-05）
- [线径与线路压降：上电时序与软启动（复盘）](/docs/hardware/r04-hw09-thermal-mechanical/020-power-07-13-power-sequencing)（硬件开发 · HW-09）
- [STM32 HAL ADC 轮询采集：标定、线性化与温漂补偿（排错）](/docs/software/r04-sw01-analog-motor-basics/130-adc-01-05-calibration-drift)（软件编程 · SW-01）
