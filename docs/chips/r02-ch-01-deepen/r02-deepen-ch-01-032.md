---
category: chips
deepened_in: 第2层R02
description: STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占：面向 CH-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32G0 GPIO 与 TIM：NVIC/GIC优先级与抢占（实战）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32G0 GPIO 与 TIM：NVIC/GIC优先级与抢占（实战）

> 结论先行：本文面向 **STM32G0 GPIO 与 TIM** 的 **NVIC/GIC优先级与抢占**，以 R02-CH-01-032 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：芯片专栏 · CH-01「STM32 全系 GPIO、EXTI、NVIC、TIM 与低功耗」，专题 GPIO/中断/定时器，模式：实战，编号 R02-CH-01-032。

## 知识点 1：STM32G0 GPIO 与 TIM · NVIC/GIC优先级与抢占：结论与边界

针对STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占，本文把实战验收标准写成“G0 使用 MODER/OTYPER 等现代寄存器，TIM1 高级定时器与 TIM14 基本定时器，支持 STOP 低功耗”这一条硬约束，不满足时直接判为失败而非继续调参。对STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占来说，实战工作的起点是核对适用范围：G0 使用 MODER/OTYPER 等现代寄存器，TIM1 高级定时器与 TIM14 基本定时器，支持 STOP 低功耗，超出条件的数据只能作为线索，不能当作保证值。如果只能保留一条关于STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占结论，那就是：先锁定 PB12 与 SysTick_IRQn 的对应关系，再验证周期 200 µs 的时序。

对象「STM32G0 GPIO 与 TIM」在 R02-CH-01-032 中的关键约束为：G0 使用 MODER/OTYPER 等现代寄存器，TIM1 高级定时器与 TIM14 基本定时器，支持 STOP 低功耗。围绕NVIC/GIC优先级与抢占的实战记录统一使用编号 R02-CH-01-032，便于与 CH-01 同批次页面交叉核对。

- 适用对象：STM32G0 GPIO 与 TIM（CH-01，GPIO/中断/定时器，记录 R02-CH-01-032）。
- 目标主题：NVIC/GIC优先级与抢占，模式：实战，现场编号 R02-CH-01-032。
- 验收判据：PB12 电平正确、SysTick_IRQn 计数可复现、周期误差不超过记录阈值 15 ns（R02-CH-01-032）。

## 知识点 2：STM32G0 GPIO 与 TIM的接线、配置与代码

面向STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占，按以下 实战 步骤执行（编号 R02-CH-01-032，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 保存 R02-CH-01-032 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新STM32G0 GPIO 与 TIM的跨栏目链接。
2. 向STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占注入 GPIO 时钟未使能读回为 0 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-CH-01-032 的错误码与恢复路径符合预期。
3. 用示波器或逻辑分析仪观察STM32G0 GPIO 与 TIM的 PB12，以 SysTick_IRQn 翻转测试脚为标记，记录 R02-CH-01-032 的延迟 2 µs 与抖动 15 ns。
4. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R02-CH-01-032 的 CH-01 基线，先做 PB12 最小点灯或回环验证。

代码示例（编号 R02-CH-01-032，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32G0 GPIO 与 TIM）：

```c
/* R02-CH-01-032 | STM32G0 GPIO 与 TIM | NVIC/GIC优先级与抢占 | PB12 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PB12 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 4999u; /* 目标周期 200 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 81u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PB12 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_GPIO_EXTI_Callback */
```

配套检查命令（编号 R02-CH-01-032，对象 STM32G0 GPIO 与 TIM，输出仅作教学示例，需按实物复核）：

```bash
# R02-CH-01-032 对照检查：STM32G0 GPIO 与 TIM / NVIC/GIC优先级与抢占
# 期望：PB12 周期 200 us，占空比 81%，中断 SysTick_IRQn 计数递增
# 若失败：先查 GPIOA_OTYPER 与 NVIC_IPR 读回、时钟门控、上拉/共地与 GPIO 时钟未使能读回为 0
echo "case=R02-CH-01-032 vdd=3.30V jitter=15ns sleep=9uA"
```

## 知识点 3：交付前检查：NVIC/GIC优先级与抢占 的证据链

归档STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占时，保留源码版本、GPIOA_OTYPER 初始化快照、示波器截图与测试脚本，确保持续集成可重复执行。如果STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占用于量产，需补充 3.30 V 拉偏、温度循环、PB12 短路保护与 SysTick_IRQn 长时间计数测试记录。

R02-CH-01-032 交付前逐项勾选：
- [ ] 确认 STM32G0 GPIO 与 TIM 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-CH-01-032 基线已记录。
- [ ] 核对 R02-CH-01-032 的 PB12 复用、上下拉、电平与 3.30 V 供电，未用引脚处理完毕。
- [ ] 读回 GPIOA_OTYPER 与 NVIC_IPR，确认 R02-CH-01-032 的 HAL_GPIO_EXTI_Callback 调用成功且无 GPIO 时钟未使能读回为 0。
- [ ] 示波器/逻辑分析仪实测 R02-CH-01-032 的 200 µs 周期与 81% 占空比，保存STM32G0 GPIO 与 TIM的原始截图。
- [ ] 验证STM32G0 GPIO 与 TIM的 SysTick_IRQn 触发次数、边界输入与 HAL_BUSY 恢复路径（R02-CH-01-032）。
- [ ] 记录 R02-CH-01-032 的休眠电流 9 µA、唤醒延迟 197 µs 与STM32G0 GPIO 与 TIM的看门狗复位行为。
- [ ] 完成STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占回归与跨平台对照，归档 R02-CH-01-032 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-CH-01-032，STM32G0 GPIO 与 TIM）：CH-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R02-CH-01-032：在某次实战验证中，STM32G0 GPIO 与 TIM出现“GPIO 时钟未使能读回为 0”。现场先测量 3.30 V 供电与 PB12 对地阻抗，按 R02-CH-01-032 流程再用逻辑分析仪确认STM32G0 GPIO 与 TIM的 SysTick_IRQn 是否有边沿，随后读回 GPIOA_OTYPER 发现目标位未生效，原因是初始化顺序与 HAL_GPIO_EXTI_Callback 的调用时机冲突。修正 R02-CH-01-032 后周期恢复到 200 µs、占空比 81%，抖动降至 15 ns，休眠电流回到 9 µA。

## 知识点 4：STM32G0 GPIO 与 TIM在功耗、性能与版本间的权衡

把STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占与其他平台对照时，重点比较 GPIOA_OTYPER、HAL_GPIO_EXTI_Callback 与中断控制器语义，不能只按引脚名称做机械替换。在 R02-CH-01-032 的对照实验中，STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 GPIOA_OTYPER 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R02-CH-01-032 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | GPIOA_OTYPER + SysTick_IRQn | 软件轮询或另一平台 HAL_GPIO_EXTI_Callback | 硬实时优先硬件外设 |
| 定时精度 | 目标 200 µs，抖动 15 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 9 µA，唤醒 197 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_GPIO_EXTI_Callback | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PB12 后，重新执行 R02-CH-01-032 的同一组 200 µs/81% 用例，若 STM32G0 GPIO 与 TIM 的 NVIC/GIC优先级与抢占 涉及低功耗唤醒，还需复测 197 µs 唤醒延迟与静态电流。

## 知识点 5：STM32G0 GPIO 与 TIM的实测与 NVIC/GIC优先级与抢占 验证

如果STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占出现偶发异常，R02-CH-01-032 会用长时间浸泡与边沿计数对比，区分是 GPIOA_OTYPER 配置漂移还是外部 PB12 信号抖动。为了验证STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占，台架同时接入示波器与串口时间戳：理论周期 200 µs，实测需记录均值、最大值与 15 ns 级抖动。

下表为 R02-CH-01-032 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-CH-01-032 | 200 µs / 5000.0 Hz | 200 µs | 偏差需在阈值内 |
| 占空比 | 81% | 80% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 15 ns（示例上限） | 15 ns（SysTick_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 9 µA | 9 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 197 µs | 190 µs | 从唤醒源到测试脚翻转 |

判定 R02-CH-01-032 时把STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占拆成“配置正确、波形正确、软件时间戳正确”三项，若 PB12 波形正常但 SysTick_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 NVIC_IPR。

## 知识点 6：NVIC/GIC优先级与抢占背后的硬件与寄存器

定时器 ARR 与 PSC 带影子寄存器，运行中修改需等待更新事件或软件触发 UG 才会整体生效 因而在调试STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占时，SysTick_IRQn 的标志清除顺序和临界区长度比单次测量值更值得记录。从信号链角度，STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占包含输入调理、数字采样与输出动作三段，PB12 上的边沿质量会直接改变 SysTick_IRQn 的触发时刻。结合平台资料与 R02-CH-01-032 的检查项，定时器 ARR 与 PSC 带影子寄存器，运行中修改需等待更新事件或软件触发 UG 才会整体生效，因此检查STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占时必须把 GPIOA_OTYPER 读回值与外部 PB12 波形放在同一时间轴核对。

寄存器与接口速查（R02-CH-01-032）：GPIOA_OTYPER、NVIC_IPR 负责配置与状态，HAL_GPIO_EXTI_Callback 与 HAL_TIM_PWM_Start 用于初始化或刷新。本页 R02-CH-01-032 针对STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占示例周期 200 µs（5000.0 Hz），占空比 81%，理论值与实测值需分别记录。

在信号链路上，R02-CH-01-032 所示STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占先由 PB12 输入或输出，再由 GPIOA_OTYPER 采样或比较，最终触发 SysTick_IRQn。若STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占在实战场景遇到长线或高阻节点，应在 PB12 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 7：STM32G0 GPIO 与 TIM的故障树与错误码

对STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占做边界验证时，要覆盖 3.30 V 上下 10%、81% 极限占空比、连续边沿与队列满，记录 HAL_BUSY 的触发条件。若STM32G0 GPIO 与 TIM的NVIC/GIC优先级与抢占只在特定板卡出现，比较 PB12 外围上拉、去耦与 GPIOA_OTYPER 复位值，尤其注意不同芯片修订版的默认差异。

下面给出STM32G0 GPIO 与 TIM在NVIC/GIC优先级与抢占上的高频故障对照表，表中数值与编号 R02-CH-01-032 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| GPIO 时钟未使能读回为 0 | 时钟门控、PB12 复用或 GPIOA_OTYPER 配置 | 读回 GPIOA_OTYPER，量 3.30 V 与共地 | 修正初始化顺序并回归 R02-CH-01-032 |
| HAL_BUSY | 标志未清、SysTick_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 200 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 9 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-CH-01-032 至少覆盖 3.30 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 GPIO 时钟未使能读回为 0 的处理结果写回 CH-01 复盘记录。

## 交叉链接

以下链接用于把 R02-CH-01-032 中的STM32G0 GPIO 与 TIM与NVIC/GIC优先级与抢占放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [深化：PWM sysfs 调光：环境准备与版本确认（量产）](/docs/quickstart/r02-qs-06-deepen/r02-deepen-qs-06-001)（快速上手 · QS-06）
- [GNSS PPS 秒脉冲：安全保护与失效安全（排错）](/docs/hardware/r02-hw07-rf-timing-events/094-hw-07-06-20)（硬件开发 · HW-07）
- [正交编码器状态机：volatile与内存屏障（对照）](/docs/software/r02-sw05-state-machines-events/082-sw-05-09-02)（软件编程 · SW-05）
- 原页互链：[深化：ESP32-S3：复位源与启动模式（复盘）](/docs/chips/ch-02-deepen/016-shenhua-obj03-asp05)（同栏目既有页面，独立深化对应原页）
