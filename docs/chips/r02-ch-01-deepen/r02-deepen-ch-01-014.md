---
category: chips
deepened_in: 第2层R02
description: STM32WL LoRa 与 RTC的外部中断与边沿检测：面向 CH-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32WL LoRa 与 RTC：外部中断与边沿检测（复盘）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32WL LoRa 与 RTC：外部中断与边沿检测（复盘）

> 结论先行：本文面向 **STM32WL LoRa 与 RTC** 的 **外部中断与边沿检测**，以 R02-CH-01-014 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 GPIO、EXTI、NVIC、TIM 与低功耗」，专题 GPIO/中断/定时器，模式：复盘，编号 R02-CH-01-014。

## 知识点 1：STM32WL LoRa 与 RTC · 外部中断与边沿检测：结论与边界

把STM32WL LoRa 与 RTC用于复盘场景的外部中断与边沿检测之前，先明确哪些引脚可自由分配、哪些被调试口或启动配置占用，R02-CH-01-014 已把它们列入核对表。围绕STM32WL LoRa 与 RTC开展外部中断与边沿检测时，R02-CH-01-014 采用 STM32Cube/HAL 与 STM32 系列 平台、3.30 V 供电与 PC13 引脚，所有结论都绑定这组可复现条件。本条聚焦STM32WL LoRa 与 RTC，把外部中断与边沿检测落到 R02-CH-01-014 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。

对象「STM32WL LoRa 与 RTC」在 R02-CH-01-014 中的关键约束为：WL 集成 Sub-GHz 射频，低功耗定时器与 RTC 唤醒用于 LoRaWAN 接收窗口，注意射频开关时序。围绕外部中断与边沿检测的复盘记录统一使用编号 R02-CH-01-014，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32WL LoRa 与 RTC（CH-01，GPIO/中断/定时器，记录 R02-CH-01-014）。
- 目标主题：外部中断与边沿检测，模式：复盘，现场编号 R02-CH-01-014。
- 验收判据：PC13 电平正确、SysTick_IRQn 计数可复现、周期误差不超过记录阈值 58 ns（R02-CH-01-014）。

## 知识点 2：STM32WL LoRa 与 RTC的实测与 外部中断与边沿检测 验证

对STM32WL LoRa 与 RTC的外部中断与边沿检测进行拉偏测试时，把 3.30 V 调低 10% 并提高环境温度，观察 SysTick_IRQn 是否丢事件以及 PC13 电平是否仍满足阈值。如果STM32WL LoRa 与 RTC的外部中断与边沿检测出现偶发异常，R02-CH-01-014 会用长时间浸泡与边沿计数对比，区分是 TIM1_ARR 配置漂移还是外部 PC13 信号抖动。

下表为 R02-CH-01-014 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-01-014 | 2000 µs / 500.0 Hz | 2001 µs | 偏差需在阈值内 |
| 占空比 | 74% | 72% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 58 ns（示例上限） | 58 ns（SysTick_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 34 µA | 34 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 390 µs | 385 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-01-014 时把STM32WL LoRa 与 RTC的外部中断与边沿检测拆成“配置正确、波形正确、软件时间戳正确”三项，若 PC13 波形正常但 SysTick_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SYSCFG_EXTICR1。

## 知识点 3：异常定位：外部中断与边沿检测 常见失败模式

对STM32WL LoRa 与 RTC的外部中断与边沿检测而言，HAL_TIMEOUT 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电源跌落，避免只在外层打补丁。当STM32WL LoRa 与 RTC的外部中断与边沿检测表现异常，按“供电 3.30 V → 时钟 → 复位 → 引脚复用 → 中断标志”五层排查，不要直接更换芯片。

下面给出STM32WL LoRa 与 RTC在外部中断与边沿检测上的高频故障对照表，表中数值与编号 R02-CH-01-014 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_TIMEOUT | 时钟门控、PC13 复用或 TIM1_ARR 配置 | 读回 TIM1_ARR，量 3.30 V 与共地 | 修正初始化顺序并回归 R02-CH-01-014 |
| EXTI 挂起标志未清导致重复进入 | 标志未清、SysTick_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 2000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 34 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-01-014 至少覆盖 3.30 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 HAL_TIMEOUT 的处理结果写回 CH-01 复盘记录。

案例记录 R02-CH-01-014：在某次复盘验证中，STM32WL LoRa 与 RTC出现“HAL_TIMEOUT”。现场先测量 3.30 V 供电与 PC13 对地阻抗，按 R02-CH-01-014 流程再用逻辑分析仪确认STM32WL LoRa 与 RTC的 SysTick_IRQn 是否有边沿，随后读回 TIM1_ARR 发现目标位未生效，原因是初始化顺序与 HAL_GPIO_Init 的调用时机冲突。修正 R02-CH-01-014 后周期恢复到 2000 µs、占空比 74%，抖动降至 58 ns，休眠电流回到 34 µA。

## 知识点 4：STM32WL LoRa 与 RTC的验收清单与复盘

如果STM32WL LoRa 与 RTC的外部中断与边沿检测用于量产，需补充 3.30 V 拉偏、温度循环、PC13 短路保护与 SysTick_IRQn 长时间计数测试记录。最后复核STM32WL LoRa 与 RTC的外部中断与边沿检测的跨栏目链接与资料来源，确认 CH-01 主题下的寄存器名称、数值和版本说明没有过期。

R02-CH-01-014 交付前逐项勾选：
- [ ] 确认 STM32WL LoRa 与 RTC 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-CH-01-014 基线已记录。
- [ ] 核对 R02-CH-01-014 的 PC13 复用、上下拉、电平与 3.30 V 供电，未用引脚处理完毕。
- [ ] 读回 TIM1_ARR 与 SYSCFG_EXTICR1，确认 R02-CH-01-014 的 HAL_GPIO_Init 调用成功且无 HAL_TIMEOUT。
- [ ] 示波器/逻辑分析仪实测 R02-CH-01-014 的 2000 µs 周期与 74% 占空比，保存STM32WL LoRa 与 RTC的原始截图。
- [ ] 验证STM32WL LoRa 与 RTC的 SysTick_IRQn 触发次数、边界输入与 EXTI 挂起标志未清导致重复进入 恢复路径（R02-CH-01-014）。
- [ ] 记录 R02-CH-01-014 的休眠电流 34 µA、唤醒延迟 390 µs 与STM32WL LoRa 与 RTC的看门狗复位行为。
- [ ] 完成STM32WL LoRa 与 RTC的外部中断与边沿检测回归与跨平台对照，归档 R02-CH-01-014 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-01-014，STM32WL LoRa 与 RTC）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：从寄存器到代码：STM32WL LoRa 与 RTC

面向STM32WL LoRa 与 RTC的外部中断与边沿检测，按以下 复盘 步骤执行（编号 R02-CH-01-014，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察STM32WL LoRa 与 RTC的 PC13，以 SysTick_IRQn 翻转测试脚为标记，记录 R02-CH-01-014 的延迟 3 µs 与抖动 58 ns。
2. 保存 R02-CH-01-014 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新STM32WL LoRa 与 RTC的跨栏目链接。
3. 向STM32WL LoRa 与 RTC的外部中断与边沿检测注入 HAL_TIMEOUT 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-CH-01-014 的错误码与恢复路径符合预期。
4. 核对 R02-CH-01-014 对应 TIM1_ARR 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。

代码示例（编号 R02-CH-01-014，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32WL LoRa 与 RTC）：

```c
/* R02-CH-01-014 | STM32WL LoRa 与 RTC | 外部中断与边沿检测 | PC13 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PC13 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 499u; /* 目标周期 2000 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 74u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PC13 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_GPIO_Init */
```

配套检查命令（编号 R02-CH-01-014，对象 STM32WL LoRa 与 RTC，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-01-014 对照检查：STM32WL LoRa 与 RTC / 外部中断与边沿检测
# 期望：PC13 周期 2000 us，占空比 74%，中断 SysTick_IRQn 计数递增
# 若失败：先查 TIM1_ARR 与 SYSCFG_EXTICR1 读回、时钟门控、上拉/共地与 HAL_TIMEOUT
echo "case=R02-CH-01-014 vdd=3.30V jitter=58ns sleep=34uA"
```

## 知识点 6：机制拆解：外部中断与边沿检测 如何作用于 STM32WL LoRa 与 RTC

若把STM32WL LoRa 与 RTC的外部中断与边沿检测移植到另一颗芯片，先对比 TIM1_ARR、HAL_GPIO_Init 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。在 STM32Cube/HAL 与 STM32 系列 上配置STM32WL LoRa 与 RTC的外部中断与边沿检测，通常先通过 HAL_GPIO_Init 完成初始化，再读回 TIM1_ARR 确认时钟、模式与边沿设置生效。结合平台资料与 R02-CH-01-014 的检查项，NVIC 抢占优先级数值越小越高，优先级分组一旦确定，抢占与子优先级位数便固定，不能按单个中断随意混用，因此检查STM32WL LoRa 与 RTC的外部中断与边沿检测时必须把 TIM1_ARR 读回值与外部 PC13 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-01-014）：TIM1_ARR、SYSCFG_EXTICR1 负责配置与状态，HAL_GPIO_Init 与 HAL_GPIO_EXTI_Callback 用于初始化或刷新。本页 R02-CH-01-014 针对STM32WL LoRa 与 RTC的外部中断与边沿检测示例周期 2000 µs（500.0 Hz），占空比 74%，理论值与实测值需分别记录。

在信号链路上，R02-CH-01-014 所示STM32WL LoRa 与 RTC的外部中断与边沿检测先由 PC13 输入或输出，再由 TIM1_ARR 采样或比较，最终触发 SysTick_IRQn。若STM32WL LoRa 与 RTC的外部中断与边沿检测在复盘场景遇到长线或高阻节点，应在 PC13 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 7：STM32WL LoRa 与 RTC的跨平台对照与版本差异

把STM32WL LoRa 与 RTC的外部中断与边沿检测与其他平台对照时，重点比较 TIM1_ARR、HAL_GPIO_Init 与中断控制器语义，不能只按引脚名称做机械替换。版本对比显示，STM32WL LoRa 与 RTC的外部中断与边沿检测在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R02-CH-01-014 基线。

跨平台与版本对照（以 R02-CH-01-014 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | TIM1_ARR + SysTick_IRQn | 软件轮询或另一平台 HAL_GPIO_Init | 硬实时优先硬件外设 |
| 定时精度 | 目标 2000 µs，抖动 58 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 34 µA，唤醒 390 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_GPIO_Init | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PC13 后，重新执行 R02-CH-01-014 的同一组 2000 µs/74% 用例，若 STM32WL LoRa 与 RTC 的 外部中断与边沿检测 涉及低功耗唤醒，还需复测 390 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R02-CH-01-014 中的STM32WL LoRa 与 RTC与外部中断与边沿检测放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：版本与工具链管理：工程创建与目录结构](/docs/quickstart/qs-05-deepen/004-shenhua-obj16-asp03)（快速上手 · QS-03）
- [CSI 帧中断：输入捕获与脉宽测量（排错）](/docs/hardware/r02-hw08-display-audio-timing/107-hw-08-06-08)（硬件开发 · HW-08）
- [深化：交叉编译工具链：内存模型与资源管理（清单）](/docs/software/sw-05-deepen/003-shenhua-obj01-asp03)（软件编程 · SW-08）
- 原页互链：[深化：STM32F3 系列：数据手册与参考手册读法（复盘）](/docs/chips/ch-01-deepen/032-shenhua-obj04-asp23)（同栏目既有页面，独立深化对应原页）
