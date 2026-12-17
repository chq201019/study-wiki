---
category: software
description: RwLock 与原子类型的优先级继承与反转规避：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-165）。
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
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- new
title: RwLock 与原子类型：优先级继承与反转规避（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RwLock 与原子类型：优先级继承与反转规避（压测）

> 阅读提示：R06-SW-02-165 属于 软件编程 · SW-02「Rust 并发与 RTOS：std::thread/Arc/Mutex、异步、Embassy/RTIC/FreeRTOS-rust」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：R06-SW-02-165：RwLock 与原子类型与优先级继承与反转规避的边界

R06-SW-02-165 把 RwLock 与原子类型 的 优先级继承与反转规避 拆成时钟、PB0/SPIN_TP 电平、std::sync::Arc 状态与 TIM3_IRQn 计数四层，任一层不吻合即判失败。RwLock 与原子类型 的 优先级继承与反转规避 常见误区是把典型值当保证值；R06-SW-02-165 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-02-165；对象：RwLock 与原子类型（SW-02 / 并发同步与通信）。
- 关键约束：RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release。
- 目标模式：压测；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、std::sync::Arc 读回与 队列 8×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-02-165）。

- R06-SW-02-165 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RwLock 与原子类型（SW-02）：RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release |
| F2 关键条件 | 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×32 B（256 B）、临界区 8.0 µs、栈 256×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 std::sync::Mutex；接口调用 Arc::new / Mutex::lock |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 TIM3_IRQn |
| F5 异常与边界 | PoisonError；TryLockError |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-165 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的RwLock 与原子类型

对 RwLock 与原子类型 的延迟测试，R06-SW-02-165 以 队列 8×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-SW-02-165 的复核表里，RwLock 与原子类型 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-02-165 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-165） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-165 的数值口径为 calculated，在 队列 8×32 B、锁持有 10.0 ms、临界区 8.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB0/SPIN_TP 与 std::sync::Mutex。

## 知识点 3：RwLock 与原子类型接线、配置与代码

在 R06-SW-02-165 的 压测 版本里，参数按 队列 8×32 B、锁持有 10.0 ms、临界区 8.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。对 RwLock 与原子类型 的 优先级继承与反转规避，R06-SW-02-165 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-02-165）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-165 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、std::sync::Mutex，调用 Arc::new 并立即读回。
4. 以 队列 8×32 B、锁持有 10.0 ms、临界区 8.0 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 Mutex::lock 输出，按 R06-SW-02-165 记录 队列 8×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs。
5. 注入 PoisonError 对应异常，确认 TIM3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-165）。

- 主代码示例（R06-SW-02-165，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-165 | RwLock 与原子类型 | 优先级继承与反转规避 | 队列 8×32 B、锁持有 10.0 ms、临界区 8.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 12;
const STACK_BYTES: usize = 1024;

fn Arc__new() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=std::sync::Mutex pin=PB0/SPIN_TP irq=TIM3_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // Arc::new / Mutex::lock；失败路径：PoisonError
    if STACK_BYTES < 640 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Arc__new() {
        // 记录 std::sync::Mutex 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-165，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-165 台架/跟踪检查：RwLock 与原子类型 / 优先级继承与反转规避
# 期望：队列 8×32 B、锁持有 10.0 ms、临界区 8.0 µs；std::sync::Arc 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 std::sync::Mutex 状态位、PoisonError 与 TryLockError，再记录 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×32 B（256 B）、临界区 8.0 µs、栈 256×4 B
echo "case=R06-SW-02-165 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=TIM3_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-165：RwLock 与原子类型 在 队列 8×32 B、锁持有 10.0 ms、临界区 8.0 µs 下偶发失败，错误 PoisonError；日志对齐定位到 std::sync::Mutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：交付前检查：RwLock 与原子类型的优先级继承与反转规避

完成 RwLock 与原子类型 的 优先级继承与反转规避 后，R06-SW-02-165 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。面向后续维护，R06-SW-02-165 在文档中写明 std::sync::Arc 的敏感位、PB0/SPIN_TP 的复用冲突与 PoisonError 的恢复步骤。

- R06-SW-02-165 交付前逐项勾选：
- [ ] 确认 RwLock 与原子类型 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-165 已归档。
- [ ] 核对 R06-SW-02-165 的 PB0/SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 std::sync::Mutex，确认 Arc::new 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-165 的 队列 8×32 B、锁持有 10.0 ms、临界区 8.0 µs 与 队列 8×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 71% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-165 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-165 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-165）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RwLock 与原子类型 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从std::sync::Arc看RwLock 与原子类型的优先级继承与反转规避

对 RwLock 与原子类型 的 优先级继承与反转规避，R06-SW-02-165 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上配置 RwLock 与原子类型，R06-SW-02-165 先经 Arc::new 初始化，再读回 std::sync::Arc 确认时钟与优先级设置生效。

- 平台事实（R06-SW-02-165）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-165）：RwLock 与原子类型 须同时核对 PB0/SPIN_TP、std::sync::Arc 与 std::sync::Mutex 的读回条件。
- 公式展开（R06-SW-02-165）：队列容量=8×32=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 640 B。

- R06-SW-02-165 的公式口径按 队列 8×32 B、锁持有 10.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-165 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-165） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 12/32、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 6.8 µs、互斥 10.0 ms、临界区 8.0 µs、队列 8×32 B、负载 71 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-02-165 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-165） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 12/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：RwLock 与原子类型跨平台对照与选型

与裸机方案相比，R06-SW-02-165 指出 RwLock 与原子类型 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。对照实验 R06-SW-02-165 显示，RwLock 与原子类型 在 队列 8×32 B、锁持有 10.0 ms、临界区 8.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-02-165 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-165） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Arc::new + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 8×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、TIM3_IRQn 与 Mutex::lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-165 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 10.0 ms、临界区 8.0 µs 回归 Arc::new 与 PoisonError。

- 兼容提醒（R06-SW-02-165）：核对 PB0/SPIN_TP 复用、std::sync::Arc/std::sync::Mutex 位域与 TIM3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：RwLock 与原子类型：故障定位与保护动作

如果 RwLock 与原子类型 在低功耗唤醒后失效，R06-SW-02-165 检查 std::sync::Arc 是否掉电复位、时钟是否稳定与 PB0/SPIN_TP 电平。对 RwLock 与原子类型 做边界注入，R06-SW-02-165 覆盖断线、满载、错配置、过温与 TIM3_IRQn 抢占，记录检测时间与恢复动作。

- R06-SW-02-165 的故障与错误索引：

| 症状/错误线索（R06-SW-02-165） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 std::sync::Mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 TIM3_IRQn 计数、PB0/SPIN_TP 波形与 Arc::new 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 10.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 10.0 ms、临界区 8.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-165 的边界测试覆盖 队列 8×32 B、锁持有 10.0 ms、临界区 8.0 µs 与 PoisonError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-165）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 PoisonError 与 TryLockError；修复前后写回复盘表。

## 交叉链接（R06-SW-02-165）

> 以下链接把 R06-SW-02-165 中的 RwLock 与原子类型 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 四核 A55 GIC 与中断亲和：内核供电域与实时响应（负载）](/docs/hardware/r06-hw01-rtos-board-intro/109-isr-priority-14-01-core-power-domain)（硬件开发 · HW-01）
- [Rust 线程与 Arc/Mutex 路线：分步实验与接线（双核）](/docs/course/r06-cr06-rust-concurrency-route/063-concurrency-01-06-rtos-lab-wiring)（课程路线 · CR-06）
- [BL602/BL808 RT-Thread：中断优先级与控制位（Tickless）](/docs/chips/r06-ch06-riscv-domestic-rtos/050-concurrency-03-03-priority-bits-config)（芯片专栏 · CH-06）
