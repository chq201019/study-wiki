---
category: software
description: RwLock 与原子类型的优先级继承与反转规避：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-071）。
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
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- new
title: RwLock 与原子类型：优先级继承与反转规避（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RwLock 与原子类型：优先级继承与反转规避（双核）

> 结论先行：R06-SW-02-071 面向 **RwLock 与原子类型** 的 **优先级继承与反转规避**，在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上用 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：RwLock 与原子类型的优先级继承与反转规避（R06-SW-02-071）

把 RwLock 与原子类型 用于 双核 场景前，R06-SW-02-071 先界定边界：队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs，且 RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release。在 双核 阶段处理 RwLock 与原子类型 的 优先级继承与反转规避，R06-SW-02-071 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-02-071；对象：RwLock 与原子类型（SW-02 / 并发同步与通信）。
- 关键约束：RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release。
- 目标模式：双核；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA6/MUTEX_TP 波形、std::sync::Arc 读回与 队列 64×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±5.0 µs 同时成立（R06-SW-02-071）。

- R06-SW-02-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RwLock 与原子类型（SW-02）：RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release |
| F2 关键条件 | 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×32 B（2048 B）、临界区 3.5 µs、栈 128×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 std::sync::Mutex；接口调用 Mutex::lock / Signal::wait |
| F4 引脚/通道 | PA6/MUTEX_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | TryLockError；PoisonError |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-071 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：优先级继承与反转规避的另一种实现

在 R06-SW-02-071 中比较 RwLock 与原子类型 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。从选型看，R06-SW-02-071 认为 RwLock 与原子类型 适合 双核 场景的前提是 RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release；条件变化需重算 队列 64×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±5.0 µs 余量。

- R06-SW-02-071 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Mutex::lock + PA6/MUTEX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、DMA_IRQn 与 Signal::wait 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-071 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs 回归 Mutex::lock 与 TryLockError。

- 兼容提醒（R06-SW-02-071）：核对 PA6/MUTEX_TP 复用、std::sync::Arc/std::sync::Mutex 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：从std::sync::Arc看RwLock 与原子类型的优先级继承与反转规避

在 R06-SW-02-071 中，RwLock 与原子类型 的 优先级继承与反转规避 依赖 Mutex::lock 与 Signal::wait 的协作，任一返回错误都会让 队列 64×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±5.0 µs 偏离预期。R06-SW-02-071 给出的 RwLock 与原子类型 关键条件是 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-02-071）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-071）：RwLock 与原子类型 须同时核对 PA6/MUTEX_TP、std::sync::Arc 与 std::sync::Mutex 的读回条件。
- 公式展开（R06-SW-02-071）：队列容量=64×32=2048 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 320 B。

- R06-SW-02-071 的公式口径按 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-071 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-071） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 1.8 V、400 MHz、tick 200 Hz（5000 µs）、优先级 5/7、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 4.0 ms、临界区 3.5 µs、队列 64×32 B、负载 57 %、看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-02-071 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-071） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 5/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：代码路径：RwLock 与原子类型的优先级继承与反转规避

对 RwLock 与原子类型 的 优先级继承与反转规避，R06-SW-02-071 建议先单步运行到 Signal::wait 前后，确认 DMA_IRQn 计数与 std::sync::Arc 读回一致。接线前在 R06-SW-02-071 中用万用表确认 1.8 V 极性、共地与 PA6/MUTEX_TP 无短路，再上电执行 Mutex::lock 初始化。

- 可复现步骤（R06-SW-02-071）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-071 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA6/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、std::sync::Mutex，调用 Mutex::lock 并立即读回。
4. 以 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs 条件触发测试，保存 PA6/MUTEX_TP 波形或日志与 Signal::wait 输出，按 R06-SW-02-071 记录 队列 64×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±5.0 µs。
5. 注入 TryLockError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-071）。

- 主代码示例（R06-SW-02-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-071 | RwLock 与原子类型 | 优先级继承与反转规避 | 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 5;
const STACK_BYTES: usize = 512;

fn Mutex__lock() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=std::sync::Mutex pin=PA6/MUTEX_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // Mutex::lock / Signal::wait；失败路径：TryLockError
    if STACK_BYTES < 320 {
        return Err("TryLockError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Mutex__lock() {
        // 记录 std::sync::Mutex 状态与 PoisonError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-071 台架/跟踪检查：RwLock 与原子类型 / 优先级继承与反转规避
# 期望：队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs；std::sync::Arc 读回与写入一致，PA6/MUTEX_TP 波形/电平正常
# 若失败：先查 std::sync::Mutex 状态位、TryLockError 与 PoisonError，再记录 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×32 B（2048 B）、临界区 3.5 µs、栈 128×4 B
echo "case=R06-SW-02-071 batch=SW-02 topic=concurrency pin=PA6/MUTEX_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-071：双核 验证中 RwLock 与原子类型 触发“TryLockError”；现场先量 1.8 V 与 PA6/MUTEX_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 DMA_IRQn 与日志，读回 std::sync::Arc 发现配置位未生效，修正后恢复 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs。

## 知识点 5：RwLock 与原子类型的双核证据链与复盘（R06-SW-02-071）

如果 RwLock 与原子类型 涉及低功耗或故障安全，R06-SW-02-071 放行前额外确认唤醒源、看门狗超时与调试口锁定。把 RwLock 与原子类型 交接给团队时，R06-SW-02-071 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本与 2026-12-17 核验日期。

- R06-SW-02-071 交付前逐项勾选：
- [ ] 确认 RwLock 与原子类型 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-071 已归档。
- [ ] 核对 R06-SW-02-071 的 PA6/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 std::sync::Mutex，确认 Mutex::lock 调用成功且无 TryLockError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-071 的 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs 与 队列 64×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±5.0 µs。
- [ ] 完成 双核 边界测试：1.8 V 拉偏、负载 57% 与异常注入、PoisonError 注入。
- [ ] 保存 R06-SW-02-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-071 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-071）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RwLock 与原子类型 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RwLock 与原子类型的双核台架与判据

在 R06-SW-02-071 的台架记录中，RwLock 与原子类型 的 优先级继承与反转规避 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 RwLock 与原子类型 的 优先级继承与反转规避 做稳定性测试，R06-SW-02-071 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-02-071 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 PoisonError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | TryLockError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-071 的数值口径为 calculated，在 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA6/MUTEX_TP 与 std::sync::Mutex。

## 知识点 7：RwLock 与原子类型故障树与优先级继承与反转规避错误码

排查 RwLock 与原子类型 的 优先级继承与反转规避 死锁时，R06-SW-02-071 记录任务等待链与持锁任务，并检查超时返回值 PoisonError。如果 RwLock 与原子类型 在低功耗唤醒后失效，R06-SW-02-071 检查 std::sync::Arc 是否掉电复位、时钟是否稳定与 PA6/MUTEX_TP 电平。

- R06-SW-02-071 的故障与错误索引：

| 症状/错误线索（R06-SW-02-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/MUTEX_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 std::sync::Mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TryLockError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PA6/MUTEX_TP 波形与 Mutex::lock 返回值 | 修正配置、栈大小或超时 |
| PoisonError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-071 的边界测试覆盖 队列 64×32 B、锁持有 4.0 ms、临界区 3.5 µs 与 TryLockError / PoisonError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-071）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 TryLockError 与 PoisonError；修复前后写回复盘表。

## 交叉链接（R06-SW-02-071）

> 以下链接把 R06-SW-02-071 中的 RwLock 与原子类型 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 NVIC 与中断延迟：内核供电域与实时响应（对照）](/docs/hardware/r06-hw03-irq-priority-nesting/082-isr-priority-04-01-core-power-domain)（硬件开发 · HW-03）
- [SWD/SWO 与调试接口路线：优先级数值与公式（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/020-isr-priority-03-05-priority-formula)（课程路线 · CR-05）
- [ESP32-H2/P4 中断与多核：调试与 ETM/SWO 支持（缓存）](/docs/chips/r06-ch02-esp-freertos/008-isr-priority-05-16-debug-trace-support)（芯片专栏 · CH-02）
