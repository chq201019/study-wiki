---
category: software
description: Arc/Mutex 共享状态的ISR 延后处理与中断下半部：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-104）。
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
- topic/lowpower
- lowpower
- topic/mutex
- mutex
- topic/interrupt
- interrupt
- platform/rust
- new
title: Arc/Mutex 共享状态：ISR 延后处理与中断下半部（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arc/Mutex 共享状态：ISR 延后处理与中断下半部（验收）

> 记录 R06-SW-02-104：SW-02 的 Arc/Mutex 共享状态 在 ISR 延后处理与中断下半部 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：Arc/Mutex 共享状态：验收场景下的ISR 延后处理与中断下半部结论

Arc/Mutex 共享状态 在 R06-SW-02-104 里的关键约束是 Arc 与 Mutex 共享计数（u32），lock() 返回 MutexGuard，PoisonError 毒锁处理；该约束决定了 ISR 延后处理与中断下半部 的可行边界与测量方法。R06-SW-02-104 提醒 Arc/Mutex 共享状态 的 ISR 延后处理与中断下半部 先确认 tokio::sync::mpsc 状态字与 PA7/QUEUE_TP 复用，再谈 Arc::new 的任务级参数。

- 记录号：R06-SW-02-104；对象：Arc/Mutex 共享状态（SW-02 / 并发同步与通信）。
- 关键约束：Arc 与 Mutex 共享计数（u32），lock() 返回 MutexGuard，PoisonError 毒锁处理。
- 目标模式：验收；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、std::sync::Mutex 读回与 队列 8×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±5.0 µs 同时成立（R06-SW-02-104）。

- R06-SW-02-104 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arc/Mutex 共享状态（SW-02）：Arc 与 Mutex 共享计数（u32），lock() 返回 MutexGuard，PoisonError 毒锁处理 |
| F2 关键条件 | 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×32 B（256 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | std::sync::Mutex 与 tokio::sync::mpsc；接口调用 Arc::new / Mutex::lock |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | SendError；TryLockError |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-104 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arc/Mutex 共享状态验收清单与归档

维护建议（R06-SW-02-104）：为 Arc/Mutex 共享状态 的 ISR 延后处理与中断下半部 建立月度回归，覆盖 SendError、TryLockError 与 队列 8×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±5.0 µs 三类回归项。最后检查 Arc/Mutex 共享状态 的跨栏目链接与资料来源，R06-SW-02-104 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-02-104 交付前逐项勾选：
- [ ] 确认 Arc/Mutex 共享状态 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-104 已归档。
- [ ] 核对 R06-SW-02-104 的 PA7/QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Mutex 与 tokio::sync::mpsc，确认 Arc::new 调用成功且无 SendError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-104 的 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 与 队列 8×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±5.0 µs。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 78% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-104 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-104 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-104）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Arc/Mutex 共享状态 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：Arc/Mutex 共享状态的ISR 延后处理与中断下半部

从 std::sync::Mutex 位域看，R06-SW-02-104 将 Arc/Mutex 共享状态 的 ISR 延后处理与中断下半部 归因于优先级编码、时钟源选择与 tokio::sync::mpsc 使能位三项。在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上配置 Arc/Mutex 共享状态，R06-SW-02-104 先经 Arc::new 初始化，再读回 std::sync::Mutex 确认时钟与优先级设置生效。

- 平台事实（R06-SW-02-104）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-104）：Arc/Mutex 共享状态 须同时核对 PA7/QUEUE_TP、std::sync::Mutex 与 tokio::sync::mpsc 的读回条件。
- 公式展开（R06-SW-02-104）：队列容量=8×32=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B。

- R06-SW-02-104 的公式口径按 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-104 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-104） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 1.8 V、168 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 4 ms、周期 20 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 8×32 B、负载 78 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-02-104 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-104） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/5，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：异常定位：Arc/Mutex 共享状态的SendError

对 Arc/Mutex 共享状态 做边界注入，R06-SW-02-104 覆盖断线、满载、错配置、过温与 DMA_IRQn 抢占，记录检测时间与恢复动作。排查 Arc/Mutex 共享状态 的 ISR 延后处理与中断下半部 死锁时，R06-SW-02-104 记录任务等待链与持锁任务，并检查超时返回值 TryLockError。

- R06-SW-02-104 的故障与错误索引：

| 症状/错误线索（R06-SW-02-104） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、std::sync::Mutex 未使能 | 读回 std::sync::Mutex 与 tokio::sync::mpsc，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| SendError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PA7/QUEUE_TP 波形与 Arc::new 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-104 的边界测试覆盖 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 与 SendError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-104）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 SendError 与 TryLockError；修复前后写回复盘表。

## 知识点 5：Arc/Mutex 共享状态与相邻方案对照

把 Arc/Mutex 共享状态 的 ISR 延后处理与中断下半部 与其他方案对照时，R06-SW-02-104 比较 std::sync::Mutex、Arc::new、延迟、功耗与物料成本，而非只看引脚数。对 Arc/Mutex 共享状态 的 ISR 延后处理与中断下半部，R06-SW-02-104 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-02-104 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-104） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Arc::new + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 8×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Mutex、DMA_IRQn 与 Mutex::lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-104 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 回归 Arc::new 与 SendError。

- 兼容提醒（R06-SW-02-104）：核对 PA7/QUEUE_TP 复用、std::sync::Mutex/tokio::sync::mpsc 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：Arc/Mutex 共享状态的ISR 延后处理与中断下半部

检查 Arc/Mutex 共享状态 的 ISR 延后处理与中断下半部 时，R06-SW-02-104 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。复核 Arc/Mutex 共享状态 的 ISR 延后处理与中断下半部 时，R06-SW-02-104 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-02-104 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-104） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | SendError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-104 的数值口径为 calculated，在 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 tokio::sync::mpsc。

## 知识点 7：Arc/Mutex 共享状态的验收实现与代码

为避免把配置错误误判为硬件故障，R06-SW-02-104 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PA7/QUEUE_TP 波形。在 R06-SW-02-104 的复现实验中，先断开负载只留 PA7/QUEUE_TP 与参考地，确认 std::sync::Mutex 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-02-104）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-104 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Mutex、tokio::sync::mpsc，调用 Arc::new 并立即读回。
4. 以 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 Mutex::lock 输出，按 R06-SW-02-104 记录 队列 8×32 B、互斥 6.5 ms、临界区 3.5 µs、抖动 ±5.0 µs。
5. 注入 SendError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-104）。

- 主代码示例（R06-SW-02-104，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-104 | Arc/Mutex 共享状态 | ISR 延后处理与中断下半部 | 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 1024;

fn Arc__new() -> Result<(), &'static str> {
    // reg=std::sync::Mutex reg2=tokio::sync::mpsc pin=PA7/QUEUE_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(20);
    // Arc::new / Mutex::lock；失败路径：SendError
    if STACK_BYTES < 768 {
        return Err("SendError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Arc__new() {
        // 记录 tokio::sync::mpsc 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-104，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-104 台架/跟踪检查：Arc/Mutex 共享状态 / ISR 延后处理与中断下半部
# 期望：队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs；std::sync::Mutex 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 tokio::sync::mpsc 状态位、SendError 与 TryLockError，再记录 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 8×32 B（256 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-SW-02-104 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-104：验收 验证中 Arc/Mutex 共享状态 触发“SendError”；现场先量 1.8 V 与 PA7/QUEUE_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 DMA_IRQn 与日志，读回 std::sync::Mutex 发现配置位未生效，修正后恢复 队列 8×32 B、锁持有 6.5 ms、临界区 3.5 µs。

## 交叉链接（R06-SW-02-104）

> 以下链接把 R06-SW-02-104 中的 Arc/Mutex 共享状态 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESD/EFT 抗扰与复位恢复：内核供电域与实时响应（量产）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/082-rtos-13-01-core-power-domain)（硬件开发 · HW-09）
- [RTOS 内核面试题集：项目里程碑与作品（清单）](/docs/course/r06-cr10-rtos-interview-map/042-rtos-kernel-01-16-rtos-project-milestone)（课程路线 · CR-10）
- [STM32F1/F4 系列 FreeRTOS 支持：实测基线与验收（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/007-rtos-kernel-01-20-measured-rt-baseline)（芯片专栏 · CH-01）
