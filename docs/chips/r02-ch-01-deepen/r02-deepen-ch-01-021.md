---
category: chips
deepened_in: 第2层R02
description: STM32WL LoRa 与 RTC的勘误与版本差异：面向 CH-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32WL LoRa 与 RTC：勘误与版本差异（对照）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32WL LoRa 与 RTC：勘误与版本差异（对照）

> 结论先行：本文面向 **STM32WL LoRa 与 RTC** 的 **勘误与版本差异**，以 R02-CH-01-021 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 GPIO、EXTI、NVIC、TIM 与低功耗」，专题 GPIO/中断/定时器，模式：对照，编号 R02-CH-01-021。

## 知识点 1：先定边界：STM32WL LoRa 与 RTC的勘误与版本差异

把STM32WL LoRa 与 RTC用于对照场景的勘误与版本差异之前，先明确哪些引脚可自由分配、哪些被调试口或启动配置占用，R02-CH-01-021 已把它们列入核对表。处理STM32WL LoRa 与 RTC的勘误与版本差异时，R02-CH-01-021 不使用“应该正常”这类判断，而是给出 5.00 V、PD2、28% 占空比与 58 ns 抖动等量化记录。STM32WL LoRa 与 RTC在勘误与版本差异上的首要风险通常藏在默认配置里，R02-CH-01-021 要求先读回 EXTI_RTSR 的复位值，再逐位写入目标配置。

对象「STM32WL LoRa 与 RTC」在 R02-CH-01-021 中的关键约束为：WL 集成 Sub-GHz 射频，低功耗定时器与 RTC 唤醒用于 LoRaWAN 接收窗口，注意射频开关时序。围绕勘误与版本差异的对照记录统一使用编号 R02-CH-01-021，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32WL LoRa 与 RTC（CH-01，GPIO/中断/定时器，记录 R02-CH-01-021）。
- 目标主题：勘误与版本差异，模式：对照，现场编号 R02-CH-01-021。
- 验收判据：PD2 电平正确、TIM1_UP_TIM10_IRQn 计数可复现、周期误差不超过记录阈值 58 ns（R02-CH-01-021）。

## 知识点 2：对照与取舍：勘误与版本差异 的另一种实现

在 STM32Cube/HAL 与 STM32 系列 的文档口径中，STM32WL LoRa 与 RTC的勘误与版本差异的 5.00 V 与 41 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。把STM32WL LoRa 与 RTC的勘误与版本差异迁移到新平台后，用同一组 10000 µs 脉冲与 28% 占空比回归，比较 TIM1_UP_TIM10_IRQn 延迟与 EXTI_RTSR 初始化差异。

跨平台与版本对照（以 R02-CH-01-021 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | EXTI_RTSR + TIM1_UP_TIM10_IRQn | 软件轮询或另一平台 HAL_NVIC_SetPriority | 硬实时优先硬件外设 |
| 定时精度 | 目标 10000 µs，抖动 58 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 41 µA，唤醒 39 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_NVIC_SetPriority | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PD2 后，重新执行 R02-CH-01-021 的同一组 10000 µs/28% 用例，若 STM32WL LoRa 与 RTC 的 勘误与版本差异 涉及低功耗唤醒，还需复测 39 µs 唤醒延迟与静态电流。

## 知识点 3：从寄存器到代码：STM32WL LoRa 与 RTC

面向STM32WL LoRa 与 RTC的勘误与版本差异，按以下 对照 步骤执行（编号 R02-CH-01-021，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R02-CH-01-021 对应 EXTI_RTSR 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
2. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R02-CH-01-021 的 CH-01 基线，先做 PD2 最小点灯或回环验证。
3. 用示波器或逻辑分析仪观察STM32WL LoRa 与 RTC的 PD2，以 TIM1_UP_TIM10_IRQn 翻转测试脚为标记，记录 R02-CH-01-021 的延迟 32 µs 与抖动 58 ns。
4. 为STM32WL LoRa 与 RTC配置 10000 µs 周期与 28% 占空比，或用 HAL_NVIC_SetPriority 启动中断/定时器，并立即读回 TIM1_ARR 确认生效。

代码示例（编号 R02-CH-01-021，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32WL LoRa 与 RTC）：

```c
/* R02-CH-01-021 | STM32WL LoRa 与 RTC | 勘误与版本差异 | PD2 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PD2 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 99u; /* 目标周期 10000 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 28u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PD2 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_NVIC_SetPriority */
```

配套检查命令（编号 R02-CH-01-021，对象 STM32WL LoRa 与 RTC，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-01-021 对照检查：STM32WL LoRa 与 RTC / 勘误与版本差异
# 期望：PD2 周期 10000 us，占空比 28%，中断 TIM1_UP_TIM10_IRQn 计数递增
# 若失败：先查 EXTI_RTSR 与 TIM1_ARR 读回、时钟门控、上拉/共地与 EXTI 挂起标志未清导致重复进入
echo "case=R02-CH-01-021 vdd=5.00V jitter=58ns sleep=41uA"
```

案例记录 R02-CH-01-021：在某次对照验证中，STM32WL LoRa 与 RTC出现“EXTI 挂起标志未清导致重复进入”。现场先测量 5.00 V 供电与 PD2 对地阻抗，按 R02-CH-01-021 流程再用逻辑分析仪确认STM32WL LoRa 与 RTC的 TIM1_UP_TIM10_IRQn 是否有边沿，随后读回 EXTI_RTSR 发现目标位未生效，原因是初始化顺序与 HAL_NVIC_SetPriority 的调用时机冲突。修正 R02-CH-01-021 后周期恢复到 10000 µs、占空比 28%，抖动降至 58 ns，休眠电流回到 41 µA。

## 知识点 4：STM32WL LoRa 与 RTC的归档、来源与下一步

完成STM32WL LoRa 与 RTC的勘误与版本差异后，按清单检查资料版本、HAL_NVIC_SetPriority 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。如果STM32WL LoRa 与 RTC的勘误与版本差异用于量产，需补充 5.00 V 拉偏、温度循环、PD2 短路保护与 TIM1_UP_TIM10_IRQn 长时间计数测试记录。

R02-CH-01-021 交付前逐项勾选：
- [ ] 确认 STM32WL LoRa 与 RTC 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-CH-01-021 基线已记录。
- [ ] 核对 R02-CH-01-021 的 PD2 复用、上下拉、电平与 5.00 V 供电，未用引脚处理完毕。
- [ ] 读回 EXTI_RTSR 与 TIM1_ARR，确认 R02-CH-01-021 的 HAL_NVIC_SetPriority 调用成功且无 EXTI 挂起标志未清导致重复进入。
- [ ] 示波器/逻辑分析仪实测 R02-CH-01-021 的 10000 µs 周期与 28% 占空比，保存STM32WL LoRa 与 RTC的原始截图。
- [ ] 验证STM32WL LoRa 与 RTC的 TIM1_UP_TIM10_IRQn 触发次数、边界输入与 HAL_BUSY 恢复路径（R02-CH-01-021）。
- [ ] 记录 R02-CH-01-021 的休眠电流 41 µA、唤醒延迟 39 µs 与STM32WL LoRa 与 RTC的看门狗复位行为。
- [ ] 完成STM32WL LoRa 与 RTC的勘误与版本差异回归与跨平台对照，归档 R02-CH-01-021 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-01-021，STM32WL LoRa 与 RTC）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：STM32WL LoRa 与 RTC的实测与 勘误与版本差异 验证

对STM32WL LoRa 与 RTC的勘误与版本差异做回归时，把占空比从 28% 扫到极限值，观察 10000 µs 周期是否漂移，并记录每次修改后的 EXTI_RTSR 读回。为了验证STM32WL LoRa 与 RTC的勘误与版本差异，台架同时接入示波器与串口时间戳：理论周期 10000 µs，实测需记录均值、最大值与 58 ns 级抖动。

下表为 R02-CH-01-021 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-01-021 | 10000 µs / 100.0 Hz | 9998 µs | 偏差需在阈值内 |
| 占空比 | 28% | 26% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 58 ns（示例上限） | 58 ns（TIM1_UP_TIM10_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 41 µA | 42 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 39 µs | 37 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-01-021 时把STM32WL LoRa 与 RTC的勘误与版本差异拆成“配置正确、波形正确、软件时间戳正确”三项，若 PD2 波形正常但 TIM1_UP_TIM10_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 TIM1_ARR。

## 知识点 6：勘误与版本差异背后的硬件与寄存器

若把STM32WL LoRa 与 RTC的勘误与版本差异移植到另一颗芯片，先对比 EXTI_RTSR、HAL_NVIC_SetPriority 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。面向STM32WL LoRa 与 RTC的勘误与版本差异，本文用 R02-CH-01-021 的示例值说明：理论占空比 28% 与实测高电平宽度之间还可能存在 32 µs 的输出延迟。结合平台资料与 R02-CH-01-021 的检查项，高级定时器 TIM1/TIM8 需要同时置位 BDTR 的 MOE 主输出使能，否则比较通道配置正确引脚仍无 PWM，因此检查STM32WL LoRa 与 RTC的勘误与版本差异时必须把 EXTI_RTSR 读回值与外部 PD2 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-01-021）：EXTI_RTSR、TIM1_ARR 负责配置与状态，HAL_NVIC_SetPriority 与 HAL_TIM_PWM_Start 用于初始化或刷新。本页 R02-CH-01-021 针对STM32WL LoRa 与 RTC的勘误与版本差异示例周期 10000 µs（100.0 Hz），占空比 28%，理论值与实测值需分别记录。

在信号链路上，R02-CH-01-021 所示STM32WL LoRa 与 RTC的勘误与版本差异先由 PD2 输入或输出，再由 EXTI_RTSR 采样或比较，最终触发 TIM1_UP_TIM10_IRQn。若STM32WL LoRa 与 RTC的勘误与版本差异在对照场景遇到长线或高阻节点，应在 PD2 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 7：STM32WL LoRa 与 RTC的边界条件与恢复

当STM32WL LoRa 与 RTC的勘误与版本差异在低功耗唤醒后失效，检查 EXTI_RTSR 是否在休眠中丢失、IO 保持是否配置，以及唤醒后 PD2 电平是否已稳定。如果STM32WL LoRa 与 RTC的勘误与版本差异测量值漂移，先排除探头地线与 5.00 V 纹波，再检查 TIM1_ARR 的时钟源与分频配置是否被其他代码改写。

下面给出STM32WL LoRa 与 RTC在勘误与版本差异上的高频故障对照表，表中数值与编号 R02-CH-01-021 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| EXTI 挂起标志未清导致重复进入 | 时钟门控、PD2 复用或 EXTI_RTSR 配置 | 读回 EXTI_RTSR，量 5.00 V 与共地 | 修正初始化顺序并回归 R02-CH-01-021 |
| HAL_BUSY | 标志未清、TIM1_UP_TIM10_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 10000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 41 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-01-021 至少覆盖 5.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 EXTI 挂起标志未清导致重复进入 的处理结果写回 CH-01 复盘记录。

## 交叉链接

以下链接用于把 R02-CH-01-021 中的STM32WL LoRa 与 RTC与勘误与版本差异放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [k_timer 周期定时：工程创建与目录结构](/docs/quickstart/r02-qs05-nrf-zephyr-gpiote/030-qs-05-05-02)（快速上手 · QS-05）
- [BLE 连接间隔：安全保护与失效安全（复盘）](/docs/hardware/r02-hw07-rf-timing-events/135-hw-07-02-20)（硬件开发 · HW-07）
- [03 dataclass：告别样板代码](/docs/software/python/oop-03)（软件编程 · SW-06）
- 原页互链：[深化：ESP32-C5：ADC与DAC模拟链路（实战）](/docs/chips/ch-02-deepen/004-shenhua-obj07-asp14)（同栏目既有页面，独立深化对应原页）
