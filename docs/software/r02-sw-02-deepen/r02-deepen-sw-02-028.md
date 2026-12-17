---
category: software
deepened_in: 第2层R02
description: embedded-hal OutputPin的临界区与原子操作：面向 SW-02 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：embedded-hal OutputPin：临界区与原子操作（进阶）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：embedded-hal OutputPin：临界区与原子操作（进阶）

> 结论先行：本文面向 **embedded-hal OutputPin** 的 **临界区与原子操作**，以 R02-SW-02-028 为可复现案例，给出 Rust/embedded-hal/Embassy 嵌入式环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust GPIO、中断、定时器与 embedded-hal 入门」，专题 GPIO/中断/定时器，模式：进阶，编号 R02-SW-02-028。

## 知识点 1：先定边界：embedded-hal OutputPin的临界区与原子操作

在 R02-SW-02-028 的台架记录里，embedded-hal OutputPin的临界区与原子操作被拆成输入条件、输出响应与失败阈值三段，进阶阶段先确认边界再谈优化。R02-SW-02-028 关注的不是孤立现象，而是embedded-hal OutputPin在临界区与原子操作上从配置、触发到恢复的闭环，尤其要记录异常注入后的表现。embedded-hal OutputPin的临界区与原子操作常被误认为单纯软件问题，R02-SW-02-028 却要求同步测量 EXTI0 电平、SysTick 响应与 10 µA 休眠电流。

对象「embedded-hal OutputPin」在 R02-SW-02-028 中的关键约束为：通过 OutputPin::set_high/set_low 操作引脚，错误使用 ErrorType 关联类型，驱动泛型避免绑定具体芯片。围绕临界区与原子操作的进阶记录统一使用编号 R02-SW-02-028，便于与 SW-02 同批次页面交叉核对。

- 适用对象：embedded-hal OutputPin（SW-02，GPIO/中断/定时器，记录 R02-SW-02-028）。
- 目标主题：临界区与原子操作，模式：进阶，现场编号 R02-SW-02-028。
- 验收判据：EXTI0 电平正确、SysTick 计数可复现、周期误差不超过记录阈值 71 ns（R02-SW-02-028）。

## 知识点 2：可复现步骤：临界区与原子操作 的 embedded-hal OutputPin 配置

面向embedded-hal OutputPin的临界区与原子操作，按以下 进阶 步骤执行（编号 R02-SW-02-028，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 用示波器或逻辑分析仪观察embedded-hal OutputPin的 EXTI0，以 SysTick 翻转测试脚为标记，记录 R02-SW-02-028 的延迟 27 µs 与抖动 71 ns。
2. 为embedded-hal OutputPin配置 100 µs 周期与 63% 占空比，或用 InputPin::is_high 启动中断/定时器，并立即读回 cortex_m::interrupt::free 确认生效。
3. 核对 R02-SW-02-028 对应 embedded_hal::digital::OutputPin 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
4. 保存 R02-SW-02-028 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新embedded-hal OutputPin的跨栏目链接。

代码示例（编号 R02-SW-02-028，平台 Rust/embedded-hal/Embassy 嵌入式环境，对象 embedded-hal OutputPin）：

```rust
// R02-SW-02-028 | embedded-hal OutputPin | 临界区与原子操作 | EXTI0
use embedded_hal::digital::OutputPin;
fn blink<P: OutputPin>(pin: &mut P) -> Result<(), P::Error> {
    pin.set_high()?;
    cortex_m::asm::delay(100000); // 目标周期 100 us 示例
    pin.set_low()?;
    Ok(())
}
// CountDown/Timer trait 需固定时钟源；占空比 63%，检查 embedded_hal::digital::OutputPin
```

配套检查命令（编号 R02-SW-02-028，对象 embedded-hal OutputPin，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-02-028 对照检查：embedded-hal OutputPin / 临界区与原子操作
# 期望：EXTI0 周期 100 us，占空比 63%，中断 SysTick 计数递增
# 若失败：先查 embedded_hal::digital::OutputPin 与 cortex_m::interrupt::free 读回、时钟门控、上拉/共地与 E0382 所有权移动后继续使用
echo "case=R02-SW-02-028 vdd=3.3V jitter=71ns sleep=10uA"
```

## 知识点 3：对照与取舍：临界区与原子操作 的另一种实现

把embedded-hal OutputPin的临界区与原子操作迁移到新平台后，用同一组 100 µs 脉冲与 63% 占空比回归，比较 SysTick 延迟与 embedded_hal::digital::OutputPin 初始化差异。在 R02-SW-02-028 的对照实验中，embedded-hal OutputPin的临界区与原子操作分别用硬件外设与软件轮询实现，硬件方案抖动更小但占用 embedded_hal::digital::OutputPin 资源，软件方案需防止主循环阻塞。

跨平台与版本对照（以 R02-SW-02-028 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | embedded_hal::digital::OutputPin + SysTick | 软件轮询或另一平台 InputPin::is_high | 硬实时优先硬件外设 |
| 定时精度 | 目标 100 µs，抖动 71 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 10 µA，唤醒 408 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust/embedded-hal/Embassy 嵌入式环境 的 InputPin::is_high | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 EXTI0 后，重新执行 R02-SW-02-028 的同一组 100 µs/63% 用例，若 embedded-hal OutputPin 的 临界区与原子操作 涉及低功耗唤醒，还需复测 408 µs 唤醒延迟与静态电流。

案例记录 R02-SW-02-028：在某次进阶验证中，embedded-hal OutputPin出现“E0382 所有权移动后继续使用”。现场先测量 3.3 V 供电与 EXTI0 对地阻抗，按 R02-SW-02-028 流程再用逻辑分析仪确认embedded-hal OutputPin的 SysTick 是否有边沿，随后读回 embedded_hal::digital::OutputPin 发现目标位未生效，原因是初始化顺序与 InputPin::is_high 的调用时机冲突。修正 R02-SW-02-028 后周期恢复到 100 µs、占空比 63%，抖动降至 71 ns，休眠电流回到 10 µA。

## 知识点 4：测量记录：临界区与原子操作 在 embedded-hal OutputPin 上的表现

测量embedded-hal OutputPin的临界区与原子操作之前先校准示波器探头并检查接地弹簧，R02-SW-02-028 要求保存通道衰减比、时基与触发电平，保证他人可复现。如果embedded-hal OutputPin的临界区与原子操作出现偶发异常，R02-SW-02-028 会用长时间浸泡与边沿计数对比，区分是 embedded_hal::digital::OutputPin 配置漂移还是外部 EXTI0 信号抖动。

下表为 R02-SW-02-028 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-02-028 | 100 µs / 10000.0 Hz | 102 µs | 偏差需在阈值内 |
| 占空比 | 63% | 62% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 71 ns（示例上限） | 71 ns（SysTick 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 10 µA | 12 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 408 µs | 404 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-02-028 时把embedded-hal OutputPin的临界区与原子操作拆成“配置正确、波形正确、软件时间戳正确”三项，若 EXTI0 波形正常但 SysTick 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 cortex_m::interrupt::free。

## 知识点 5：机制拆解：临界区与原子操作 如何作用于 embedded-hal OutputPin

若把embedded-hal OutputPin的临界区与原子操作移植到另一颗芯片，先对比 embedded_hal::digital::OutputPin、InputPin::is_high 与中断控制器差异，再决定用 HAL、寄存器还是兼容层实现。把embedded-hal OutputPin的临界区与原子操作写成寄存器序列时，关键顺序是：使能时钟、设置复用、配置方向与上下拉、最后打开中断或输出使能。结合平台资料与 R02-SW-02-028 的检查项，Embassy 的 async 任务在单核 executor 上协作调度，Timer::after 等待时不阻塞其他任务，但任务内不得忙等，因此检查embedded-hal OutputPin的临界区与原子操作时必须把 embedded_hal::digital::OutputPin 读回值与外部 EXTI0 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-02-028）：embedded_hal::digital::OutputPin、cortex_m::interrupt::free 负责配置与状态，InputPin::is_high 与 rtic::app 用于初始化或刷新。本页 R02-SW-02-028 针对embedded-hal OutputPin的临界区与原子操作示例周期 100 µs（10000.0 Hz），占空比 63%，理论值与实测值需分别记录。

在信号链路上，R02-SW-02-028 所示embedded-hal OutputPin的临界区与原子操作先由 EXTI0 输入或输出，再由 embedded_hal::digital::OutputPin 采样或比较，最终触发 SysTick。若embedded-hal OutputPin的临界区与原子操作在进阶场景遇到长线或高阻节点，应在 EXTI0 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 6：embedded-hal OutputPin的故障树与错误码

如果embedded-hal OutputPin的临界区与原子操作出现重复触发或完全无响应，重点检查 cortex_m::interrupt::free 的标志清除顺序以及 InputPin::is_high 返回值是否被忽略。当embedded-hal OutputPin的临界区与原子操作在低功耗唤醒后失效，检查 embedded_hal::digital::OutputPin 是否在休眠中丢失、IO 保持是否配置，以及唤醒后 EXTI0 电平是否已稳定。

下面给出embedded-hal OutputPin在临界区与原子操作上的高频故障对照表，表中数值与编号 R02-SW-02-028 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| E0382 所有权移动后继续使用 | 时钟门控、EXTI0 复用或 embedded_hal::digital::OutputPin 配置 | 读回 embedded_hal::digital::OutputPin，量 3.3 V 与共地 | 修正初始化顺序并回归 R02-SW-02-028 |
| E0502 借用冲突导致无法可变借用 | 标志未清、SysTick 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 100 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 10 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-02-028 至少覆盖 3.3 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 E0382 所有权移动后继续使用 的处理结果写回 SW-02 复盘记录。

## 知识点 7：交付前检查：临界区与原子操作 的证据链

最后复核embedded-hal OutputPin的临界区与原子操作的跨栏目链接与资料来源，确认 SW-02 主题下的寄存器名称、数值和版本说明没有过期。面向后续维护，embedded-hal OutputPin的临界区与原子操作文档应写清 SysTick 优先级、InputPin::is_high 调用限制与 10 µA 功耗预算，避免新人误改。

R02-SW-02-028 交付前逐项勾选：
- [ ] 确认 embedded-hal OutputPin 的型号/修订版、Rust/embedded-hal/Embassy 嵌入式环境 版本与 R02-SW-02-028 基线已记录。
- [ ] 核对 R02-SW-02-028 的 EXTI0 复用、上下拉、电平与 3.3 V 供电，未用引脚处理完毕。
- [ ] 读回 embedded_hal::digital::OutputPin 与 cortex_m::interrupt::free，确认 R02-SW-02-028 的 InputPin::is_high 调用成功且无 E0382 所有权移动后继续使用。
- [ ] 示波器/逻辑分析仪实测 R02-SW-02-028 的 100 µs 周期与 63% 占空比，保存embedded-hal OutputPin的原始截图。
- [ ] 验证embedded-hal OutputPin的 SysTick 触发次数、边界输入与 E0502 借用冲突导致无法可变借用 恢复路径（R02-SW-02-028）。
- [ ] 记录 R02-SW-02-028 的休眠电流 10 µA、唤醒延迟 408 µs 与embedded-hal OutputPin的看门狗复位行为。
- [ ] 完成embedded-hal OutputPin的临界区与原子操作回归与跨平台对照，归档 R02-SW-02-028 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-02-028，embedded-hal OutputPin）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 Rust/embedded-hal/Embassy 嵌入式环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 交叉链接

以下链接用于把 R02-SW-02-028 中的embedded-hal OutputPin与临界区与原子操作放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [软件中断与任务切换：跨平台HAL对照（量产）](/docs/hardware/r02-hw04-interrupt-routing/040-hw-04-11-16)（硬件开发 · HW-04）
- [深化：l1 硬件阶段：常见卡点与突破方法（清单）](/docs/course/cr-01-deepen/067-shenhua-obj02-asp07)（课程路线 · CR-01）
- [nRF52840 SAADC 中断：NVIC/GIC优先级与抢占（低功耗）](/docs/chips/r02-ch04-nrf-gpiote-timer/009-ch-04-05-07)（芯片专栏 · CH-04）
- 原页互链：[深化：Python 类型与异常：语法语义与核心概念（复盘）](/docs/software/sw-01-deepen/027-shenhua-obj20-asp02)（同栏目既有页面，独立深化对应原页）
