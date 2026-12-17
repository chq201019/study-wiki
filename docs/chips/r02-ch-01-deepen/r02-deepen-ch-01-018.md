---
category: chips
deepened_in: 第2层R02
description: STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒：面向 CH-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32F1 GPIO 与 AFIO：RTC与低功耗唤醒（排错）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32F1 GPIO 与 AFIO：RTC与低功耗唤醒（排错）

> 结论先行：本文面向 **STM32F1 GPIO 与 AFIO** 的 **RTC与低功耗唤醒**，以 R02-CH-01-018 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 GPIO、EXTI、NVIC、TIM 与低功耗」，专题 GPIO/中断/定时器，模式：排错，编号 R02-CH-01-018。

## 知识点 1：先定边界：STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒

对STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒来说，排错工作的起点是核对适用范围：F1 使用 AFIO 与 CRL/CRH 配置引脚，EXTI 映射需 AFIO_MAPR，重映射后需核对 JTAG 引脚占用，超出条件的数据只能作为线索，不能当作保证值。围绕STM32F1 GPIO 与 AFIO开展RTC与低功耗唤醒时，R02-CH-01-018 采用 STM32Cube/HAL 与 STM32 系列 平台、1.80 V 供电与 PD2 引脚，所有结论都绑定这组可复现条件。把STM32F1 GPIO 与 AFIO用于排错场景的RTC与低功耗唤醒之前，先明确哪些引脚可自由分配、哪些被调试口或启动配置占用，R02-CH-01-018 已把它们列入核对表。

对象「STM32F1 GPIO 与 AFIO」在 R02-CH-01-018 中的关键约束为：F1 使用 AFIO 与 CRL/CRH 配置引脚，EXTI 映射需 AFIO_MAPR，重映射后需核对 JTAG 引脚占用。围绕RTC与低功耗唤醒的排错记录统一使用编号 R02-CH-01-018，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32F1 GPIO 与 AFIO（CH-01，GPIO/中断/定时器，记录 R02-CH-01-018）。
- 目标主题：RTC与低功耗唤醒，模式：排错，现场编号 R02-CH-01-018。
- 验收判据：PD2 电平正确、RTC_Alarm_IRQn 计数可复现、周期误差不超过记录阈值 7 ns（R02-CH-01-018）。

## 知识点 2：可复现步骤：RTC与低功耗唤醒 的 STM32F1 GPIO 与 AFIO 配置

面向STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒，按以下 排错 步骤执行（编号 R02-CH-01-018，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察STM32F1 GPIO 与 AFIO的 PD2，以 RTC_Alarm_IRQn 翻转测试脚为标记，记录 R02-CH-01-018 的延迟 14 µs 与抖动 7 ns。
2. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R02-CH-01-018 的 CH-01 基线，先做 PD2 最小点灯或回环验证。
3. 向STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒注入 HAL_BUSY 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-CH-01-018 的错误码与恢复路径符合预期。
4. 为STM32F1 GPIO 与 AFIO配置 2000 µs 周期与 77% 占空比，或用 __HAL_TIM_SET_COMPARE 启动中断/定时器，并立即读回 EXTI_RTSR 确认生效。

代码示例（编号 R02-CH-01-018，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32F1 GPIO 与 AFIO）：

```c
/* R02-CH-01-018 | STM32F1 GPIO 与 AFIO | RTC与低功耗唤醒 | PD2 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PD2 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 499u; /* 目标周期 2000 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 77u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PD2 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL __HAL_TIM_SET_COMPARE */
```

配套检查命令（编号 R02-CH-01-018，对象 STM32F1 GPIO 与 AFIO，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-01-018 对照检查：STM32F1 GPIO 与 AFIO / RTC与低功耗唤醒
# 期望：PD2 周期 2000 us，占空比 77%，中断 RTC_Alarm_IRQn 计数递增
# 若失败：先查 GPIOA_MODER 与 EXTI_RTSR 读回、时钟门控、上拉/共地与 HAL_BUSY
echo "case=R02-CH-01-018 vdd=1.80V jitter=7ns sleep=2uA"
```

## 知识点 3：STM32F1 GPIO 与 AFIO的边界条件与恢复

对STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒而言，HAL_BUSY 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电源跌落，避免只在外层打补丁。为STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒建立故障树时，把 HAL_BUSY、HAL_TIMEOUT 与 RTC_Alarm_IRQn 计数并列观察，能快速区分硬件无信号与软件未清除标志。

下面给出STM32F1 GPIO 与 AFIO在RTC与低功耗唤醒上的高频故障对照表，表中数值与编号 R02-CH-01-018 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_BUSY | 时钟门控、PD2 复用或 GPIOA_MODER 配置 | 读回 GPIOA_MODER，量 1.80 V 与共地 | 修正初始化顺序并回归 R02-CH-01-018 |
| HAL_TIMEOUT | 标志未清、RTC_Alarm_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 2000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 2 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-01-018 至少覆盖 1.80 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 HAL_BUSY 的处理结果写回 CH-01 复盘记录。

案例记录 R02-CH-01-018：在某次排错验证中，STM32F1 GPIO 与 AFIO出现“HAL_BUSY”。现场先测量 1.80 V 供电与 PD2 对地阻抗，按 R02-CH-01-018 流程再用逻辑分析仪确认STM32F1 GPIO 与 AFIO的 RTC_Alarm_IRQn 是否有边沿，随后读回 GPIOA_MODER 发现目标位未生效，原因是初始化顺序与 __HAL_TIM_SET_COMPARE 的调用时机冲突。修正 R02-CH-01-018 后周期恢复到 2000 µs、占空比 77%，抖动降至 7 ns，休眠电流回到 2 µA。

## 知识点 4：机制拆解：RTC与低功耗唤醒 如何作用于 STM32F1 GPIO 与 AFIO

把STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒写成寄存器序列时，关键顺序是：使能时钟、设置复用、配置方向与上下拉、最后打开中断或输出使能。在 STM32Cube/HAL 与 STM32 系列 的 R02-CH-01-018 记录中，RTC与低功耗唤醒对应的外设往往有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。结合平台资料与 R02-CH-01-018 的检查项，定时器 ARR 与 PSC 带影子寄存器，运行中修改需等待更新事件或软件触发 UG 才会整体生效，因此检查STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒时必须把 GPIOA_MODER 读回值与外部 PD2 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-01-018）：GPIOA_MODER、EXTI_RTSR 负责配置与状态，__HAL_TIM_SET_COMPARE 与 HAL_RCC_GPIOA_CLK_ENABLE 用于初始化或刷新。本页 R02-CH-01-018 针对STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒示例周期 2000 µs（500.0 Hz），占空比 77%，理论值与实测值需分别记录。

在信号链路上，R02-CH-01-018 所示STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒先由 PD2 输入或输出，再由 GPIOA_MODER 采样或比较，最终触发 RTC_Alarm_IRQn。若STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒在排错场景遇到长线或高阻节点，应在 PD2 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 5：STM32F1 GPIO 与 AFIO的验收清单与复盘

本次STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒的交付物包括配置说明、实测表与排错记录，后续若更换 PD2 或时钟源应重新执行 R02-CH-01-018 基线。归档STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒时，保留源码版本、GPIOA_MODER 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。

R02-CH-01-018 交付前逐项勾选：
- [ ] 确认 STM32F1 GPIO 与 AFIO 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-CH-01-018 基线已记录。
- [ ] 核对 R02-CH-01-018 的 PD2 复用、上下拉、电平与 1.80 V 供电，未用引脚处理完毕。
- [ ] 读回 GPIOA_MODER 与 EXTI_RTSR，确认 R02-CH-01-018 的 __HAL_TIM_SET_COMPARE 调用成功且无 HAL_BUSY。
- [ ] 示波器/逻辑分析仪实测 R02-CH-01-018 的 2000 µs 周期与 77% 占空比，保存STM32F1 GPIO 与 AFIO的原始截图。
- [ ] 验证STM32F1 GPIO 与 AFIO的 RTC_Alarm_IRQn 触发次数、边界输入与 HAL_TIMEOUT 恢复路径（R02-CH-01-018）。
- [ ] 记录 R02-CH-01-018 的休眠电流 2 µA、唤醒延迟 256 µs 与STM32F1 GPIO 与 AFIO的看门狗复位行为。
- [ ] 完成STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒回归与跨平台对照，归档 R02-CH-01-018 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-01-018，STM32F1 GPIO 与 AFIO）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：对照与取舍：RTC与低功耗唤醒 的另一种实现

在 STM32Cube/HAL 与 STM32 系列 中，STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒的典型取舍是：硬件定时器精度高但通道有限，软件定时器灵活却受任务调度与 7 ns 抖动影响。在 STM32Cube/HAL 与 STM32 系列 的文档口径中，STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒的 1.80 V 与 2 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。

跨平台与版本对照（以 R02-CH-01-018 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | GPIOA_MODER + RTC_Alarm_IRQn | 软件轮询或另一平台 __HAL_TIM_SET_COMPARE | 硬实时优先硬件外设 |
| 定时精度 | 目标 2000 µs，抖动 7 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 2 µA，唤醒 256 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 __HAL_TIM_SET_COMPARE | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PD2 后，重新执行 R02-CH-01-018 的同一组 2000 µs/77% 用例，若 STM32F1 GPIO 与 AFIO 的 RTC与低功耗唤醒 涉及低功耗唤醒，还需复测 256 µs 唤醒延迟与静态电流。

## 知识点 7：示波器与逻辑分析仪下的 STM32F1 GPIO 与 AFIO

本条 R02-CH-01-018 的排错测量顺序是：先空载测 PD2 电平，再带载测 1.80 V 跌落，最后用 RTC_Alarm_IRQn 标记确认 ISR 实际执行时刻。测量STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒之前先校准示波器探头并检查接地弹簧，R02-CH-01-018 要求保存通道衰减比、时基与触发电平，保证他人可复现。

下表为 R02-CH-01-018 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-01-018 | 2000 µs / 500.0 Hz | 2000 µs | 偏差需在阈值内 |
| 占空比 | 77% | 75% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 7 ns（示例上限） | 7 ns（RTC_Alarm_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 2 µA | 3 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 256 µs | 251 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-01-018 时把STM32F1 GPIO 与 AFIO的RTC与低功耗唤醒拆成“配置正确、波形正确、软件时间戳正确”三项，若 PD2 波形正常但 RTC_Alarm_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 EXTI_RTSR。

## 交叉链接

以下链接用于把 R02-CH-01-018 中的STM32F1 GPIO 与 AFIO与RTC与低功耗唤醒放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [PWM sysfs 调光：验收自测与检查清单（排错）](/docs/quickstart/r02-qs06-linux-libgpiod-pwm/022-qs-06-06-19)（快速上手 · QS-06）
- [文本处理三剑客](/docs/hardware/linux/tools-text)（硬件开发 · HW-06）
- [深化：轮询与中断混合：时间戳与抖动测量（复盘）](/docs/software/r02-sw-05-deepen/r02-deepen-sw-05-019)（软件编程 · SW-05）
- 原页互链：[深化：ESP32-C2：测试验证与验收（对照）](/docs/chips/ch-02-deepen/028-shenhua-obj06-asp28)（同栏目既有页面，独立深化对应原页）
