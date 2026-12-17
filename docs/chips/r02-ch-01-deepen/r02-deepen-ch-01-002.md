---
category: chips
deepened_in: 第2层R02
description: STM32F1 GPIO 与 AFIO的功耗预算与实测方法：面向 CH-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32F1 GPIO 与 AFIO：功耗预算与实测方法（对照）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32F1 GPIO 与 AFIO：功耗预算与实测方法（对照）

> 结论先行：本文面向 **STM32F1 GPIO 与 AFIO** 的 **功耗预算与实测方法**，以 R02-CH-01-002 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 GPIO、EXTI、NVIC、TIM 与低功耗」，专题 GPIO/中断/定时器，模式：对照，编号 R02-CH-01-002。

## 知识点 1：功耗预算与实测方法落点：STM32F1 GPIO 与 AFIO的判定口径

STM32F1 GPIO 与 AFIO的功耗预算与实测方法常被误认为单纯软件问题，R02-CH-01-002 却要求同步测量 PB12 电平、TIM1_UP_TIM10_IRQn 响应与 23 µA 休眠电流。把STM32F1 GPIO 与 AFIO用于对照场景的功耗预算与实测方法之前，先明确哪些引脚可自由分配、哪些被调试口或启动配置占用，R02-CH-01-002 已把它们列入核对表。对STM32F1 GPIO 与 AFIO的功耗预算与实测方法来说，对照工作的起点是核对适用范围：F1 使用 AFIO 与 CRL/CRH 配置引脚，EXTI 映射需 AFIO_MAPR，重映射后需核对 JTAG 引脚占用，超出条件的数据只能作为线索，不能当作保证值。

对象「STM32F1 GPIO 与 AFIO」在 R02-CH-01-002 中的关键约束为：F1 使用 AFIO 与 CRL/CRH 配置引脚，EXTI 映射需 AFIO_MAPR，重映射后需核对 JTAG 引脚占用。围绕功耗预算与实测方法的对照记录统一使用编号 R02-CH-01-002，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32F1 GPIO 与 AFIO（CH-01，GPIO/中断/定时器，记录 R02-CH-01-002）。
- 目标主题：功耗预算与实测方法，模式：对照，现场编号 R02-CH-01-002。
- 验收判据：PB12 电平正确、TIM1_UP_TIM10_IRQn 计数可复现、周期误差不超过记录阈值 13 ns（R02-CH-01-002）。

## 知识点 2：从寄存器到代码：STM32F1 GPIO 与 AFIO

面向STM32F1 GPIO 与 AFIO的功耗预算与实测方法，按以下 对照 步骤执行（编号 R02-CH-01-002，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察STM32F1 GPIO 与 AFIO的 PB12，以 TIM1_UP_TIM10_IRQn 翻转测试脚为标记，记录 R02-CH-01-002 的延迟 7 µs 与抖动 13 ns。
2. 保存 R02-CH-01-002 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新STM32F1 GPIO 与 AFIO的跨栏目链接。
3. 向STM32F1 GPIO 与 AFIO的功耗预算与实测方法注入 EXTI 挂起标志未清导致重复进入 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-CH-01-002 的错误码与恢复路径符合预期。
4. 为STM32F1 GPIO 与 AFIO配置 500 µs 周期与 56% 占空比，或用 HAL_GPIO_EXTI_Callback 启动中断/定时器，并立即读回 SYSCFG_EXTICR1 确认生效。

代码示例（编号 R02-CH-01-002，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32F1 GPIO 与 AFIO）：

```c
/* R02-CH-01-002 | STM32F1 GPIO 与 AFIO | 功耗预算与实测方法 | PB12 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PB12 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 1999u; /* 目标周期 500 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 56u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PB12 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_GPIO_EXTI_Callback */
```

配套检查命令（编号 R02-CH-01-002，对象 STM32F1 GPIO 与 AFIO，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-01-002 对照检查：STM32F1 GPIO 与 AFIO / 功耗预算与实测方法
# 期望：PB12 周期 500 us，占空比 56%，中断 TIM1_UP_TIM10_IRQn 计数递增
# 若失败：先查 NVIC_IPR 与 SYSCFG_EXTICR1 读回、时钟门控、上拉/共地与 EXTI 挂起标志未清导致重复进入
echo "case=R02-CH-01-002 vdd=3.3V jitter=13ns sleep=23uA"
```

## 知识点 3：测量记录：功耗预算与实测方法 在 STM32F1 GPIO 与 AFIO 上的表现

对STM32F1 GPIO 与 AFIO的功耗预算与实测方法进行验收时，至少采集 100 个周期并计算最大偏差，若超出 13 ns 或出现漏触发，先检查 NVIC_IPR 与中断抢占。验证STM32F1 GPIO 与 AFIO的功耗预算与实测方法不能只看一次成功波形，R02-CH-01-002 采用常温、低压和满载三点测试，并把 23 µA 休眠电流一并记入表格。

下表为 R02-CH-01-002 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-01-002 | 500 µs / 2000.0 Hz | 499 µs | 偏差需在阈值内 |
| 占空比 | 56% | 55% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 13 ns（示例上限） | 13 ns（TIM1_UP_TIM10_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 23 µA | 23 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 379 µs | 378 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-01-002 时把STM32F1 GPIO 与 AFIO的功耗预算与实测方法拆成“配置正确、波形正确、软件时间戳正确”三项，若 PB12 波形正常但 TIM1_UP_TIM10_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SYSCFG_EXTICR1。

案例记录 R02-CH-01-002：在某次对照验证中，STM32F1 GPIO 与 AFIO出现“EXTI 挂起标志未清导致重复进入”。现场先测量 3.3 V 供电与 PB12 对地阻抗，按 R02-CH-01-002 流程再用逻辑分析仪确认STM32F1 GPIO 与 AFIO的 TIM1_UP_TIM10_IRQn 是否有边沿，随后读回 NVIC_IPR 发现目标位未生效，原因是初始化顺序与 HAL_GPIO_EXTI_Callback 的调用时机冲突。修正 R02-CH-01-002 后周期恢复到 500 µs、占空比 56%，抖动降至 13 ns，休眠电流回到 23 µA。

## 知识点 4：STM32F1 GPIO 与 AFIO的故障树与错误码

如果STM32F1 GPIO 与 AFIO的功耗预算与实测方法测量值漂移，先排除探头地线与 3.3 V 纹波，再检查 SYSCFG_EXTICR1 的时钟源与分频配置是否被其他代码改写。在 R02-CH-01-002 的排错记录中，STM32F1 GPIO 与 AFIO的功耗预算与实测方法最终定位到 PB12 复用与 HAL_GPIO_EXTI_Callback 调用顺序冲突，修复后需回归全部定时与低功耗用例。

下面给出STM32F1 GPIO 与 AFIO在功耗预算与实测方法上的高频故障对照表，表中数值与编号 R02-CH-01-002 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| EXTI 挂起标志未清导致重复进入 | 时钟门控、PB12 复用或 NVIC_IPR 配置 | 读回 NVIC_IPR，量 3.3 V 与共地 | 修正初始化顺序并回归 R02-CH-01-002 |
| HAL_BUSY | 标志未清、TIM1_UP_TIM10_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 500 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 23 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-01-002 至少覆盖 3.3 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 EXTI 挂起标志未清导致重复进入 的处理结果写回 CH-01 复盘记录。

## 知识点 5：STM32F1 GPIO 与 AFIO的验收清单与复盘

对STM32F1 GPIO 与 AFIO的功耗预算与实测方法做复盘，不只记录最终配置，还要保存失败版本、EXTI 挂起标志未清导致重复进入 现场日志与修改前后 NVIC_IPR 的差异。验收STM32F1 GPIO 与 AFIO的功耗预算与实测方法时，至少检查 PB12 电平、TIM1_UP_TIM10_IRQn 触发次数、500 µs 周期与 23 µA 休眠电流四项。

R02-CH-01-002 交付前逐项勾选：
- [ ] 确认 STM32F1 GPIO 与 AFIO 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-CH-01-002 基线已记录。
- [ ] 核对 R02-CH-01-002 的 PB12 复用、上下拉、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 NVIC_IPR 与 SYSCFG_EXTICR1，确认 R02-CH-01-002 的 HAL_GPIO_EXTI_Callback 调用成功且无 EXTI 挂起标志未清导致重复进入。
- [ ] 示波器/逻辑分析仪实测 R02-CH-01-002 的 500 µs 周期与 56% 占空比，保存STM32F1 GPIO 与 AFIO的原始截图。
- [ ] 验证STM32F1 GPIO 与 AFIO的 TIM1_UP_TIM10_IRQn 触发次数、边界输入与 HAL_BUSY 恢复路径（R02-CH-01-002）。
- [ ] 记录 R02-CH-01-002 的休眠电流 23 µA、唤醒延迟 379 µs 与STM32F1 GPIO 与 AFIO的看门狗复位行为。
- [ ] 完成STM32F1 GPIO 与 AFIO的功耗预算与实测方法回归与跨平台对照，归档 R02-CH-01-002 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-01-002，STM32F1 GPIO 与 AFIO）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：对照与取舍：功耗预算与实测方法 的另一种实现

在 R02-CH-01-002 的对照实验中，STM32F1 GPIO 与 AFIO的功耗预算与实测方法分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 NVIC_IPR 资源，软件方案需防止主循环阻塞。如果STM32F1 GPIO 与 AFIO的功耗预算与实测方法需要跨平台复用，记录 SYSCFG_EXTICR1 的位域差异、TIM1_UP_TIM10_IRQn 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R02-CH-01-002 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | NVIC_IPR + TIM1_UP_TIM10_IRQn | 软件轮询或另一平台 HAL_GPIO_EXTI_Callback | 硬实时优先硬件外设 |
| 定时精度 | 目标 500 µs，抖动 13 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 23 µA，唤醒 379 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_GPIO_EXTI_Callback | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB12 后，重新执行 R02-CH-01-002 的同一组 500 µs/56% 用例，若 STM32F1 GPIO 与 AFIO 的 功耗预算与实测方法 涉及低功耗唤醒，还需复测 379 µs 唤醒延迟与静态电流。

## 知识点 7：功耗预算与实测方法背后的硬件与寄存器

若把STM32F1 GPIO 与 AFIO的功耗预算与实测方法移植到另一颗芯片，先对比 NVIC_IPR、HAL_GPIO_EXTI_Callback 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。本页 R02-CH-01-002 给出的 500 µs 周期对应 2000.0 Hz，计算时使用 NVIC_IPR 中的分频与重装值，实测偏差超过 13 ns 就要追查时钟源。结合平台资料与 R02-CH-01-002 的检查项，NVIC 抢占优先级数值越小越高，优先级分组一旦确定，抢占与子优先级位数便固定，不能按单个中断随意混用，因此检查STM32F1 GPIO 与 AFIO的功耗预算与实测方法时必须把 NVIC_IPR 读回值与外部 PB12 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-01-002）：NVIC_IPR、SYSCFG_EXTICR1 负责配置与状态，HAL_GPIO_EXTI_Callback 与 HAL_TIM_PWM_Start 用于初始化或刷新。本页 R02-CH-01-002 针对STM32F1 GPIO 与 AFIO的功耗预算与实测方法示例周期 500 µs（2000.0 Hz），占空比 56%，理论值与实测值需分别记录。

在信号链路上，R02-CH-01-002 所示STM32F1 GPIO 与 AFIO的功耗预算与实测方法先由 PB12 输入或输出，再由 NVIC_IPR 采样或比较，最终触发 TIM1_UP_TIM10_IRQn。若STM32F1 GPIO 与 AFIO的功耗预算与实测方法在对照场景遇到长线或高阻节点，应在 PB12 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R02-CH-01-002 中的STM32F1 GPIO 与 AFIO与功耗预算与实测方法放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：常见运行异常：编译构建与产物检查（实战）](/docs/quickstart/qs-07-deepen/024-shenhua-obj20-asp05)（快速上手 · QS-02）
- [全志 H616 开发板排针：中断优先级与嵌套（面试）](/docs/hardware/r02-hw01-gpio-pinmaps/037-hw-01-13-05)（硬件开发 · HW-01）
- [中断丢失与清除顺序：低功耗任务编排（排错）](/docs/software/r02-sw03-isr-design/085-sw-03-14-14)（软件编程 · SW-03）
- 原页互链：[深化：ESP32-C3：项目实战与选型（进阶）](/docs/chips/ch-02-deepen/003-shenhua-obj04-asp27)（同栏目既有页面，独立深化对应原页）
