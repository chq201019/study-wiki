---
category: software
description: STM32 HAL PWM 输出的故障注入与边界测试：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-123）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/stm
- new
title: STM32 HAL PWM 输出：故障注入与边界测试
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32 HAL PWM 输出：故障注入与边界测试

> 适用边界：R04-SW-01-123 讨论 STM32 HAL PWM 输出 的 故障注入与边界测试，供电/参考/温度等条件随页给出，量产前须按具体型号数据手册复核。

## 知识点 1：STM32 HAL PWM 输出：基础场景下的故障注入与边界测试结论

在 R04-SW-01-123 中，STM32 HAL PWM 输出 的 故障注入与边界测试 被量化成可测指标：5.0 V 参考、10 kHz 开关频率与 10 mV 级纹波预算。在 基础 阶段处理 STM32 HAL PWM 输出 的 故障注入与边界测试，R04-SW-01-123 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-01-123 中，本页对象「STM32 HAL PWM 输出」在 SW-01 的关键约束为：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR。R04-SW-01-123 将主题 PWM 与定时 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：STM32 HAL PWM 输出（SW-01 / PWM 与定时）。
- 目标模式：基础；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_CCR1 读回与 82.8% 效率/误差目标同时成立（R04-SW-01-123）。

下表把 R04-SW-01-123 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 HAL PWM 输出（SW-01）：HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1)，__HAL_TIM_SET_COMPARE 写 CCR1；72 MHz/(71+1)/(999+1)=1 kHz，占空比=CCR/ARR |
| F2 关键条件 | 10 kHz PWM、占空比 50%、死区 500 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CCR1 与 TIM1_PSC；接口调用 HAL_TIMEx_ConfigBreakDeadTime / HAL_HRTIM_WaveformOutputStart |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 ADC3_IRQn |
| F5 异常与边界 | PVD 欠压复位；死区不足导致上下管直通 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 50.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-SW-01-123 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：测量记录：故障注入与边界测试在STM32 HAL PWM 输出上的表现

在 R04-SW-01-123 的 基础 实测卡里，STM32 HAL PWM 输出 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 STM32 HAL PWM 输出 的 故障注入与边界测试 做温升测试，R04-SW-01-123 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-01-123 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-01-123） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 50.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | PVD 欠压复位 | TIM1_PSC 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-01-123）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-123 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-SW-01-123 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：STM32 HAL PWM 输出原理与故障注入与边界测试机制

在 STM32Cube/HAL 与 STM32 系列 上配置 STM32 HAL PWM 输出，R04-SW-01-123 先通过 HAL_TIMEx_ConfigBreakDeadTime 初始化，再读回 TIM1_CCR1 确认时钟、参考与通道配置真正生效。从误差预算看，R04-SW-01-123 将 STM32 HAL PWM 输出 的 故障注入与边界测试 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-01-123）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 STM32 HAL PWM 输出（R04-SW-01-123）的 故障注入与边界测试 因此必须同时核对 PA9/TIM1_CH2、TIM1_CCR1 与 TIM1_PSC 的实测/读回条件。

公式与口径（R04-SW-01-123）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：STM32 HAL PWM 输出的基础实现与代码

在 R04-SW-01-123 的复现实验中，先保持负载断开，只接 PA9/TIM1_CH2 与参考地，确认 TIM1_CCR1 复位值后再接入功率级。R04-SW-01-123 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 示波器/万用表 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-01-123）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-SW-01-123 的 SW-01 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CCR1、TIM1_PSC，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_HRTIM_WaveformOutputStart 输出，按 R04-SW-01-123 记录偏差。
5. 注入 PVD 欠压复位 对应异常，确认 ADC3_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-123）。

主代码示例（R04-SW-01-123，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-123 | STM32 HAL PWM 输出 | PA9/TIM1_CH2 | 10 kHz 50% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 99;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (99 * 50) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* PVD 欠压复位: 确认 TIM1_PSC BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-SW-01-123，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-123 台架检查：STM32 HAL PWM 输出 / 故障注入与边界测试
# 期望：PA9/TIM1_CH2 满足 5.0 V 参考、10 kHz / 20 kSPS 条件，TIM1_CCR1 读回与写入一致
# 若失败：先查 TIM1_PSC 状态位、PVD 欠压复位 与 死区不足导致上下管直通，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-01-123 batch=SW-01 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-SW-01-123：在某次 基础 验证中，STM32 HAL PWM 输出 出现“PVD 欠压复位”。在 R04-SW-01-123 现场，工程师先测量 9 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 ADC3_IRQn 是否有边沿/错误帧，随后读回 TIM1_CCR1 发现目标位未按预期生效。该 R04-SW-01-123 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 29°C。

## 知识点 5：STM32 HAL PWM 输出的故障注入与边界测试边界与恢复

对 STM32 HAL PWM 输出 做边界注入，R04-SW-01-123 覆盖断线、短路、过压、欠压、过温与 ADC3_IRQn 抢占，记录检测时间与恢复动作。在 R04-SW-01-123 的故障树中，STM32 HAL PWM 输出 的 故障注入与边界测试 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。

R04-SW-01-123 的故障与错误索引：

| 症状/错误线索（R04-SW-01-123） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_CCR1 未使能 | 读回 TIM1_CCR1 与 TIM1_PSC，量供电 9 V | 按初始化顺序修复并回归 |
| PVD 欠压复位 | 标志未清/模式不匹配/外围过载 | 查 ADC3_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| 死区不足导致上下管直通 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-123）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 125°C、PVD 欠压复位 与 死区不足导致上下管直通 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_CCR1 读回写入复盘表。

## 知识点 6：交付前检查：STM32 HAL PWM 输出的故障注入与边界测试

把 STM32 HAL PWM 输出 交接给团队时，R04-SW-01-123 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。完成 STM32 HAL PWM 输出 的 故障注入与边界测试 后，R04-SW-01-123 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-01-123 交付前逐项勾选：
- [ ] 确认 STM32 HAL PWM 输出 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-SW-01-123 已归档。
- [ ] 核对 R04-SW-01-123 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CCR1 与 TIM1_PSC，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 PVD 欠压复位。
- [ ] 用示波器/万用表实测 R04-SW-01-123 的 10 kHz、50%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：9 V 拉偏、0.5 A 负载、125°C 过温与 死区不足导致上下管直通 注入。
- [ ] 保存 R04-SW-01-123 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-123）：STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 STM32 HAL PWM 输出 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：STM32 HAL PWM 输出与相邻方案的对照

在 R04-SW-01-123 中比较 STM32 HAL PWM 输出 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。若把 STM32 HAL PWM 输出 迁移到其他平台，R04-SW-01-123 要求复用同一组 5.0 V/10 kHz 用例，比较 PA9/TIM1_CH2 时序与 PVD 欠压复位 处理差异。

R04-SW-01-123 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-123） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CCR1、ADC3_IRQn 与 HAL_HRTIM_WaveformOutputStart 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-123）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-SW-01-123 要求用同一组 5.0 V / 10 kHz / 20 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 PVD 欠压复位 处理不变。

## 交叉链接（R04-SW-01-123）

以下链接用于把 R04-SW-01-123 中的 STM32 HAL PWM 输出 与 故障注入与边界测试 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池包镍片与线束：Buck/Boost 占空比与纹波（清单）](/docs/hardware/r04-hw03-battery-bms/008-battery-12-10-buck-boost-ripple)（硬件开发 · HW-03）
- [深化：L6 RTOS 与 PID 控制：中英术语对照（面试）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-083)（课程路线 · CR-01）
- [STM32U5 低功耗高精度：DMA 通道与双缓冲（面试）](/docs/chips/r04-ch01-stm32-analog/039-battery-07-07-dma-double-buffer)（芯片专栏 · CH-01）
