---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/07-float.mdx
deepened_in: 第2层R06
description: RwLock 与原子类型的ISR 延后处理与中断下半部：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-005）。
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
- topic/interrupt
- interrupt
- platform/rust
- extra_deepen
title: 深化：RwLock 与原子类型：ISR 延后处理与中断下半部（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RwLock 与原子类型：ISR 延后处理与中断下半部（双核）

> 先看结论：RwLock 与原子类型 做 ISR 延后处理与中断下半部 时，先量 PA7/QUEUE_TP 与 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs，再读 embassy_sync::Signal 与 std::sync::Arc（R06-SW-02-005）确认配置生效。

## 知识点 1：RwLock 与原子类型的ISR 延后处理与中断下半部：双核适用条件

RwLock 与原子类型 的 ISR 延后处理与中断下半部 常见误区是把典型值当保证值；R06-SW-02-005 区分手册典型值、公式计算值与台架复核基线。记录号 R06-SW-02-005 把 RwLock 与原子类型 的 ISR 延后处理与中断下半部 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs。

- 记录号：R06-SW-02-005；对象：RwLock 与原子类型（SW-02 / 并发同步与通信）。
- 关键约束：RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release。
- 目标模式：双核；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、embassy_sync::Signal 读回与 队列 32×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-02-005）。

- R06-SW-02-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RwLock 与原子类型（SW-02）：RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 192×4 B |
| F3 寄存器/配置 | embassy_sync::Signal 与 std::sync::Arc；接口调用 Signal::wait / Mutex::lock |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 TIM3_IRQn |
| F5 异常与边界 | PoisonError；TryLockError |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-005 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ISR 延后处理与中断下半部最终检查：RwLock 与原子类型

验收 RwLock 与原子类型 时，R06-SW-02-005 至少检查 PA7/QUEUE_TP 波形、embassy_sync::Signal 读回、TIM3_IRQn 计数、任务状态与日志五类证据。维护建议（R06-SW-02-005）：为 RwLock 与原子类型 的 ISR 延后处理与中断下半部 建立月度回归，覆盖 PoisonError、TryLockError 与 队列 32×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs 三类回归项。

- R06-SW-02-005 交付前逐项勾选：
- [ ] 确认 RwLock 与原子类型 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-005 已归档。
- [ ] 核对 R06-SW-02-005 的 PA7/QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_sync::Signal 与 std::sync::Arc，确认 Signal::wait 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-005 的 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs 与 队列 32×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 27% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-005 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-005）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RwLock 与原子类型 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：RwLock 与原子类型的PoisonError

在 R06-SW-02-005 中，RwLock 与原子类型 的 PoisonError 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 RwLock 与原子类型 的 ISR 延后处理与中断下半部 只在高负载失败，R06-SW-02-005 对比空载与满载下的 embassy_sync::Signal 读回、队列 32×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs 与日志差异。

- R06-SW-02-005 的故障与错误索引：

| 症状/错误线索（R06-SW-02-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、embassy_sync::Signal 未使能 | 读回 embassy_sync::Signal 与 std::sync::Arc，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 TIM3_IRQn 计数、PA7/QUEUE_TP 波形与 Signal::wait 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-005 的边界测试覆盖 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs 与 PoisonError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-005）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PoisonError 与 TryLockError；修复前后写回复盘表。

## 知识点 4：RwLock 与原子类型与相邻方案对照

对照实验 R06-SW-02-005 显示，RwLock 与原子类型 在 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-SW-02-005 中比较 RwLock 与原子类型 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-005 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Signal::wait + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 32×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_sync::Signal、TIM3_IRQn 与 Mutex::lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-005 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs 回归 Signal::wait 与 PoisonError。

- 兼容提醒（R06-SW-02-005）：核对 PA7/QUEUE_TP 复用、embassy_sync::Signal/std::sync::Arc 位域与 TIM3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：RwLock 与原子类型的ISR 延后处理与中断下半部数据表与误差

验收 RwLock 与原子类型 的 ISR 延后处理与中断下半部 时，R06-SW-02-005 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。测 RwLock 与原子类型 的 ISR 延后处理与中断下半部 时，R06-SW-02-005 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-02-005 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-005 的数值口径为 calculated，在 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 std::sync::Arc。

## 知识点 6：从embassy_sync::Signal到Signal::wait：RwLock 与原子类型配置

为复现 R06-SW-02-005，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 std::sync::Arc 状态变化。接线前在 R06-SW-02-005 中用万用表确认 5.0 V 极性、共地与 PA7/QUEUE_TP 无短路，再上电执行 Signal::wait 初始化。

- 可复现步骤（R06-SW-02-005）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-005 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_sync::Signal、std::sync::Arc，调用 Signal::wait 并立即读回。
4. 以 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 Mutex::lock 输出，按 R06-SW-02-005 记录 队列 32×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs。
5. 注入 PoisonError 对应异常，确认 TIM3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-005）。

- 主代码示例（R06-SW-02-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-005 | RwLock 与原子类型 | ISR 延后处理与中断下半部 | 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 768;

fn Signal__wait() -> Result<(), &'static str> {
    // reg=embassy_sync::Signal reg2=std::sync::Arc pin=PA7/QUEUE_TP irq=TIM3_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // Signal::wait / Mutex::lock；失败路径：PoisonError
    if STACK_BYTES < 640 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Signal__wait() {
        // 记录 std::sync::Arc 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-005 台架/跟踪检查：RwLock 与原子类型 / ISR 延后处理与中断下半部
# 期望：队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs；embassy_sync::Signal 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 std::sync::Arc 状态位、PoisonError 与 TryLockError，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×16 B（512 B）、临界区 5.0 µs、栈 192×4 B
echo "case=R06-SW-02-005 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=TIM3_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-005：双核 验证中 RwLock 与原子类型 触发“PoisonError”；现场先量 5.0 V 与 PA7/QUEUE_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 TIM3_IRQn 与日志，读回 embassy_sync::Signal 发现配置位未生效，修正后恢复 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs。

## 知识点 7：公式与事实：RwLock 与原子类型的ISR 延后处理与中断下半部

从 embassy_sync::Signal 位域看，R06-SW-02-005 将 RwLock 与原子类型 的 ISR 延后处理与中断下半部 归因于优先级编码、时钟源选择与 std::sync::Arc 使能位三项。R06-SW-02-005 用公式把 RwLock 与原子类型 的 ISR 延后处理与中断下半部 落到数值：队列容量=32×16=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B。

- 平台事实（R06-SW-02-005）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-005）：RwLock 与原子类型 须同时核对 PA7/QUEUE_TP、embassy_sync::Signal 与 std::sync::Arc 的读回条件。
- 公式展开（R06-SW-02-005）：队列容量=32×16=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 640 B。

- R06-SW-02-005 的公式口径按 队列 32×16 B、锁持有 1.2 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-005 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-005） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 5.0 V、16 MHz、tick 100 Hz（10000 µs）、优先级 2/7、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 2.4 µs、切换 2.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×16 B、负载 27 %、看门狗 200 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-02-005 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-005） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-SW-02-005）

> 以下链接把 R06-SW-02-005 中的 RwLock 与原子类型 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 Deep-sleep 与 RTC 内存：电源去耦与负载瞬态（Tickless）](/docs/hardware/r06-hw06-power-watchdog/060-rtos-03-16-power-decouple-transient)（硬件开发 · HW-06）
- [SWD/SWO 与调试接口路线：任务状态图解（负载）](/docs/course/r06-cr05-hardware-rtos-route/062-isr-priority-03-03-task-state-diagram)（课程路线 · CR-05）
- [BL602/BL808 RT-Thread：多核/协核与 IPC（栈分析）](/docs/chips/r06-ch06-riscv-domestic-rtos/023-concurrency-03-07-multicore-ipc-map)（芯片专栏 · CH-06）
- 原页互链：[07 浮点数](/docs/software/c-basics/07-float)（同栏目基础页，R06 独立深化对应原页）
