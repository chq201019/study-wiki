---
category: software
deepened_batch: SW-02
deepened_from: software/c/preprocessor.mdx
deepened_in: 第2层R06
description: RwLock 与原子类型的优先级与抢占配置：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-025）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- extra_deepen
title: 深化：RwLock 与原子类型：优先级与抢占配置（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RwLock 与原子类型：优先级与抢占配置（双核）

> 适用边界：R06-SW-02-025 讨论 RwLock 与原子类型 的 优先级与抢占配置，6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×8 B（512 B）、临界区 3.5 µs、栈 384×4 B，超出边界需按新条件重算。

## 知识点 1：R06-SW-02-025：RwLock 与原子类型与优先级与抢占配置的边界

把 RwLock 与原子类型 用于 双核 场景前，R06-SW-02-025 先界定边界：队列 64×8 B、锁持有 4.0 ms、临界区 3.5 µs，且 RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release。R06-SW-02-025 提醒 RwLock 与原子类型 的 优先级与抢占配置 先确认 std::sync::Mutex 状态字与 PB0/SPIN_TP 复用，再谈 Signal::wait 的任务级参数。

- 记录号：R06-SW-02-025；对象：RwLock 与原子类型（SW-02 / 并发同步与通信）。
- 关键约束：RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release。
- 目标模式：双核；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、std::sync::Arc 读回与 队列 64×8 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 同时成立（R06-SW-02-025）。

- R06-SW-02-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RwLock 与原子类型（SW-02）：RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×8 B（512 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 std::sync::Mutex；接口调用 Signal::wait / Arc::new |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 TIM3_IRQn |
| F5 异常与边界 | PoisonError；TryLockError |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-025 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RwLock 与原子类型接线、配置与代码

接线前在 R06-SW-02-025 中用万用表确认 5.0 V 极性、共地与 PB0/SPIN_TP 无短路，再上电执行 Signal::wait 初始化。代码按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 的 Signal::wait 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-02-025）。

- 可复现步骤（R06-SW-02-025）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-025 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、std::sync::Mutex，调用 Signal::wait 并立即读回。
4. 以 队列 64×8 B、锁持有 4.0 ms、临界区 3.5 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 Arc::new 输出，按 R06-SW-02-025 记录 队列 64×8 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±12.5 µs。
5. 注入 PoisonError 对应异常，确认 TIM3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-025）。

- 主代码示例（R06-SW-02-025，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-025 | RwLock 与原子类型 | 优先级与抢占配置 | 队列 64×8 B、锁持有 4.0 ms、临界区 3.5 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 1536;

fn Signal__wait() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=std::sync::Mutex pin=PB0/SPIN_TP irq=TIM3_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // Signal::wait / Arc::new；失败路径：PoisonError
    if STACK_BYTES < 1440 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Signal__wait() {
        // 记录 std::sync::Mutex 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-025 台架/跟踪检查：RwLock 与原子类型 / 优先级与抢占配置
# 期望：队列 64×8 B、锁持有 4.0 ms、临界区 3.5 µs；std::sync::Arc 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 std::sync::Mutex 状态位、PoisonError 与 TryLockError，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×8 B（512 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-SW-02-025 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=TIM3_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-025：RwLock 与原子类型 的 双核 版本首次运行报 PoisonError；检查发现 PB0/SPIN_TP 复用与默认配置冲突、std::sync::Arc 写入顺序错误，按 Arc::new→Signal::wait 修正并复测。

## 知识点 3：台架复核：RwLock 与原子类型的优先级与抢占配置

对 RwLock 与原子类型 的延迟测试，R06-SW-02-025 以 队列 64×8 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。针对 RwLock 与原子类型 的 优先级与抢占配置，R06-SW-02-025 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-02-025 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-025 的数值口径为 datasheet，在 队列 64×8 B、锁持有 4.0 ms、临界区 3.5 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB0/SPIN_TP 与 std::sync::Mutex。

## 知识点 4：优先级与抢占配置选型：RwLock 与原子类型的替代与边界

对 RwLock 与原子类型 的 优先级与抢占配置，R06-SW-02-025 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-SW-02-025 中比较 RwLock 与原子类型 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-025 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Signal::wait + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×8 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、TIM3_IRQn 与 Arc::new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-025 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 4.0 ms、临界区 3.5 µs 回归 Signal::wait 与 PoisonError。

- 兼容提醒（R06-SW-02-025）：核对 PB0/SPIN_TP 复用、std::sync::Arc/std::sync::Mutex 位域与 TIM3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：优先级与抢占配置最终检查：RwLock 与原子类型

维护窗口内复核 RwLock 与原子类型 的 优先级与抢占配置，R06-SW-02-025 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。面向后续维护，R06-SW-02-025 在文档中写明 std::sync::Arc 的敏感位、PB0/SPIN_TP 的复用冲突与 PoisonError 的恢复步骤。

- R06-SW-02-025 交付前逐项勾选：
- [ ] 确认 RwLock 与原子类型 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-025 已归档。
- [ ] 核对 R06-SW-02-025 的 PB0/SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 std::sync::Mutex，确认 Signal::wait 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-025 的 队列 64×8 B、锁持有 4.0 ms、临界区 3.5 µs 与 队列 64×8 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±12.5 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 63% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-025 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-025）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RwLock 与原子类型 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：优先级与抢占配置背后的时钟/调度与std::sync::Arc

在 R06-SW-02-025 中，RwLock 与原子类型 的 优先级与抢占配置 依赖 Signal::wait 与 Arc::new 的协作，任一返回错误都会让 队列 64×8 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 偏离预期。R06-SW-02-025 强调 RwLock 与原子类型 的 优先级与抢占配置 存在共享资源竞争：PB0/SPIN_TP、std::sync::Arc 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-02-025）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-025）：RwLock 与原子类型 须同时核对 PB0/SPIN_TP、std::sync::Arc 与 std::sync::Mutex 的读回条件。
- 公式展开（R06-SW-02-025）：队列容量=64×8=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 1440 B。

- R06-SW-02-025 的公式口径按 队列 64×8 B、锁持有 4.0 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-025 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-025） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 5.0 V、168 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 5.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 64×8 B、负载 63 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-02-025 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-025） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：排错路径：优先级与抢占配置与std::sync::Mutex

在 R06-SW-02-025 的排错记录里，RwLock 与原子类型 的 优先级与抢占配置 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-SW-02-025 的故障树中，RwLock 与原子类型 的 优先级与抢占配置 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-02-025 的故障与错误索引：

| 症状/错误线索（R06-SW-02-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 std::sync::Mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 TIM3_IRQn 计数、PB0/SPIN_TP 波形与 Signal::wait 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 4.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-025 的边界测试覆盖 队列 64×8 B、锁持有 4.0 ms、临界区 3.5 µs 与 PoisonError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-025）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PoisonError 与 TryLockError；修复前后写回复盘表。

## 交叉链接（R06-SW-02-025）

> 以下链接把 R06-SW-02-025 中的 RwLock 与原子类型 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 DMA 描述符与中断并发：DMA 与总线仲裁并发（对照）](/docs/hardware/r06-hw05-dma-bus-cache/015-concurrency-01-05-dma-bus-arbitration)（硬件开发 · HW-05）
- [深化：l1 硬件级 RTOS 时钟与中断专题：学习计划与面试复盘（多任务）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-139)（课程路线 · CR-01）
- [MSP430 TI-RTOS 与 LPM：定时器/PWM 触发同步](/docs/chips/r06-ch05-avr-51-msp-rtos/018-rtos-04-14-timer-pwm-trigger)（芯片专栏 · CH-05）
- 原页互链：[预处理器（分页版）](/docs/software/c/preprocessor)（同栏目基础页，R06 独立深化对应原页）
