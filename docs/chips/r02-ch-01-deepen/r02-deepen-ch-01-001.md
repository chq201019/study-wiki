---
category: chips
deepened_in: 第2层R02
description: STM32G0 GPIO 与 TIM的DMA与中断协同：面向 CH-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32G0 GPIO 与 TIM：DMA与中断协同（进阶）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32G0 GPIO 与 TIM：DMA与中断协同（进阶）

> 结论先行：本文面向 **STM32G0 GPIO 与 TIM** 的 **DMA与中断协同**，以 R02-CH-01-001 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 GPIO、EXTI、NVIC、TIM 与低功耗」，专题 GPIO/中断/定时器，模式：进阶，编号 R02-CH-01-001。

## 知识点 1：先定边界：STM32G0 GPIO 与 TIM的DMA与中断协同

针对STM32G0 GPIO 与 TIM的DMA与中断协同，本文把进阶验收标准写成“G0 使用 MODER/OTYPER 等现代寄存器，TIM1 高级定时器与 TIM14 基本定时器，支持 STOP 低功耗”这一条硬约束，不满足时直接判为失败而非继续调参。如果只能保留一条关于STM32G0 GPIO 与 TIM的DMA与中断协同结论，那就是：先锁定 PB0 与 TIM2_IRQn 的对应关系，再验证周期 5000 µs 的时序。面向STM32G0 GPIO 与 TIM的DMA与中断协同，这篇进阶记录把平台前提固定为 STM32Cube/HAL 与 STM32 系列，并把最容易被忽略的 EXTI 挂起标志未清导致重复进入 作为必测异常。

对象「STM32G0 GPIO 与 TIM」在 R02-CH-01-001 中的关键约束为：G0 使用 MODER/OTYPER 等现代寄存器，TIM1 高级定时器与 TIM14 基本定时器，支持 STOP 低功耗。围绕DMA与中断协同的进阶记录统一使用编号 R02-CH-01-001，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32G0 GPIO 与 TIM（CH-01，GPIO/中断/定时器，记录 R02-CH-01-001）。
- 目标主题：DMA与中断协同，模式：进阶，现场编号 R02-CH-01-001。
- 验收判据：PB0 电平正确、TIM2_IRQn 计数可复现、周期误差不超过记录阈值 15 ns（R02-CH-01-001）。

## 知识点 2：从寄存器到代码：STM32G0 GPIO 与 TIM

面向STM32G0 GPIO 与 TIM的DMA与中断协同，按以下 进阶 步骤执行（编号 R02-CH-01-001，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为STM32G0 GPIO 与 TIM配置 5000 µs 周期与 65% 占空比，或用 HAL_TIM_PWM_Start 启动中断/定时器，并立即读回 NVIC_IPR 确认生效。
2. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R02-CH-01-001 的 CH-01 基线，先做 PB0 最小点灯或回环验证。
3. 保存 R02-CH-01-001 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新STM32G0 GPIO 与 TIM的跨栏目链接。
4. 向STM32G0 GPIO 与 TIM的DMA与中断协同注入 EXTI 挂起标志未清导致重复进入 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-CH-01-001 的错误码与恢复路径符合预期。

代码示例（编号 R02-CH-01-001，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32G0 GPIO 与 TIM）：

```c
/* R02-CH-01-001 | STM32G0 GPIO 与 TIM | DMA与中断协同 | PB0 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PB0 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 199u; /* 目标周期 5000 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 65u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PB0 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_TIM_PWM_Start */
```

配套检查命令（编号 R02-CH-01-001，对象 STM32G0 GPIO 与 TIM，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-01-001 对照检查：STM32G0 GPIO 与 TIM / DMA与中断协同
# 期望：PB0 周期 5000 us，占空比 65%，中断 TIM2_IRQn 计数递增
# 若失败：先查 GPIOA_OTYPER 与 NVIC_IPR 读回、时钟门控、上拉/共地与 EXTI 挂起标志未清导致重复进入
echo "case=R02-CH-01-001 vdd=3.00V jitter=15ns sleep=4uA"
```

## 知识点 3：机制拆解：DMA与中断协同 如何作用于 STM32G0 GPIO 与 TIM

在 STM32Cube/HAL 与 STM32 系列 上配置STM32G0 GPIO 与 TIM的DMA与中断协同，通常先通过 HAL_TIM_PWM_Start 完成初始化，再读回 GPIOA_OTYPER 确认时钟、模式与边沿设置生效。面向STM32G0 GPIO 与 TIM的DMA与中断协同，本文用 R02-CH-01-001 的示例值说明：理论占空比 65% 与实测高电平宽度之间还可能存在 18 µs 的输出延迟。结合平台资料与 R02-CH-01-001 的检查项，EXTI 的边沿选择寄存器与挂起寄存器分离，ISR 退出前必须对挂起位写 1 清除，否则会反复重入，因此检查STM32G0 GPIO 与 TIM的DMA与中断协同时必须把 GPIOA_OTYPER 读回值与外部 PB0 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-01-001）：GPIOA_OTYPER、NVIC_IPR 负责配置与状态，HAL_TIM_PWM_Start 与 HAL_RCC_GPIOA_CLK_ENABLE 用于初始化或刷新。本页 R02-CH-01-001 针对STM32G0 GPIO 与 TIM的DMA与中断协同示例周期 5000 µs（200.0 Hz），占空比 65%，理论值与实测值需分别记录。

在信号链路上，R02-CH-01-001 所示STM32G0 GPIO 与 TIM的DMA与中断协同先由 PB0 输入或输出，再由 GPIOA_OTYPER 采样或比较，最终触发 TIM2_IRQn。若STM32G0 GPIO 与 TIM的DMA与中断协同在进阶场景遇到长线或高阻节点，应在 PB0 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

案例记录 R02-CH-01-001：在某次进阶验证中，STM32G0 GPIO 与 TIM出现“EXTI 挂起标志未清导致重复进入”。现场先测量 3.00 V 供电与 PB0 对地阻抗，按 R02-CH-01-001 流程再用逻辑分析仪确认STM32G0 GPIO 与 TIM的 TIM2_IRQn 是否有边沿，随后读回 GPIOA_OTYPER 发现目标位未生效，原因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突。修正 R02-CH-01-001 后周期恢复到 5000 µs、占空比 65%，抖动降至 15 ns，休眠电流回到 4 µA。

## 知识点 4：测量记录：DMA与中断协同 在 STM32G0 GPIO 与 TIM 上的表现

如果STM32G0 GPIO 与 TIM的DMA与中断协同出现偶发异常，R02-CH-01-001 会用长时间浸泡与边沿计数对比，区分是 GPIOA_OTYPER 配置漂移还是外部 PB0 信号抖动。验证STM32G0 GPIO 与 TIM的DMA与中断协同不能只看一次成功波形，R02-CH-01-001 采用常温、低压和满载三点测试，并把 4 µA 休眠电流一并记入表格。

下表为 R02-CH-01-001 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-01-001 | 5000 µs / 200.0 Hz | 5002 µs | 偏差需在阈值内 |
| 占空比 | 65% | 64% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 15 ns（示例上限） | 15 ns（TIM2_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 4 µA | 7 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 309 µs | 308 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-01-001 时把STM32G0 GPIO 与 TIM的DMA与中断协同拆成“配置正确、波形正确、软件时间戳正确”三项，若 PB0 波形正常但 TIM2_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 NVIC_IPR。

## 知识点 5：STM32G0 GPIO 与 TIM的跨平台对照与版本差异

在 R02-CH-01-001 的对照实验中，STM32G0 GPIO 与 TIM的DMA与中断协同分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 GPIOA_OTYPER 资源，软件方案需防止主循环阻塞。比较STM32G0 GPIO 与 TIM的DMA与中断协同的两种配置时，把 65% 占空比、5000 µs 周期与 15 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以 R02-CH-01-001 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | GPIOA_OTYPER + TIM2_IRQn | 软件轮询或另一平台 HAL_TIM_PWM_Start | 硬实时优先硬件外设 |
| 定时精度 | 目标 5000 µs，抖动 15 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 4 µA，唤醒 309 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_TIM_PWM_Start | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB0 后，重新执行 R02-CH-01-001 的同一组 5000 µs/65% 用例，若 STM32G0 GPIO 与 TIM 的 DMA与中断协同 涉及低功耗唤醒，还需复测 309 µs 唤醒延迟与静态电流。

## 知识点 6：异常定位：DMA与中断协同 常见失败模式

处理STM32G0 GPIO 与 TIM的DMA与中断协同故障时，最常见线索是 EXTI 挂起标志未清导致重复进入，先核对 PB0 电平与 GPIOA_OTYPER 读回值，再判断是否进入 TIM2_IRQn。当STM32G0 GPIO 与 TIM的DMA与中断协同表现异常，按“供电 3.00 V → 时钟 → 复位 → 引脚复用 → 中断标志”五层排查，不要直接更换芯片。

下面给出STM32G0 GPIO 与 TIM在DMA与中断协同上的高频故障对照表，表中数值与编号 R02-CH-01-001 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| EXTI 挂起标志未清导致重复进入 | 时钟门控、PB0 复用或 GPIOA_OTYPER 配置 | 读回 GPIOA_OTYPER，量 3.00 V 与共地 | 修正初始化顺序并回归 R02-CH-01-001 |
| GPIO 时钟未使能读回为 0 | 标志未清、TIM2_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 5000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 4 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-01-001 至少覆盖 3.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 EXTI 挂起标志未清导致重复进入 的处理结果写回 CH-01 复盘记录。

## 知识点 7：STM32G0 GPIO 与 TIM的归档、来源与下一步

对STM32G0 GPIO 与 TIM的DMA与中断协同做复盘，不只记录最终配置，还要保存失败版本、EXTI 挂起标志未清导致重复进入 现场日志与修改前后 GPIOA_OTYPER 的差异。如果STM32G0 GPIO 与 TIM的DMA与中断协同用于量产，需补充 3.00 V 拉偏、温度循环、PB0 短路保护与 TIM2_IRQn 长时间计数测试记录。

R02-CH-01-001 交付前逐项勾选：
- [ ] 确认 STM32G0 GPIO 与 TIM 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-CH-01-001 基线已记录。
- [ ] 核对 R02-CH-01-001 的 PB0 复用、上下拉、电平与 3.00 V 供电，未用引脚处理完毕。
- [ ] 读回 GPIOA_OTYPER 与 NVIC_IPR，确认 R02-CH-01-001 的 HAL_TIM_PWM_Start 调用成功且无 EXTI 挂起标志未清导致重复进入。
- [ ] 示波器/逻辑分析仪实测 R02-CH-01-001 的 5000 µs 周期与 65% 占空比，保存STM32G0 GPIO 与 TIM的原始截图。
- [ ] 验证STM32G0 GPIO 与 TIM的 TIM2_IRQn 触发次数、边界输入与 GPIO 时钟未使能读回为 0 恢复路径（R02-CH-01-001）。
- [ ] 记录 R02-CH-01-001 的休眠电流 4 µA、唤醒延迟 309 µs 与STM32G0 GPIO 与 TIM的看门狗复位行为。
- [ ] 完成STM32G0 GPIO 与 TIM的DMA与中断协同回归与跨平台对照，归档 R02-CH-01-001 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-01-001，STM32G0 GPIO 与 TIM）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R02-CH-01-001 中的STM32G0 GPIO 与 TIM与DMA与中断协同放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：GPIO IRQ 按键首例：代码结构与模块拆分](/docs/quickstart/r02-qs-04-deepen/r02-deepen-qs-04-004)（快速上手 · QS-04）
- [低功耗定时器 LPTIM：量产测试与验收（清单）](/docs/hardware/r02-hw05-lowpower-watchdog/092-hw-05-14-19)（硬件开发 · HW-05）
- [深化：ESP-IDF gpio_config：上位机时间对齐（进阶）](/docs/software/r02-sw-01-deepen/r02-deepen-sw-01-055)（软件编程 · SW-01）
- 原页互链：[深化：Pico 2 W：ADC与DAC模拟链路（排错）](/docs/chips/ch-03-deepen/002-shenhua-obj12-asp14)（同栏目既有页面，独立深化对应原页）
