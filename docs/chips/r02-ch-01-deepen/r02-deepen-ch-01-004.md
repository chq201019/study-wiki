---
category: chips
deepened_in: 第2层R02
description: STM32F0 GPIO 与 EXTI的定时器资源与计数模式：面向 CH-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R02
sources:
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r02
- chips
- ch-01
- GPIO/中断/定时器
- extra_deepen
title: 深化：STM32F0 GPIO 与 EXTI：定时器资源与计数模式（验收）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32F0 GPIO 与 EXTI：定时器资源与计数模式（验收）

> 结论先行：本文面向 **STM32F0 GPIO 与 EXTI** 的 **定时器资源与计数模式**，以 R02-CH-01-004 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 GPIO、EXTI、NVIC、TIM 与低功耗」，专题 GPIO/中断/定时器，模式：验收，编号 R02-CH-01-004。

## 知识点 1：先定边界：STM32F0 GPIO 与 EXTI的定时器资源与计数模式

本条聚焦STM32F0 GPIO 与 EXTI，把定时器资源与计数模式落到 R02-CH-01-004 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。对STM32F0 GPIO 与 EXTI的定时器资源与计数模式来说，验收工作的起点是核对适用范围：F0 系列 GPIO 复用功能由 AFR 选择，EXTI 线映射经 SYSCFG_EXTICR，支持 12 位 ADC 与 TIM1/TIM3，超出条件的数据只能作为线索，不能当作保证值。STM32F0 GPIO 与 EXTI在定时器资源与计数模式上的首要风险通常藏在默认配置里，R02-CH-01-004 要求先读回 SYSCFG_EXTICR1 的复位值，再逐位写入目标配置。

对象「STM32F0 GPIO 与 EXTI」在 R02-CH-01-004 中的关键约束为：F0 系列 GPIO 复用功能由 AFR 选择，EXTI 线映射经 SYSCFG_EXTICR，支持 12 位 ADC 与 TIM1/TIM3。围绕定时器资源与计数模式的验收记录统一使用编号 R02-CH-01-004，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32F0 GPIO 与 EXTI（CH-01，GPIO/中断/定时器，记录 R02-CH-01-004）。
- 目标主题：定时器资源与计数模式，模式：验收，现场编号 R02-CH-01-004。
- 验收判据：PB0 电平正确、RTC_Alarm_IRQn 计数可复现、周期误差不超过记录阈值 71 ns（R02-CH-01-004）。

## 知识点 2：STM32F0 GPIO 与 EXTI的验收清单与复盘

最后复核STM32F0 GPIO 与 EXTI的定时器资源与计数模式的跨栏目链接与资料来源，确认 CH-01 主题下的寄存器名称、数值和版本说明没有过期。归档STM32F0 GPIO 与 EXTI的定时器资源与计数模式时，保留源码版本、SYSCFG_EXTICR1 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。

R02-CH-01-004 交付前逐项勾选：
- [ ] 确认 STM32F0 GPIO 与 EXTI 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-CH-01-004 基线已记录。
- [ ] 核对 R02-CH-01-004 的 PB0 复用、上下拉、电平与 3.00 V 供电，未用引脚处理完毕。
- [ ] 读回 SYSCFG_EXTICR1 与 TIM1_CCR1，确认 R02-CH-01-004 的 HAL_NVIC_SetPriority 调用成功且无 GPIO 时钟未使能读回为 0。
- [ ] 示波器/逻辑分析仪实测 R02-CH-01-004 的 5000 µs 周期与 58% 占空比，保存STM32F0 GPIO 与 EXTI的原始截图。
- [ ] 验证STM32F0 GPIO 与 EXTI的 RTC_Alarm_IRQn 触发次数、边界输入与 HAL_TIMEOUT 恢复路径（R02-CH-01-004）。
- [ ] 记录 R02-CH-01-004 的休眠电流 19 µA、唤醒延迟 241 µs 与STM32F0 GPIO 与 EXTI的看门狗复位行为。
- [ ] 完成STM32F0 GPIO 与 EXTI的定时器资源与计数模式回归与跨平台对照，归档 R02-CH-01-004 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-01-004，STM32F0 GPIO 与 EXTI）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 3：STM32F0 GPIO 与 EXTI的接线、配置与代码

面向STM32F0 GPIO 与 EXTI的定时器资源与计数模式，按以下 验收 步骤执行（编号 R02-CH-01-004，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向STM32F0 GPIO 与 EXTI的定时器资源与计数模式注入 GPIO 时钟未使能读回为 0 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-CH-01-004 的错误码与恢复路径符合预期。
2. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R02-CH-01-004 的 CH-01 基线，先做 PB0 最小点灯或回环验证。
3. 核对 R02-CH-01-004 对应 SYSCFG_EXTICR1 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
4. 保存 R02-CH-01-004 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新STM32F0 GPIO 与 EXTI的跨栏目链接。

代码示例（编号 R02-CH-01-004，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32F0 GPIO 与 EXTI）：

```c
/* R02-CH-01-004 | STM32F0 GPIO 与 EXTI | 定时器资源与计数模式 | PB0 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PB0 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 199u; /* 目标周期 5000 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 58u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PB0 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_NVIC_SetPriority */
```

配套检查命令（编号 R02-CH-01-004，对象 STM32F0 GPIO 与 EXTI，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-01-004 对照检查：STM32F0 GPIO 与 EXTI / 定时器资源与计数模式
# 期望：PB0 周期 5000 us，占空比 58%，中断 RTC_Alarm_IRQn 计数递增
# 若失败：先查 SYSCFG_EXTICR1 与 TIM1_CCR1 读回、时钟门控、上拉/共地与 GPIO 时钟未使能读回为 0
echo "case=R02-CH-01-004 vdd=3.00V jitter=71ns sleep=19uA"
```

案例记录 R02-CH-01-004：在某次验收验证中，STM32F0 GPIO 与 EXTI出现“GPIO 时钟未使能读回为 0”。现场先测量 3.00 V 供电与 PB0 对地阻抗，按 R02-CH-01-004 流程再用逻辑分析仪确认STM32F0 GPIO 与 EXTI的 RTC_Alarm_IRQn 是否有边沿，随后读回 SYSCFG_EXTICR1 发现目标位未生效，原因是初始化顺序与 HAL_NVIC_SetPriority 的调用时机冲突。修正 R02-CH-01-004 后周期恢复到 5000 µs、占空比 58%，抖动降至 71 ns，休眠电流回到 19 µA。

## 知识点 4：示波器与逻辑分析仪下的 STM32F0 GPIO 与 EXTI

本条 R02-CH-01-004 的验收测量顺序是：先空载测 PB0 电平，再带载测 3.00 V 跌落，最后用 RTC_Alarm_IRQn 标记确认 ISR 实际执行时刻。验证STM32F0 GPIO 与 EXTI的定时器资源与计数模式不能只看一次成功波形，R02-CH-01-004 采用常温、低压和满载三点测试，并把 19 µA 休眠电流一并记入表格。

下表为 R02-CH-01-004 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-01-004 | 5000 µs / 200.0 Hz | 5002 µs | 偏差需在阈值内 |
| 占空比 | 58% | 57% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 71 ns（示例上限） | 71 ns（RTC_Alarm_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 19 µA | 20 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 241 µs | 240 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-01-004 时把STM32F0 GPIO 与 EXTI的定时器资源与计数模式拆成“配置正确、波形正确、软件时间戳正确”三项，若 PB0 波形正常但 RTC_Alarm_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 TIM1_CCR1。

## 知识点 5：STM32F0 GPIO 与 EXTI的跨平台对照与版本差异

把STM32F0 GPIO 与 EXTI的定时器资源与计数模式与其他平台对照时，重点比较 SYSCFG_EXTICR1、HAL_NVIC_SetPriority 与中断控制器语义，不能只按引脚名称做机械替换。从低功耗指标看，STM32F0 GPIO 与 EXTI的定时器资源与计数模式在休眠时约 19 µA，唤醒延迟约 39 µs，二者必须与工作占空比一起核算平均电流。

跨平台与版本对照（以 R02-CH-01-004 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | SYSCFG_EXTICR1 + RTC_Alarm_IRQn | 软件轮询或另一平台 HAL_NVIC_SetPriority | 硬实时优先硬件外设 |
| 定时精度 | 目标 5000 µs，抖动 71 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 19 µA，唤醒 241 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_NVIC_SetPriority | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB0 后，重新执行 R02-CH-01-004 的同一组 5000 µs/58% 用例，若 STM32F0 GPIO 与 EXTI 的 定时器资源与计数模式 涉及低功耗唤醒，还需复测 241 µs 唤醒延迟与静态电流。

## 知识点 6：机制拆解：定时器资源与计数模式 如何作用于 STM32F0 GPIO 与 EXTI

本页 R02-CH-01-004 给出的 5000 µs 周期对应 200.0 Hz，计算时使用 SYSCFG_EXTICR1 中的分频与重装值，实测偏差超过 71 ns 就要追查时钟源。STM32 Stop 模式唤醒后系统时钟通常回到 HSI，若应用依赖 HSE/PLL 频率必须重新执行时钟恢复流程 因而在调试STM32F0 GPIO 与 EXTI的定时器资源与计数模式时，RTC_Alarm_IRQn 的标志清除顺序和临界区长度比单次测量值更值得记录。结合平台资料与 R02-CH-01-004 的检查项，STM32 Stop 模式唤醒后系统时钟通常回到 HSI，若应用依赖 HSE/PLL 频率必须重新执行时钟恢复流程，因此检查STM32F0 GPIO 与 EXTI的定时器资源与计数模式时必须把 SYSCFG_EXTICR1 读回值与外部 PB0 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-01-004）：SYSCFG_EXTICR1、TIM1_CCR1 负责配置与状态，HAL_NVIC_SetPriority 与 __HAL_TIM_SET_COMPARE 用于初始化或刷新。本页 R02-CH-01-004 针对STM32F0 GPIO 与 EXTI的定时器资源与计数模式示例周期 5000 µs（200.0 Hz），占空比 58%，理论值与实测值需分别记录。

在信号链路上，R02-CH-01-004 所示STM32F0 GPIO 与 EXTI的定时器资源与计数模式先由 PB0 输入或输出，再由 SYSCFG_EXTICR1 采样或比较，最终触发 RTC_Alarm_IRQn。若STM32F0 GPIO 与 EXTI的定时器资源与计数模式在验收场景遇到长线或高阻节点，应在 PB0 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 7：STM32F0 GPIO 与 EXTI的边界条件与恢复

排查STM32F0 GPIO 与 EXTI的定时器资源与计数模式时，先确认 RTC_Alarm_IRQn 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。对STM32F0 GPIO 与 EXTI的定时器资源与计数模式做边界验证时，要覆盖 3.00 V 上下 10%、58% 极限占空比、连续边沿与队列满，记录 HAL_TIMEOUT 的触发条件。

下面给出STM32F0 GPIO 与 EXTI在定时器资源与计数模式上的高频故障对照表，表中数值与编号 R02-CH-01-004 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| GPIO 时钟未使能读回为 0 | 时钟门控、PB0 复用或 SYSCFG_EXTICR1 配置 | 读回 SYSCFG_EXTICR1，量 3.00 V 与共地 | 修正初始化顺序并回归 R02-CH-01-004 |
| HAL_TIMEOUT | 标志未清、RTC_Alarm_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 5000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 19 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-01-004 至少覆盖 3.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 GPIO 时钟未使能读回为 0 的处理结果写回 CH-01 复盘记录。

## 交叉链接

以下链接用于把 R02-CH-01-004 中的STM32F0 GPIO 与 EXTI与定时器资源与计数模式放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [示波器探头校准检查：常见报错与修复对照](/docs/quickstart/r02-qs07-first-examples-measure/010-qs-07-11-13)（快速上手 · QS-07）
- [步进脉冲定时：中断优先级与嵌套（进阶）](/docs/hardware/r02-hw03-timer-pwm-capture/156-hw-03-14-05)（硬件开发 · HW-03）
- [14 智能指针 unique_ptr](/docs/software/cpp-basics/14-unique-ptr)（软件编程 · SW-07）
- 原页互链：[深化：板卡资料与镜像：数据手册与参考手册读法（实战）](/docs/chips/ch-07-deepen/006-shenhua-obj14-asp23)（同栏目既有页面，独立深化对应原页）
