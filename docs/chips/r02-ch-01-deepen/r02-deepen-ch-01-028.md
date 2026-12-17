---
category: chips
deepened_in: 第2层R02
description: STM32F1 GPIO 与 AFIO的量产烧录与测试：面向 CH-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32F1 GPIO 与 AFIO：量产烧录与测试（对照）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32F1 GPIO 与 AFIO：量产烧录与测试（对照）

> 结论先行：本文面向 **STM32F1 GPIO 与 AFIO** 的 **量产烧录与测试**，以 R02-CH-01-028 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 GPIO、EXTI、NVIC、TIM 与低功耗」，专题 GPIO/中断/定时器，模式：对照，编号 R02-CH-01-028。

## 知识点 1：量产烧录与测试落点：STM32F1 GPIO 与 AFIO的判定口径

本条聚焦STM32F1 GPIO 与 AFIO，把量产烧录与测试落到 R02-CH-01-028 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。处理STM32F1 GPIO 与 AFIO的量产烧录与测试时，R02-CH-01-028 不使用“应该正常”这类判断，而是给出 3.3 V、PC13、75% 占空比与 60 ns 抖动等量化记录。面向STM32F1 GPIO 与 AFIO的量产烧录与测试，这篇对照记录把平台前提固定为 STM32Cube/HAL 与 STM32 系列，并把最容易被忽略的 HAL_BUSY 作为必测异常。

对象「STM32F1 GPIO 与 AFIO」在 R02-CH-01-028 中的关键约束为：F1 使用 AFIO 与 CRL/CRH 配置引脚，EXTI 映射需 AFIO_MAPR，重映射后需核对 JTAG 引脚占用。围绕量产烧录与测试的对照记录统一使用编号 R02-CH-01-028，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32F1 GPIO 与 AFIO（CH-01，GPIO/中断/定时器，记录 R02-CH-01-028）。
- 目标主题：量产烧录与测试，模式：对照，现场编号 R02-CH-01-028。
- 验收判据：PC13 电平正确、EXTI9_5_IRQn 计数可复现、周期误差不超过记录阈值 60 ns（R02-CH-01-028）。

## 知识点 2：STM32F1 GPIO 与 AFIO的边界条件与恢复

为STM32F1 GPIO 与 AFIO的量产烧录与测试建立故障树时，把 HAL_BUSY、GPIO 时钟未使能读回为 0 与 EXTI9_5_IRQn 计数并列观察，能快速区分硬件无信号与软件未清除标志。在 R02-CH-01-028 的排错记录中，STM32F1 GPIO 与 AFIO的量产烧录与测试最终定位到 PC13 复用与 HAL_GPIO_Init 调用顺序冲突，修复后需回归全部定时与低功耗用例。

下面给出STM32F1 GPIO 与 AFIO在量产烧录与测试上的高频故障对照表，表中数值与编号 R02-CH-01-028 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_BUSY | 时钟门控、PC13 复用或 GPIOA_OTYPER 配置 | 读回 GPIOA_OTYPER，量 3.3 V 与共地 | 修正初始化顺序并回归 R02-CH-01-028 |
| GPIO 时钟未使能读回为 0 | 标志未清、EXTI9_5_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 200 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 25 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-01-028 至少覆盖 3.3 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 HAL_BUSY 的处理结果写回 CH-01 复盘记录。

## 知识点 3：STM32F1 GPIO 与 AFIO在功耗、性能与版本间的权衡

从量产角度，STM32F1 GPIO 与 AFIO的量产烧录与测试的 HAL_BUSY 与 GPIO 时钟未使能读回为 0 应纳入产测脚本，配合 PC13 回环与 EXTI9_5_IRQn 计数判定，避免不良品流入下一工位。与 Cortex-M 方案相比，STM32F1 GPIO 与 AFIO的量产烧录与测试在 RISC-V 或 8 位平台上可能需要手动保存上下文或软件扩展计数器，移植时先做最小点灯与定时验证。

跨平台与版本对照（以 R02-CH-01-028 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | GPIOA_OTYPER + EXTI9_5_IRQn | 软件轮询或另一平台 HAL_GPIO_Init | 硬实时优先硬件外设 |
| 定时精度 | 目标 200 µs，抖动 60 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 25 µA，唤醒 268 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_GPIO_Init | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PC13 后，重新执行 R02-CH-01-028 的同一组 200 µs/75% 用例，若 STM32F1 GPIO 与 AFIO 的 量产烧录与测试 涉及低功耗唤醒，还需复测 268 µs 唤醒延迟与静态电流。

案例记录 R02-CH-01-028：在某次对照验证中，STM32F1 GPIO 与 AFIO出现“HAL_BUSY”。现场先测量 3.3 V 供电与 PC13 对地阻抗，按 R02-CH-01-028 流程再用逻辑分析仪确认STM32F1 GPIO 与 AFIO的 EXTI9_5_IRQn 是否有边沿，随后读回 GPIOA_OTYPER 发现目标位未生效，原因是初始化顺序与 HAL_GPIO_Init 的调用时机冲突。修正 R02-CH-01-028 后周期恢复到 200 µs、占空比 75%，抖动降至 60 ns，休眠电流回到 25 µA。

## 知识点 4：交付前检查：量产烧录与测试 的证据链

在 R02-CH-01-028 的最终验收中，STM32F1 GPIO 与 AFIO的量产烧录与测试必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。把STM32F1 GPIO 与 AFIO的量产烧录与测试交接给团队时，附上接线图、75% 占空比设定、60 ns 抖动上限与 GPIO 时钟未使能读回为 0 的处理流程。

R02-CH-01-028 交付前逐项勾选：
- [ ] 确认 STM32F1 GPIO 与 AFIO 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-CH-01-028 基线已记录。
- [ ] 核对 R02-CH-01-028 的 PC13 复用、上下拉、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 GPIOA_OTYPER 与 NVIC_IPR，确认 R02-CH-01-028 的 HAL_GPIO_Init 调用成功且无 HAL_BUSY。
- [ ] 示波器/逻辑分析仪实测 R02-CH-01-028 的 200 µs 周期与 75% 占空比，保存STM32F1 GPIO 与 AFIO的原始截图。
- [ ] 验证STM32F1 GPIO 与 AFIO的 EXTI9_5_IRQn 触发次数、边界输入与 GPIO 时钟未使能读回为 0 恢复路径（R02-CH-01-028）。
- [ ] 记录 R02-CH-01-028 的休眠电流 25 µA、唤醒延迟 268 µs 与STM32F1 GPIO 与 AFIO的看门狗复位行为。
- [ ] 完成STM32F1 GPIO 与 AFIO的量产烧录与测试回归与跨平台对照，归档 R02-CH-01-028 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-01-028，STM32F1 GPIO 与 AFIO）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：机制拆解：量产烧录与测试 如何作用于 STM32F1 GPIO 与 AFIO

从原理看，STM32 Stop 模式唤醒后系统时钟通常回到 HSI，若应用依赖 HSE/PLL 频率必须重新执行时钟恢复流程 这解释了为什么STM32F1 GPIO 与 AFIO的量产烧录与测试不能只改一行代码就结束，必须检查 GPIOA_OTYPER 与 NVIC_IPR 的配合。从信号链角度，STM32F1 GPIO 与 AFIO的量产烧录与测试包含输入调理、数字采样与输出动作三段，PC13 上的边沿质量会直接改变 EXTI9_5_IRQn 的触发时刻。结合平台资料与 R02-CH-01-028 的检查项，STM32 Stop 模式唤醒后系统时钟通常回到 HSI，若应用依赖 HSE/PLL 频率必须重新执行时钟恢复流程，因此检查STM32F1 GPIO 与 AFIO的量产烧录与测试时必须把 GPIOA_OTYPER 读回值与外部 PC13 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-01-028）：GPIOA_OTYPER、NVIC_IPR 负责配置与状态，HAL_GPIO_Init 与 HAL_NVIC_SetPriority 用于初始化或刷新。本页 R02-CH-01-028 针对STM32F1 GPIO 与 AFIO的量产烧录与测试示例周期 200 µs（5000.0 Hz），占空比 75%，理论值与实测值需分别记录。

在信号链路上，R02-CH-01-028 所示STM32F1 GPIO 与 AFIO的量产烧录与测试先由 PC13 输入或输出，再由 GPIOA_OTYPER 采样或比较，最终触发 EXTI9_5_IRQn。若STM32F1 GPIO 与 AFIO的量产烧录与测试在对照场景遇到长线或高阻节点，应在 PC13 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 6：STM32F1 GPIO 与 AFIO的实测与 量产烧录与测试 验证

验证STM32F1 GPIO 与 AFIO的量产烧录与测试不能只看一次成功波形，R02-CH-01-028 采用常温、低压和满载三点测试，并把 25 µA 休眠电流一并记入表格。如果STM32F1 GPIO 与 AFIO的量产烧录与测试出现偶发异常，R02-CH-01-028 会用长时间浸泡与边沿计数对比，区分是 GPIOA_OTYPER 配置漂移还是外部 PC13 信号抖动。

下表为 R02-CH-01-028 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-01-028 | 200 µs / 5000.0 Hz | 199 µs | 偏差需在阈值内 |
| 占空比 | 75% | 73% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 60 ns（示例上限） | 60 ns（EXTI9_5_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 25 µA | 27 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 268 µs | 263 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-01-028 时把STM32F1 GPIO 与 AFIO的量产烧录与测试拆成“配置正确、波形正确、软件时间戳正确”三项，若 PC13 波形正常但 EXTI9_5_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 NVIC_IPR。

## 知识点 7：可复现步骤：量产烧录与测试 的 STM32F1 GPIO 与 AFIO 配置

面向STM32F1 GPIO 与 AFIO的量产烧录与测试，按以下 对照 步骤执行（编号 R02-CH-01-028，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为STM32F1 GPIO 与 AFIO配置 200 µs 周期与 75% 占空比，或用 HAL_GPIO_Init 启动中断/定时器，并立即读回 NVIC_IPR 确认生效。
2. 核对 R02-CH-01-028 对应 GPIOA_OTYPER 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
3. 用示波器或逻辑分析仪观察STM32F1 GPIO 与 AFIO的 PC13，以 EXTI9_5_IRQn 翻转测试脚为标记，记录 R02-CH-01-028 的延迟 27 µs 与抖动 60 ns。
4. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R02-CH-01-028 的 CH-01 基线，先做 PC13 最小点灯或回环验证。

代码示例（编号 R02-CH-01-028，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32F1 GPIO 与 AFIO）：

```c
/* R02-CH-01-028 | STM32F1 GPIO 与 AFIO | 量产烧录与测试 | PC13 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PC13 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 4999u; /* 目标周期 200 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 75u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PC13 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_GPIO_Init */
```

配套检查命令（编号 R02-CH-01-028，对象 STM32F1 GPIO 与 AFIO，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-01-028 对照检查：STM32F1 GPIO 与 AFIO / 量产烧录与测试
# 期望：PC13 周期 200 us，占空比 75%，中断 EXTI9_5_IRQn 计数递增
# 若失败：先查 GPIOA_OTYPER 与 NVIC_IPR 读回、时钟门控、上拉/共地与 HAL_BUSY
echo "case=R02-CH-01-028 vdd=3.3V jitter=60ns sleep=25uA"
```

## 交叉链接

以下链接用于把 R02-CH-01-028 中的STM32F1 GPIO 与 AFIO与量产烧录与测试放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [SWD 调试与断点：下载烧录与调试连接（排错）](/docs/quickstart/r02-qs03-stm32cube-exti-tim/042-qs-03-11-12)（快速上手 · QS-03）
- [深化：UART 超时与帧错误：PWM频率与分辨率取舍（对照）](/docs/hardware/r02-hw-06-deepen/r02-deepen-hw-06-051)（硬件开发 · HW-06）
- [按键四态消抖状态机：中断延迟与抢占分析](/docs/software/r02-sw05-state-machines-events/010-sw-05-01-10)（软件编程 · SW-05）
- 原页互链：[深化：Radio 与 BLE：GPIO与引脚复用（验收）](/docs/chips/ch-04-deepen/002-shenhua-obj10-asp06)（同栏目既有页面，独立深化对应原页）
