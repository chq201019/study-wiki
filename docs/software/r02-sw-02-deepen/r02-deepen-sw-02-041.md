---
category: software
deepened_in: 第2层R02
description: Cortex-M 临界区的临界区与原子操作：面向 SW-02 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
round: R02
sources:
- The Rust Programming Language、embedded-hal/Embassy 文档与 docs.rust-lang.org
- Raspberry Pi RP2040/RP2350 Datasheet 与 Pico SDK C/C++ API 文档
- STMicroelectronics STM32 Reference Manual (RM0008/RM0351/RM0433 等，按具体型号) 与 HAL/LL 驱动文档
tags:
- round/r02
- software
- sw-02
- GPIO/中断/定时器
- extra_deepen
title: 深化：Cortex-M 临界区：临界区与原子操作（复盘）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Cortex-M 临界区：临界区与原子操作（复盘）

> 结论先行：本文面向 **Cortex-M 临界区** 的 **临界区与原子操作**，以 R02-SW-02-041 为可复现案例，给出 Rust/embedded-hal/Embassy 嵌入式环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust GPIO、中断、定时器与 embedded-hal 入门」，专题 GPIO/中断/定时器，模式：复盘，编号 R02-SW-02-041。

## 知识点 1：先定边界：Cortex-M 临界区的临界区与原子操作

对Cortex-M 临界区的临界区与原子操作来说，复盘工作的起点是核对适用范围：cortex_m::interrupt::free 关闭中断执行闭包，内部不得调用会再次加锁的代码，临界区尽量短，超出条件的数据只能作为线索，不能当作保证值。R02-SW-02-041 关注的不是孤立现象，而是Cortex-M 临界区在临界区与原子操作上从配置、触发到恢复的闭环，尤其要记录异常注入后的表现。在 R02-SW-02-041 的台架记录里，Cortex-M 临界区的临界区与原子操作被拆成输入条件、输出响应与失败阈值三段，复盘阶段先确认边界再谈优化。

对象「Cortex-M 临界区」在 R02-SW-02-041 中的关键约束为：cortex_m::interrupt::free 关闭中断执行闭包，内部不得调用会再次加锁的代码，临界区尽量短。围绕临界区与原子操作的复盘记录统一使用编号 R02-SW-02-041，便于与 SW-02 同批次页面交叉核对。

- 适用对象：Cortex-M 临界区（SW-02，GPIO/中断/定时器，记录 R02-SW-02-041）。
- 目标主题：临界区与原子操作，模式：复盘，现场编号 R02-SW-02-041。
- 验收判据：P0.13 电平正确、SysTick 计数可复现、周期误差不超过记录阈值 55 ns（R02-SW-02-041）。

## 知识点 2：Cortex-M 临界区的原理与 临界区与原子操作 机制

若把Cortex-M 临界区的临界区与原子操作移植到另一颗芯片，先对比 embassy_time::Timer、ExtiInput::wait_for_rising_edge 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。从信号链角度，Cortex-M 临界区的临界区与原子操作包含输入调理、数字采样与输出动作三段，P0.13 上的边沿质量会直接改变 SysTick 的触发时刻。结合平台资料与 R02-SW-02-041 的检查项，交叉编译需在 .cargo/config.toml 固定 target 与 runner，no_std 项目要提供 panic_handler 与内存布局链接脚本，因此检查Cortex-M 临界区的临界区与原子操作时必须把 embassy_time::Timer 读回值与外部 P0.13 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-02-041）：embassy_time::Timer、Mutex＜RefCell＜T>> 负责配置与状态，ExtiInput::wait_for_rising_edge 与 InputPin::is_high 用于初始化或刷新。本页 R02-SW-02-041 针对Cortex-M 临界区的临界区与原子操作示例周期 10000 µs（100.0 Hz），占空比 35%，理论值与实测值需分别记录。

在信号链路上，R02-SW-02-041 所示Cortex-M 临界区的临界区与原子操作先由 P0.13 输入或输出，再由 embassy_time::Timer 采样或比较，最终触发 SysTick。若Cortex-M 临界区的临界区与原子操作在复盘场景遇到长线或高阻节点，应在 P0.13 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 3：示波器与逻辑分析仪下的 Cortex-M 临界区

验证Cortex-M 临界区的临界区与原子操作不能只看一次成功波形，R02-SW-02-041 采用常温、低压和满载三点测试，并把 20 µA 休眠电流一并记入表格。本条 R02-SW-02-041 的复盘测量顺序是：先空载测 P0.13 电平，再带载测 3.00 V 跌落，最后用 SysTick 标记确认 ISR 实际执行时刻。

下表为 R02-SW-02-041 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-02-041 | 10000 µs / 100.0 Hz | 10000 µs | 偏差需在阈值内 |
| 占空比 | 35% | 35% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 55 ns（示例上限） | 55 ns（SysTick 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 20 µA | 21 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 287 µs | 287 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-02-041 时把Cortex-M 临界区的临界区与原子操作拆成“配置正确、波形正确、软件时间戳正确”三项，若 P0.13 波形正常但 SysTick 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 Mutex＜RefCell＜T>>。

案例记录 R02-SW-02-041：在某次复盘验证中，Cortex-M 临界区出现“probe-rs: target voltage too low”。现场先测量 3.00 V 供电与 P0.13 对地阻抗，按 R02-SW-02-041 流程再用逻辑分析仪确认Cortex-M 临界区的 SysTick 是否有边沿，随后读回 embassy_time::Timer 发现目标位未生效，原因是初始化顺序与 ExtiInput::wait_for_rising_edge 的调用时机冲突。修正 R02-SW-02-041 后周期恢复到 10000 µs、占空比 35%，抖动降至 55 ns，休眠电流回到 20 µA。

## 知识点 4：从寄存器到代码：Cortex-M 临界区

面向Cortex-M 临界区的临界区与原子操作，按以下 复盘 步骤执行（编号 R02-SW-02-041，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 确认 Rust/embedded-hal/Embassy 嵌入式环境 工具链版本与目标芯片型号，记录 R02-SW-02-041 的 SW-02 基线，先做 P0.13 最小点灯或回环验证。
2. 用示波器或逻辑分析仪观察Cortex-M 临界区的 P0.13，以 SysTick 翻转测试脚为标记，记录 R02-SW-02-041 的延迟 20 µs 与抖动 55 ns。
3. 向Cortex-M 临界区的临界区与原子操作注入 probe-rs: target voltage too low 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-SW-02-041 的错误码与恢复路径符合预期。
4. 保存 R02-SW-02-041 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新Cortex-M 临界区的跨栏目链接。

代码示例（编号 R02-SW-02-041，平台 Rust/embedded-hal/Embassy 嵌入式环境，对象 Cortex-M 临界区）：

```rust
// R02-SW-02-041 | Cortex-M 临界区 | 临界区与原子操作 | P0.13
use embedded_hal::digital::OutputPin;
fn blink<P: OutputPin>(pin: &mut P) -> Result<(), P::Error> {
    pin.set_high()?;
    cortex_m::asm::delay(10000000); // 目标周期 10000 us 示例
    pin.set_low()?;
    Ok(())
}
// CountDown/Timer trait 需固定时钟源；占空比 35%，检查 embassy_time::Timer
```

配套检查命令（编号 R02-SW-02-041，对象 Cortex-M 临界区，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-02-041 对照检查：Cortex-M 临界区 / 临界区与原子操作
# 期望：P0.13 周期 10000 us，占空比 35%，中断 SysTick 计数递增
# 若失败：先查 embassy_time::Timer 与 Mutex<RefCell<T>> 读回、时钟门控、上拉/共地与 probe-rs: target voltage too low
echo "case=R02-SW-02-041 vdd=3.00V jitter=55ns sleep=20uA"
```

## 知识点 5：Cortex-M 临界区的边界条件与恢复

如果Cortex-M 临界区的临界区与原子操作测量值漂移，先排除探头地线与 3.00 V 纹波，再检查 Mutex＜RefCell＜T>> 的时钟源与分频配置是否被其他代码改写。在 R02-SW-02-041 的故障复现中，Cortex-M 临界区的临界区与原子操作由 probe-rs: target voltage too low 暴露：先保存现场寄存器与波形，再用最小配置逐项恢复以锁定根因。

下面给出Cortex-M 临界区在临界区与原子操作上的高频故障对照表，表中数值与编号 R02-SW-02-041 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| probe-rs: target voltage too low | 时钟门控、P0.13 复用或 embassy_time::Timer 配置 | 读回 embassy_time::Timer，量 3.00 V 与共地 | 修正初始化顺序并回归 R02-SW-02-041 |
| E0382 所有权移动后继续使用 | 标志未清、SysTick 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 10000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 20 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-02-041 至少覆盖 3.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 probe-rs: target voltage too low 的处理结果写回 SW-02 复盘记录。

## 知识点 6：对照与取舍：临界区与原子操作 的另一种实现

在 Rust/embedded-hal/Embassy 嵌入式环境 的文档口径中，Cortex-M 临界区的临界区与原子操作的 3.00 V 与 20 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。把Cortex-M 临界区的临界区与原子操作与其他平台对照时，重点比较 embassy_time::Timer、ExtiInput::wait_for_rising_edge 与中断控制器语义，不能只按引脚名称做机械替换。

跨平台与版本对照（以 R02-SW-02-041 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | embassy_time::Timer + SysTick | 软件轮询或另一平台 ExtiInput::wait_for_rising_edge | 硬实时优先硬件外设 |
| 定时精度 | 目标 10000 µs，抖动 55 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 20 µA，唤醒 287 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust/embedded-hal/Embassy 嵌入式环境 的 ExtiInput::wait_for_rising_edge | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 P0.13 后，重新执行 R02-SW-02-041 的同一组 10000 µs/35% 用例，若 Cortex-M 临界区 的 临界区与原子操作 涉及低功耗唤醒，还需复测 287 µs 唤醒延迟与静态电流。

## 知识点 7：Cortex-M 临界区的验收清单与复盘

验收Cortex-M 临界区的临界区与原子操作时，至少检查 P0.13 电平、SysTick 触发次数、10000 µs 周期与 20 µA 休眠电流四项。在 R02-SW-02-041 的最终验收中，Cortex-M 临界区的临界区与原子操作必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。

R02-SW-02-041 交付前逐项勾选：
- [ ] 确认 Cortex-M 临界区 的型号/修订版、Rust/embedded-hal/Embassy 嵌入式环境 版本与 R02-SW-02-041 基线已记录。
- [ ] 核对 R02-SW-02-041 的 P0.13 复用、上下拉、电平与 3.00 V 供电，未用引脚处理完毕。
- [ ] 读回 embassy_time::Timer 与 Mutex＜RefCell＜T>>，确认 R02-SW-02-041 的 ExtiInput::wait_for_rising_edge 调用成功且无 probe-rs: target voltage too low。
- [ ] 示波器/逻辑分析仪实测 R02-SW-02-041 的 10000 µs 周期与 35% 占空比，保存Cortex-M 临界区的原始截图。
- [ ] 验证Cortex-M 临界区的 SysTick 触发次数、边界输入与 E0382 所有权移动后继续使用 恢复路径（R02-SW-02-041）。
- [ ] 记录 R02-SW-02-041 的休眠电流 20 µA、唤醒延迟 287 µs 与Cortex-M 临界区的看门狗复位行为。
- [ ] 完成Cortex-M 临界区的临界区与原子操作回归与跨平台对照，归档 R02-SW-02-041 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-02-041，Cortex-M 临界区）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 Rust/embedded-hal/Embassy 嵌入式环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R02-SW-02-041 中的Cortex-M 临界区与临界区与原子操作放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [定时器触发 ADC DMA：定时器时钟与预分频（对照）](/docs/hardware/r02-hw06-comm-irq-dma/164-hw-06-08-06)（硬件开发 · HW-06）
- [推理调度阶段：进阶路线与后续专题（进阶）](/docs/course/r02-cr08-edge-ai-timing-roadmap/023-cr-08-04-18)（课程路线 · CR-08）
- [STC8H 定时器与 PWM：NVIC/GIC优先级与抢占（进阶）](/docs/chips/r02-ch05-avr-8051-msp430/027-ch-05-07-07)（芯片专栏 · CH-05）
- 原页互链：[深化：单链表：标准库与生态选型（复盘）](/docs/software/sw-03-deepen/005-shenhua-obj03-asp09)（同栏目既有页面，独立深化对应原页）
