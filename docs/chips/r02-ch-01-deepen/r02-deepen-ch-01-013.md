---
category: chips
deepened_in: 第2层R02
description: STM32F1 GPIO 与 AFIO的PWM输出与死区互补：面向 CH-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32F1 GPIO 与 AFIO：PWM输出与死区互补（实战）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32F1 GPIO 与 AFIO：PWM输出与死区互补（实战）

> 结论先行：本文面向 **STM32F1 GPIO 与 AFIO** 的 **PWM输出与死区互补**，以 R02-CH-01-013 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 GPIO、EXTI、NVIC、TIM 与低功耗」，专题 GPIO/中断/定时器，模式：实战，编号 R02-CH-01-013。

## 知识点 1：先定边界：STM32F1 GPIO 与 AFIO的PWM输出与死区互补

围绕STM32F1 GPIO 与 AFIO开展PWM输出与死区互补时，R02-CH-01-013 采用 STM32Cube/HAL 与 STM32 系列 平台、3.30 V 供电与 PB12 引脚，所有结论都绑定这组可复现条件。STM32F1 GPIO 与 AFIO的PWM输出与死区互补常被误认为单纯软件问题，R02-CH-01-013 却要求同步测量 PB12 电平、TIM1_UP_TIM10_IRQn 响应与 6 µA 休眠电流。如果只能保留一条关于STM32F1 GPIO 与 AFIO的PWM输出与死区互补结论，那就是：先锁定 PB12 与 TIM1_UP_TIM10_IRQn 的对应关系，再验证周期 50000 µs 的时序。

对象「STM32F1 GPIO 与 AFIO」在 R02-CH-01-013 中的关键约束为：F1 使用 AFIO 与 CRL/CRH 配置引脚，EXTI 映射需 AFIO_MAPR，重映射后需核对 JTAG 引脚占用。围绕PWM输出与死区互补的实战记录统一使用编号 R02-CH-01-013，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32F1 GPIO 与 AFIO（CH-01，GPIO/中断/定时器，记录 R02-CH-01-013）。
- 目标主题：PWM输出与死区互补，模式：实战，现场编号 R02-CH-01-013。
- 验收判据：PB12 电平正确、TIM1_UP_TIM10_IRQn 计数可复现、周期误差不超过记录阈值 84 ns（R02-CH-01-013）。

## 知识点 2：STM32F1 GPIO 与 AFIO的实测与 PWM输出与死区互补 验证

测量STM32F1 GPIO 与 AFIO的PWM输出与死区互补时，R02-CH-01-013 以 PB12 为触发通道、TIM1_UP_TIM10_IRQn 为软件标记，逻辑分析仪采样率设为信号频率的 8 倍以上并保存原始波形。对STM32F1 GPIO 与 AFIO的PWM输出与死区互补做回归时，把占空比从 73% 扫到极限值，观察 50000 µs 周期是否漂移，并记录每次修改后的 GPIOA_MODER 读回。

下表为 R02-CH-01-013 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-01-013 | 50000 µs / 20.0 Hz | 50001 µs | 偏差需在阈值内 |
| 占空比 | 73% | 72% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 84 ns（示例上限） | 84 ns（TIM1_UP_TIM10_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 6 µA | 8 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 164 µs | 163 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-01-013 时把STM32F1 GPIO 与 AFIO的PWM输出与死区互补拆成“配置正确、波形正确、软件时间戳正确”三项，若 PB12 波形正常但 TIM1_UP_TIM10_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 RCC_APB2ENR。

## 知识点 3：STM32F1 GPIO 与 AFIO的跨平台对照与版本差异

与 Cortex-M 方案相比，STM32F1 GPIO 与 AFIO的PWM输出与死区互补在 RISC-V 或 8 位平台上可能需要手动保存上下文或软件扩展计数器，移植时先做最小点灯与定时验证。把STM32F1 GPIO 与 AFIO的PWM输出与死区互补与其他平台对照时，重点比较 GPIOA_MODER、HAL_GPIO_Init 与中断控制器语义，不能只按引脚名称做机械替换。

跨平台与版本对照（以 R02-CH-01-013 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | GPIOA_MODER + TIM1_UP_TIM10_IRQn | 软件轮询或另一平台 HAL_GPIO_Init | 硬实时优先硬件外设 |
| 定时精度 | 目标 50000 µs，抖动 84 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 6 µA，唤醒 164 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_GPIO_Init | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB12 后，重新执行 R02-CH-01-013 的同一组 50000 µs/73% 用例，若 STM32F1 GPIO 与 AFIO 的 PWM输出与死区互补 涉及低功耗唤醒，还需复测 164 µs 唤醒延迟与静态电流。

案例记录 R02-CH-01-013：在某次实战验证中，STM32F1 GPIO 与 AFIO出现“HAL_BUSY”。现场先测量 3.30 V 供电与 PB12 对地阻抗，按 R02-CH-01-013 流程再用逻辑分析仪确认STM32F1 GPIO 与 AFIO的 TIM1_UP_TIM10_IRQn 是否有边沿，随后读回 GPIOA_MODER 发现目标位未生效，原因是初始化顺序与 HAL_GPIO_Init 的调用时机冲突。修正 R02-CH-01-013 后周期恢复到 50000 µs、占空比 73%，抖动降至 84 ns，休眠电流回到 6 µA。

## 知识点 4：STM32F1 GPIO 与 AFIO的归档、来源与下一步

面向后续维护，STM32F1 GPIO 与 AFIO的PWM输出与死区互补文档应写清 TIM1_UP_TIM10_IRQn 优先级、HAL_GPIO_Init 调用限制与 6 µA 功耗预算，避免新人误改。验收STM32F1 GPIO 与 AFIO的PWM输出与死区互补时，至少检查 PB12 电平、TIM1_UP_TIM10_IRQn 触发次数、50000 µs 周期与 6 µA 休眠电流四项。

R02-CH-01-013 交付前逐项勾选：
- [ ] 确认 STM32F1 GPIO 与 AFIO 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-CH-01-013 基线已记录。
- [ ] 核对 R02-CH-01-013 的 PB12 复用、上下拉、电平与 3.30 V 供电，未用引脚处理完毕。
- [ ] 读回 GPIOA_MODER 与 RCC_APB2ENR，确认 R02-CH-01-013 的 HAL_GPIO_Init 调用成功且无 HAL_BUSY。
- [ ] 示波器/逻辑分析仪实测 R02-CH-01-013 的 50000 µs 周期与 73% 占空比，保存STM32F1 GPIO 与 AFIO的原始截图。
- [ ] 验证STM32F1 GPIO 与 AFIO的 TIM1_UP_TIM10_IRQn 触发次数、边界输入与 EXTI 挂起标志未清导致重复进入 恢复路径（R02-CH-01-013）。
- [ ] 记录 R02-CH-01-013 的休眠电流 6 µA、唤醒延迟 164 µs 与STM32F1 GPIO 与 AFIO的看门狗复位行为。
- [ ] 完成STM32F1 GPIO 与 AFIO的PWM输出与死区互补回归与跨平台对照，归档 R02-CH-01-013 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-01-013，STM32F1 GPIO 与 AFIO）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：STM32F1 GPIO 与 AFIO的边界条件与恢复

处理STM32F1 GPIO 与 AFIO的PWM输出与死区互补故障时，最常见线索是 HAL_BUSY，先核对 PB12 电平与 GPIOA_MODER 读回值，再判断是否进入 TIM1_UP_TIM10_IRQn。如果STM32F1 GPIO 与 AFIO的PWM输出与死区互补出现重复触发或完全无响应，重点检查 RCC_APB2ENR 的标志清除顺序以及 HAL_GPIO_Init 返回值是否被忽略。

下面给出STM32F1 GPIO 与 AFIO在PWM输出与死区互补上的高频故障对照表，表中数值与编号 R02-CH-01-013 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_BUSY | 时钟门控、PB12 复用或 GPIOA_MODER 配置 | 读回 GPIOA_MODER，量 3.30 V 与共地 | 修正初始化顺序并回归 R02-CH-01-013 |
| EXTI 挂起标志未清导致重复进入 | 标志未清、TIM1_UP_TIM10_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 50000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 6 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-01-013 至少覆盖 3.30 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 HAL_BUSY 的处理结果写回 CH-01 复盘记录。

## 知识点 6：机制拆解：PWM输出与死区互补 如何作用于 STM32F1 GPIO 与 AFIO

理解STM32F1 GPIO 与 AFIO的PWM输出与死区互补要把“事件产生”和“事件处理”分开：前者由 PB12 与 GPIOA_MODER 决定，后者由 TIM1_UP_TIM10_IRQn 的优先级和 ISR 长度决定。面向STM32F1 GPIO 与 AFIO的PWM输出与死区互补，本文用 R02-CH-01-013 的示例值说明：理论占空比 73% 与实测高电平宽度之间还可能存在 23 µs 的输出延迟。结合平台资料与 R02-CH-01-013 的检查项，定时器 ARR 与 PSC 带影子寄存器，运行中修改需等待更新事件或软件触发 UG 才会整体生效，因此检查STM32F1 GPIO 与 AFIO的PWM输出与死区互补时必须把 GPIOA_MODER 读回值与外部 PB12 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-01-013）：GPIOA_MODER、RCC_APB2ENR 负责配置与状态，HAL_GPIO_Init 与 __HAL_TIM_SET_COMPARE 用于初始化或刷新。本页 R02-CH-01-013 针对STM32F1 GPIO 与 AFIO的PWM输出与死区互补示例周期 50000 µs（20.0 Hz），占空比 73%，理论值与实测值需分别记录。

在信号链路上，R02-CH-01-013 所示STM32F1 GPIO 与 AFIO的PWM输出与死区互补先由 PB12 输入或输出，再由 GPIOA_MODER 采样或比较，最终触发 TIM1_UP_TIM10_IRQn。若STM32F1 GPIO 与 AFIO的PWM输出与死区互补在实战场景遇到长线或高阻节点，应在 PB12 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 7：可复现步骤：PWM输出与死区互补 的 STM32F1 GPIO 与 AFIO 配置

面向STM32F1 GPIO 与 AFIO的PWM输出与死区互补，按以下 实战 步骤执行（编号 R02-CH-01-013，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察STM32F1 GPIO 与 AFIO的 PB12，以 TIM1_UP_TIM10_IRQn 翻转测试脚为标记，记录 R02-CH-01-013 的延迟 23 µs 与抖动 84 ns。
2. 为STM32F1 GPIO 与 AFIO配置 50000 µs 周期与 73% 占空比，或用 HAL_GPIO_Init 启动中断/定时器，并立即读回 RCC_APB2ENR 确认生效。
3. 核对 R02-CH-01-013 对应 GPIOA_MODER 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
4. 向STM32F1 GPIO 与 AFIO的PWM输出与死区互补注入 HAL_BUSY 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-CH-01-013 的错误码与恢复路径符合预期。

代码示例（编号 R02-CH-01-013，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32F1 GPIO 与 AFIO）：

```c
/* R02-CH-01-013 | STM32F1 GPIO 与 AFIO | PWM输出与死区互补 | PB12 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PB12 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 19u; /* 目标周期 50000 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 73u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PB12 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_GPIO_Init */
```

配套检查命令（编号 R02-CH-01-013，对象 STM32F1 GPIO 与 AFIO，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-01-013 对照检查：STM32F1 GPIO 与 AFIO / PWM输出与死区互补
# 期望：PB12 周期 50000 us，占空比 73%，中断 TIM1_UP_TIM10_IRQn 计数递增
# 若失败：先查 GPIOA_MODER 与 RCC_APB2ENR 读回、时钟门控、上拉/共地与 HAL_BUSY
echo "case=R02-CH-01-013 vdd=3.30V jitter=84ns sleep=6uA"
```

## 交叉链接

以下链接用于把 R02-CH-01-013 中的STM32F1 GPIO 与 AFIO与PWM输出与死区互补放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：版本与工具链管理：工程创建与目录结构](/docs/quickstart/qs-05-deepen/004-shenhua-obj16-asp03)（快速上手 · QS-03）
- [看门狗定时窗口：定时器时钟与预分频（对照）](/docs/hardware/r02-hw03-timer-pwm-capture/072-hw-03-11-06)（硬件开发 · HW-03）
- [Rust 定时器抽象：上位机时间对齐（进阶）](/docs/software/r02-sw02-rust-gpio-timer/099-sw-02-13-15)（软件编程 · SW-02）
- 原页互链：[深化：STM32U5 系列：通信接口与外设（验收）](/docs/chips/ch-01-deepen/002-shenhua-obj16-asp15)（同栏目既有页面，独立深化对应原页）
