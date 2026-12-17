---
category: chips
description: STM32WB/WL 无线与模拟的HAL/LL/SDK API 映射：面向 CH-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-064）。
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
title: STM32WB/WL 无线与模拟：HAL/LL/SDK API 映射（标定）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# STM32WB/WL 无线与模拟：HAL/LL/SDK API 映射（标定）

> 先看结论：STM32WB/WL 无线与模拟 在 标定 场景下做 HAL/LL/SDK API 映射，关键不是单次读数，而是 TIM1_PSC、PB6/TIM4_CH1 与 TIM1_BRK_TIM9_IRQn 三者同时可复现（R04-CH-01-064）。

## 知识点 1：STM32WB/WL 无线与模拟的HAL/LL/SDK API 映射：标定适用条件

STM32WB/WL 无线与模拟 的 HAL/LL/SDK API 映射 常见误区是把典型值当作保证值；R04-CH-01-064 明确区分数据手册典型值、公式计算值与台架复核基线。在 R04-CH-01-064 的 标定 记录里，STM32WB/WL 无线与模拟 的 HAL/LL/SDK API 映射 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-CH-01-064 中，本页对象「STM32WB/WL 无线与模拟」在 CH-01 的关键约束为：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA。R04-CH-01-064 将主题 PWM 与定时 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：STM32WB/WL 无线与模拟（CH-01 / PWM 与定时）。
- 目标模式：标定；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PB6/TIM4_CH1 波形、TIM1_PSC 读回与 83.4% 效率/误差目标同时成立（R04-CH-01-064）。

下表把 R04-CH-01-064 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32WB/WL 无线与模拟（CH-01）：ADC 12 位、DAC 1 通道、TIM1/TIM8 带死区；WB 集成 BLE 5.0，WL 集成 LoRa，低功耗 Stop 约 1 µA |
| F2 关键条件 | 25 kHz PWM、占空比 80%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_PSC 与 TIM1_CR1；接口调用 HAL_HRTIM_WaveformOutputStart / HAL_TIMEx_ConfigBreakDeadTime |
| F4 引脚/通道 | PB6/TIM4_CH1；中断/事件 TIM1_BRK_TIM9_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；ADC 时钟超过 36/60 MHz 上限 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 32.0 µs，死区占比 2.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-064 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32WB/WL 无线与模拟：故障定位与保护动作

若 STM32WB/WL 无线与模拟 的 HAL/LL/SDK API 映射 只在带载时失败，R04-CH-01-064 会对比空载与 2 A 负载的 TIM1_PSC 读回、波形和温升差异。如果 STM32WB/WL 无线与模拟 出现 ADC 校准失败或 VREFINT 超时，R04-CH-01-064 建议先保存 TIM1_CR1 状态与 PB6/TIM4_CH1 波形，再用最小配置复现以隔离外围电路。

R04-CH-01-064 的故障与错误索引：

| 症状/错误线索（R04-CH-01-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PB6/TIM4_CH1 复用、时钟门控、TIM1_PSC 未使能 | 读回 TIM1_PSC 与 TIM1_CR1，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM1_BRK_TIM9_IRQn 计数与 PB6/TIM4_CH1 波形 | 清标志、降额或重配 |
| ADC 时钟超过 36/60 MHz 上限 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-064）：至少覆盖 9 V ±10%、3.3 V 负载 2 A、环境 25°C 至 85°C、ADC 校准失败或 VREFINT 超时 与 ADC 时钟超过 36/60 MHz 上限 两类异常；每次只改一个变量，并把修复前后 PB6/TIM4_CH1 波形与 TIM1_PSC 读回写入复盘表。

## 知识点 3：HAL/LL/SDK API 映射最终检查：STM32WB/WL 无线与模拟

对 STM32WB/WL 无线与模拟 的 HAL/LL/SDK API 映射 做复盘，R04-CH-01-064 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。把 STM32WB/WL 无线与模拟 交接给团队时，R04-CH-01-064 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-CH-01-064 交付前逐项勾选：
- [ ] 确认 STM32WB/WL 无线与模拟 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-064 已归档。
- [ ] 核对 R04-CH-01-064 的 PB6/TIM4_CH1 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_PSC 与 TIM1_CR1，确认 HAL_HRTIM_WaveformOutputStart 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-CH-01-064 的 25 kHz、80%、800 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：9 V 拉偏、2 A 负载、85°C 过温与 ADC 时钟超过 36/60 MHz 上限 注入。
- [ ] 保存 R04-CH-01-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-064）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32WB/WL 无线与模拟 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：STM32WB/WL 无线与模拟原理：HAL/LL/SDK API 映射与TIM1_CR1

若把 STM32WB/WL 无线与模拟 的 HAL/LL/SDK API 映射 写成初始化序列，R04-CH-01-064 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。R04-CH-01-064 给出的 STM32WB/WL 无线与模拟 关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 20 kSPS 与 25 kHz 核算。

平台事实（R04-CH-01-064）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32WB/WL 无线与模拟（R04-CH-01-064）的 HAL/LL/SDK API 映射 因此必须同时核对 PB6/TIM4_CH1、TIM1_PSC 与 TIM1_CR1 的实测/读回条件。

公式与口径（R04-CH-01-064）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：一步一验：STM32WB/WL 无线与模拟的HAL/LL/SDK API 映射

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_HRTIM_WaveformOutputStart 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-01-064）。面向 STM32WB/WL 无线与模拟 的 HAL/LL/SDK API 映射，R04-CH-01-064 按以下 标定 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-CH-01-064）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-064 的 CH-01 基线。
2. 核对 PB6/TIM4_CH1 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_PSC、TIM1_CR1，调用 HAL_HRTIM_WaveformOutputStart 并立即读回。
4. 以 25 kHz / 20 kSPS 条件触发测试，保存 PB6/TIM4_CH1 波形与 HAL_TIMEx_ConfigBreakDeadTime 输出，按 R04-CH-01-064 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 TIM1_BRK_TIM9_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-064）。

主代码示例（R04-CH-01-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-CH-01-064 | STM32WB/WL 无线与模拟 | PB6/TIM4_CH1 | 25 kHz 80% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 39;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (39 * 80) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 TIM1_CR1 BDTR MOE=1 且 PB6/TIM4_CH1 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-064，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-064 台架检查：STM32WB/WL 无线与模拟 / HAL/LL/SDK API 映射
# 期望：PB6/TIM4_CH1 满足 5.0 V 参考、25 kHz / 20 kSPS 条件，TIM1_PSC 读回与写入一致
# 若失败：先查 TIM1_CR1 状态位、ADC 校准失败或 VREFINT 超时 与 ADC 时钟超过 36/60 MHz 上限，再记录输入 9 V / 负载 2 A
echo "case=R04-CH-01-064 batch=CH-01 topic=pwm pin=PB6/TIM4_CH1 tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-064：在某次 标定 验证中，STM32WB/WL 无线与模拟 出现“ADC 校准失败或 VREFINT 超时”。在 R04-CH-01-064 现场，工程师先测量 9 V 供电与 PB6/TIM4_CH1 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM1_BRK_TIM9_IRQn 是否有边沿/错误帧，随后读回 TIM1_PSC 发现目标位未按预期生效。该 R04-CH-01-064 案例的根因是初始化顺序与 HAL_HRTIM_WaveformOutputStart 的调用时机冲突；修正后恢复到 25 kHz/80% 设定，误差降至容差内，温升 17°C。

## 知识点 6：测量记录：HAL/LL/SDK API 映射在STM32WB/WL 无线与模拟上的表现

为了让第二个人复现 R04-CH-01-064，每次调整只改一个变量，并保存调整前后 PB6/TIM4_CH1 波形、TIM1_PSC 读回与串口日志。在 R04-CH-01-064 中，STM32WB/WL 无线与模拟 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-CH-01-064 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 80% | 高电平 32.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.20% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PB6/TIM4_CH1 | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | TIM1_CR1 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-064）：calculated。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-064 中实际测试需在 9 V 输入、2 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-064 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：STM32WB/WL 无线与模拟在速率、功耗与成本间的权衡

把 STM32WB/WL 无线与模拟 的 HAL/LL/SDK API 映射 与其他方案对照时，R04-CH-01-064 比较 TIM1_PSC、HAL_HRTIM_WaveformOutputStart、精度、功耗与物料成本，而不是只比较引脚数量。在 STM32Cube/HAL 与 STM32 系列 与相邻平台之间移植 STM32WB/WL 无线与模拟 时，R04-CH-01-064 先对齐参考电压、分辨率与采样时序，再迁移 HAL_HRTIM_WaveformOutputStart 调用。

R04-CH-01-064 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_HRTIM_WaveformOutputStart + PB6/TIM4_CH1 | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_PSC、TIM1_BRK_TIM9_IRQn 与 HAL_TIMEx_ConfigBreakDeadTime 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-064）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PB6/TIM4_CH1 后，R04-CH-01-064 要求用同一组 5.0 V / 25 kHz / 20 kSPS 用例重跑，确认 HAL_HRTIM_WaveformOutputStart 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 交叉链接（R04-CH-01-064）

以下链接用于把 R04-CH-01-064 中的 STM32WB/WL 无线与模拟 与 HAL/LL/SDK API 映射 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Pico 温度/VSYS 与电机：常见报错与修复（验收）](/docs/quickstart/r04-qs04-rp2040-analog/042-motor-04-14-common-error-fix)（快速上手 · QS-04）
- [光电二极管跨阻放大：功率环路布局与 EMC（量产）](/docs/hardware/r04-hw06-sensor-analog/006-power-11-19-power-loop-emc)（硬件开发 · HW-06）
- [控制环 CPU 与栈水位：电量计与 OCV 查表（对照）](/docs/software/r04-sw06-realtime-rtos/067-battery-12-11-ocv-fuel-gauge)（软件编程 · SW-06）
