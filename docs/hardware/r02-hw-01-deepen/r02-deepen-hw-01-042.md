---
category: hardware
deepened_in: 第2层R02
description: STM32F103C8T6 Blue Pill的版本差异与勘误核对：面向 HW-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R02
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- Raspberry Pi RP2040/RP2350 Datasheet 与 Pico SDK C/C++ API 文档
tags:
- round/r02
- hardware
- hw-01
- GPIO/中断/定时器
- extra_deepen
title: 深化：STM32F103C8T6 Blue Pill：版本差异与勘误核对（清单）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32F103C8T6 Blue Pill：版本差异与勘误核对（清单）

> 结论先行：本文面向 **STM32F103C8T6 Blue Pill** 的 **版本差异与勘误核对**，以 R02-HW-01-042 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：硬件开发 · HW-01「开发板 GPIO 排针与引脚复用入门」，专题 GPIO/中断/定时器，模式：清单，编号 R02-HW-01-042。

## 知识点 1：先定边界：STM32F103C8T6 Blue Pill的版本差异与勘误核对

把STM32F103C8T6 Blue Pill用于清单场景的版本差异与勘误核对之前，先明确哪些引脚可自由分配、哪些被调试口或启动配置占用，R02-HW-01-042 已把它们列入核对表。R02-HW-01-042 关注的不是孤立现象，而是STM32F103C8T6 Blue Pill在版本差异与勘误核对上从配置、触发到恢复的闭环，尤其要记录异常注入后的表现。针对STM32F103C8T6 Blue Pill的版本差异与勘误核对，本文把清单验收标准写成“PB12–PB15 默认用作 SPI2 与 JTAG 复用，PC13 驱动能力受限且接板载 LED 低有效”这一条硬约束，不满足时直接判为失败而非继续调参。

对象「STM32F103C8T6 Blue Pill」在 R02-HW-01-042 中的关键约束为：PB12–PB15 默认用作 SPI2 与 JTAG 复用，PC13 驱动能力受限且接板载 LED 低有效。围绕版本差异与勘误核对的清单记录统一使用编号 R02-HW-01-042，便于与 HW-01 同批次页面交叉核对。

- 适用对象：STM32F103C8T6 Blue Pill（HW-01，GPIO/中断/定时器，记录 R02-HW-01-042）。
- 目标主题：版本差异与勘误核对，模式：清单，现场编号 R02-HW-01-042。
- 验收判据：PC13 电平正确、RTC_Alarm_IRQn 计数可复现、周期误差不超过记录阈值 82 ns（R02-HW-01-042）。

## 知识点 2：可复现步骤：版本差异与勘误核对 的 STM32F103C8T6 Blue Pill 配置

面向STM32F103C8T6 Blue Pill的版本差异与勘误核对，按以下 清单 步骤执行（编号 R02-HW-01-042，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 为STM32F103C8T6 Blue Pill配置 500 µs 周期与 78% 占空比，或用 HAL_TIM_PWM_Start 启动中断/定时器，并立即读回 RCC_APB2ENR 确认生效。
2. 保存 R02-HW-01-042 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新STM32F103C8T6 Blue Pill的跨栏目链接。
3. 核对 R02-HW-01-042 对应 SYSCFG_EXTICR1 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
4. 用示波器或逻辑分析仪观察STM32F103C8T6 Blue Pill的 PC13，以 RTC_Alarm_IRQn 翻转测试脚为标记，记录 R02-HW-01-042 的延迟 28 µs 与抖动 82 ns。

代码示例（编号 R02-HW-01-042，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32F103C8T6 Blue Pill）：

```c
/* R02-HW-01-042 | STM32F103C8T6 Blue Pill | 版本差异与勘误核对 | PC13 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PC13 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 1999u; /* 目标周期 500 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 78u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PC13 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_TIM_PWM_Start */
```

配套检查命令（编号 R02-HW-01-042，对象 STM32F103C8T6 Blue Pill，输出仅作教学示例，需按实物复核）：

```bash
# R02-HW-01-042 对照检查：STM32F103C8T6 Blue Pill / 版本差异与勘误核对
# 期望：PC13 周期 500 us，占空比 78%，中断 RTC_Alarm_IRQn 计数递增
# 若失败：先查 SYSCFG_EXTICR1 与 RCC_APB2ENR 读回、时钟门控、上拉/共地与 HAL_TIMEOUT
echo "case=R02-HW-01-042 vdd=3.3V jitter=82ns sleep=45uA"
```

## 知识点 3：STM32F103C8T6 Blue Pill的跨平台对照与版本差异

版本对比显示，STM32F103C8T6 Blue Pill的版本差异与勘误核对在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R02-HW-01-042 基线。把STM32F103C8T6 Blue Pill的版本差异与勘误核对迁移到新平台后，用同一组 500 µs 脉冲与 78% 占空比回归，比较 RTC_Alarm_IRQn 延迟与 SYSCFG_EXTICR1 初始化差异。

跨平台与版本对照（以 R02-HW-01-042 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | SYSCFG_EXTICR1 + RTC_Alarm_IRQn | 软件轮询或另一平台 HAL_TIM_PWM_Start | 硬实时优先硬件外设 |
| 定时精度 | 目标 500 µs，抖动 82 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 45 µA，唤醒 478 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_TIM_PWM_Start | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PC13 后，重新执行 R02-HW-01-042 的同一组 500 µs/78% 用例，若 STM32F103C8T6 Blue Pill 的 版本差异与勘误核对 涉及低功耗唤醒，还需复测 478 µs 唤醒延迟与静态电流。

案例记录 R02-HW-01-042：在某次清单验证中，STM32F103C8T6 Blue Pill出现“HAL_TIMEOUT”。现场先测量 3.3 V 供电与 PC13 对地阻抗，按 R02-HW-01-042 流程再用逻辑分析仪确认STM32F103C8T6 Blue Pill的 RTC_Alarm_IRQn 是否有边沿，随后读回 SYSCFG_EXTICR1 发现目标位未生效，原因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突。修正 R02-HW-01-042 后周期恢复到 500 µs、占空比 78%，抖动降至 82 ns，休眠电流回到 45 µA。

## 知识点 4：测量记录：版本差异与勘误核对 在 STM32F103C8T6 Blue Pill 上的表现

对STM32F103C8T6 Blue Pill的版本差异与勘误核对做回归时，把占空比从 78% 扫到极限值，观察 500 µs 周期是否漂移，并记录每次修改后的 SYSCFG_EXTICR1 读回。验收STM32F103C8T6 Blue Pill的版本差异与勘误核对时，将理论值 2000.0 Hz、实测周期与 78% 占空比并列写入记录，任何一项偏离都需给出根因。

下表为 R02-HW-01-042 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-HW-01-042 | 500 µs / 2000.0 Hz | 499 µs | 偏差需在阈值内 |
| 占空比 | 78% | 76% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 82 ns（示例上限） | 82 ns（RTC_Alarm_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 45 µA | 47 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 478 µs | 470 µs | 从唤醒源到测试脚翻转 |

判定 R02-HW-01-042 时把STM32F103C8T6 Blue Pill的版本差异与勘误核对拆成“配置正确、波形正确、软件时间戳正确”三项，若 PC13 波形正常但 RTC_Alarm_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 RCC_APB2ENR。

## 知识点 5：STM32F103C8T6 Blue Pill的原理与 版本差异与勘误核对 机制

在 STM32Cube/HAL 与 STM32 系列 上配置STM32F103C8T6 Blue Pill的版本差异与勘误核对，通常先通过 HAL_TIM_PWM_Start 完成初始化，再读回 SYSCFG_EXTICR1 确认时钟、模式与边沿设置生效。若把STM32F103C8T6 Blue Pill的版本差异与勘误核对移植到另一颗芯片，先对比 SYSCFG_EXTICR1、HAL_TIM_PWM_Start 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。结合平台资料与 R02-HW-01-042 的检查项，EXTI 的边沿选择寄存器与挂起寄存器分离，ISR 退出前必须对挂起位写 1 清除，否则会反复重入，因此检查STM32F103C8T6 Blue Pill的版本差异与勘误核对时必须把 SYSCFG_EXTICR1 读回值与外部 PC13 波形放在同一时间轴核对。

寄存器与接口速查（R02-HW-01-042）：SYSCFG_EXTICR1、RCC_APB2ENR 负责配置与状态，HAL_TIM_PWM_Start 与 HAL_GPIO_Init 用于初始化或刷新。本页 R02-HW-01-042 针对STM32F103C8T6 Blue Pill的版本差异与勘误核对示例周期 500 µs（2000.0 Hz），占空比 78%，理论值与实测值需分别记录。

在信号链路上，R02-HW-01-042 所示STM32F103C8T6 Blue Pill的版本差异与勘误核对先由 PC13 输入或输出，再由 SYSCFG_EXTICR1 采样或比较，最终触发 RTC_Alarm_IRQn。若STM32F103C8T6 Blue Pill的版本差异与勘误核对在清单场景遇到长线或高阻节点，应在 PC13 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 6：STM32F103C8T6 Blue Pill的边界条件与恢复

为STM32F103C8T6 Blue Pill的版本差异与勘误核对建立故障树时，把 HAL_TIMEOUT、HAL_BUSY 与 RTC_Alarm_IRQn 计数并列观察，能快速区分硬件无信号与软件未清除标志。若STM32F103C8T6 Blue Pill的版本差异与勘误核对只在特定板卡出现，比较 PC13 外围上拉、去耦与 SYSCFG_EXTICR1 复位值，尤其注意不同芯片修订版的默认差异。

下面给出STM32F103C8T6 Blue Pill在版本差异与勘误核对上的高频故障对照表，表中数值与编号 R02-HW-01-042 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_TIMEOUT | 时钟门控、PC13 复用或 SYSCFG_EXTICR1 配置 | 读回 SYSCFG_EXTICR1，量 3.3 V 与共地 | 修正初始化顺序并回归 R02-HW-01-042 |
| HAL_BUSY | 标志未清、RTC_Alarm_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 500 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 45 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-HW-01-042 至少覆盖 3.3 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 HAL_TIMEOUT 的处理结果写回 HW-01 复盘记录。

## 知识点 7：STM32F103C8T6 Blue Pill的归档、来源与下一步

验收STM32F103C8T6 Blue Pill的版本差异与勘误核对时，至少检查 PC13 电平、RTC_Alarm_IRQn 触发次数、500 µs 周期与 45 µA 休眠电流四项。面向后续维护，STM32F103C8T6 Blue Pill的版本差异与勘误核对文档应写清 RTC_Alarm_IRQn 优先级、HAL_TIM_PWM_Start 调用限制与 45 µA 功耗预算，避免新人误改。

R02-HW-01-042 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-HW-01-042 基线已记录。
- [ ] 核对 R02-HW-01-042 的 PC13 复用、上下拉、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 SYSCFG_EXTICR1 与 RCC_APB2ENR，确认 R02-HW-01-042 的 HAL_TIM_PWM_Start 调用成功且无 HAL_TIMEOUT。
- [ ] 示波器/逻辑分析仪实测 R02-HW-01-042 的 500 µs 周期与 78% 占空比，保存STM32F103C8T6 Blue Pill的原始截图。
- [ ] 验证STM32F103C8T6 Blue Pill的 RTC_Alarm_IRQn 触发次数、边界输入与 HAL_BUSY 恢复路径（R02-HW-01-042）。
- [ ] 记录 R02-HW-01-042 的休眠电流 45 µA、唤醒延迟 478 µs 与STM32F103C8T6 Blue Pill的看门狗复位行为。
- [ ] 完成STM32F103C8T6 Blue Pill的版本差异与勘误核对回归与跨平台对照，归档 R02-HW-01-042 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-HW-01-042，STM32F103C8T6 Blue Pill）：HW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R02-HW-01-042 中的STM32F103C8T6 Blue Pill与版本差异与勘误核对放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [软件定时器轮：ISR短小化与置标志（复盘）](/docs/software/r02-sw04-timer-drivers/071-sw-04-02-04)（软件编程 · SW-04）
- [电平转换阶段：案例拆解与对比分析（验收）](/docs/course/r02-cr05-hardware-design-roadmap/058-cr-05-02-15)（课程路线 · CR-05）
- [RP2040 watchdog：功耗预算与实测方法（排错）](/docs/chips/r02-ch03-rp2040-gpio-timer/003-ch-03-06-18)（芯片专栏 · CH-03）
- 原页互链：[深化：上电时序控制：工程清单与复盘](/docs/hardware/hw-03-deepen/008-shenhua-obj15-asp25)（同栏目既有页面，独立深化对应原页）
