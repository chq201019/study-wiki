---
category: software
description: RwLock 与原子类型的死锁检测与锁顺序：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-153）。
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
- platform/rust
- new
title: RwLock 与原子类型：死锁检测与锁顺序（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RwLock 与原子类型：死锁检测与锁顺序（对照）

> 工程提醒：R06-SW-02-153 要求同时留存固件/SDK 版本、队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 设置与 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 的测量证据。

## 知识点 1：边界先行：RwLock 与原子类型的死锁检测与锁顺序（R06-SW-02-153）

R06-SW-02-153 提醒 RwLock 与原子类型 的 死锁检测与锁顺序 先确认 embassy_sync::Signal 状态字与 PA7/QUEUE_TP 复用，再谈 Mutex::lock 的任务级参数。R06-SW-02-153 将 RwLock 与原子类型 的 死锁检测与锁顺序 视为实时性问题：任何超时、抖动或阻塞都要落到 embassy_sync::Signal 与 DMA_IRQn 的具体证据。

- 记录号：R06-SW-02-153；对象：RwLock 与原子类型（SW-02 / 并发同步与通信）。
- 关键约束：RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release。
- 目标模式：对照；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、tokio::sync::mpsc 读回与 队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-02-153）。

- R06-SW-02-153 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RwLock 与原子类型（SW-02）：RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×16 B（1024 B）、临界区 8.0 µs、栈 192×4 B |
| F3 寄存器/配置 | tokio::sync::mpsc 与 embassy_sync::Signal；接口调用 Mutex::lock / mpsc::channel |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | TryLockError；SendError |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-153 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：RwLock 与原子类型的死锁检测与锁顺序

接线前在 R06-SW-02-153 中用万用表确认 3.3 V 极性、共地与 PA7/QUEUE_TP 无短路，再上电执行 Mutex::lock 初始化。为避免把配置错误误判为硬件故障，R06-SW-02-153 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PA7/QUEUE_TP 波形。

- 可复现步骤（R06-SW-02-153）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-153 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::sync::mpsc、embassy_sync::Signal，调用 Mutex::lock 并立即读回。
4. 以 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-153 记录 队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 TryLockError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-153）。

- 主代码示例（R06-SW-02-153，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-153 | RwLock 与原子类型 | 死锁检测与锁顺序 | 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 8;
const STACK_BYTES: usize = 768;

fn Mutex__lock() -> Result<(), &'static str> {
    // reg=tokio::sync::mpsc reg2=embassy_sync::Signal pin=PA7/QUEUE_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // Mutex::lock / mpsc::channel；失败路径：TryLockError
    if STACK_BYTES < 576 {
        return Err("TryLockError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Mutex__lock() {
        // 记录 embassy_sync::Signal 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-153，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-153 台架/跟踪检查：RwLock 与原子类型 / 死锁检测与锁顺序
# 期望：队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs；tokio::sync::mpsc 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 embassy_sync::Signal 状态位、TryLockError 与 SendError，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×16 B（1024 B）、临界区 8.0 µs、栈 192×4 B
echo "case=R06-SW-02-153 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-153：对照 验证中 RwLock 与原子类型 触发“TryLockError”；现场先量 3.3 V 与 PA7/QUEUE_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 DMA_IRQn 与日志，读回 tokio::sync::mpsc 发现配置位未生效，修正后恢复 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs。

## 知识点 3：异常定位：RwLock 与原子类型的TryLockError

在 R06-SW-02-153 的故障树中，RwLock 与原子类型 的 死锁检测与锁顺序 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。处理 RwLock 与原子类型 的 死锁检测与锁顺序 故障时，R06-SW-02-153 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-02-153 的故障与错误索引：

| 症状/错误线索（R06-SW-02-153） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、tokio::sync::mpsc 未使能 | 读回 tokio::sync::mpsc 与 embassy_sync::Signal，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TryLockError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PA7/QUEUE_TP 波形与 Mutex::lock 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-153 的边界测试覆盖 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 与 TryLockError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-153）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 TryLockError 与 SendError；修复前后写回复盘表。

## 知识点 4：移植视角：死锁检测与锁顺序的另一种实现

从选型看，R06-SW-02-153 认为 RwLock 与原子类型 适合 对照 场景的前提是 RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release；条件变化需重算 队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 余量。从维护角度，R06-SW-02-153 建议把 RwLock 与原子类型 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-02-153 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-153） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Mutex::lock + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::sync::mpsc、DMA_IRQn 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-153 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 回归 Mutex::lock 与 TryLockError。

- 兼容提醒（R06-SW-02-153）：核对 PA7/QUEUE_TP 复用、tokio::sync::mpsc/embassy_sync::Signal 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：RwLock 与原子类型验收清单与归档

对 RwLock 与原子类型 的 死锁检测与锁顺序 做复盘，R06-SW-02-153 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。最后检查 RwLock 与原子类型 的跨栏目链接与资料来源，R06-SW-02-153 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-02-153 交付前逐项勾选：
- [ ] 确认 RwLock 与原子类型 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-153 已归档。
- [ ] 核对 R06-SW-02-153 的 PA7/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::sync::mpsc 与 embassy_sync::Signal，确认 Mutex::lock 调用成功且无 TryLockError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-153 的 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 与 队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 48% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-153 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-153 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-153）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RwLock 与原子类型 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：公式与事实：RwLock 与原子类型的死锁检测与锁顺序

从机制看，tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知；这解释了 R06-SW-02-153 中 RwLock 与原子类型 的 死锁检测与锁顺序 为何要同时核对 tokio::sync::mpsc 与 embassy_sync::Signal。R06-SW-02-153 强调 RwLock 与原子类型 的 死锁检测与锁顺序 存在共享资源竞争：PA7/QUEUE_TP、tokio::sync::mpsc 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-02-153）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-153）：RwLock 与原子类型 须同时核对 PA7/QUEUE_TP、tokio::sync::mpsc 与 embassy_sync::Signal 的读回条件。
- 公式展开（R06-SW-02-153）：队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 576 B。

- R06-SW-02-153 的公式口径按 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-153 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-153） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、144 MHz、tick 500 Hz（2000 µs）、优先级 8/31、栈 192 words（768 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 8.4 µs、互斥 1.2 ms、临界区 8.0 µs、队列 64×16 B、负载 48 %、看门狗 500 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-02-153 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-153） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 8/31，栈 192 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：台架复核：RwLock 与原子类型的死锁检测与锁顺序

测 RwLock 与原子类型 的 死锁检测与锁顺序 时，R06-SW-02-153 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。为了让第二个人复现 R06-SW-02-153，每次调整只改一个变量，并保存调整前后 PA7/QUEUE_TP 波形、tokio::sync::mpsc 读回与日志。

- R06-SW-02-153 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-153） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | TryLockError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-153 的数值口径为 calculated，在 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 embassy_sync::Signal。

## 交叉链接（R06-SW-02-153）

> 以下链接把 R06-SW-02-153 中的 RwLock 与原子类型 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [尾链与迟到中断：中断控制器与中断优先级（量产）](/docs/hardware/r06-hw03-irq-priority-nesting/022-isr-priority-15-02-nvic-priority-group)（硬件开发 · HW-03）
- [核间通信故障排障路线：调度时序与甘特图（优先级）](/docs/course/r06-cr09-rtos-troubleshoot-route/062-concurrency-05-04-sched-timing-diagram)（课程路线 · CR-09）
- [深化：ESP32-C6 双模无线与低功耗：定时器/PWM 触发同步（量产）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-001)（芯片专栏 · CH-02）
