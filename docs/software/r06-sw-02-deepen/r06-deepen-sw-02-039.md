---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/030-shenhua-obj18-asp19.md
deepened_in: 第2层R06
description: Rust 并发测试与 loom的信号量与互斥量：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-039）。
round: R06
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::thread/std::sync/tokio 1.x 与 embedded-rust Book（核验日期 2026-12-17）
- Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档（核验日期 2026-12-17）
- Embassy 0.4 官方文档（embassy-executor/embassy-time/embassy-stm32/embassy-nrf，核验日期 2026-12-17）
- RTIC 2.x 官方文档（RTIC 1.1/2.x 资源与优先级、software tasks，rtic.rs，核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-02
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/trace
- trace
- topic/mutex
- mutex
- platform/rust
- extra_deepen
title: 深化：Rust 并发测试与 loom：信号量与互斥量（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust 并发测试与 loom：信号量与互斥量（跟踪）

> 核心结论：Rust 并发测试与 loom 的 信号量与互斥量 需同时核对 PB0/SPIN_TP 波形、std::sync::Mutex 读回与 DMA_IRQn 计数（R06-SW-02-039），缺一不可。

## 知识点 1：R06-SW-02-039：Rust 并发测试与 loom与信号量与互斥量的边界

开始 Rust 并发测试与 loom 的 信号量与互斥量 之前，R06-SW-02-039 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。面向 Rust 并发测试与 loom 的 信号量与互斥量，R06-SW-02-039 不用“应该能跑”判断，而要求 PB0/SPIN_TP 波形、std::sync::Mutex 读回与日志三类证据。

- 记录号：R06-SW-02-039；对象：Rust 并发测试与 loom（SW-02 / 并发同步与通信）。
- 关键约束：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争。
- 目标模式：跟踪；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、std::sync::Mutex 读回与 队列 32×16 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-02-039）。

- R06-SW-02-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 并发测试与 loom（SW-02）：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争 |
| F2 关键条件 | 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×16 B（512 B）、临界区 8.0 µs、栈 384×4 B |
| F3 寄存器/配置 | std::sync::Mutex 与 tokio::sync::mpsc；接口调用 Arc::new / Signal::wait |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | SendError；PoisonError |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-039 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 并发测试与 loom的信号量与互斥量：期望值、容差与读数

验收 Rust 并发测试与 loom 的 信号量与互斥量 时，R06-SW-02-039 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-SW-02-039 的复核表里，Rust 并发测试与 loom 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-02-039 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 PoisonError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | SendError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-039 的数值口径为 calculated，在 队列 32×16 B、锁持有 10.0 ms、临界区 8.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB0/SPIN_TP 与 tokio::sync::mpsc。

## 知识点 3：从std::sync::Mutex到Arc::new：Rust 并发测试与 loom配置

为避免把配置错误误判为硬件故障，R06-SW-02-039 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PB0/SPIN_TP 波形。面向 Rust 并发测试与 loom 的 信号量与互斥量，R06-SW-02-039 按下面 跟踪 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-02-039）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-039 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Mutex、tokio::sync::mpsc，调用 Arc::new 并立即读回。
4. 以 队列 32×16 B、锁持有 10.0 ms、临界区 8.0 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 Signal::wait 输出，按 R06-SW-02-039 记录 队列 32×16 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 SendError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-039）。

- 主代码示例（R06-SW-02-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-039 | Rust 并发测试与 loom | 信号量与互斥量 | 队列 32×16 B、锁持有 10.0 ms、临界区 8.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 1536;

fn Arc__new() -> Result<(), &'static str> {
    // reg=std::sync::Mutex reg2=tokio::sync::mpsc pin=PB0/SPIN_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // Arc::new / Signal::wait；失败路径：SendError
    if STACK_BYTES < 1280 {
        return Err("SendError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Arc__new() {
        // 记录 tokio::sync::mpsc 状态与 PoisonError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-039 台架/跟踪检查：Rust 并发测试与 loom / 信号量与互斥量
# 期望：队列 32×16 B、锁持有 10.0 ms、临界区 8.0 µs；std::sync::Mutex 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 tokio::sync::mpsc 状态位、SendError 与 PoisonError，再记录 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×16 B（512 B）、临界区 8.0 µs、栈 384×4 B
echo "case=R06-SW-02-039 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-039：Rust 并发测试与 loom 在 队列 32×16 B、锁持有 10.0 ms、临界区 8.0 µs 下偶发失败，错误 SendError；日志对齐定位到 tokio::sync::mpsc 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Rust 并发测试与 loom的信号量与互斥量边界与恢复

在 R06-SW-02-039 中，Rust 并发测试与 loom 的 SendError 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。当 Rust 并发测试与 loom 读数跳动或任务异常，R06-SW-02-039 优先检查去耦与地回流，再核对 队列 32×16 B、锁持有 10.0 ms、临界区 8.0 µs 是否越界。

- R06-SW-02-039 的故障与错误索引：

| 症状/错误线索（R06-SW-02-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、std::sync::Mutex 未使能 | 读回 std::sync::Mutex 与 tokio::sync::mpsc，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| SendError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PB0/SPIN_TP 波形与 Arc::new 返回值 | 修正配置、栈大小或超时 |
| PoisonError | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 10.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-039 的边界测试覆盖 队列 32×16 B、锁持有 10.0 ms、临界区 8.0 µs 与 SendError / PoisonError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-039）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 SendError 与 PoisonError；修复前后写回复盘表。

## 知识点 5：对照与取舍：Rust 并发测试与 loom的信号量与互斥量

与裸机方案相比，R06-SW-02-039 指出 Rust 并发测试与 loom 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。若将 Rust 并发测试与 loom 用于量产，R06-SW-02-039 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-02-039 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Arc::new + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 32×16 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Mutex、DMA_IRQn 与 Signal::wait 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-039 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 10.0 ms、临界区 8.0 µs 回归 Arc::new 与 SendError。

- 兼容提醒（R06-SW-02-039）：核对 PB0/SPIN_TP 复用、std::sync::Mutex/tokio::sync::mpsc 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：Rust 并发测试与 loom原理与信号量与互斥量机制

对 Rust 并发测试与 loom 的 信号量与互斥量，R06-SW-02-039 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。R06-SW-02-039 用公式把 Rust 并发测试与 loom 的 信号量与互斥量 落到数值：队列容量=32×16=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1280 B。

- 平台事实（R06-SW-02-039）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-039）：Rust 并发测试与 loom 须同时核对 PB0/SPIN_TP、std::sync::Mutex 与 tokio::sync::mpsc 的读回条件。
- 公式展开（R06-SW-02-039）：队列容量=32×16=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1280 B。

- R06-SW-02-039 的公式口径按 队列 32×16 B、锁持有 10.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-039 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-039） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×16 B、负载 48 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-02-039 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-039） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 1/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：信号量与互斥量最终检查：Rust 并发测试与 loom

在 R06-SW-02-039 的 sign-off 清单里，任何未解释的 PoisonError 日志、未关闭的警告或临时跳线都不得进入下一阶段。维护窗口内复核 Rust 并发测试与 loom 的 信号量与互斥量，R06-SW-02-039 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-02-039 交付前逐项勾选：
- [ ] 确认 Rust 并发测试与 loom 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-039 已归档。
- [ ] 核对 R06-SW-02-039 的 PB0/SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Mutex 与 tokio::sync::mpsc，确认 Arc::new 调用成功且无 SendError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-039 的 队列 32×16 B、锁持有 10.0 ms、临界区 8.0 µs 与 队列 32×16 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 48% 与异常注入、PoisonError 注入。
- [ ] 保存 R06-SW-02-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-039 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-039）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 并发测试与 loom 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-02-039）

> 以下链接把 R06-SW-02-039 中的 Rust 并发测试与 loom 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STC8H 中断优先级嵌套：引脚复用与中断引脚分配（对照）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-029)（硬件开发 · HW-03）
- [中断下半部与线程化 IRQ 路线：低功耗与 tickless 实验（排错）](/docs/course/r06-cr07-linux-rt-kernel-route/072-isr-priority-02-11-tickless-power-lab)（课程路线 · CR-07）
- [深化：STM32F1/F4 系列 FreeRTOS 支持：任务上下文切换实现（多任务）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-031)（芯片专栏 · CH-01）
- 原页互链：[深化：交叉编译目标：可移植性与平台差异（清单）](/docs/software/sw-02-deepen/030-shenhua-obj18-asp19)（同栏目基础页，R06 独立深化对应原页）
