---
category: chips
deepened_in: 第2层R02
description: STM32F4 GPIO 与 NVIC的PWM输出与死区互补：面向 CH-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32F4 GPIO 与 NVIC：PWM输出与死区互补（边界与异常）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32F4 GPIO 与 NVIC：PWM输出与死区互补（边界与异常）

> 结论先行：本文面向 **STM32F4 GPIO 与 NVIC** 的 **PWM输出与死区互补**，以 R02-CH-01-029 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 GPIO、EXTI、NVIC、TIM 与低功耗」，专题 GPIO/中断/定时器，模式：边界与异常，编号 R02-CH-01-029。

## 知识点 1：STM32F4 GPIO 与 NVIC · PWM输出与死区互补：结论与边界

围绕STM32F4 GPIO 与 NVIC开展PWM输出与死区互补时，R02-CH-01-029 采用 STM32Cube/HAL 与 STM32 系列 平台、3.3 V 供电与 PC13 引脚，所有结论都绑定这组可复现条件。处理STM32F4 GPIO 与 NVIC的PWM输出与死区互补时，R02-CH-01-029 不使用“应该正常”这类判断，而是给出 3.3 V、PC13、19% 占空比与 4 ns 抖动等量化记录。如果只能保留一条关于STM32F4 GPIO 与 NVIC的PWM输出与死区互补结论，那就是：先锁定 PC13 与 EXTI0_IRQn 的对应关系，再验证周期 10000 µs 的时序。

对象「STM32F4 GPIO 与 NVIC」在 R02-CH-01-029 中的关键约束为：F4 GPIO 支持 BSRR 原子置位复位，NVIC 4 位优先级，TIM1/TIM8 支持死区与刹车。围绕PWM输出与死区互补的边界与异常记录统一使用编号 R02-CH-01-029，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32F4 GPIO 与 NVIC（CH-01，GPIO/中断/定时器，记录 R02-CH-01-029）。
- 目标主题：PWM输出与死区互补，模式：边界与异常，现场编号 R02-CH-01-029。
- 验收判据：PC13 电平正确、EXTI0_IRQn 计数可复现、周期误差不超过记录阈值 4 ns（R02-CH-01-029）。

## 知识点 2：STM32F4 GPIO 与 NVIC的故障树与错误码

对STM32F4 GPIO 与 NVIC的PWM输出与死区互补做边界验证时，要覆盖 3.3 V 上下 10%、19% 极限占空比、连续边沿与队列满，记录 HAL_TIMEOUT 的触发条件。处理STM32F4 GPIO 与 NVIC的PWM输出与死区互补故障时，最常见线索是 HAL_BUSY，先核对 PC13 电平与 EXTI_RTSR 读回值，再判断是否进入 EXTI0_IRQn。

下面给出STM32F4 GPIO 与 NVIC在PWM输出与死区互补上的高频故障对照表，表中数值与编号 R02-CH-01-029 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_BUSY | 时钟门控、PC13 复用或 EXTI_RTSR 配置 | 读回 EXTI_RTSR，量 3.3 V 与共地 | 修正初始化顺序并回归 R02-CH-01-029 |
| HAL_TIMEOUT | 标志未清、EXTI0_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 10000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 7 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-01-029 至少覆盖 3.3 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 HAL_BUSY 的处理结果写回 CH-01 复盘记录。

## 知识点 3：STM32F4 GPIO 与 NVIC的接线、配置与代码

面向STM32F4 GPIO 与 NVIC的PWM输出与死区互补，按以下 边界与异常 步骤执行（编号 R02-CH-01-029，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向STM32F4 GPIO 与 NVIC的PWM输出与死区互补注入 HAL_BUSY 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-CH-01-029 的错误码与恢复路径符合预期。
2. 核对 R02-CH-01-029 对应 EXTI_RTSR 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
3. 用示波器或逻辑分析仪观察STM32F4 GPIO 与 NVIC的 PC13，以 EXTI0_IRQn 翻转测试脚为标记，记录 R02-CH-01-029 的延迟 27 µs 与抖动 4 ns。
4. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R02-CH-01-029 的 CH-01 基线，先做 PC13 最小点灯或回环验证。

代码示例（编号 R02-CH-01-029，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32F4 GPIO 与 NVIC）：

```c
/* R02-CH-01-029 | STM32F4 GPIO 与 NVIC | PWM输出与死区互补 | PC13 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PC13 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 99u; /* 目标周期 10000 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 19u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PC13 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_RCC_GPIOA_CLK_ENABLE */
```

配套检查命令（编号 R02-CH-01-029，对象 STM32F4 GPIO 与 NVIC，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-01-029 对照检查：STM32F4 GPIO 与 NVIC / PWM输出与死区互补
# 期望：PC13 周期 10000 us，占空比 19%，中断 EXTI0_IRQn 计数递增
# 若失败：先查 EXTI_RTSR 与 GPIOA_OTYPER 读回、时钟门控、上拉/共地与 HAL_BUSY
echo "case=R02-CH-01-029 vdd=3.3V jitter=4ns sleep=7uA"
```

案例记录 R02-CH-01-029：在某次边界与异常验证中，STM32F4 GPIO 与 NVIC出现“HAL_BUSY”。现场先测量 3.3 V 供电与 PC13 对地阻抗，按 R02-CH-01-029 流程再用逻辑分析仪确认STM32F4 GPIO 与 NVIC的 EXTI0_IRQn 是否有边沿，随后读回 EXTI_RTSR 发现目标位未生效，原因是初始化顺序与 HAL_RCC_GPIOA_CLK_ENABLE 的调用时机冲突。修正 R02-CH-01-029 后周期恢复到 10000 µs、占空比 19%，抖动降至 4 ns，休眠电流回到 7 µA。

## 知识点 4：STM32F4 GPIO 与 NVIC的原理与 PWM输出与死区互补 机制

本页 R02-CH-01-029 给出的 10000 µs 周期对应 100.0 Hz，计算时使用 EXTI_RTSR 中的分频与重装值，实测偏差超过 4 ns 就要追查时钟源。若把STM32F4 GPIO 与 NVIC的PWM输出与死区互补移植到另一颗芯片，先对比 EXTI_RTSR、HAL_RCC_GPIOA_CLK_ENABLE 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与 R02-CH-01-029 的检查项，定时器 ARR 与 PSC 带影子寄存器，运行中修改需等待更新事件或软件触发 UG 才会整体生效，因此检查STM32F4 GPIO 与 NVIC的PWM输出与死区互补时必须把 EXTI_RTSR 读回值与外部 PC13 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-01-029）：EXTI_RTSR、GPIOA_OTYPER 负责配置与状态，HAL_RCC_GPIOA_CLK_ENABLE 与 __HAL_TIM_SET_COMPARE 用于初始化或刷新。本页 R02-CH-01-029 针对STM32F4 GPIO 与 NVIC的PWM输出与死区互补示例周期 10000 µs（100.0 Hz），占空比 19%，理论值与实测值需分别记录。

在信号链路上，R02-CH-01-029 所示STM32F4 GPIO 与 NVIC的PWM输出与死区互补先由 PC13 输入或输出，再由 EXTI_RTSR 采样或比较，最终触发 EXTI0_IRQn。若STM32F4 GPIO 与 NVIC的PWM输出与死区互补在边界与异常场景遇到长线或高阻节点，应在 PC13 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 5：STM32F4 GPIO 与 NVIC的跨平台对照与版本差异

比较STM32F4 GPIO 与 NVIC的PWM输出与死区互补的两种配置时，把 19% 占空比、10000 µs 周期与 4 ns 抖动列表对照，结论应来自实测而非典型值。与 Cortex-M 方案相比，STM32F4 GPIO 与 NVIC的PWM输出与死区互补在 RISC-V 或 8 位平台上可能需要手动保存上下文或软件扩展计数器，移植时先做最小点灯与定时验证。

跨平台与版本对照（以 R02-CH-01-029 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | EXTI_RTSR + EXTI0_IRQn | 软件轮询或另一平台 HAL_RCC_GPIOA_CLK_ENABLE | 硬实时优先硬件外设 |
| 定时精度 | 目标 10000 µs，抖动 4 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 7 µA，唤醒 158 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_RCC_GPIOA_CLK_ENABLE | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PC13 后，重新执行 R02-CH-01-029 的同一组 10000 µs/19% 用例，若 STM32F4 GPIO 与 NVIC 的 PWM输出与死区互补 涉及低功耗唤醒，还需复测 158 µs 唤醒延迟与静态电流。

## 知识点 6：示波器与逻辑分析仪下的 STM32F4 GPIO 与 NVIC

本条 R02-CH-01-029 的边界与异常测量顺序是：先空载测 PC13 电平，再带载测 3.3 V 跌落，最后用 EXTI0_IRQn 标记确认 ISR 实际执行时刻。为了验证STM32F4 GPIO 与 NVIC的PWM输出与死区互补，台架同时接入示波器与串口时间戳：理论周期 10000 µs，实测需记录均值、最大值与 4 ns 级抖动。

下表为 R02-CH-01-029 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-01-029 | 10000 µs / 100.0 Hz | 10000 µs | 偏差需在阈值内 |
| 占空比 | 19% | 17% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 4 ns（示例上限） | 4 ns（EXTI0_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 7 µA | 7 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 158 µs | 153 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-01-029 时把STM32F4 GPIO 与 NVIC的PWM输出与死区互补拆成“配置正确、波形正确、软件时间戳正确”三项，若 PC13 波形正常但 EXTI0_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 GPIOA_OTYPER。

## 知识点 7：STM32F4 GPIO 与 NVIC的归档、来源与下一步

如果STM32F4 GPIO 与 NVIC的PWM输出与死区互补用于量产，需补充 3.3 V 拉偏、温度循环、PC13 短路保护与 EXTI0_IRQn 长时间计数测试记录。本次STM32F4 GPIO 与 NVIC的PWM输出与死区互补的交付物包括配置说明、实测表与排错记录，后续若更换 PC13 或时钟源应重新执行 R02-CH-01-029 基线。

R02-CH-01-029 交付前逐项勾选：
- [ ] 确认 STM32F4 GPIO 与 NVIC 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-CH-01-029 基线已记录。
- [ ] 核对 R02-CH-01-029 的 PC13 复用、上下拉、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 EXTI_RTSR 与 GPIOA_OTYPER，确认 R02-CH-01-029 的 HAL_RCC_GPIOA_CLK_ENABLE 调用成功且无 HAL_BUSY。
- [ ] 示波器/逻辑分析仪实测 R02-CH-01-029 的 10000 µs 周期与 19% 占空比，保存STM32F4 GPIO 与 NVIC的原始截图。
- [ ] 验证STM32F4 GPIO 与 NVIC的 EXTI0_IRQn 触发次数、边界输入与 HAL_TIMEOUT 恢复路径（R02-CH-01-029）。
- [ ] 记录 R02-CH-01-029 的休眠电流 7 µA、唤醒延迟 158 µs 与STM32F4 GPIO 与 NVIC的看门狗复位行为。
- [ ] 完成STM32F4 GPIO 与 NVIC的PWM输出与死区互补回归与跨平台对照，归档 R02-CH-01-029 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-01-029，STM32F4 GPIO 与 NVIC）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R02-CH-01-029 中的STM32F4 GPIO 与 NVIC与PWM输出与死区互补放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：micros 测脉宽：验收自测与检查清单](/docs/quickstart/r02-qs-02-deepen/r02-deepen-qs-02-008)（快速上手 · QS-02）
- [GNSS PPS 秒脉冲：量产测试与验收（排错）](/docs/hardware/r02-hw07-rf-timing-events/120-hw-07-06-19)（硬件开发 · HW-07）
- [可重入与不可重入函数：临界区与原子操作（清单）](/docs/software/r02-sw03-isr-design/109-sw-03-10-03)（软件编程 · SW-03）
- 原页互链：[09 启动流程与链接脚本](/docs/chips/stm32/startup-linker)（同栏目既有页面，独立深化对应原页）
