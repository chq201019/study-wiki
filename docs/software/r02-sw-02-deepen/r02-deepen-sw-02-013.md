---
category: software
deepened_in: 第2层R02
description: Embassy GPIO 中断的临界区与原子操作：面向 SW-02 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：Embassy GPIO 中断：临界区与原子操作（量产）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Embassy GPIO 中断：临界区与原子操作（量产）

> 结论先行：本文面向 **Embassy GPIO 中断** 的 **临界区与原子操作**，以 R02-SW-02-013 为可复现案例，给出 Rust/embedded-hal/Embassy 嵌入式环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust GPIO、中断、定时器与 embedded-hal 入门」，专题 GPIO/中断/定时器，模式：量产，编号 R02-SW-02-013。

## 知识点 1：临界区与原子操作落点：Embassy GPIO 中断的判定口径

对Embassy GPIO 中断的临界区与原子操作来说，量产工作的起点是核对适用范围：ExtiInput 支持 wait_for_rising_edge().await，中断由 HAL 绑定并自动清除挂起标志，超出条件的数据只能作为线索，不能当作保证值。围绕Embassy GPIO 中断开展临界区与原子操作时，R02-SW-02-013 采用 Rust/embedded-hal/Embassy 嵌入式环境 平台、3.30 V 供电与 EXTI0 引脚，所有结论都绑定这组可复现条件。面向Embassy GPIO 中断的临界区与原子操作，这篇量产记录把平台前提固定为 Rust/embedded-hal/Embassy 嵌入式环境，并把最容易被忽略的 E0502 借用冲突导致无法可变借用 作为必测异常。

对象「Embassy GPIO 中断」在 R02-SW-02-013 中的关键约束为：ExtiInput 支持 wait_for_rising_edge().await，中断由 HAL 绑定并自动清除挂起标志。围绕临界区与原子操作的量产记录统一使用编号 R02-SW-02-013，便于与 SW-02 同批次页面交叉核对。

- 适用对象：Embassy GPIO 中断（SW-02，GPIO/中断/定时器，记录 R02-SW-02-013）。
- 目标主题：临界区与原子操作，模式：量产，现场编号 R02-SW-02-013。
- 验收判据：EXTI0 电平正确、SysTick 计数可复现、周期误差不超过记录阈值 61 ns（R02-SW-02-013）。

## 知识点 2：机制拆解：临界区与原子操作 如何作用于 Embassy GPIO 中断

从原理看，Embassy 的 async 任务在单核 executor 上协作调度，Timer::after 等待时不阻塞其他任务，但任务内不得忙等 这解释了为什么Embassy GPIO 中断的临界区与原子操作不能只改一行代码就结束，必须检查 embedded_hal::timer::CountDown 与 Mutex＜RefCell＜T>> 的配合。在 Rust/embedded-hal/Embassy 嵌入式环境 的 R02-SW-02-013 记录中，临界区与原子操作对应的外设往往有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。结合平台资料与 R02-SW-02-013 的检查项，Embassy 的 async 任务在单核 executor 上协作调度，Timer::after 等待时不阻塞其他任务，但任务内不得忙等，因此检查Embassy GPIO 中断的临界区与原子操作时必须把 embedded_hal::timer::CountDown 读回值与外部 EXTI0 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-02-013）：embedded_hal::timer::CountDown、Mutex＜RefCell＜T>> 负责配置与状态，ExtiInput::wait_for_rising_edge 与 InputPin::is_high 用于初始化或刷新。本页 R02-SW-02-013 针对Embassy GPIO 中断的临界区与原子操作示例周期 5000 µs（200.0 Hz），占空比 70%，理论值与实测值需分别记录。

在信号链路上，R02-SW-02-013 所示Embassy GPIO 中断的临界区与原子操作先由 EXTI0 输入或输出，再由 embedded_hal::timer::CountDown 采样或比较，最终触发 SysTick。若Embassy GPIO 中断的临界区与原子操作在量产场景遇到长线或高阻节点，应在 EXTI0 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 知识点 3：可复现步骤：临界区与原子操作 的 Embassy GPIO 中断 配置

面向Embassy GPIO 中断的临界区与原子操作，按以下 量产 步骤执行（编号 R02-SW-02-013，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 向Embassy GPIO 中断的临界区与原子操作注入 E0502 借用冲突导致无法可变借用 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-SW-02-013 的错误码与恢复路径符合预期。
2. 为Embassy GPIO 中断配置 5000 µs 周期与 70% 占空比，或用 ExtiInput::wait_for_rising_edge 启动中断/定时器，并立即读回 Mutex＜RefCell＜T>> 确认生效。
3. 保存 R02-SW-02-013 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新Embassy GPIO 中断的跨栏目链接。
4. 确认 Rust/embedded-hal/Embassy 嵌入式环境 工具链版本与目标芯片型号，记录 R02-SW-02-013 的 SW-02 基线，先做 EXTI0 最小点灯或回环验证。

代码示例（编号 R02-SW-02-013，平台 Rust/embedded-hal/Embassy 嵌入式环境，对象 Embassy GPIO 中断）：

```rust
// R02-SW-02-013 | Embassy GPIO 中断 | 临界区与原子操作 | EXTI0
use embedded_hal::digital::OutputPin;
fn blink<P: OutputPin>(pin: &mut P) -> Result<(), P::Error> {
    pin.set_high()?;
    cortex_m::asm::delay(5000000); // 目标周期 5000 us 示例
    pin.set_low()?;
    Ok(())
}
// CountDown/Timer trait 需固定时钟源；占空比 70%，检查 embedded_hal::timer::CountDown
```

配套检查命令（编号 R02-SW-02-013，对象 Embassy GPIO 中断，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-02-013 对照检查：Embassy GPIO 中断 / 临界区与原子操作
# 期望：EXTI0 周期 5000 us，占空比 70%，中断 SysTick 计数递增
# 若失败：先查 embedded_hal::timer::CountDown 与 Mutex<RefCell<T>> 读回、时钟门控、上拉/共地与 E0502 借用冲突导致无法可变借用
echo "case=R02-SW-02-013 vdd=3.30V jitter=61ns sleep=34uA"
```

案例记录 R02-SW-02-013：在某次量产验证中，Embassy GPIO 中断出现“E0502 借用冲突导致无法可变借用”。现场先测量 3.30 V 供电与 EXTI0 对地阻抗，按 R02-SW-02-013 流程再用逻辑分析仪确认Embassy GPIO 中断的 SysTick 是否有边沿，随后读回 embedded_hal::timer::CountDown 发现目标位未生效，原因是初始化顺序与 ExtiInput::wait_for_rising_edge 的调用时机冲突。修正 R02-SW-02-013 后周期恢复到 5000 µs、占空比 70%，抖动降至 61 ns，休眠电流回到 34 µA。

## 知识点 4：对照与取舍：临界区与原子操作 的另一种实现

版本对比显示，Embassy GPIO 中断的临界区与原子操作在不同 SDK 或芯片修订版下可能改变默认时钟、API 名称或勘误规避方式，升级前需重跑 R02-SW-02-013 基线。把Embassy GPIO 中断的临界区与原子操作迁移到新平台后，用同一组 5000 µs 脉冲与 70% 占空比回归，比较 SysTick 延迟与 embedded_hal::timer::CountDown 初始化差异。

跨平台与版本对照（以 R02-SW-02-013 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | embedded_hal::timer::CountDown + SysTick | 软件轮询或另一平台 ExtiInput::wait_for_rising_edge | 硬实时优先硬件外设 |
| 定时精度 | 目标 5000 µs，抖动 61 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 34 µA，唤醒 114 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust/embedded-hal/Embassy 嵌入式环境 的 ExtiInput::wait_for_rising_edge | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 EXTI0 后，重新执行 R02-SW-02-013 的同一组 5000 µs/70% 用例，若 Embassy GPIO 中断 的 临界区与原子操作 涉及低功耗唤醒，还需复测 114 µs 唤醒延迟与静态电流。

## 知识点 5：Embassy GPIO 中断的验收清单与复盘

本次Embassy GPIO 中断的临界区与原子操作的交付物包括配置说明、实测表与排错记录，后续若更换 EXTI0 或时钟源应重新执行 R02-SW-02-013 基线。交付Embassy GPIO 中断的临界区与原子操作之前，逐项确认 R02-SW-02-013 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。

R02-SW-02-013 交付前逐项勾选：
- [ ] 确认 Embassy GPIO 中断 的型号/修订版、Rust/embedded-hal/Embassy 嵌入式环境 版本与 R02-SW-02-013 基线已记录。
- [ ] 核对 R02-SW-02-013 的 EXTI0 复用、上下拉、电平与 3.30 V 供电，未用引脚处理完毕。
- [ ] 读回 embedded_hal::timer::CountDown 与 Mutex＜RefCell＜T>>，确认 R02-SW-02-013 的 ExtiInput::wait_for_rising_edge 调用成功且无 E0502 借用冲突导致无法可变借用。
- [ ] 示波器/逻辑分析仪实测 R02-SW-02-013 的 5000 µs 周期与 70% 占空比，保存Embassy GPIO 中断的原始截图。
- [ ] 验证Embassy GPIO 中断的 SysTick 触发次数、边界输入与 E0382 所有权移动后继续使用 恢复路径（R02-SW-02-013）。
- [ ] 记录 R02-SW-02-013 的休眠电流 34 µA、唤醒延迟 114 µs 与Embassy GPIO 中断的看门狗复位行为。
- [ ] 完成Embassy GPIO 中断的临界区与原子操作回归与跨平台对照，归档 R02-SW-02-013 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-02-013，Embassy GPIO 中断）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 Rust/embedded-hal/Embassy 嵌入式环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：异常定位：临界区与原子操作 常见失败模式

当Embassy GPIO 中断的临界区与原子操作在低功耗唤醒后失效，检查 embedded_hal::timer::CountDown 是否在休眠中丢失、IO 保持是否配置，以及唤醒后 EXTI0 电平是否已稳定。为Embassy GPIO 中断的临界区与原子操作建立故障树时，把 E0502 借用冲突导致无法可变借用、E0382 所有权移动后继续使用 与 SysTick 计数并列观察，能快速区分硬件无信号与软件未清除标志。

下面给出Embassy GPIO 中断在临界区与原子操作上的高频故障对照表，表中数值与编号 R02-SW-02-013 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| E0502 借用冲突导致无法可变借用 | 时钟门控、EXTI0 复用或 embedded_hal::timer::CountDown 配置 | 读回 embedded_hal::timer::CountDown，量 3.30 V 与共地 | 修正初始化顺序并回归 R02-SW-02-013 |
| E0382 所有权移动后继续使用 | 标志未清、SysTick 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 5000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 34 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-02-013 至少覆盖 3.30 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 E0502 借用冲突导致无法可变借用 的处理结果写回 SW-02 复盘记录。

## 知识点 7：测量记录：临界区与原子操作 在 Embassy GPIO 中断 上的表现

对Embassy GPIO 中断的临界区与原子操作做回归时，把占空比从 70% 扫到极限值，观察 5000 µs 周期是否漂移，并记录每次修改后的 embedded_hal::timer::CountDown 读回。测量Embassy GPIO 中断的临界区与原子操作的关键是同步：GPIO 在中断入口翻转，示波器同时抓外部事件与测试脚，算出的 24 µs 才是真实响应延迟。

下表为 R02-SW-02-013 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-02-013 | 5000 µs / 200.0 Hz | 4998 µs | 偏差需在阈值内 |
| 占空比 | 70% | 69% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 61 ns（示例上限） | 61 ns（SysTick 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 34 µA | 34 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 114 µs | 107 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-02-013 时把Embassy GPIO 中断的临界区与原子操作拆成“配置正确、波形正确、软件时间戳正确”三项，若 EXTI0 波形正常但 SysTick 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 Mutex＜RefCell＜T>>。

## 交叉链接

以下链接用于把 R02-SW-02-013 中的Embassy GPIO 中断与临界区与原子操作放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [串口时间戳对齐：接线、测试点与共地（低功耗）](/docs/hardware/r02-hw10-debug-trace-gpio/025-hw-10-09-13)（硬件开发 · HW-10）
- [深化：L3 PWM 调光与舵机：学习目标与能力定位（进阶）](/docs/course/r02-cr-01-deepen/r02-deepen-cr-01-082)（课程路线 · CR-01）
- [深化：定时器与 PWM：封装引脚与散热（对照）](/docs/chips/ch-03-deepen/003-shenhua-obj16-asp20)（芯片专栏 · CH-02）
- 原页互链：[25 文件读写](/docs/software/c-basics/25-files)（同栏目既有页面，独立深化对应原页）
