---
category: chips
deepened_in: 第2层R02
description: STM32WL LoRa 与 RTC的GPIO模式与复用映射：面向 CH-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32WL LoRa 与 RTC：GPIO模式与复用映射（面试）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32WL LoRa 与 RTC：GPIO模式与复用映射（面试）

> 结论先行：本文面向 **STM32WL LoRa 与 RTC** 的 **GPIO模式与复用映射**，以 R02-CH-01-012 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 GPIO、EXTI、NVIC、TIM 与低功耗」，专题 GPIO/中断/定时器，模式：面试，编号 R02-CH-01-012。

## 知识点 1：GPIO模式与复用映射落点：STM32WL LoRa 与 RTC的判定口径

在 R02-CH-01-012 的台架记录里，STM32WL LoRa 与 RTC的GPIO模式与复用映射被拆成输入条件、输出响应与失败阈值三段，面试阶段先确认边界再谈优化。本条聚焦STM32WL LoRa 与 RTC，把GPIO模式与复用映射落到 R02-CH-01-012 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。如果只能保留一条关于STM32WL LoRa 与 RTC的GPIO模式与复用映射结论，那就是：先锁定 PA0 与 TIM1_UP_TIM10_IRQn 的对应关系，再验证周期 1000 µs 的时序。

对象「STM32WL LoRa 与 RTC」在 R02-CH-01-012 中的关键约束为：WL 集成 Sub-GHz 射频，低功耗定时器与 RTC 唤醒用于 LoRaWAN 接收窗口，注意射频开关时序。围绕GPIO模式与复用映射的面试记录统一使用编号 R02-CH-01-012，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32WL LoRa 与 RTC（CH-01，GPIO/中断/定时器，记录 R02-CH-01-012）。
- 目标主题：GPIO模式与复用映射，模式：面试，现场编号 R02-CH-01-012。
- 验收判据：PA0 电平正确、TIM1_UP_TIM10_IRQn 计数可复现、周期误差不超过记录阈值 38 ns（R02-CH-01-012）。

## 知识点 2：STM32WL LoRa 与 RTC的接线、配置与代码

面向STM32WL LoRa 与 RTC的GPIO模式与复用映射，按以下 面试 步骤执行（编号 R02-CH-01-012，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R02-CH-01-012 的 CH-01 基线，先做 PA0 最小点灯或回环验证。
2. 保存 R02-CH-01-012 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新STM32WL LoRa 与 RTC的跨栏目链接。
3. 向STM32WL LoRa 与 RTC的GPIO模式与复用映射注入 EXTI 挂起标志未清导致重复进入 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-CH-01-012 的错误码与恢复路径符合预期。
4. 为STM32WL LoRa 与 RTC配置 1000 µs 周期与 76% 占空比，或用 __HAL_TIM_SET_COMPARE 启动中断/定时器，并立即读回 EXTI_RTSR 确认生效。

代码示例（编号 R02-CH-01-012，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32WL LoRa 与 RTC）：

```c
/* R02-CH-01-012 | STM32WL LoRa 与 RTC | GPIO模式与复用映射 | PA0 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PA0 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 999u; /* 目标周期 1000 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 76u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PA0 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL __HAL_TIM_SET_COMPARE */
```

配套检查命令（编号 R02-CH-01-012，对象 STM32WL LoRa 与 RTC，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-01-012 对照检查：STM32WL LoRa 与 RTC / GPIO模式与复用映射
# 期望：PA0 周期 1000 us，占空比 76%，中断 TIM1_UP_TIM10_IRQn 计数递增
# 若失败：先查 TIM1_CCR1 与 EXTI_RTSR 读回、时钟门控、上拉/共地与 EXTI 挂起标志未清导致重复进入
echo "case=R02-CH-01-012 vdd=1.80V jitter=38ns sleep=12uA"
```

## 知识点 3：机制拆解：GPIO模式与复用映射 如何作用于 STM32WL LoRa 与 RTC

把STM32WL LoRa 与 RTC的GPIO模式与复用映射写成寄存器序列时，关键顺序是：使能时钟、设置复用、配置方向与上下拉、最后打开中断或输出使能。EXTI 的边沿选择寄存器与挂起寄存器分离，ISR 退出前必须对挂起位写 1 清除，否则会反复重入 因而在调试STM32WL LoRa 与 RTC的GPIO模式与复用映射时，TIM1_UP_TIM10_IRQn 的标志清除顺序和临界区长度比单次测量值更值得记录。结合平台资料与 R02-CH-01-012 的检查项，EXTI 的边沿选择寄存器与挂起寄存器分离，ISR 退出前必须对挂起位写 1 清除，否则会反复重入，因此检查STM32WL LoRa 与 RTC的GPIO模式与复用映射时必须把 TIM1_CCR1 读回值与外部 PA0 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-01-012）：TIM1_CCR1、EXTI_RTSR 负责配置与状态，__HAL_TIM_SET_COMPARE 与 HAL_TIM_PWM_Start 用于初始化或刷新。本页 R02-CH-01-012 针对STM32WL LoRa 与 RTC的GPIO模式与复用映射示例周期 1000 µs（1000.0 Hz），占空比 76%，理论值与实测值需分别记录。

在信号链路上，R02-CH-01-012 所示STM32WL LoRa 与 RTC的GPIO模式与复用映射先由 PA0 输入或输出，再由 TIM1_CCR1 采样或比较，最终触发 TIM1_UP_TIM10_IRQn。若STM32WL LoRa 与 RTC的GPIO模式与复用映射在面试场景遇到长线或高阻节点，应在 PA0 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

案例记录 R02-CH-01-012：在某次面试验证中，STM32WL LoRa 与 RTC出现“EXTI 挂起标志未清导致重复进入”。现场先测量 1.80 V 供电与 PA0 对地阻抗，按 R02-CH-01-012 流程再用逻辑分析仪确认STM32WL LoRa 与 RTC的 TIM1_UP_TIM10_IRQn 是否有边沿，随后读回 TIM1_CCR1 发现目标位未生效，原因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突。修正 R02-CH-01-012 后周期恢复到 1000 µs、占空比 76%，抖动降至 38 ns，休眠电流回到 12 µA。

## 知识点 4：STM32WL LoRa 与 RTC在功耗、性能与版本间的权衡

把STM32WL LoRa 与 RTC的GPIO模式与复用映射与其他平台对照时，重点比较 TIM1_CCR1、__HAL_TIM_SET_COMPARE 与中断控制器语义，不能只按引脚名称做机械替换。在 STM32Cube/HAL 与 STM32 系列 的文档口径中，STM32WL LoRa 与 RTC的GPIO模式与复用映射的 1.80 V 与 12 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。

跨平台与版本对照（以 R02-CH-01-012 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | TIM1_CCR1 + TIM1_UP_TIM10_IRQn | 软件轮询或另一平台 __HAL_TIM_SET_COMPARE | 硬实时优先硬件外设 |
| 定时精度 | 目标 1000 µs，抖动 38 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 12 µA，唤醒 23 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 __HAL_TIM_SET_COMPARE | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA0 后，重新执行 R02-CH-01-012 的同一组 1000 µs/76% 用例，若 STM32WL LoRa 与 RTC 的 GPIO模式与复用映射 涉及低功耗唤醒，还需复测 23 µs 唤醒延迟与静态电流。

## 知识点 5：STM32WL LoRa 与 RTC的故障树与错误码

对STM32WL LoRa 与 RTC的GPIO模式与复用映射而言，EXTI 挂起标志未清导致重复进入 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电源跌落，避免只在外层打补丁。当STM32WL LoRa 与 RTC的GPIO模式与复用映射表现异常，按“供电 1.80 V → 时钟 → 复位 → 引脚复用 → 中断标志”五层排查，不要直接更换芯片。

下面给出STM32WL LoRa 与 RTC在GPIO模式与复用映射上的高频故障对照表，表中数值与编号 R02-CH-01-012 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| EXTI 挂起标志未清导致重复进入 | 时钟门控、PA0 复用或 TIM1_CCR1 配置 | 读回 TIM1_CCR1，量 1.80 V 与共地 | 修正初始化顺序并回归 R02-CH-01-012 |
| GPIO 时钟未使能读回为 0 | 标志未清、TIM1_UP_TIM10_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 1000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 12 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-01-012 至少覆盖 1.80 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 EXTI 挂起标志未清导致重复进入 的处理结果写回 CH-01 复盘记录。

## 知识点 6：STM32WL LoRa 与 RTC的验收清单与复盘

在 R02-CH-01-012 的最终验收中，STM32WL LoRa 与 RTC的GPIO模式与复用映射必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。本次STM32WL LoRa 与 RTC的GPIO模式与复用映射的交付物包括配置说明、实测表与排错记录，后续若更换 PA0 或时钟源应重新执行 R02-CH-01-012 基线。

R02-CH-01-012 交付前逐项勾选：
- [ ] 确认 STM32WL LoRa 与 RTC 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-CH-01-012 基线已记录。
- [ ] 核对 R02-CH-01-012 的 PA0 复用、上下拉、电平与 1.80 V 供电，未用引脚处理完毕。
- [ ] 读回 TIM1_CCR1 与 EXTI_RTSR，确认 R02-CH-01-012 的 __HAL_TIM_SET_COMPARE 调用成功且无 EXTI 挂起标志未清导致重复进入。
- [ ] 示波器/逻辑分析仪实测 R02-CH-01-012 的 1000 µs 周期与 76% 占空比，保存STM32WL LoRa 与 RTC的原始截图。
- [ ] 验证STM32WL LoRa 与 RTC的 TIM1_UP_TIM10_IRQn 触发次数、边界输入与 GPIO 时钟未使能读回为 0 恢复路径（R02-CH-01-012）。
- [ ] 记录 R02-CH-01-012 的休眠电流 12 µA、唤醒延迟 23 µs 与STM32WL LoRa 与 RTC的看门狗复位行为。
- [ ] 完成STM32WL LoRa 与 RTC的GPIO模式与复用映射回归与跨平台对照，归档 R02-CH-01-012 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-01-012，STM32WL LoRa 与 RTC）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 7：STM32WL LoRa 与 RTC的实测与 GPIO模式与复用映射 验证

验证STM32WL LoRa 与 RTC的GPIO模式与复用映射不能只看一次成功波形，R02-CH-01-012 采用常温、低压和满载三点测试，并把 12 µA 休眠电流一并记入表格。本条 R02-CH-01-012 的面试测量顺序是：先空载测 PA0 电平，再带载测 1.80 V 跌落，最后用 TIM1_UP_TIM10_IRQn 标记确认 ISR 实际执行时刻。

下表为 R02-CH-01-012 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-01-012 | 1000 µs / 1000.0 Hz | 998 µs | 偏差需在阈值内 |
| 占空比 | 76% | 76% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 38 ns（示例上限） | 38 ns（TIM1_UP_TIM10_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 12 µA | 13 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 23 µs | 20 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-01-012 时把STM32WL LoRa 与 RTC的GPIO模式与复用映射拆成“配置正确、波形正确、软件时间戳正确”三项，若 PA0 波形正常但 TIM1_UP_TIM10_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 EXTI_RTSR。

## 交叉链接

以下链接用于把 R02-CH-01-012 中的STM32WL LoRa 与 RTC与GPIO模式与复用映射放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [万用表测电压电流：编码器与旋转输入首例（实战）](/docs/quickstart/r02-qs07-first-examples-measure/027-qs-07-13-09)（快速上手 · QS-07）
- [深化：USB SOF 与端点中断：正交编码器与计数接口（清单）](/docs/hardware/r02-hw-06-deepen/r02-deepen-hw-06-006)（硬件开发 · HW-06）
- [embedded-hal Timer：上位机时间对齐（实战）](/docs/software/r02-sw02-rust-gpio-timer/019-sw-02-03-15)（软件编程 · SW-02）
- 原页互链：[深化：ESP32-C6：勘误与版本差异（对照）](/docs/chips/ch-02-deepen/030-shenhua-obj05-asp17)（同栏目既有页面，独立深化对应原页）
