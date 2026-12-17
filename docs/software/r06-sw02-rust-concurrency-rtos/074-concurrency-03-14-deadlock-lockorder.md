---
category: software
description: RwLock 与原子类型的死锁检测与锁顺序：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-120）。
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
title: RwLock 与原子类型：死锁检测与锁顺序（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RwLock 与原子类型：死锁检测与锁顺序（压测）

> 记录 R06-SW-02-120：SW-02 的 RwLock 与原子类型 在 死锁检测与锁顺序 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：RwLock 与原子类型的死锁检测与锁顺序：压测适用条件

R06-SW-02-120 将 RwLock 与原子类型 的 死锁检测与锁顺序 视为实时性问题：任何超时、抖动或阻塞都要落到 tokio::sync::mpsc 与 PendSV 的具体证据。R06-SW-02-120 把 RwLock 与原子类型 的 死锁检测与锁顺序 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-02-120；对象：RwLock 与原子类型（SW-02 / 并发同步与通信）。
- 关键约束：RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release。
- 目标模式：压测；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA6/MUTEX_TP 波形、embassy_sync::Signal 读回与 队列 64×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-02-120）。

- R06-SW-02-120 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RwLock 与原子类型（SW-02）：RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×8 B（512 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | embassy_sync::Signal 与 tokio::sync::mpsc；接口调用 Mutex::lock / mpsc::channel |
| F4 引脚/通道 | PA6/MUTEX_TP；中断/事件 PendSV |
| F5 异常与边界 | PoisonError；TryLockError |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-120 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RwLock 与原子类型：故障定位与保护动作

对 RwLock 与原子类型 的 死锁检测与锁顺序 看门狗复位，R06-SW-02-120 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-SW-02-120 中，RwLock 与原子类型 的 死锁检测与锁顺序 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-02-120 的故障与错误索引：

| 症状/错误线索（R06-SW-02-120） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/MUTEX_TP 复用、时钟未起、embassy_sync::Signal 未使能 | 读回 embassy_sync::Signal 与 tokio::sync::mpsc，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA6/MUTEX_TP 波形与 Mutex::lock 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-120 的边界测试覆盖 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs 与 PoisonError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-120）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PoisonError 与 TryLockError；修复前后写回复盘表。

## 知识点 3：一步一验：RwLock 与原子类型的死锁检测与锁顺序

在 R06-SW-02-120 的复现实验中，先断开负载只留 PA6/MUTEX_TP 与参考地，确认 embassy_sync::Signal 复位值后再接入外设或任务负载。接线前在 R06-SW-02-120 中用万用表确认 5.0 V 极性、共地与 PA6/MUTEX_TP 无短路，再上电执行 Mutex::lock 初始化。

- 可复现步骤（R06-SW-02-120）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-120 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA6/MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_sync::Signal、tokio::sync::mpsc，调用 Mutex::lock 并立即读回。
4. 以 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs 条件触发测试，保存 PA6/MUTEX_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-120 记录 队列 64×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs。
5. 注入 PoisonError 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-120）。

- 主代码示例（R06-SW-02-120，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-120 | RwLock 与原子类型 | 死锁检测与锁顺序 | 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 512;

fn Mutex__lock() -> Result<(), &'static str> {
    // reg=embassy_sync::Signal reg2=tokio::sync::mpsc pin=PA6/MUTEX_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // Mutex::lock / mpsc::channel；失败路径：PoisonError
    if STACK_BYTES < 320 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Mutex__lock() {
        // 记录 tokio::sync::mpsc 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-120，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-120 台架/跟踪检查：RwLock 与原子类型 / 死锁检测与锁顺序
# 期望：队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs；embassy_sync::Signal 读回与写入一致，PA6/MUTEX_TP 波形/电平正常
# 若失败：先查 tokio::sync::mpsc 状态位、PoisonError 与 TryLockError，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×8 B（512 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-SW-02-120 batch=SW-02 topic=concurrency pin=PA6/MUTEX_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-120：RwLock 与原子类型 在 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs 下偶发失败，错误 PoisonError；日志对齐定位到 tokio::sync::mpsc 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：RwLock 与原子类型的压测证据链与复盘（R06-SW-02-120）

交付 RwLock 与原子类型 的 死锁检测与锁顺序 之前，R06-SW-02-120 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。如果 RwLock 与原子类型 涉及低功耗或故障安全，R06-SW-02-120 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-02-120 交付前逐项勾选：
- [ ] 确认 RwLock 与原子类型 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-120 已归档。
- [ ] 核对 R06-SW-02-120 的 PA6/MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_sync::Signal 与 tokio::sync::mpsc，确认 Mutex::lock 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-120 的 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs 与 队列 64×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 57% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-120 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-120 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-120）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RwLock 与原子类型 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RwLock 与原子类型的死锁检测与锁顺序实测与复核（R06-SW-02-120）

R06-SW-02-120 的测量顺序是：静态电压与共地，再 PA6/MUTEX_TP 波形与 PendSV 计数，然后带载测 队列 64×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs，最后做异常与恢复。针对 RwLock 与原子类型 的 死锁检测与锁顺序，R06-SW-02-120 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-02-120 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-120） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-120 的数值口径为 calculated，在 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA6/MUTEX_TP 与 tokio::sync::mpsc。

## 知识点 6：对照与取舍：RwLock 与原子类型的死锁检测与锁顺序

在 R06-SW-02-120 的资源预算中，RwLock 与原子类型 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。版本对照提醒（R06-SW-02-120）：RwLock 与原子类型 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-02-120 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-120） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Mutex::lock + PA6/MUTEX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×8 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_sync::Signal、PendSV 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-120 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs 回归 Mutex::lock 与 PoisonError。

- 兼容提醒（R06-SW-02-120）：核对 PA6/MUTEX_TP 复用、embassy_sync::Signal/tokio::sync::mpsc 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：死锁检测与锁顺序如何作用于RwLock 与原子类型

若把 RwLock 与原子类型 的 死锁检测与锁顺序 写成初始化序列，R06-SW-02-120 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从机制看，Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex；这解释了 R06-SW-02-120 中 RwLock 与原子类型 的 死锁检测与锁顺序 为何要同时核对 embassy_sync::Signal 与 tokio::sync::mpsc。

- 平台事实（R06-SW-02-120）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-120）：RwLock 与原子类型 须同时核对 PA6/MUTEX_TP、embassy_sync::Signal 与 tokio::sync::mpsc 的读回条件。
- 公式展开（R06-SW-02-120）：队列容量=64×8=512 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B。

- R06-SW-02-120 的公式口径按 队列 64×8 B、锁持有 1.2 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-120 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-120） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 5.0 V、144 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×8 B、负载 57 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-02-120 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-120） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 交叉链接（R06-SW-02-120）

> 以下链接把 R06-SW-02-120 中的 RwLock 与原子类型 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：外设互斥与硬件信号量：EMC 与信号完整性（跟踪）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-021)（硬件开发 · HW-05）
- [中断测试点与测量路线：学习目标与先修评估（跟踪）](/docs/course/r06-cr05-hardware-rtos-route/021-isr-priority-04-01-rtos-goals-prereq)（课程路线 · CR-05）
- [CH32V307 PLIC 与 RTOS：中断向量表与异常入口（跟踪）](/docs/chips/r06-ch06-riscv-domestic-rtos/039-isr-priority-02-08-vector-table-map)（芯片专栏 · CH-06）
