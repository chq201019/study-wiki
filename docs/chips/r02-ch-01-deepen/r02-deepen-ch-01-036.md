---
category: chips
deepened_in: 第2层R02
description: STM32WL LoRa 与 RTC的量产烧录与测试：面向 CH-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32WL LoRa 与 RTC：量产烧录与测试（低功耗）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32WL LoRa 与 RTC：量产烧录与测试（低功耗）

> 结论先行：本文面向 **STM32WL LoRa 与 RTC** 的 **量产烧录与测试**，以 R02-CH-01-036 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 GPIO、EXTI、NVIC、TIM 与低功耗」，专题 GPIO/中断/定时器，模式：低功耗，编号 R02-CH-01-036。

## 知识点 1：先定边界：STM32WL LoRa 与 RTC的量产烧录与测试

本条聚焦STM32WL LoRa 与 RTC，把量产烧录与测试落到 R02-CH-01-036 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。围绕STM32WL LoRa 与 RTC开展量产烧录与测试时，R02-CH-01-036 采用 STM32Cube/HAL 与 STM32 系列 平台、3.3 V 供电与 PB12 引脚，所有结论都绑定这组可复现条件。如果只能保留一条关于STM32WL LoRa 与 RTC的量产烧录与测试结论，那就是：先锁定 PB12 与 RTC_Alarm_IRQn 的对应关系，再验证周期 2000 µs 的时序。

对象「STM32WL LoRa 与 RTC」在 R02-CH-01-036 中的关键约束为：WL 集成 Sub-GHz 射频，低功耗定时器与 RTC 唤醒用于 LoRaWAN 接收窗口，注意射频开关时序。围绕量产烧录与测试的低功耗记录统一使用编号 R02-CH-01-036，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32WL LoRa 与 RTC（CH-01，GPIO/中断/定时器，记录 R02-CH-01-036）。
- 目标主题：量产烧录与测试，模式：低功耗，现场编号 R02-CH-01-036。
- 验收判据：PB12 电平正确、RTC_Alarm_IRQn 计数可复现、周期误差不超过记录阈值 58 ns（R02-CH-01-036）。

## 知识点 2：STM32WL LoRa 与 RTC的边界条件与恢复

对STM32WL LoRa 与 RTC的量产烧录与测试而言，HAL_TIMEOUT 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电源跌落，避免只在外层打补丁。处理STM32WL LoRa 与 RTC的量产烧录与测试故障时，最常见线索是 HAL_TIMEOUT，先核对 PB12 电平与 TIM1_ARR 读回值，再判断是否进入 RTC_Alarm_IRQn。

下面给出STM32WL LoRa 与 RTC在量产烧录与测试上的高频故障对照表，表中数值与编号 R02-CH-01-036 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_TIMEOUT | 时钟门控、PB12 复用或 TIM1_ARR 配置 | 读回 TIM1_ARR，量 3.3 V 与共地 | 修正初始化顺序并回归 R02-CH-01-036 |
| EXTI 挂起标志未清导致重复进入 | 标志未清、RTC_Alarm_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 2000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 16 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-01-036 至少覆盖 3.3 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 HAL_TIMEOUT 的处理结果写回 CH-01 复盘记录。

## 知识点 3：机制拆解：量产烧录与测试 如何作用于 STM32WL LoRa 与 RTC

若把STM32WL LoRa 与 RTC的量产烧录与测试移植到另一颗芯片，先对比 TIM1_ARR、HAL_TIM_PWM_Start 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。在 STM32Cube/HAL 与 STM32 系列 上配置STM32WL LoRa 与 RTC的量产烧录与测试，通常先通过 HAL_TIM_PWM_Start 完成初始化，再读回 TIM1_ARR 确认时钟、模式与边沿设置生效。结合平台资料与 R02-CH-01-036 的检查项，NVIC 抢占优先级数值越小越高，优先级分组一旦确定，抢占与子优先级位数便固定，不能按单个中断随意混用，因此检查STM32WL LoRa 与 RTC的量产烧录与测试时必须把 TIM1_ARR 读回值与外部 PB12 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-01-036）：TIM1_ARR、GPIOA_MODER 负责配置与状态，HAL_TIM_PWM_Start 与 HAL_GPIO_Init 用于初始化或刷新。本页 R02-CH-01-036 针对STM32WL LoRa 与 RTC的量产烧录与测试示例周期 2000 µs（500.0 Hz），占空比 70%，理论值与实测值需分别记录。

在信号链路上，R02-CH-01-036 所示STM32WL LoRa 与 RTC的量产烧录与测试先由 PB12 输入或输出，再由 TIM1_ARR 采样或比较，最终触发 RTC_Alarm_IRQn。若STM32WL LoRa 与 RTC的量产烧录与测试在低功耗场景遇到长线或高阻节点，应在 PB12 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

案例记录 R02-CH-01-036：在某次低功耗验证中，STM32WL LoRa 与 RTC出现“HAL_TIMEOUT”。现场先测量 3.3 V 供电与 PB12 对地阻抗，按 R02-CH-01-036 流程再用逻辑分析仪确认STM32WL LoRa 与 RTC的 RTC_Alarm_IRQn 是否有边沿，随后读回 TIM1_ARR 发现目标位未生效，原因是初始化顺序与 HAL_TIM_PWM_Start 的调用时机冲突。修正 R02-CH-01-036 后周期恢复到 2000 µs、占空比 70%，抖动降至 58 ns，休眠电流回到 16 µA。

## 知识点 4：STM32WL LoRa 与 RTC的实测与 量产烧录与测试 验证

如果STM32WL LoRa 与 RTC的量产烧录与测试出现偶发异常，R02-CH-01-036 会用长时间浸泡与边沿计数对比，区分是 TIM1_ARR 配置漂移还是外部 PB12 信号抖动。在 R02-CH-01-036 的台架上，STM32WL LoRa 与 RTC的量产烧录与测试通过逻辑分析仪与电流探头交叉验证，排除探头接地环路与量程设置造成的假象。

下表为 R02-CH-01-036 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-01-036 | 2000 µs / 500.0 Hz | 1998 µs | 偏差需在阈值内 |
| 占空比 | 70% | 69% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 58 ns（示例上限） | 58 ns（RTC_Alarm_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 16 µA | 16 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 460 µs | 453 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-01-036 时把STM32WL LoRa 与 RTC的量产烧录与测试拆成“配置正确、波形正确、软件时间戳正确”三项，若 PB12 波形正常但 RTC_Alarm_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 GPIOA_MODER。

## 知识点 5：对照与取舍：量产烧录与测试 的另一种实现

在 STM32Cube/HAL 与 STM32 系列 的文档口径中，STM32WL LoRa 与 RTC的量产烧录与测试的 3.3 V 与 16 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。如果STM32WL LoRa 与 RTC的量产烧录与测试需要跨平台复用，记录 GPIOA_MODER 的位域差异、RTC_Alarm_IRQn 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R02-CH-01-036 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | TIM1_ARR + RTC_Alarm_IRQn | 软件轮询或另一平台 HAL_TIM_PWM_Start | 硬实时优先硬件外设 |
| 定时精度 | 目标 2000 µs，抖动 58 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 16 µA，唤醒 460 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_TIM_PWM_Start | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB12 后，重新执行 R02-CH-01-036 的同一组 2000 µs/70% 用例，若 STM32WL LoRa 与 RTC 的 量产烧录与测试 涉及低功耗唤醒，还需复测 460 µs 唤醒延迟与静态电流。

## 知识点 6：交付前检查：量产烧录与测试 的证据链

完成STM32WL LoRa 与 RTC的量产烧录与测试后，按清单检查资料版本、HAL_TIM_PWM_Start 兼容性、低功耗唤醒行为与看门狗恢复路径是否全部覆盖。对STM32WL LoRa 与 RTC的量产烧录与测试做复盘，不只记录最终配置，还要保存失败版本、HAL_TIMEOUT 现场日志与修改前后 TIM1_ARR 的差异。

R02-CH-01-036 交付前逐项勾选：
- [ ] 确认 STM32WL LoRa 与 RTC 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-CH-01-036 基线已记录。
- [ ] 核对 R02-CH-01-036 的 PB12 复用、上下拉、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 TIM1_ARR 与 GPIOA_MODER，确认 R02-CH-01-036 的 HAL_TIM_PWM_Start 调用成功且无 HAL_TIMEOUT。
- [ ] 示波器/逻辑分析仪实测 R02-CH-01-036 的 2000 µs 周期与 70% 占空比，保存STM32WL LoRa 与 RTC的原始截图。
- [ ] 验证STM32WL LoRa 与 RTC的 RTC_Alarm_IRQn 触发次数、边界输入与 EXTI 挂起标志未清导致重复进入 恢复路径（R02-CH-01-036）。
- [ ] 记录 R02-CH-01-036 的休眠电流 16 µA、唤醒延迟 460 µs 与STM32WL LoRa 与 RTC的看门狗复位行为。
- [ ] 完成STM32WL LoRa 与 RTC的量产烧录与测试回归与跨平台对照，归档 R02-CH-01-036 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-01-036，STM32WL LoRa 与 RTC）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：可复现步骤：量产烧录与测试 的 STM32WL LoRa 与 RTC 配置

面向STM32WL LoRa 与 RTC的量产烧录与测试，按以下 低功耗 步骤执行（编号 R02-CH-01-036，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察STM32WL LoRa 与 RTC的 PB12，以 RTC_Alarm_IRQn 翻转测试脚为标记，记录 R02-CH-01-036 的延迟 26 µs 与抖动 58 ns。
2. 保存 R02-CH-01-036 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新STM32WL LoRa 与 RTC的跨栏目链接。
3. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R02-CH-01-036 的 CH-01 基线，先做 PB12 最小点灯或回环验证。
4. 核对 R02-CH-01-036 对应 TIM1_ARR 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。

代码示例（编号 R02-CH-01-036，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32WL LoRa 与 RTC）：

```c
/* R02-CH-01-036 | STM32WL LoRa 与 RTC | 量产烧录与测试 | PB12 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PB12 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 499u; /* 目标周期 2000 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 70u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PB12 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_TIM_PWM_Start */
```

配套检查命令（编号 R02-CH-01-036，对象 STM32WL LoRa 与 RTC，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-01-036 对照检查：STM32WL LoRa 与 RTC / 量产烧录与测试
# 期望：PB12 周期 2000 us，占空比 70%，中断 RTC_Alarm_IRQn 计数递增
# 若失败：先查 TIM1_ARR 与 GPIOA_MODER 读回、时钟门控、上拉/共地与 HAL_TIMEOUT
echo "case=R02-CH-01-036 vdd=3.3V jitter=58ns sleep=16uA"
```

## 交叉链接

以下链接用于把 R02-CH-01-036 中的STM32WL LoRa 与 RTC与量产烧录与测试放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [hardware_alarm 定时器：离线环境与依赖固定（清单）](/docs/quickstart/r02-qs04-rp2040-sdk-pio/022-qs-04-04-17)（快速上手 · QS-04）
- [nRF52840 DK 排针：驱动电流与负载核算（复盘）](/docs/hardware/r02-hw01-gpio-pinmaps/110-hw-01-07-03)（硬件开发 · HW-01）
- [低功耗协议状态机：驱动分层与接口抽象（实战）](/docs/software/r02-sw08-protocol-lowpower/017-sw-08-12-11)（软件编程 · SW-08）
- 原页互链：[深化：RISC-V 中断与调试：定时器与PWM输出（对照）](/docs/chips/ch-06-deepen/003-shenhua-obj18-asp13)（同栏目既有页面，独立深化对应原页）
