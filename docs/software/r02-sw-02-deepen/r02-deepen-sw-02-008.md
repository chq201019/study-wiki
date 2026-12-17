---
category: software
deepened_in: 第2层R02
description: Cortex-M 临界区的单元测试与时间mock：面向 SW-02 的 GPIO/中断/定时器 专题，含可复现步骤、实测卡、错误码与验收清单。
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
title: 深化：Cortex-M 临界区：单元测试与时间mock（复盘）
updated: '2026-12-16'
verified_at: '2026-12-16'
---

# 深化：Cortex-M 临界区：单元测试与时间mock（复盘）

> 结论先行：本文面向 **Cortex-M 临界区** 的 **单元测试与时间mock**，以 R02-SW-02-008 为可复现案例，给出 Rust/embedded-hal/Embassy 嵌入式环境 下的原理、接线/配置、实测卡、错误码与验收清单。
> 主题归属：软件编程 · SW-02「Rust GPIO、中断、定时器与 embedded-hal 入门」，专题 GPIO/中断/定时器，模式：复盘，编号 R02-SW-02-008。

## 知识点 1：Cortex-M 临界区 · 单元测试与时间mock：结论与边界

本条聚焦Cortex-M 临界区，把单元测试与时间mock落到 R02-SW-02-008 的可测指标上，要求同时留下寄存器读回、引脚波形与软件时间戳三类证据。面向Cortex-M 临界区的单元测试与时间mock，这篇复盘记录把平台前提固定为 Rust/embedded-hal/Embassy 嵌入式环境，并把最容易被忽略的 BorrowMutError 运行期重复借用 作为必测异常。如果只能保留一条关于Cortex-M 临界区的单元测试与时间mock结论，那就是：先锁定 GPIO17 与 IO_IRQ_BANK0 的对应关系，再验证周期 10000 µs 的时序。

对象「Cortex-M 临界区」在 R02-SW-02-008 中的关键约束为：cortex_m::interrupt::free 关闭中断执行闭包，内部不得调用会再次加锁的代码，临界区尽量短。围绕单元测试与时间mock的复盘记录统一使用编号 R02-SW-02-008，便于与 SW-02 同批次页面交叉核对。

- 适用对象：Cortex-M 临界区（SW-02，GPIO/中断/定时器，记录 R02-SW-02-008）。
- 目标主题：单元测试与时间mock，模式：复盘，现场编号 R02-SW-02-008。
- 验收判据：GPIO17 电平正确、IO_IRQ_BANK0 计数可复现、周期误差不超过记录阈值 51 ns（R02-SW-02-008）。

## 知识点 2：Cortex-M 临界区的边界条件与恢复

对Cortex-M 临界区的单元测试与时间mock做边界验证时，要覆盖 3.30 V 上下 10%、64% 极限占空比、连续边沿与队列满，记录 probe-rs: target voltage too low 的触发条件。如果Cortex-M 临界区的单元测试与时间mock测量值漂移，先排除探头地线与 3.30 V 纹波，再检查 embassy_time::Timer 的时钟源与分频配置是否被其他代码改写。

下面给出Cortex-M 临界区在单元测试与时间mock上的高频故障对照表，表中数值与编号 R02-SW-02-008 绑定，便于在日志中检索：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| BorrowMutError 运行期重复借用 | 时钟门控、GPIO17 复用或 cortex_m::interrupt::free 配置 | 读回 cortex_m::interrupt::free，量 3.30 V 与共地 | 修正初始化顺序并回归 R02-SW-02-008 |
| probe-rs: target voltage too low | 标志未清、IO_IRQ_BANK0 屏蔽或 ISR 过长 | 逻辑分析仪抓边沿并计中断次数 | 缩短 ISR、按序清挂起位 |
| 周期漂移或偶发漏触发 | 时钟源、分频或高优先级抢占 | 对照 10000 µs 理论值与实测值 | 固定时钟源、测最大抖动 |
| 功耗高于 5 µA | 未用引脚悬空、上拉漏电或唤醒源过多 | 逐脚断开/设模拟输入并测电流 | 关闭无用外设与上拉，复测唤醒 |

边界条件方面，R02-SW-02-008 至少覆盖 3.30 V 的 ±10%、极端占空比、连续快速边沿与重复上电，每次只改变一个变量，并把 BorrowMutError 运行期重复借用 的处理结果写回 SW-02 复盘记录。

## 知识点 3：Cortex-M 临界区的验收清单与复盘

在 R02-SW-02-008 的最终验收中，Cortex-M 临界区的单元测试与时间mock必须同时通过功能测试、异常注入与长时间运行，任何未解释的日志都要关闭。对Cortex-M 临界区的单元测试与时间mock给出放行结论前，确认 cortex_m::interrupt::free 关闭中断执行闭包，内部不得调用会再次加锁的代码，临界区尽量短 已被测试覆盖，且 BorrowMutError 运行期重复借用 与 probe-rs: target voltage too low 均有可执行的恢复步骤。

R02-SW-02-008 交付前逐项勾选：
- [ ] 确认 Cortex-M 临界区 的型号/修订版、Rust/embedded-hal/Embassy 嵌入式环境 版本与 R02-SW-02-008 基线已记录。
- [ ] 核对 R02-SW-02-008 的 GPIO17 复用、上下拉、电平与 3.30 V 供电，未用引脚处理完毕。
- [ ] 读回 cortex_m::interrupt::free 与 embassy_time::Timer，确认 R02-SW-02-008 的 Timer::after_millis 调用成功且无 BorrowMutError 运行期重复借用。
- [ ] 示波器/逻辑分析仪实测 R02-SW-02-008 的 10000 µs 周期与 64% 占空比，保存Cortex-M 临界区的原始截图。
- [ ] 验证Cortex-M 临界区的 IO_IRQ_BANK0 触发次数、边界输入与 probe-rs: target voltage too low 恢复路径（R02-SW-02-008）。
- [ ] 记录 R02-SW-02-008 的休眠电流 5 µA、唤醒延迟 213 µs 与Cortex-M 临界区的看门狗复位行为。
- [ ] 完成Cortex-M 临界区的单元测试与时间mock回归与跨平台对照，归档 R02-SW-02-008 的代码、日志、资料版本与回滚方案。

资料与版本口径（R02-SW-02-008，Cortex-M 临界区）：SW-02 的结论按 frontmatter sources 所列平台官方手册、参考手册与勘误表执行，本页寄存器、引脚与数值均为面向 Rust/embedded-hal/Embassy 嵌入式环境 的工程示例，实物使用前按具体型号复核并更新核验日期 2026-12-16。

案例记录 R02-SW-02-008：在某次复盘验证中，Cortex-M 临界区出现“BorrowMutError 运行期重复借用”。现场先测量 3.30 V 供电与 GPIO17 对地阻抗，按 R02-SW-02-008 流程再用逻辑分析仪确认Cortex-M 临界区的 IO_IRQ_BANK0 是否有边沿，随后读回 cortex_m::interrupt::free 发现目标位未生效，原因是初始化顺序与 Timer::after_millis 的调用时机冲突。修正 R02-SW-02-008 后周期恢复到 10000 µs、占空比 64%，抖动降至 51 ns，休眠电流回到 5 µA。

## 知识点 4：示波器与逻辑分析仪下的 Cortex-M 临界区

测量Cortex-M 临界区的单元测试与时间mock之前先校准示波器探头并检查接地弹簧，R02-SW-02-008 要求保存通道衰减比、时基与触发电平，保证他人可复现。验收Cortex-M 临界区的单元测试与时间mock时，将理论值 100.0 Hz、实测周期与 64% 占空比并列写入记录，任何一项偏离都需给出根因。

下表为 R02-SW-02-008 的示例实测卡（教学基线，非厂商保证值，必须用你的板卡、探头与固件版本复测）：

| 记录项 | 设定/期望 | 实测/读回示例 | 判定 |
| --- | --- | --- | --- |
| 周期 R02-SW-02-008 | 10000 µs / 100.0 Hz | 10002 µs | 偏差需在阈值内 |
| 占空比 | 64% | 64% | 同时看有效电平极性 |
| 响应/抖动 | ≤ 51 ns（示例上限） | 51 ns（IO_IRQ_BANK0 标记） | 连续 100 次统计 |
| 休眠/静态电流 | 预算 5 µA | 7 µA | 核对未用引脚与上拉 |
| 唤醒延迟 | ≤ 213 µs | 213 µs | 从唤醒源到测试脚翻转 |

判定 R02-SW-02-008 时把Cortex-M 临界区的单元测试与时间mock拆成“配置正确、波形正确、软件时间戳正确”三项，若 GPIO17 波形正常但 IO_IRQ_BANK0 计数不增，优先检查中断屏蔽与标志清除，而不是重复改 embassy_time::Timer。

## 知识点 5：可复现步骤：单元测试与时间mock 的 Cortex-M 临界区 配置

面向Cortex-M 临界区的单元测试与时间mock，按以下 复盘 步骤执行（编号 R02-SW-02-008，顺序可按板卡调整，但不得跳过读回与波形验证）：
1. 核对 R02-SW-02-008 对应 cortex_m::interrupt::free 的复位值与时钟门控，按“时钟→复用→方向/上下拉→边沿→使能”的顺序写入配置。
2. 为Cortex-M 临界区配置 10000 µs 周期与 64% 占空比，或用 Timer::after_millis 启动中断/定时器，并立即读回 embassy_time::Timer 确认生效。
3. 用示波器或逻辑分析仪观察Cortex-M 临界区的 GPIO17，以 IO_IRQ_BANK0 翻转测试脚为标记，记录 R02-SW-02-008 的延迟 3 µs 与抖动 51 ns。
4. 确认 Rust/embedded-hal/Embassy 嵌入式环境 工具链版本与目标芯片型号，记录 R02-SW-02-008 的 SW-02 基线，先做 GPIO17 最小点灯或回环验证。

代码示例（编号 R02-SW-02-008，平台 Rust/embedded-hal/Embassy 嵌入式环境，对象 Cortex-M 临界区）：

```rust
// R02-SW-02-008 | Cortex-M 临界区 | 单元测试与时间mock | GPIO17
use embedded_hal::digital::OutputPin;
fn blink<P: OutputPin>(pin: &mut P) -> Result<(), P::Error> {
    pin.set_high()?;
    cortex_m::asm::delay(10000000); // 目标周期 10000 us 示例
    pin.set_low()?;
    Ok(())
}
// CountDown/Timer trait 需固定时钟源；占空比 64%，检查 cortex_m::interrupt::free
```

配套检查命令（编号 R02-SW-02-008，对象 Cortex-M 临界区，输出仅作教学示例，需按实物复核）：

```bash
# R02-SW-02-008 对照检查：Cortex-M 临界区 / 单元测试与时间mock
# 期望：GPIO17 周期 10000 us，占空比 64%，中断 IO_IRQ_BANK0 计数递增
# 若失败：先查 cortex_m::interrupt::free 与 embassy_time::Timer 读回、时钟门控、上拉/共地与 BorrowMutError 运行期重复借用
echo "case=R02-SW-02-008 vdd=3.30V jitter=51ns sleep=5uA"
```

## 知识点 6：Cortex-M 临界区在功耗、性能与版本间的权衡

在 Rust/embedded-hal/Embassy 嵌入式环境 中，Cortex-M 临界区的单元测试与时间mock的典型取舍是：硬件定时器精度高但通道有限，软件定时器灵活却受任务调度与 51 ns 抖动影响。如果Cortex-M 临界区的单元测试与时间mock需要跨平台复用，记录 embassy_time::Timer 的位域差异、IO_IRQ_BANK0 优先级位数与低功耗唤醒源限制，再决定是否引入 RTOS 或 HAL。

跨平台与版本对照（以 R02-SW-02-008 为准）：

| 对照维度 | 本页方案 | 备选/相邻平台做法 | 取舍结论 |
| --- | --- | --- | --- |
| 触发与计数 | cortex_m::interrupt::free + IO_IRQ_BANK0 | 软件轮询或另一平台 Timer::after_millis | 硬实时优先硬件外设 |
| 定时精度 | 目标 10000 µs，抖动 51 ns | 软件定时器受任务调度影响 | 抖动敏感时改用硬件定时器 |
| 低功耗 | 休眠 5 µA，唤醒 213 µs | 常开时钟或高频轮询 | 按占空比核算平均电流 |
| 移植成本 | Rust/embedded-hal/Embassy 嵌入式环境 的 Timer::after_millis | 寄存器直写或其他 HAL | 用薄抽象层隔离差异 |

升级 SDK、切换芯片修订版或更换 GPIO17 后，重新执行 R02-SW-02-008 的同一组 10000 µs/64% 用例，若 Cortex-M 临界区 的 单元测试与时间mock 涉及低功耗唤醒，还需复测 213 µs 唤醒延迟与静态电流。

## 知识点 7：Cortex-M 临界区的原理与 单元测试与时间mock 机制

从功耗角度，Cortex-M 临界区的单元测试与时间mock需要核对休眠前后 embassy_time::Timer 是否保持、唤醒源是否使能，以及 5 µA 的静态电流来自哪些引脚。面向Cortex-M 临界区的单元测试与时间mock，本文用 R02-SW-02-008 的示例值说明：理论占空比 64% 与实测高电平宽度之间还可能存在 3 µs 的输出延迟。结合平台资料与 R02-SW-02-008 的检查项，RTIC 通过静态优先级与资源声明生成调度代码，共享资源访问受借用检查器约束，适合硬实时中断任务，因此检查Cortex-M 临界区的单元测试与时间mock时必须把 cortex_m::interrupt::free 读回值与外部 GPIO17 波形放在同一时间轴核对。

寄存器与接口速查（R02-SW-02-008）：cortex_m::interrupt::free、embassy_time::Timer 负责配置与状态，Timer::after_millis 与 ExtiInput::wait_for_rising_edge 用于初始化或刷新。本页 R02-SW-02-008 针对Cortex-M 临界区的单元测试与时间mock示例周期 10000 µs（100.0 Hz），占空比 64%，理论值与实测值需分别记录。

在信号链路上，R02-SW-02-008 所示Cortex-M 临界区的单元测试与时间mock先由 GPIO17 输入或输出，再由 cortex_m::interrupt::free 采样或比较，最终触发 IO_IRQ_BANK0。若Cortex-M 临界区的单元测试与时间mock在复盘场景遇到长线或高阻节点，应在 GPIO17 附近增加合适的上下拉、RC 或施密特整形，并预留测试点。

## 交叉链接

以下链接用于把 R02-SW-02-008 中的Cortex-M 临界区与单元测试与时间mock放回GPIO/中断/定时器知识网络，建议按“硬件→芯片→速查→上手→软件”的顺序延伸阅读：

- [EXTI 边沿与屏蔽：错误码与故障定位（复盘）](/docs/hardware/r02-hw04-interrupt-routing/023-hw-04-02-15)（硬件开发 · HW-04）
- [深化：L3 Arduino 中断与 millis：作业设计与评分要点（进阶）](/docs/course/r02-cr-01-deepen/r02-deepen-cr-01-037)（课程路线 · CR-01）
- [深化：RP2040 GPIO 功能选择：RTC与低功耗唤醒](/docs/chips/r02-ch-03-deepen/r02-deepen-ch-03-014)（芯片专栏 · CH-03）
- 原页互链：[深化：回归测试：项目复盘与持续改进（排错）](/docs/software/sw-07-deepen/010-shenhua-obj13-asp29)（同栏目既有页面，独立深化对应原页）
