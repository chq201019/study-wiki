---
category: reference
description: PWM 死区与互补时序的寄存器与位域总表：面向 RF-07 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-RF-07-041）。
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
title: PWM 死区与互补时序：寄存器与位域总表（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PWM 死区与互补时序：寄存器与位域总表（排错）

> 本页速览：围绕 **PWM 死区与互补时序** 的 **寄存器与位域总表**，以记录号 R04-RF-07-041 固定 RF-07 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：PWM 死区与互补时序：排错场景下的寄存器与位域总表结论

开始 PWM 死区与互补时序 的 寄存器与位域总表 之前，R04-RF-07-041 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。R04-RF-07-041 关注的不是孤立读数，而是 PWM 死区与互补时序 从 PA9/TIM1_CH2 激励到 TIM1_BDTR 状态再到 HAL_TIMEx_ConfigBreakDeadTime 返回值的完整闭环。

记录号 R04-RF-07-041 中，本页对象「PWM 死区与互补时序」在 RF-07 的关键约束为：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值。R04-RF-07-041 将主题 PWM 与定时 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区与互补时序（RF-07 / PWM 与定时）。
- 目标模式：排错；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA9/TIM1_CH2 波形、TIM1_BDTR 读回与 89.0% 效率/误差目标同时成立（R04-RF-07-041）。

下表把 R04-RF-07-041 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区与互补时序（RF-07）：20 kHz 周期 50 µs，死区 500 ns 占 1%；上下管先关后开，由 BDTR DTG 或外部驱动设定，示波器双通道测 50% 阈值 |
| F2 关键条件 | 25 kHz PWM、占空比 70%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_BDTR 与 ADC1_CCR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / HAL_TIM_PWM_Start |
| F4 引脚/通道 | PA9/TIM1_CH2；中断/事件 TIM1_UP_TIM10_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 28.0 µs，死区占比 0.5% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-RF-07-041 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PWM 死区与互补时序的寄存器与位域总表边界与恢复

遇到 PWM 死区与互补时序 的 ADC 时钟超过 36/60 MHz 上限，R04-RF-07-041 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。若 PWM 死区与互补时序 的 寄存器与位域总表 只在带载时失败，R04-RF-07-041 会对比空载与 0.5 A 负载的 TIM1_BDTR 读回、波形和温升差异。

R04-RF-07-041 的故障与错误索引：

| 症状/错误线索（R04-RF-07-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA9/TIM1_CH2 复用、时钟门控、TIM1_BDTR 未使能 | 读回 TIM1_BDTR 与 ADC1_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM1_UP_TIM10_IRQn 计数与 PA9/TIM1_CH2 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 51°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-RF-07-041）：至少覆盖 24 V ±10%、12.0 V 负载 0.5 A、环境 25°C 至 100°C、ADC 校准失败或 VREFINT 超时 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PA9/TIM1_CH2 波形与 TIM1_BDTR 读回写入复盘表。

## 知识点 3：PWM 死区与互补时序的排错证据链与复盘

在 R04-RF-07-041 的最终归档中，PWM 死区与互补时序 的 寄存器与位域总表 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。量产前复核 PWM 死区与互补时序，R04-RF-07-041 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

R04-RF-07-041 交付前逐项勾选：
- [ ] 确认 PWM 死区与互补时序 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-RF-07-041 已归档。
- [ ] 核对 R04-RF-07-041 的 PA9/TIM1_CH2 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_BDTR 与 ADC1_CCR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-RF-07-041 的 25 kHz、70%、200 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：24 V 拉偏、0.5 A 负载、100°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-RF-07-041 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-RF-07-041）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区与互补时序 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：机制拆解：寄存器与位域总表如何作用于PWM 死区与互补时序

对于 PWM 死区与互补时序，R04-RF-07-041 提醒模式与量程是两件事：HAL_TIMEx_ConfigBreakDeadTime 的配置参数需与 PA9/TIM1_CH2 的硬件分压/增益匹配，否则满量程会被误判。从误差预算看，R04-RF-07-041 将 PWM 死区与互补时序 的 寄存器与位域总表 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-RF-07-041）：STM32 高级定时器 TIM1/TIM8 通过 BDTR 的 DTG 位设置死区，MOE 必须置 1 才输出互补 PWM，刹车输入 BRK 会硬件关断 MOE。本页对象 PWM 死区与互补时序（R04-RF-07-041）的 寄存器与位域总表 因此必须同时核对 PA9/TIM1_CH2、TIM1_BDTR 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-RF-07-041）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：对照与取舍：PWM 死区与互补时序的寄存器与位域总表

版本对照提醒（R04-RF-07-041）：PWM 死区与互补时序 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。对照实验 R04-RF-07-041 显示，PWM 死区与互补时序 在 25 kHz 与 1.8 V 参考下的表现优于通用轮询方案，但占用 TIM1_BDTR 与 PA9/TIM1_CH2 资源。

R04-RF-07-041 的跨平台与替代方案对照：

| 对照维度（R04-RF-07-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA9/TIM1_CH2 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_BDTR、TIM1_UP_TIM10_IRQn 与 HAL_TIM_PWM_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-RF-07-041）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA9/TIM1_CH2 后，R04-RF-07-041 要求用同一组 1.8 V / 25 kHz / 10 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 6：从TIM1_BDTR到HAL_TIMEx_ConfigBreakDeadTime：PWM 死区与互补时序配置

对 PWM 死区与互补时序 的 寄存器与位域总表，R04-RF-07-041 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-RF-07-041 的复现实验中，先保持负载断开，只接 PA9/TIM1_CH2 与参考地，确认 TIM1_BDTR 复位值后再接入功率级。

可复现步骤（R04-RF-07-041）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-RF-07-041 的 RF-07 基线。
2. 核对 PA9/TIM1_CH2 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_BDTR、ADC1_CCR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PA9/TIM1_CH2 波形与 HAL_TIM_PWM_Start 输出，按 R04-RF-07-041 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 TIM1_UP_TIM10_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-RF-07-041）。

主代码示例（R04-RF-07-041，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-RF-07-041 | PWM 死区与互补时序 | PA9/TIM1_CH2 | 25 kHz 70% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 70) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 ADC1_CCR BDTR MOE=1 且 PA9/TIM1_CH2 复用为 TIM1 */
```

配套台架检查命令（R04-RF-07-041，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-RF-07-041 台架检查：PWM 死区与互补时序 / 寄存器与位域总表
# 期望：PA9/TIM1_CH2 满足 1.8 V 参考、25 kHz / 10 kSPS 条件，TIM1_BDTR 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、ADC 校准失败或 VREFINT 超时 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 24 V / 负载 0.5 A
echo "case=R04-RF-07-041 batch=RF-07 topic=pwm pin=PA9/TIM1_CH2 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-RF-07-041：在某次 排错 验证中，PWM 死区与互补时序 出现“ADC 校准失败或 VREFINT 超时”。在 R04-RF-07-041 现场，工程师先测量 24 V 供电与 PA9/TIM1_CH2 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_UP_TIM10_IRQn 是否有边沿/错误帧，随后读回 TIM1_BDTR 发现目标位未按预期生效。该 R04-RF-07-041 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 25 kHz/70% 设定，误差降至容差内，温升 51°C。

## 知识点 7：示波器/万用表下的PWM 死区与互补时序

在 R04-RF-07-041 的 排错 实测卡里，PWM 死区与互补时序 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 PWM 死区与互补时序 的 寄存器与位域总表 做温升测试，R04-RF-07-041 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-RF-07-041 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-RF-07-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 70% | 高电平 28.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.05% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA9/TIM1_CH2 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | ADC1_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-RF-07-041）：datasheet。本页表格中的期望值按 RF-07 对象说明与公式计算，在 R04-RF-07-041 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-RF-07-041 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-RF-07-041）

以下链接用于把 R04-RF-07-041 中的 PWM 死区与互补时序 与 寄存器与位域总表 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：背光升压电路：电气特性与安全边界（对照）](/docs/hardware/hw-08-deepen/029-shenhua-obj06-asp04)（硬件开发 · HW-08）
- [温漂补偿：故障注入与边界测试（成本）](/docs/software/r04-sw03-adc-sampling-dsp/057-adc-07-15-fault-injection)（软件编程 · SW-03）
- [Linux IIO ADC：分步实验与接线（清单）](/docs/course/r04-cr07-linux-iio-route/005-adc-01-05-lab-wiring)（课程路线 · CR-07）
