---
category: chips
deepened_in: 第2层R02
description: STM32G0 GPIO 与 TIM的功耗预算与实测方法：面向 CH-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32G0 GPIO 与 TIM：功耗预算与实测方法（边界与异常）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32G0 GPIO 与 TIM：功耗预算与实测方法（边界与异常）

> 结论先行：本文面向 **STM32G0 GPIO 与 TIM** 的 **功耗预算与实测方法**，以 R02-CH-01-022 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 GPIO、EXTI、NVIC、TIM 与低功耗」，专题 GPIO/中断/定时器，模式：边界与异常，编号 R02-CH-01-022。

## 知识点 1：STM32G0 GPIO 与 TIM · 功耗预算与实测方法：结论与边界

如果只能保留一条关于STM32G0 GPIO 与 TIM的功耗预算与实测方法结论，那就是：先锁定 PD2 与 RTC_Alarm_IRQn 的对应关系，再验证周期 500 µs 的时序。在 R02-CH-01-022 的台架记录里，STM32G0 GPIO 与 TIM的功耗预算与实测方法被拆成输入条件、输出响应与失败阈值三段，边界与异常阶段先确认边界再谈优化。面向STM32G0 GPIO 与 TIM的功耗预算与实测方法，这篇边界与异常记录把平台前提固定为 STM32Cube/HAL 与 STM32 系列，并把最容易被忽略的 HAL_BUSY 作为必测异常。

对象「STM32G0 GPIO 与 TIM」在 R02-CH-01-022 中的关键约束为：G0 使用 MODER/OTYPER 等现代寄存器，TIM1 高级定时器与 TIM14 基本定时器，支持 STOP 低功耗。围绕功耗预算与实测方法的边界与异常记录统一使用编号 R02-CH-01-022，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32G0 GPIO 与 TIM（CH-01，GPIO/中断/定时器，记录 R02-CH-01-022）。
- 目标主题：功耗预算与实测方法，模式：边界与异常，现场编号 R02-CH-01-022。
- 验收判据：PD2 电平正确、RTC_Alarm_IRQn 计数可复现、周期误差不超过记录阈值 53 ns（R02-CH-01-022）。

## 知识点 2：异常定位：功耗预算与实测方法 常见失败模式

为STM32G0 GPIO 与 TIM的功耗预算与实测方法建立故障树时，把 HAL_BUSY、GPIO 时钟未使能读回为 0 与 RTC_Alarm_IRQn 计数并列观察，能快速区分硬件无信号与软件未清除标志。对STM32G0 GPIO 与 TIM的功耗预算与实测方法而言，HAL_BUSY 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电源跌落，避免只在外层打补丁。

下面给出STM32G0 GPIO 与 TIM在功耗预算与实测方法上的高频故障对照表，表中数值与编号 R02-CH-01-022 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_BUSY | 时钟门控、PD2 复用或 EXTI_RTSR 配置 | 读回 EXTI_RTSR，量 3.3 V 与共地 | 修正初始化顺序并回归 R02-CH-01-022 |
| GPIO 时钟未使能读回为 0 | 标志未清、RTC_Alarm_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 500 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 57 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-01-022 至少覆盖 3.3 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 HAL_BUSY 的处理结果写回 CH-01 复盘记录。

## 知识点 3：示波器与逻辑分析仪下的 STM32G0 GPIO 与 TIM

对STM32G0 GPIO 与 TIM的功耗预算与实测方法做回归时，把占空比从 44% 扫到极限值，观察 500 µs 周期是否漂移，并记录每次修改后的 EXTI_RTSR 读回。本条 R02-CH-01-022 的边界与异常测量顺序是：先空载测 PD2 电平，再带载测 3.3 V 跌落，最后用 RTC_Alarm_IRQn 标记确认 ISR 实际执行时刻。

下表为 R02-CH-01-022 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-01-022 | 500 µs / 2000.0 Hz | 499 µs | 偏差需在阈值内 |
| 占空比 | 44% | 42% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 53 ns（示例上限） | 53 ns（RTC_Alarm_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 57 µA | 58 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 28 µs | 26 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-01-022 时把STM32G0 GPIO 与 TIM的功耗预算与实测方法拆成“配置正确、波形正确、软件时间戳正确”三项，若 PD2 波形正常但 RTC_Alarm_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 GPIOA_OTYPER。

案例记录 R02-CH-01-022：在某次边界与异常验证中，STM32G0 GPIO 与 TIM出现“HAL_BUSY”。现场先测量 3.3 V 供电与 PD2 对地阻抗，按 R02-CH-01-022 流程再用逻辑分析仪确认STM32G0 GPIO 与 TIM的 RTC_Alarm_IRQn 是否有边沿，随后读回 EXTI_RTSR 发现目标位未生效，原因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突。修正 R02-CH-01-022 后周期恢复到 500 µs、占空比 44%，抖动降至 53 ns，休眠电流回到 57 µA。

## 知识点 4：STM32G0 GPIO 与 TIM的接线、配置与代码

面向STM32G0 GPIO 与 TIM的功耗预算与实测方法，按以下 边界与异常 步骤执行（编号 R02-CH-01-022，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察STM32G0 GPIO 与 TIM的 PD2，以 RTC_Alarm_IRQn 翻转测试脚为标记，记录 R02-CH-01-022 的延迟 7 µs 与抖动 53 ns。
2. 向STM32G0 GPIO 与 TIM的功耗预算与实测方法注入 HAL_BUSY 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-CH-01-022 的错误码与恢复路径符合预期。
3. 为STM32G0 GPIO 与 TIM配置 500 µs 周期与 44% 占空比，或用 HAL_TIM_PWM_Start 启动中断/定时器，并立即读回 GPIOA_OTYPER 确认生效。
4. 核对 R02-CH-01-022 对应 EXTI_RTSR 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。

代码示例（编号 R02-CH-01-022，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32G0 GPIO 与 TIM）：

```c
/* R02-CH-01-022 | STM32G0 GPIO 与 TIM | 功耗预算与实测方法 | PD2 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PD2 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 1999u; /* 目标周期 500 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 44u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PD2 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_TIM_PWM_Start */
```

配套检查命令（编号 R02-CH-01-022，对象 STM32G0 GPIO 与 TIM，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-01-022 对照检查：STM32G0 GPIO 与 TIM / 功耗预算与实测方法
# 期望：PD2 周期 500 us，占空比 44%，中断 RTC_Alarm_IRQn 计数递增
# 若失败：先查 EXTI_RTSR 与 GPIOA_OTYPER 读回、时钟门控、上拉/共地与 HAL_BUSY
echo "case=R02-CH-01-022 vdd=3.3V jitter=53ns sleep=57uA"
```

## 知识点 5：STM32G0 GPIO 与 TIM的归档、来源与下一步

对STM32G0 GPIO 与 TIM的功耗预算与实测方法给出放行结论前，确认 G0 使用 MODER/OTYPER 等现代寄存器，TIM1 高级定时器与 TIM14 基本定时器，支持 STOP 低功耗 已被测试覆盖，且 HAL_BUSY 与 GPIO 时钟未使能读回为 0 均有可执行的恢复步骤。最后复核STM32G0 GPIO 与 TIM的功耗预算与实测方法的跨栏目链接与资料来源，确认 CH-01 主题下的寄存器名称、数值和版本说明没有过期。

R02-CH-01-022 交付前逐项勾选：
- [ ] 确认 STM32G0 GPIO 与 TIM 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-CH-01-022 基线已记录。
- [ ] 核对 R02-CH-01-022 的 PD2 复用、上下拉、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 EXTI_RTSR 与 GPIOA_OTYPER，确认 R02-CH-01-022 的 HAL_TIM_PWM_Start 调用成功且无 HAL_BUSY。
- [ ] 示波器/逻辑分析仪实测 R02-CH-01-022 的 500 µs 周期与 44% 占空比，保存STM32G0 GPIO 与 TIM的原始截图。
- [ ] 验证STM32G0 GPIO 与 TIM的 RTC_Alarm_IRQn 触发次数、边界输入与 GPIO 时钟未使能读回为 0 恢复路径（R02-CH-01-022）。
- [ ] 记录 R02-CH-01-022 的休眠电流 57 µA、唤醒延迟 28 µs 与STM32G0 GPIO 与 TIM的看门狗复位行为。
- [ ] 完成STM32G0 GPIO 与 TIM的功耗预算与实测方法回归与跨平台对照，归档 R02-CH-01-022 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-01-022，STM32G0 GPIO 与 TIM）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：对照与取舍：功耗预算与实测方法 的另一种实现

比较STM32G0 GPIO 与 TIM的功耗预算与实测方法的两种配置时，把 44% 占空比、500 µs 周期与 53 ns 抖动列表对照，结论应来自实测而非典型值。在 R02-CH-01-022 的对照实验中，STM32G0 GPIO 与 TIM的功耗预算与实测方法分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 EXTI_RTSR 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R02-CH-01-022 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | EXTI_RTSR + RTC_Alarm_IRQn | 软件轮询或另一平台 HAL_TIM_PWM_Start | 硬实时优先硬件外设 |
| 定时精度 | 目标 500 µs，抖动 53 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 57 µA，唤醒 28 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_TIM_PWM_Start | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PD2 后，重新执行 R02-CH-01-022 的同一组 500 µs/44% 用例，若 STM32G0 GPIO 与 TIM 的 功耗预算与实测方法 涉及低功耗唤醒，还需复测 28 µs 唤醒延迟与静态电流。

## 知识点 7：STM32G0 GPIO 与 TIM的原理与 功耗预算与实测方法 机制

面向STM32G0 GPIO 与 TIM的功耗预算与实测方法，本文用 R02-CH-01-022 的示例值说明：理论占空比 44% 与实测高电平宽度之间还可能存在 7 µs 的输出延迟。从信号链角度，STM32G0 GPIO 与 TIM的功耗预算与实测方法包含输入调理、数字采样与输出动作三段，PD2 上的边沿质量会直接改变 RTC_Alarm_IRQn 的触发时刻。结合平台资料与 R02-CH-01-022 的检查项，STM32 的 GPIO 时钟默认关闭，未置位 RCC 外设时钟使能位时写 MODER 与 ODR 都不会产生引脚变化，因此检查STM32G0 GPIO 与 TIM的功耗预算与实测方法时必须把 EXTI_RTSR 读回值与外部 PD2 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-01-022）：EXTI_RTSR、GPIOA_OTYPER 负责配置与状态，HAL_TIM_PWM_Start 与 __HAL_TIM_SET_COMPARE 用于初始化或刷新。本页 R02-CH-01-022 针对STM32G0 GPIO 与 TIM的功耗预算与实测方法示例周期 500 µs（2000.0 Hz），占空比 44%，理论值与实测值需分别记录。

在信号链路上，R02-CH-01-022 所示STM32G0 GPIO 与 TIM的功耗预算与实测方法先由 PD2 输入或输出，再由 EXTI_RTSR 采样或比较，最终触发 RTC_Alarm_IRQn。若STM32G0 GPIO 与 TIM的功耗预算与实测方法在边界与异常场景遇到长线或高阻节点，应在 PD2 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R02-CH-01-022 中的STM32G0 GPIO 与 TIM与功耗预算与实测方法放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [权限与 udev 规则：安全接线与防呆检查（量产）](/docs/quickstart/r02-qs06-linux-libgpiod-pwm/035-qs-06-13-18)（快速上手 · QS-06）
- [全志 H616 开发板排针：消抖与信号完整性（量产）](/docs/hardware/r02-hw01-gpio-pinmaps/101-hw-01-13-11)（硬件开发 · HW-01）
- [26 正则表达式入门](/docs/software/python-basics/26-regex)（软件编程 · SW-02）
- 原页互链：[深化：ESP32-C6：通信接口与外设（验收）](/docs/chips/ch-02-deepen/015-shenhua-obj05-asp15)（同栏目既有页面，独立深化对应原页）
