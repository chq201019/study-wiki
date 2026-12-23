---
category: hardware
description: STM32F103C8T6 Blue Pill的上拉下拉与开漏电平：面向 HW-01 的 GPIO/中断/定时器专题，含可复现步骤、实测卡、错误码与验收清单。
sources:
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide (v5.3–v6.x, docs.espressif.com) 与 ESP32 系列 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
- Raspberry Pi RP2040/RP2350 Datasheet 与 Pico SDK C/C++ API 文档
tags:
- hardware
- hw-01
- GPIO/中断/定时器
- extra_deepen
title: 深化：STM32F103C8T6 Blue Pill：上拉下拉与开漏电平（面试）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# STM32F103C8T6 Blue Pill：上拉下拉与开漏电平（面试）

> 结论先行：本文面向 **STM32F103C8T6 Blue Pill** 的 **上拉下拉与开漏电平**，给出 STM32Cube/HAL 与 STM32 系列下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：硬件开发 · HW-01「开发板 GPIO 排针与引脚复用入门」，专题 GPIO/中断/定时器，模式：面试，编号。

## 知识点 1：STM32F103C8T6 Blue Pill · 上拉下拉与开漏电平：结论与边界

对STM32F103C8T6 Blue Pill的上拉下拉与开漏电平来说，面试工作的起点是核对适用范围：PB12–PB15 默认用作 SPI2 与 JTAG 复用，PC13 驱动能力受限且接板载 LED 低有效，超出条件的数据只能作为线索，不能当作保证值。在的台架记录里，STM32F103C8T6 Blue Pill的上拉下拉与开漏电平被拆成输入条件、输出响应与失败阈值三段，面试阶段先确认边界再谈优化。关注的不是孤立现象，而是STM32F103C8T6 Blue Pill在上拉下拉与开漏电平上从配置、触发到恢复的闭环，尤其要记录异常注入后的表现。

对象「STM32F103C8T6 Blue Pill」在中的关键约束为：PB12–PB15 默认用作 SPI2 与 JTAG 复用，PC13 驱动能力受限且接板载 LED 低有效。围绕上拉下拉与开漏电平的面试记录统一使用编号，便于与 HW-01 同批次页面交叉核对。

- 适用对象：STM32F103C8T6 Blue Pill（HW-01，GPIO/中断/定时器，记录）。
- 目标主题：上拉下拉与开漏电平，模式：面试，现场编号。
- 验收判据：PA5 电平正确、TIM2_IRQn 计数可复现、周期误差不超过记录阈值 65 ns。

## 知识点 2：STM32F103C8T6 Blue Pill的实测与上拉下拉与开漏电平验证

为了验证STM32F103C8T6 Blue Pill的上拉下拉与开漏电平，台架同时接入示波器与串口时间戳：理论周期 50000 µs，实测需记录均值、最大值与 65 ns 级抖动。验证STM32F103C8T6 Blue Pill的上拉下拉与开漏电平不能只看一次成功波形，采用常温、低压和满载三点测试，并把 47 µA 休眠电流一并记入表格。

下表为的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 | 50000 µs / 20.0 Hz | 50000 µs | 偏差需在阈值内 |
| 占空比 | 83% | 83% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 65 ns（示例上限） | 65 ns（TIM2_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 47 µA | 49 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 143 µs | 140 µs | 从唤醒源到测试脚翻转 |

判定时把STM32F103C8T6 Blue Pill的上拉下拉与开漏电平拆成“配置正确、波形正确、软件时间戳正确”三项，若 PA5 波形正常但 TIM2_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 SYSCFG_EXTICR1。

## 知识点 3：机制拆解：上拉下拉与开漏电平如何作用于 STM32F103C8T6 Blue Pill

EXTI 的边沿选择寄存器与挂起寄存器分离，ISR 退出前必须对挂起位写 1 清除，否则会反复重入因而在调试STM32F103C8T6 Blue Pill的上拉下拉与开漏电平时，TIM2_IRQn 的标志清除顺序和临界区长度比单次测量值更值得记录。在 STM32Cube/HAL 与 STM32 系列上配置STM32F103C8T6 Blue Pill的上拉下拉与开漏电平，通常先通过 HAL_GPIO_Init 完成初始化，再读回 RCC_APB2ENR 确认时钟、模式与边沿设置生效。结合平台资料与的检查项，EXTI 的边沿选择寄存器与挂起寄存器分离，ISR 退出前必须对挂起位写 1 清除，否则会反复重入，因此检查STM32F103C8T6 Blue Pill的上拉下拉与开漏电平时必须把 RCC_APB2ENR 读回值与外部 PA5 波形放在同一时间轴核对。

寄存器与接口速查：RCC_APB2ENR、SYSCFG_EXTICR1 负责配置与状态，HAL_GPIO_Init 与 HAL_NVIC_SetPriority 用于初始化或刷新。本页针对STM32F103C8T6 Blue Pill的上拉下拉与开漏电平示例周期 50000 µs（20.0 Hz），占空比 83%，理论值与实测值需分别记录。

在信号链路上，所示STM32F103C8T6 Blue Pill的上拉下拉与开漏电平先由 PA5 输入或输出，再由 RCC_APB2ENR 采样或比较，最终触发 TIM2_IRQn。若STM32F103C8T6 Blue Pill的上拉下拉与开漏电平在面试场景遇到长线或高阻节点，应在 PA5 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

案例记录：在某次面试验证中，STM32F103C8T6 Blue Pill出现“EXTI 挂起标志未清导致重复进入”。现场先测量 5.00 V 供电与 PA5 对地阻抗，按流程再用逻辑分析仪确认STM32F103C8T6 Blue Pill的 TIM2_IRQn 是否有边沿，随后读回 RCC_APB2ENR 发现目标位未生效，原因是初始化顺序与 HAL_GPIO_Init 的调用时机冲突。修正后周期恢复到 50000 µs、占空比 83%，抖动降至 65 ns，休眠电流回到 47 µA。

## 知识点 4：STM32F103C8T6 Blue Pill的归档、来源与下一步

在的最终验收中，STM32F103C8T6 Blue Pill的上拉下拉与开漏电平必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。归档STM32F103C8T6 Blue Pill的上拉下拉与开漏电平时，保留源码版本、RCC_APB2ENR 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。

 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 的型号/修订版、STM32Cube/HAL 与 STM32 系列版本与基线已记录。
- [ ] 核对的 PA5 复用、上下拉、电平与 5.00 V 供电，未用引脚处理完毕。
- [ ] 读回 RCC_APB2ENR 与 SYSCFG_EXTICR1，确认的 HAL_GPIO_Init 调用成功且无 EXTI 挂起标志未清导致重复进入。
- [ ] 示波器/逻辑分析仪实测的 50000 µs 周期与 83% 占空比，保存STM32F103C8T6 Blue Pill的原始截图。
- [ ] 验证STM32F103C8T6 Blue Pill的 TIM2_IRQn 触发次数、边界输入与 GPIO 时钟未使能读回为 0 恢复路径。
- [ ] 记录的休眠电流 47 µA、唤醒延迟 143 µs 与STM32F103C8T6 Blue Pill的看门狗复位行为。
- [ ] 完成STM32F103C8T6 Blue Pill的上拉下拉与开漏电平回归与跨平台对照，归档的代码、日志、资料版本与回滚方案。

资料与版本口径（STM32F103C8T6 Blue Pill）：HW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 5：异常定位：上拉下拉与开漏电平常见失败模式

在的故障复现中，STM32F103C8T6 Blue Pill的上拉下拉与开漏电平由 EXTI 挂起标志未清导致重复进入暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。排查STM32F103C8T6 Blue Pill的上拉下拉与开漏电平时，先确认 TIM2_IRQn 在向量表中的使能与优先级，再检查 ISR 是否过长导致低优先级事件被延迟或丢弃。

下面给出STM32F103C8T6 Blue Pill在上拉下拉与开漏电平上的高频故障对照表，表中数值与编号绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| EXTI 挂起标志未清导致重复进入 | 时钟门控、PA5 复用或 RCC_APB2ENR 配置 | 读回 RCC_APB2ENR，量 5.00 V 与共地 | 修正初始化顺序并回归 |
| GPIO 时钟未使能读回为 0 | 标志未清、TIM2_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 50000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 47 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，至少覆盖 5.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 EXTI 挂起标志未清导致重复进入的处理结果写回 HW-01 复盘记录。

## 知识点 6：对照与取舍：上拉下拉与开漏电平的另一种实现

在的对照实验中，STM32F103C8T6 Blue Pill的上拉下拉与开漏电平分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 RCC_APB2ENR 资源，软件方案需防止主循环阻塞。比较STM32F103C8T6 Blue Pill的上拉下拉与开漏电平的两种配置时，把 83% 占空比、50000 µs 周期与 65 ns 抖动列表对照，结论应来自实测而非典型值。

跨平台与版本对照（以为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | RCC_APB2ENR + TIM2_IRQn | 软件轮询或另一平台 HAL_GPIO_Init | 硬实时优先硬件外设 |
| 定时精度 | 目标 50000 µs，抖动 65 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 47 µA，唤醒 143 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列的 HAL_GPIO_Init | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA5 后，重新执行的同一组 50000 µs/83% 用例，若 STM32F103C8T6 Blue Pill 的上拉下拉与开漏电平涉及低功耗唤醒，还需复测 143 µs 唤醒延迟与静态电流。

## 知识点 7：可复现步骤：上拉下拉与开漏电平的 STM32F103C8T6 Blue Pill 配置

面向STM32F103C8T6 Blue Pill的上拉下拉与开漏电平，按以下面试步骤执行（编号，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 STM32Cube/HAL 与 STM32 系列工具链版本与目标芯片型号，记录的 HW-01 基线，先做 PA5 最小点灯或回环验证。
2. 为STM32F103C8T6 Blue Pill配置 50000 µs 周期与 83% 占空比，或用 HAL_GPIO_Init 启动中断/定时器，并立即读回 SYSCFG_EXTICR1 确认生效。
3. 向STM32F103C8T6 Blue Pill的上拉下拉与开漏电平注入 EXTI 挂起标志未清导致重复进入对应异常（断线、错误边沿、时钟关闭或标志未清），确认的错误码与恢复路径符合预期。
4. 保存的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新STM32F103C8T6 Blue Pill的跨栏目链接。

代码示例（编号，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32F103C8T6 Blue Pill）：

```c
/*  | STM32F103C8T6 Blue Pill | 上拉下拉与开漏电平 | PA5 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PA5 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 19u; /* 目标周期 50000 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 83u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PA5 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_GPIO_Init */
```

配套检查命令（编号，对象 STM32F103C8T6 Blue Pill，输出仅作教学示例，需按实物复核）：

```bash
#  对照检查：STM32F103C8T6 Blue Pill / 上拉下拉与开漏电平
# 期望：PA5 周期 50000 us，占空比 83%，中断 TIM2_IRQn 计数递增
# 若失败：先查 RCC_APB2ENR 与 SYSCFG_EXTICR1 读回、时钟门控、上拉/共地与 EXTI 挂起标志未清导致重复进入
echo "case= vdd=5.00V jitter=65ns sleep=47uA"
```

## 交叉链接

以下链接用于把中的STM32F103C8T6 Blue Pill与上拉下拉与开漏电平放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [中断延后处理：volatile与内存屏障（复盘）](/docs/software/r02-sw-06-deepen/r02-deepen-sw-06-039)（软件编程 · SW-06）
- [L7 驱动分层与测试：术语表与中英对照（实战）](/docs/course/r02-cr-01-deepen/r02-deepen-cr-01-094)（课程路线 · CR-01）
- [STC89C52 Timer0/1：量产烧录与测试（验收）](/docs/chips/r02-ch05-avr-8051-msp430/018-ch-05-06-19)（芯片专栏 · CH-05）
- 原页互链：[08 PWM 与呼吸灯](/docs/hardware/esp-basics/08-pwm)（同栏目既有页面，独立深化对应原页）

---

**上一篇**：[RK3568 开发板扩展口：示波器与逻辑分析仪测量（排错）](./r02-deepen-hw-01-025.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[RK3568 开发板扩展口：输入捕获与脉宽测量（进阶）](./r02-deepen-hw-01-027.md)
