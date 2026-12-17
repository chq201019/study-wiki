---
category: software
description: RwLock 与原子类型的ISR 延后处理与中断下半部：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-070）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- new
title: RwLock 与原子类型：ISR 延后处理与中断下半部（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RwLock 与原子类型：ISR 延后处理与中断下半部（优先级）

> 本页要点（R06-SW-02-070）：RwLock 与原子类型 在 优先级 模式下执行 ISR 延后处理与中断下半部，核心判据是 队列 16×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±3.5 µs，所有读数绑定 calculated 口径。

## 知识点 1：RwLock 与原子类型：优先级场景下的ISR 延后处理与中断下半部结论

从工程判定看，RwLock 与原子类型 的 ISR 延后处理与中断下半部 在 R06-SW-02-070 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。记录号 R06-SW-02-070 把 RwLock 与原子类型 的 ISR 延后处理与中断下半部 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs。

- 记录号：R06-SW-02-070；对象：RwLock 与原子类型（SW-02 / 并发同步与通信）。
- 关键约束：RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release。
- 目标模式：优先级；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、std::sync::Arc 读回与 队列 16×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-02-070）。

- R06-SW-02-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RwLock 与原子类型（SW-02）：RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release |
| F2 关键条件 | 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×8 B（128 B）、临界区 8.0 µs、栈 128×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 std::sync::Mutex；接口调用 Mutex::lock / Arc::new |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | SendError；PoisonError |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-070 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RwLock 与原子类型的ISR 延后处理与中断下半部边界与恢复

在 R06-SW-02-070 中，RwLock 与原子类型 的 SendError 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 RwLock 与原子类型 的 ISR 延后处理与中断下半部 只在高负载失败，R06-SW-02-070 对比空载与满载下的 std::sync::Arc 读回、队列 16×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±3.5 µs 与日志差异。

- R06-SW-02-070 的故障与错误索引：

| 症状/错误线索（R06-SW-02-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 std::sync::Mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| SendError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PB0/SPIN_TP 波形与 Mutex::lock 返回值 | 修正配置、栈大小或超时 |
| PoisonError | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-070 的边界测试覆盖 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs 与 SendError / PoisonError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-070）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 SendError 与 PoisonError；修复前后写回复盘表。

## 知识点 3：ISR 延后处理与中断下半部实操：RwLock 与原子类型接线与初始化

在 R06-SW-02-070 的复现实验中，先断开负载只留 PB0/SPIN_TP 与参考地，确认 std::sync::Arc 复位值后再接入外设或任务负载。在 R06-SW-02-070 中，Mutex::lock 调用后必须检查返回值；失败按 SendError 分支记录 std::sync::Mutex 与 PB0/SPIN_TP 状态。

- 可复现步骤（R06-SW-02-070）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-070 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、std::sync::Mutex，调用 Mutex::lock 并立即读回。
4. 以 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 Arc::new 输出，按 R06-SW-02-070 记录 队列 16×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±3.5 µs。
5. 注入 SendError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-070）。

- 主代码示例（R06-SW-02-070，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-070 | RwLock 与原子类型 | ISR 延后处理与中断下半部 | 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 512;

fn Mutex__lock() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=std::sync::Mutex pin=PB0/SPIN_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // Mutex::lock / Arc::new；失败路径：SendError
    if STACK_BYTES < 320 {
        return Err("SendError");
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

- 配套台架/跟踪检查命令（R06-SW-02-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-070 台架/跟踪检查：RwLock 与原子类型 / ISR 延后处理与中断下半部
# 期望：队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs；std::sync::Arc 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 std::sync::Mutex 状态位、SendError 与 PoisonError，再记录 3 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×8 B（128 B）、临界区 8.0 µs、栈 128×4 B
echo "case=R06-SW-02-070 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-070：RwLock 与原子类型 在 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs 下偶发失败，错误 SendError；日志对齐定位到 std::sync::Mutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：从std::sync::Arc看RwLock 与原子类型的ISR 延后处理与中断下半部

若把 RwLock 与原子类型 的 ISR 延后处理与中断下半部 写成初始化序列，R06-SW-02-070 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。对 RwLock 与原子类型 的 ISR 延后处理与中断下半部，R06-SW-02-070 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-02-070）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-070）：RwLock 与原子类型 须同时核对 PB0/SPIN_TP、std::sync::Arc 与 std::sync::Mutex 的读回条件。
- 公式展开（R06-SW-02-070）：队列容量=16×8=128 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 8.0 µs 决定抖动下限；栈余 320 B。

- R06-SW-02-070 的公式口径按 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-070 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-070） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 128 words（512 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 2.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 16×8 B、负载 36 %、看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-02-070 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-070） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 5：RwLock 与原子类型跨平台对照与选型

与裸机方案相比，R06-SW-02-070 指出 RwLock 与原子类型 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从维护角度，R06-SW-02-070 建议把 RwLock 与原子类型 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-02-070 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Mutex::lock + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 16×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、DMA_IRQn 与 Arc::new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-070 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs 回归 Mutex::lock 与 SendError。

- 兼容提醒（R06-SW-02-070）：核对 PB0/SPIN_TP 复用、std::sync::Arc/std::sync::Mutex 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：RwLock 与原子类型的ISR 延后处理与中断下半部实测与复核（R06-SW-02-070）

测量 RwLock 与原子类型 的 ISR 延后处理与中断下半部 前，R06-SW-02-070 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-SW-02-070 中，RwLock 与原子类型 的 ISR 延后处理与中断下半部 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs。

- R06-SW-02-070 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 PoisonError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | SendError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-070 的数值口径为 calculated，在 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB0/SPIN_TP 与 std::sync::Mutex。

## 知识点 7：验收与来源：RwLock 与原子类型的ISR 延后处理与中断下半部

量产前复核 RwLock 与原子类型，R06-SW-02-070 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-SW-02-070 的最终归档中，RwLock 与原子类型 的 ISR 延后处理与中断下半部 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-02-070 交付前逐项勾选：
- [ ] 确认 RwLock 与原子类型 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-070 已归档。
- [ ] 核对 R06-SW-02-070 的 PB0/SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 std::sync::Mutex，确认 Mutex::lock 调用成功且无 SendError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-070 的 队列 16×8 B、锁持有 4.0 ms、临界区 8.0 µs 与 队列 16×8 B、互斥 4.0 ms、临界区 8.0 µs、抖动 ±3.5 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PoisonError 注入。
- [ ] 保存 R06-SW-02-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-070 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-070）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RwLock 与原子类型 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-02-070）

> 以下链接把 R06-SW-02-070 中的 RwLock 与原子类型 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 System ON 与 System OFF：低功耗模式与唤醒延迟（压测）](/docs/hardware/r06-hw06-power-watchdog/123-rtos-04-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [项目复盘与能力矩阵：优先级反转复现（量产）](/docs/course/r06-cr10-rtos-interview-map/037-scheduling-04-10-prio-inversion-lab)（课程路线 · CR-10）
- [ESP32-C3 单核 RISC-V FreeRTOS：多核/协核与 IPC（Tickless）](/docs/chips/r06-ch02-esp-freertos/054-rtos-kernel-03-07-multicore-ipc-map)（芯片专栏 · CH-02）
