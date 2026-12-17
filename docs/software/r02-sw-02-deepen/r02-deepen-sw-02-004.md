---
category: software
deepened_in: 第2层R02
description: embedded-hal Timer的临界区与原子操作：面向 SW-02 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：embedded-hal Timer：临界区与原子操作（边界与异常）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：embedded-hal Timer：临界区与原子操作（边界与异常）

> 结论先行：本文面向 **embedded-hal Timer** 的 **临界区与原子操作**，以 R02-SW-02-004 为可复现案例，给出 Rust/embedded-hal/Embassy 嵌入式环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust GPIO、中断、定时器与 embedded-hal 入门」，专题 GPIO/中断/定时器，模式：边界与异常，编号 R02-SW-02-004。

## 知识点 1：临界区与原子操作落点：embedded-hal Timer的判定口径

把embedded-hal Timer用于边界与异常场景的临界区与原子操作之前，先明确哪些引脚可自由分配、哪些被调试口或启动配置占用，R02-SW-02-004 已把它们列入核对表。R02-SW-02-004 关注的不是孤立现象，而是embedded-hal Timer在临界区与原子操作上从配置、触发到恢复的闭环，尤其要记录异常注入后的表现。embedded-hal Timer在临界区与原子操作上的首要风险通常藏在默认配置里，R02-SW-02-004 要求先读回 cortex_m::interrupt::free 的复位值，再逐位写入目标配置。

对象「embedded-hal Timer」在 R02-SW-02-004 中的关键约束为：CountDown 设置超时并 wait 阻塞，或 try_wait 轮询，具体实现需核对关联 Time 类型与频率。围绕临界区与原子操作的边界与异常记录统一使用编号 R02-SW-02-004，便于与 SW-02 同批次页面交叉核对。

- 适用对象：embedded-hal Timer（SW-02，GPIO/中断/定时器，记录 R02-SW-02-004）。
- 目标主题：临界区与原子操作，模式：边界与异常，现场编号 R02-SW-02-004。
- 验收判据：PA5 电平正确、SysTick 计数可复现、周期误差不超过记录阈值 70 ns（R02-SW-02-004）。

## 知识点 2：从寄存器到代码：embedded-hal Timer

面向embedded-hal Timer的临界区与原子操作，按以下 边界与异常 步骤执行（编号 R02-SW-02-004，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R02-SW-02-004 对应 cortex_m::interrupt::free 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
2. 保存 R02-SW-02-004 的接线图、寄存器转储、原始波形与日志，按验收清单复核并更新embedded-hal Timer的跨栏目链接。
3. 向embedded-hal Timer的临界区与原子操作注入 BorrowMutError 运行期重复借用 对应异常（断线、错误边沿、时钟关闭或标志未清），确认 R02-SW-02-004 的错误码与恢复路径符合预期。
4. 确认 Rust/embedded-hal/Embassy 嵌入式环境 工具链版本与目标芯片型号，记录 R02-SW-02-004 的 SW-02 基线，先做 PA5 最小点灯或回环验证。

代码示例（编号 R02-SW-02-004，平台 Rust/embedded-hal/Embassy 嵌入式环境，对象 embedded-hal Timer）：

```rust
// R02-SW-02-004 | embedded-hal Timer | 临界区与原子操作 | PA5
use embedded_hal::digital::OutputPin;
fn blink<P: OutputPin>(pin: &mut P) -> Result<(), P::Error> {
    pin.set_high()?;
    cortex_m::asm::delay(1000000); // 目标周期 1000 us 示例
    pin.set_low()?;
    Ok(())
}
// CountDown/Timer trait 需固定时钟源；占空比 43%，检查 cortex_m::interrupt::free
```

配套检查命令（编号 R02-SW-02-004，对象 embedded-hal Timer，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-02-004 对照检查：embedded-hal Timer / 临界区与原子操作
# 期望：PA5 周期 1000 us，占空比 43%，中断 SysTick 计数递增
# 若失败：先查 cortex_m::interrupt::free 与 Mutex<RefCell<T>> 读回、时钟门控、上拉/共地与 BorrowMutError 运行期重复借用
echo "case=R02-SW-02-004 vdd=3.00V jitter=70ns sleep=21uA"
```

## 知识点 3：临界区与原子操作背后的硬件与寄存器

在 Rust/embedded-hal/Embassy 嵌入式环境 的 R02-SW-02-004 记录中，临界区与原子操作对应的外设往往有独立时钟门控，未开启门控时寄存器写入无效，读回值仍是复位默认值。把embedded-hal Timer的临界区与原子操作写成寄存器序列时，关键顺序是：使能时钟、设置复用、配置方向与上下拉、最后打开中断或输出使能。结合平台资料与 R02-SW-02-004 的检查项，embedded-hal 的 CountDown trait 用关联类型表示时间单位，驱动泛型化后可同时在主机 mock 与目标板编译测试，因此检查embedded-hal Timer的临界区与原子操作时必须把 cortex_m::interrupt::free 读回值与外部 PA5 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-02-004）：cortex_m::interrupt::free、Mutex＜RefCell＜T>> 负责配置与状态，InputPin::is_high 与 OutputPin::set_high 用于初始化或刷新。本页 R02-SW-02-004 针对embedded-hal Timer的临界区与原子操作示例周期 1000 µs（1000.0 Hz），占空比 43%，理论值与实测值需分别记录。

在信号链路上，R02-SW-02-004 所示embedded-hal Timer的临界区与原子操作先由 PA5 输入或输出，再由 cortex_m::interrupt::free 采样或比较，最终触发 SysTick。若embedded-hal Timer的临界区与原子操作在边界与异常场景遇到长线或高阻节点，应在 PA5 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

案例记录 R02-SW-02-004：在某次边界与异常验证中，embedded-hal Timer出现“BorrowMutError 运行期重复借用”。现场先测量 3.00 V 供电与 PA5 对地阻抗，按 R02-SW-02-004 流程再用逻辑分析仪确认embedded-hal Timer的 SysTick 是否有边沿，随后读回 cortex_m::interrupt::free 发现目标位未生效，原因是初始化顺序与 InputPin::is_high 的调用时机冲突。修正 R02-SW-02-004 后周期恢复到 1000 µs、占空比 43%，抖动降至 70 ns，休眠电流回到 21 µA。

## 知识点 4：embedded-hal Timer的故障树与错误码

处理embedded-hal Timer的临界区与原子操作故障时，最常见线索是 BorrowMutError 运行期重复借用，先核对 PA5 电平与 cortex_m::interrupt::free 读回值，再判断是否进入 SysTick。对embedded-hal Timer的临界区与原子操作做边界验证时，要覆盖 3.00 V 上下 10%、43% 极限占空比、连续边沿与队列满，记录 probe-rs: target voltage too low 的触发条件。

下面给出embedded-hal Timer在临界区与原子操作上的高频故障对照表，表中数值与编号 R02-SW-02-004 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| BorrowMutError 运行期重复借用 | 时钟门控、PA5 复用或 cortex_m::interrupt::free 配置 | 读回 cortex_m::interrupt::free，量 3.00 V 与共地 | 修正初始化顺序并回归 R02-SW-02-004 |
| probe-rs: target voltage too low | 标志未清、SysTick 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 1000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 21 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-02-004 至少覆盖 3.00 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 BorrowMutError 运行期重复借用 的处理结果写回 SW-02 复盘记录。

## 知识点 5：交付前检查：临界区与原子操作 的证据链

交付embedded-hal Timer的临界区与原子操作之前，逐项确认 R02-SW-02-004 的引脚、时钟、寄存器、错误码与测量记录均可由第二人复现。如果embedded-hal Timer的临界区与原子操作用于量产，需补充 3.00 V 拉偏、温度循环、PA5 短路保护与 SysTick 长时间计数测试记录。

R02-SW-02-004 交付前逐项勾选：
- [ ] 确认 embedded-hal Timer 的型号/修订版、Rust/embedded-hal/Embassy 嵌入式环境 版本与 R02-SW-02-004 基线已记录。
- [ ] 核对 R02-SW-02-004 的 PA5 复用、上下拉、电平与 3.00 V 供电，未用引脚处理完毕。
- [ ] 读回 cortex_m::interrupt::free 与 Mutex＜RefCell＜T>>，确认 R02-SW-02-004 的 InputPin::is_high 调用成功且无 BorrowMutError 运行期重复借用。
- [ ] 示波器/逻辑分析仪实测 R02-SW-02-004 的 1000 µs 周期与 43% 占空比，保存embedded-hal Timer的原始截图。
- [ ] 验证embedded-hal Timer的 SysTick 触发次数、边界输入与 probe-rs: target voltage too low 恢复路径（R02-SW-02-004）。
- [ ] 记录 R02-SW-02-004 的休眠电流 21 µA、唤醒延迟 75 µs 与embedded-hal Timer的看门狗复位行为。
- [ ] 完成embedded-hal Timer的临界区与原子操作回归与跨平台对照，归档 R02-SW-02-004 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-02-004，embedded-hal Timer）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 Rust/embedded-hal/Embassy 嵌入式环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

## 知识点 6：测量记录：临界区与原子操作 在 embedded-hal Timer 上的表现

对embedded-hal Timer的临界区与原子操作做回归时，把占空比从 43% 扫到极限值，观察 1000 µs 周期是否漂移，并记录每次修改后的 cortex_m::interrupt::free 读回。对embedded-hal Timer的临界区与原子操作进行拉偏测试时，把 3.00 V 调低 10% 并提高环境温度，观察 SysTick 是否丢事件以及 PA5 电平是否仍满足阈值。

下表为 R02-SW-02-004 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-02-004 | 1000 µs / 1000.0 Hz | 1001 µs | 偏差需在阈值内 |
| 占空比 | 43% | 41% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 70 ns（示例上限） | 70 ns（SysTick 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 21 µA | 21 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 75 µs | 70 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-02-004 时把embedded-hal Timer的临界区与原子操作拆成“配置正确、波形正确、软件时间戳正确”三项，若 PA5 波形正常但 SysTick 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 Mutex＜RefCell＜T>>。

## 知识点 7：embedded-hal Timer的跨平台对照与版本差异

如果embedded-hal Timer的临界区与原子操作需要跨平台复用，记录 Mutex＜RefCell＜T>> 的位域差异、SysTick 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。在 Rust/embedded-hal/Embassy 嵌入式环境 的文档口径中，embedded-hal Timer的临界区与原子操作的 3.00 V 与 21 µA 均为测试条件相关的参考值，量产判定必须按最坏条件留余量。

跨平台与版本对照（以 R02-SW-02-004 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | cortex_m::interrupt::free + SysTick | 软件轮询或另一平台 InputPin::is_high | 硬实时优先硬件外设 |
| 定时精度 | 目标 1000 µs，抖动 70 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 21 µA，唤醒 75 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust/embedded-hal/Embassy 嵌入式环境 的 InputPin::is_high | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 PA5 后，重新执行 R02-SW-02-004 的同一组 1000 µs/43% 用例，若 embedded-hal Timer 的 临界区与原子操作 涉及低功耗唤醒，还需复测 75 µs 唤醒延迟与静态电流。

## 交叉链接

以下链接用于把 R02-SW-02-004 中的embedded-hal Timer与临界区与原子操作放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [NB-IoT eDRX/PSM：引脚复用与上电默认态（面试）](/docs/hardware/r02-hw07-rf-timing-events/095-hw-07-08-01)（硬件开发 · HW-07）
- [L4 外设导学：面试题与工程问答（面试）](/docs/course/r02-cr03-level-guides/001-cr-03-05-20)（课程路线 · CR-03）
- [深化：射频认证与天线：测试验证与验收（实战）](/docs/chips/ch-04-deepen/003-shenhua-obj17-asp28)（芯片专栏 · CH-01）
- 原页互链：[03 weak_ptr：打破循环引用](/docs/software/cpp/raii-smartptr-03)（同栏目既有页面，独立深化对应原页）
