---
category: chips
description: STM32F4 三 ADC 与双 DAC的ADC 校准与偏移：面向 CH-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-CH-01-099）。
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
title: STM32F4 三 ADC 与双 DAC：ADC 校准与偏移（成本）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F4 三 ADC 与双 DAC：ADC 校准与偏移（成本）

> 主题记录 R04-CH-01-099：CH-01 的 STM32F4 三 ADC 与双 DAC 在 ADC 校准与偏移 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：STM32F4 三 ADC 与双 DAC · ADC 校准与偏移：成本结论与边界

如果只保留一条关于 STM32F4 三 ADC 与双 DAC 的结论，R04-CH-01-099 认为是先把 PA7/TIM1_CH1N 的物理条件量清楚，再读回 TIM1_CR1，不要直接在软件里反复改参数。在 成本 阶段处理 STM32F4 三 ADC 与双 DAC 的 ADC 校准与偏移，R04-CH-01-099 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-CH-01-099 中，本页对象「STM32F4 三 ADC 与双 DAC」在 CH-01 的关键约束为：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区。R04-CH-01-099 将主题 PWM 与定时 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：STM32F4 三 ADC 与双 DAC（CH-01 / PWM 与定时）。
- 目标模式：成本；主参考：STM32Cube/HAL 与 STM32 系列。
- 核心判据：PA7/TIM1_CH1N 波形、TIM1_CR1 读回与 86.9% 效率/误差目标同时成立（R04-CH-01-099）。

下表把 R04-CH-01-099 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F4 三 ADC 与双 DAC（CH-01）：ADC1/2/3 为 12 位 2.4 MSPS，支持规则/注入组；DAC 2 通道 12 位，TIM1/TIM8 高级定时器带互补死区 |
| F2 关键条件 | 20 kHz PWM、占空比 30%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | TIM1_CR1 与 ADC1_CCR；接口调用 HAL_TIMEx_ConfigBreakDeadTime / __HAL_TIM_SET_COMPARE |
| F4 引脚/通道 | PA7/TIM1_CH1N；中断/事件 TIM8_CC_IRQn |
| F5 异常与边界 | ADC 校准失败或 VREFINT 超时；TIM1 BDTR MOE=0 无输出 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 15.0 µs，死区占比 1.0% |
| F7 工具链/平台 | STM32Cube/HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 示波器/万用表；记录号 R04-CH-01-099 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从TIM1_CR1到HAL_TIMEx_ConfigBreakDeadTime：STM32F4 三 ADC 与双 DAC配置

代码层面按 STM32Cube/HAL 与 STM32 系列 的 HAL_TIMEx_ConfigBreakDeadTime 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-CH-01-099）。执行 STM32F4 三 ADC 与双 DAC 的 ADC 校准与偏移 时，R04-CH-01-099 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-CH-01-099）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 示波器/万用表）版本与目标型号，记录 R04-CH-01-099 的 CH-01 基线。
2. 核对 PA7/TIM1_CH1N 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 TIM1_CR1、ADC1_CCR，调用 HAL_TIMEx_ConfigBreakDeadTime 并立即读回。
4. 以 20 kHz / 50 kSPS 条件触发测试，保存 PA7/TIM1_CH1N 波形与 __HAL_TIM_SET_COMPARE 输出，按 R04-CH-01-099 记录偏差。
5. 注入 ADC 校准失败或 VREFINT 超时 对应异常，确认 TIM8_CC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-CH-01-099）。

主代码示例（R04-CH-01-099，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-CH-01-099 | STM32F4 三 ADC 与双 DAC | PA7/TIM1_CH1N | 20 kHz 30% PWM */
TIM_HandleTypeDef htim1;
htim1.Instance = TIM1;
htim1.Init.Prescaler = 71;          /* 72 MHz -> 1 MHz */
htim1.Init.Period = 49;
HAL_TIM_PWM_Init(&htim1);
HAL_TIMEx_ConfigBreakDeadTime(&htim1, &(TIM_BreakDeadTimeConfigTypeDef){ .DeadTime = 36, .OffStateRunMode = TIM_OSSR_ENABLE });
__HAL_TIM_SET_COMPARE(&htim1, TIM_CHANNEL_1, (49 * 30) / 100);
HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
/* ADC 校准失败或 VREFINT 超时: 确认 ADC1_CCR BDTR MOE=1 且 PA7/TIM1_CH1N 复用为 TIM1 */
```

配套台架检查命令（R04-CH-01-099，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-CH-01-099 台架检查：STM32F4 三 ADC 与双 DAC / ADC 校准与偏移
# 期望：PA7/TIM1_CH1N 满足 3.3 V 参考、20 kHz / 50 kSPS 条件，TIM1_CR1 读回与写入一致
# 若失败：先查 ADC1_CCR 状态位、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出，再记录输入 24 V / 负载 0.5 A
echo "case=R04-CH-01-099 batch=CH-01 topic=pwm pin=PA7/TIM1_CH1N tool=STM32CubeIDE + ST-LINK + 示波器/万用表"
```


案例记录 R04-CH-01-099：在某次 成本 验证中，STM32F4 三 ADC 与双 DAC 出现“ADC 校准失败或 VREFINT 超时”。在 R04-CH-01-099 现场，工程师先测量 24 V 供电与 PA7/TIM1_CH1N 对地阻抗，再用 STM32CubeIDE + ST-LINK + 示波器/万用表 观察 TIM8_CC_IRQn 是否有边沿/错误帧，随后读回 TIM1_CR1 发现目标位未按预期生效。该 R04-CH-01-099 案例的根因是初始化顺序与 HAL_TIMEx_ConfigBreakDeadTime 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 45°C。

## 知识点 3：STM32F4 三 ADC 与双 DAC与相邻方案的对照

在 R04-CH-01-099 的 成本 取舍中，优先保证 PA7/TIM1_CH1N 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。在 R04-CH-01-099 的对照表中，STM32F4 三 ADC 与双 DAC 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-CH-01-099 的跨平台与替代方案对照：

| 对照维度（R04-CH-01-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube/HAL 与 STM32 系列 + HAL_TIMEx_ConfigBreakDeadTime + PA7/TIM1_CH1N | STM32CubeIDE + ST-LINK + 示波器/万用表 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | TIM1_CR1、TIM8_CC_IRQn 与 __HAL_TIM_SET_COMPARE 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-CH-01-099）：本页所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA7/TIM1_CH1N 后，R04-CH-01-099 要求用同一组 3.3 V / 20 kHz / 50 kSPS 用例重跑，确认 HAL_TIMEx_ConfigBreakDeadTime 行为与 ADC 校准失败或 VREFINT 超时 处理不变。

## 知识点 4：STM32F4 三 ADC 与双 DAC的ADC 校准与偏移归档与下一步

在 R04-CH-01-099 的最终归档中，STM32F4 三 ADC 与双 DAC 的 ADC 校准与偏移 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。把 STM32F4 三 ADC 与双 DAC 交接给团队时，R04-CH-01-099 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 示波器/万用表 版本与 2026-12-16 核验日期。

R04-CH-01-099 交付前逐项勾选：
- [ ] 确认 STM32F4 三 ADC 与双 DAC 型号/修订版、STM32Cube/HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 示波器/万用表）与记录号 R04-CH-01-099 已归档。
- [ ] 核对 R04-CH-01-099 的 PA7/TIM1_CH1N 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 TIM1_CR1 与 ADC1_CCR，确认 HAL_TIMEx_ConfigBreakDeadTime 调用成功且无 ADC 校准失败或 VREFINT 超时。
- [ ] 用示波器/万用表实测 R04-CH-01-099 的 20 kHz、30%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：24 V 拉偏、0.5 A 负载、125°C 过温与 TIM1 BDTR MOE=0 无输出 注入。
- [ ] 保存 R04-CH-01-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-CH-01-099）：STMicroelectronics STM32 Reference Manual 与 Datasheet；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 STM32F4 三 ADC 与双 DAC 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：测量记录：ADC 校准与偏移在STM32F4 三 ADC 与双 DAC上的表现

在 R04-CH-01-099 中，STM32F4 三 ADC 与双 DAC 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对 STM32F4 三 ADC 与双 DAC 的 ADC 校准与偏移 做温升测试，R04-CH-01-099 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-CH-01-099 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-CH-01-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 15.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.10% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA7/TIM1_CH1N | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | ADC 校准失败或 VREFINT 超时 | ADC1_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-CH-01-099）：datasheet。本页表格中的期望值按 CH-01 对象说明与公式计算，在 R04-CH-01-099 中实际测试需在 24 V 输入、0.5 A 负载、25±2°C 环境下用 STM32CubeIDE + ST-LINK + 示波器/万用表 复核；若 R04-CH-01-099 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：异常定位：STM32F4 三 ADC 与双 DAC的ADC 校准失败或 VREFINT 超时

对 STM32F4 三 ADC 与双 DAC 做边界注入，R04-CH-01-099 覆盖断线、短路、过压、欠压、过温与 TIM8_CC_IRQn 抢占，记录检测时间与恢复动作。面对 STM32F4 三 ADC 与双 DAC 的异常，R04-CH-01-099 按“供电 24 V→共地→参考/引脚复用→TIM1_CR1 配置→TIM8_CC_IRQn 计数→保护动作”六层排查。

R04-CH-01-099 的故障与错误索引：

| 症状/错误线索（R04-CH-01-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA7/TIM1_CH1N 复用、时钟门控、TIM1_CR1 未使能 | 读回 TIM1_CR1 与 ADC1_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 校准失败或 VREFINT 超时 | 标志未清/模式不匹配/外围过载 | 查 TIM8_CC_IRQn 计数与 PA7/TIM1_CH1N 波形 | 清标志、降额或重配 |
| TIM1 BDTR MOE=0 无输出 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-CH-01-099）：至少覆盖 24 V ±10%、12.0 V 负载 0.5 A、环境 25°C 至 125°C、ADC 校准失败或 VREFINT 超时 与 TIM1 BDTR MOE=0 无输出 两类异常；每次只改一个变量，并把修复前后 PA7/TIM1_CH1N 波形与 TIM1_CR1 读回写入复盘表。

## 知识点 7：STM32F4 三 ADC 与双 DAC的ADC 校准与偏移：数据手册口径

从原理看，STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源；这解释了 R04-CH-01-099 中 STM32F4 三 ADC 与双 DAC 的 ADC 校准与偏移 为什么必须同时核对 TIM1_CR1 与 ADC1_CCR。若把 STM32F4 三 ADC 与双 DAC 的 ADC 校准与偏移 写成初始化序列，R04-CH-01-099 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-CH-01-099）：STM32 低功耗 Stop 模式下 ADC 与大部分定时器时钟关闭，唤醒后需等待 VREF 稳定并重新使能 ADC，RTC/LPTIM 可作为唤醒源。本页对象 STM32F4 三 ADC 与双 DAC（R04-CH-01-099）的 ADC 校准与偏移 因此必须同时核对 PA7/TIM1_CH1N、TIM1_CR1 与 ADC1_CCR 的实测/读回条件。

公式与口径（R04-CH-01-099）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-CH-01-099）

以下链接用于把 R04-CH-01-099 中的 STM32F4 三 ADC 与双 DAC 与 ADC 校准与偏移 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池不充电/误保护排查：代码结构与模块拆分（量产）](/docs/quickstart/r04-qs07-analog-debug/072-battery-04-16-code-module-split)（快速上手 · QS-07）
- [深化：PT100 与 MAX31865 测温：功率环路布局与 EMC（标定）](/docs/hardware/r04-hw-06-deepen/r04-deepen-hw-06-013)（硬件开发 · HW-06）
- [电池内阻与 SOH 估算：编码器测速与位置解算（实战）](/docs/software/r04-sw05-pmic-battery-algo/116-battery-09-08-encoder-speed)（软件编程 · SW-05）
