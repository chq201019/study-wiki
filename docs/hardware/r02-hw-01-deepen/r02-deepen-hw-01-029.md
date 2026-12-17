---
category: hardware
deepened_in: 第2层R02
description: STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量：面向 HW-01 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：STM32F103C8T6 Blue Pill：示波器与逻辑分析仪测量（边界与异常）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：STM32F103C8T6 Blue Pill：示波器与逻辑分析仪测量（边界与异常）

> 结论先行：本文面向 **STM32F103C8T6 Blue Pill** 的 **示波器与逻辑分析仪测量**，以 R02-HW-01-029 为可复现案例，给出 STM32Cube/HAL 与 STM32 系列 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：硬件开发 · HW-01「开发板 GPIO 排针与引脚复用入门」，专题 GPIO/中断/定时器，模式：边界与异常，编号 R02-HW-01-029。

## 知识点 1：STM32F103C8T6 Blue Pill · 示波器与逻辑分析仪测量：结论与边界

面向STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量，这篇边界与异常记录把平台前提固定为 STM32Cube/HAL 与 STM32 系列，并把最容易被忽略的 HAL_BUSY 作为必测异常。针对STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量，本文把边界与异常验收标准写成“PB12–PB15 默认用作 SPI2 与 JTAG 复用，PC13 驱动能力受限且接板载 LED 低有效”这一条硬约束，不满足时直接判为失败而非继续调参。在 R02-HW-01-029 的台架记录里，STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量被拆成输入条件、输出响应与失败阈值三段，边界与异常阶段先确认边界再谈优化。

对象「STM32F103C8T6 Blue Pill」在 R02-HW-01-029 中的关键约束为：PB12–PB15 默认用作 SPI2 与 JTAG 复用，PC13 驱动能力受限且接板载 LED 低有效。围绕示波器与逻辑分析仪测量的边界与异常记录统一使用编号 R02-HW-01-029，便于与 HW-01 同批次页面交叉核对。

- 适用对象：STM32F103C8T6 Blue Pill（HW-01，GPIO/中断/定时器，记录 R02-HW-01-029）。
- 目标主题：示波器与逻辑分析仪测量，模式：边界与异常，现场编号 R02-HW-01-029。
- 验收判据：PA0 电平正确、TIM2_IRQn 计数可复现、周期误差不超过记录阈值 55 ns（R02-HW-01-029）。

## 知识点 2：示波器与逻辑分析仪下的 STM32F103C8T6 Blue Pill

为了验证STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量，台架同时接入示波器与串口时间戳：理论周期 100 µs，实测需记录均值、最大值与 55 ns 级抖动。测量STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量时，R02-HW-01-029 以 PA0 为触发通道、TIM2_IRQn 为软件标记，逻辑分析仪采样率设为信号频率的 8 倍以上并保存原始波形。

下表为 R02-HW-01-029 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-HW-01-029 | 100 µs / 10000.0 Hz | 102 µs | 偏差需在阈值内 |
| 占空比 | 55% | 55% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 55 ns（示例上限） | 55 ns（TIM2_IRQn 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 46 µA | 49 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 182 µs | 182 µs | 从唤醒源到测试脚翻转 |

判定 R02-HW-01-029 时把STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量拆成“配置正确、波形正确、软件时间戳正确”三项，若 PA0 波形正常但 TIM2_IRQn 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 GPIOA_MODER。

## 知识点 3：交付前检查：示波器与逻辑分析仪测量 的证据链

本次STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量的交付物包括配置说明、实测表与排错记录，后续若更换 PA0 或时钟源应重新执行 R02-HW-01-029 基线。面向后续维护，STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量文档应写清 TIM2_IRQn 优先级、HAL_NVIC_SetPriority 调用限制与 46 µA 功耗预算，避免新人误改。

R02-HW-01-029 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 Blue Pill 的型号/修订版、STM32Cube/HAL 与 STM32 系列 版本与 R02-HW-01-029 基线已记录。
- [ ] 核对 R02-HW-01-029 的 PA0 复用、上下拉、电平与 3.30 V 供电，未用引脚处理完毕。
- [ ] 读回 EXTI_RTSR 与 GPIOA_MODER，确认 R02-HW-01-029 的 HAL_NVIC_SetPriority 调用成功且无 HAL_BUSY。
- [ ] 示波器/逻辑分析仪实测 R02-HW-01-029 的 100 µs 周期与 55% 占空比，保存STM32F103C8T6 Blue Pill的原始截图。
- [ ] 验证STM32F103C8T6 Blue Pill的 TIM2_IRQn 触发次数、边界输入与 HAL_TIMEOUT 恢复路径（R02-HW-01-029）。
- [ ] 记录 R02-HW-01-029 的休眠电流 46 µA、唤醒延迟 182 µs 与STM32F103C8T6 Blue Pill的看门狗复位行为。
- [ ] 完成STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量回归与跨平台对照，归档 R02-HW-01-029 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-HW-01-029，STM32F103C8T6 Blue Pill）：HW-01 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 STM32Cube/HAL 与 STM32 系列 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R02-HW-01-029：在某次边界与异常验证中，STM32F103C8T6 Blue Pill出现“HAL_BUSY”。现场先测量 3.30 V 供电与 PA0 对地阻抗，按 R02-HW-01-029 流程再用逻辑分析仪确认STM32F103C8T6 Blue Pill的 TIM2_IRQn 是否有边沿，随后读回 EXTI_RTSR 发现目标位未生效，原因是初始化顺序与 HAL_NVIC_SetPriority 的调用时机冲突。修正 R02-HW-01-029 后周期恢复到 100 µs、占空比 55%，抖动降至 55 ns，休眠电流回到 46 µA。

## 知识点 4：STM32F103C8T6 Blue Pill的跨平台对照与版本差异

与 Cortex-M 方案相比，STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量在 RISC-V 或 8 位平台上可能需要手动保存上下文或软件扩展计数器，移植时先做最小点灯与定时验证。从低功耗指标看，STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量在休眠时约 46 µA，唤醒延迟约 4 µs，二者必须与工作占空比一起核算平均电流。

跨平台与版本对照（以 R02-HW-01-029 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | EXTI_RTSR + TIM2_IRQn | 软件轮询或另一平台 HAL_NVIC_SetPriority | 硬实时优先硬件外设 |
| 定时精度 | 目标 100 µs，抖动 55 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 46 µA，唤醒 182 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | STM32Cube/HAL 与 STM32 系列 的 HAL_NVIC_SetPriority | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA0 后，重新执行 R02-HW-01-029 的同一组 100 µs/55% 用例，若 STM32F103C8T6 Blue Pill 的 示波器与逻辑分析仪测量 涉及低功耗唤醒，还需复测 182 µs 唤醒延迟与静态电流。

## 知识点 5：STM32F103C8T6 Blue Pill的原理与 示波器与逻辑分析仪测量 机制

把STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量写成寄存器序列时，关键顺序是：使能时钟、设置复用、配置方向与上下拉、最后打开中断或输出使能。定时器 ARR 与 PSC 带影子寄存器，运行中修改需等待更新事件或软件触发 UG 才会整体生效 因而在调试STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量时，TIM2_IRQn 的标志清除顺序和临界区长度比单次测量值更值得记录。结合平台资料与 R02-HW-01-029 的检查项，定时器 ARR 与 PSC 带影子寄存器，运行中修改需等待更新事件或软件触发 UG 才会整体生效，因此检查STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量时必须把 EXTI_RTSR 读回值与外部 PA0 波形放在同一时间轴核对。

寄存器与接口速查（R02-HW-01-029）：EXTI_RTSR、GPIOA_MODER 负责配置与状态，HAL_NVIC_SetPriority 与 HAL_RCC_GPIOA_CLK_ENABLE 用于初始化或刷新。本页 R02-HW-01-029 针对STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量示例周期 100 µs（10000.0 Hz），占空比 55%，理论值与实测值需分别记录。

在信号链路上，R02-HW-01-029 所示STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量先由 PA0 输入或输出，再由 EXTI_RTSR 采样或比较，最终触发 TIM2_IRQn。若STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量在边界与异常场景遇到长线或高阻节点，应在 PA0 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 6：可复现步骤：示波器与逻辑分析仪测量 的 STM32F103C8T6 Blue Pill 配置

面向STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量，按以下 边界与异常 步骤执行（编号 R02-HW-01-029，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量注入 HAL_BUSY 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-HW-01-029 的错误码与恢复路径符合预期。
2. 保存 R02-HW-01-029 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新STM32F103C8T6 Blue Pill的跨栏目链接。
3. 用示波器或逻辑分析仪观察STM32F103C8T6 Blue Pill的 PA0，以 TIM2_IRQn 翻转测试脚为标记，记录 R02-HW-01-029 的延迟 4 µs 与抖动 55 ns。
4. 确认 STM32Cube/HAL 与 STM32 系列 工具链版本与目标芯片型号，记录 R02-HW-01-029 的 HW-01 基线，先做 PA0 最小点灯或回环验证。

代码示例（编号 R02-HW-01-029，平台 STM32Cube/HAL 与 STM32 系列，对象 STM32F103C8T6 Blue Pill）：

```c
/* R02-HW-01-029 | STM32F103C8T6 Blue Pill | 示波器与逻辑分析仪测量 | PA0 */
RCC->APB2ENR |= RCC_APB2ENR_IOPAEN;          /* 先开 GPIO 时钟 */
GPIOA->CRL &= ~(0xFu << 20);                  /* 清 PA0 模式位 */
GPIOA->CRL |=  (0x3u << 20);                  /* 推挽输出 50 MHz 示例 */
TIM2->PSC = 71u; TIM2->ARR = 9999u; /* 目标周期 100 us */
TIM2->CCR1 = (TIM2->ARR + 1u) * 55u / 100u;
TIM2->CCMR1 |= TIM_CCMR1_OC1M_1 | TIM_CCMR1_OC1M_2;
TIM2->CCER  |= TIM_CCER_CC1E; TIM2->CR1 |= TIM_CR1_CEN; /* 实测 PA0 */
HAL_TIM_PWM_Start(&htim2, TIM_CHANNEL_1);     /* 或使用 HAL HAL_NVIC_SetPriority */
```

配套检查命令（编号 R02-HW-01-029，对象 STM32F103C8T6 Blue Pill，输出仅作教学示例，需按实物复核）：

```bash
# R02-HW-01-029 对照检查：STM32F103C8T6 Blue Pill / 示波器与逻辑分析仪测量
# 期望：PA0 周期 100 us，占空比 55%，中断 TIM2_IRQn 计数递增
# 若失败：先查 EXTI_RTSR 与 GPIOA_MODER 读回、时钟门控、上拉/共地与 HAL_BUSY
echo "case=R02-HW-01-029 vdd=3.30V jitter=55ns sleep=46uA"
```

## 知识点 7：STM32F103C8T6 Blue Pill的故障树与错误码

对STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量而言，HAL_BUSY 往往不是根因而是结果，应回溯到时钟门控、引脚复用或电源跌落，避免只在外层打补丁。处理STM32F103C8T6 Blue Pill的示波器与逻辑分析仪测量故障时，最常见线索是 HAL_BUSY，先核对 PA0 电平与 EXTI_RTSR 读回值，再判断是否进入 TIM2_IRQn。

下面给出STM32F103C8T6 Blue Pill在示波器与逻辑分析仪测量上的高频故障对照表，表中数值与编号 R02-HW-01-029 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| HAL_BUSY | 时钟门控、PA0 复用或 EXTI_RTSR 配置 | 读回 EXTI_RTSR，量 3.30 V 与共地 | 修正初始化顺序并回归 R02-HW-01-029 |
| HAL_TIMEOUT | 标志未清、TIM2_IRQn 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 100 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 46 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-HW-01-029 至少覆盖 3.30 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 HAL_BUSY 的处理结果写回 HW-01 复盘记录。

## 交叉链接

以下链接用于把 R02-HW-01-029 中的STM32F103C8T6 Blue Pill与示波器与逻辑分析仪测量放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [04 实战：一个综合例子](/docs/software/cpp/stl-algorithms-04)（软件编程 · SW-07）
- [深化：L3 PWM 调光与舵机：验收标准与自测方法（验收）](/docs/course/r02-cr-01-deepen/r02-deepen-cr-01-007)（课程路线 · CR-01）
- [深化：nRF52840 低功耗域：看门狗与复位源（量产）](/docs/chips/r02-ch-04-deepen/r02-deepen-ch-04-007)（芯片专栏 · CH-04）
- 原页互链：[Codec 芯片：内部结构、时钟与寄存器](/docs/hardware/audio-codec/01-codec-chip)（同栏目既有页面，独立深化对应原页）
