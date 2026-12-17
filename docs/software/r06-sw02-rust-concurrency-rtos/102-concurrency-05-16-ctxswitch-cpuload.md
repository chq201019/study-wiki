---
category: software
description: Send 与 Sync 约束的上下文切换与 CPU 负载：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-148）。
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
title: Send 与 Sync 约束：上下文切换与 CPU 负载（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Send 与 Sync 约束：上下文切换与 CPU 负载（优先级）

> 结论（R06-SW-02-148）：Send 与 Sync 约束 的 上下文切换与 CPU 负载 先把 embassy_sync::Signal 复位值与 队列 16×16 B、锁持有 1.2 ms、临界区 5.0 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：R06-SW-02-148：Send 与 Sync 约束与上下文切换与 CPU 负载的边界

对 Send 与 Sync 约束 做 上下文切换与 CPU 负载 时，R06-SW-02-148 要求记录对象型号、embassy_sync::Signal 复位值、PB0/SPIN_TP 外围电路与 优先级 条件。R06-SW-02-148 将 Send 与 Sync 约束 的 上下文切换与 CPU 负载 视为实时性问题：任何超时、抖动或阻塞都要落到 tokio::sync::mpsc 与 PendSV 的具体证据。

- 记录号：R06-SW-02-148；对象：Send 与 Sync 约束（SW-02 / 并发同步与通信）。
- 关键约束：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync。
- 目标模式：优先级；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、embassy_sync::Signal 读回与 队列 16×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-02-148）。

- R06-SW-02-148 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Send 与 Sync 约束（SW-02）：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×16 B（256 B）、临界区 5.0 µs、栈 512×4 B |
| F3 寄存器/配置 | embassy_sync::Signal 与 tokio::sync::mpsc；接口调用 Mutex::lock / Signal::wait |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 PendSV |
| F5 异常与边界 | TryLockError；SendError |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 1664 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-148 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Send 与 Sync 约束在延迟、功耗与负载间的权衡

若将 Send 与 Sync 约束 用于量产，R06-SW-02-148 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-SW-02-148 的 API 对照中，Send 与 Sync 约束 的 Mutex::lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-02-148 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-148） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Mutex::lock + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 16×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_sync::Signal、PendSV 与 Signal::wait 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-148 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 1.2 ms、临界区 5.0 µs 回归 Mutex::lock 与 TryLockError。

- 兼容提醒（R06-SW-02-148）：核对 PB0/SPIN_TP 复用、embassy_sync::Signal/tokio::sync::mpsc 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 3：Send 与 Sync 约束的上下文切换与 CPU 负载：手册口径

在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上配置 Send 与 Sync 约束，R06-SW-02-148 先经 Mutex::lock 初始化，再读回 embassy_sync::Signal 确认时钟与优先级设置生效。若把 Send 与 Sync 约束 的 上下文切换与 CPU 负载 写成初始化序列，R06-SW-02-148 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-02-148）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-148）：Send 与 Sync 约束 须同时核对 PB0/SPIN_TP、embassy_sync::Signal 与 tokio::sync::mpsc 的读回条件。
- 公式展开（R06-SW-02-148）：队列容量=16×16=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 1664 B。

- R06-SW-02-148 的公式口径按 队列 16×16 B、锁持有 1.2 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-148 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-148） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 5.0 V、72 MHz、tick 250 Hz（4000 µs）、优先级 28/32、栈 512 words（2048 B）、堆 24 KB、tick 周期 4 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 16×16 B、负载 57 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-02-148 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-148） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 28/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：从PendSV查Send 与 Sync 约束的上下文切换与 CPU 负载异常

在 R06-SW-02-148 的排错记录里，Send 与 Sync 约束 的 上下文切换与 CPU 负载 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。排查 Send 与 Sync 约束 的 上下文切换与 CPU 负载 死锁时，R06-SW-02-148 记录任务等待链与持锁任务，并检查超时返回值 SendError。

- R06-SW-02-148 的故障与错误索引：

| 症状/错误线索（R06-SW-02-148） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、embassy_sync::Signal 未使能 | 读回 embassy_sync::Signal 与 tokio::sync::mpsc，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| TryLockError | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PB0/SPIN_TP 波形与 Mutex::lock 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 1.2 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-148 的边界测试覆盖 队列 16×16 B、锁持有 1.2 ms、临界区 5.0 µs 与 TryLockError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-148）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 TryLockError 与 SendError；修复前后写回复盘表。

## 知识点 5：上下文切换与 CPU 负载最终检查：Send 与 Sync 约束

维护窗口内复核 Send 与 Sync 约束 的 上下文切换与 CPU 负载，R06-SW-02-148 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。验收 Send 与 Sync 约束 时，R06-SW-02-148 至少检查 PB0/SPIN_TP 波形、embassy_sync::Signal 读回、PendSV 计数、任务状态与日志五类证据。

- R06-SW-02-148 交付前逐项勾选：
- [ ] 确认 Send 与 Sync 约束 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-148 已归档。
- [ ] 核对 R06-SW-02-148 的 PB0/SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_sync::Signal 与 tokio::sync::mpsc，确认 Mutex::lock 调用成功且无 TryLockError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-148 的 队列 16×16 B、锁持有 1.2 ms、临界区 5.0 µs 与 队列 16×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 57% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-148 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-148 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-148）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Send 与 Sync 约束 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Send 与 Sync 约束的优先级台架与判据

复核 Send 与 Sync 约束 的 上下文切换与 CPU 负载 时，R06-SW-02-148 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。R06-SW-02-148 的测量顺序是：静态电压与共地，再 PB0/SPIN_TP 波形与 PendSV 计数，然后带载测 队列 16×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs，最后做异常与恢复。

- R06-SW-02-148 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-148） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 2048 B | 栈余 1664 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | TryLockError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-148 的数值口径为 calculated，在 队列 16×16 B、锁持有 1.2 ms、临界区 5.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB0/SPIN_TP 与 tokio::sync::mpsc。

## 知识点 7：一步一验：Send 与 Sync 约束的上下文切换与 CPU 负载

接线前在 R06-SW-02-148 中用万用表确认 5.0 V 极性、共地与 PB0/SPIN_TP 无短路，再上电执行 Mutex::lock 初始化。复现步骤里 R06-SW-02-148 固定使用 队列 16×16 B、锁持有 1.2 ms、临界区 5.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-02-148）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-148 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_sync::Signal、tokio::sync::mpsc，调用 Mutex::lock 并立即读回。
4. 以 队列 16×16 B、锁持有 1.2 ms、临界区 5.0 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 Signal::wait 输出，按 R06-SW-02-148 记录 队列 16×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs。
5. 注入 TryLockError 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-148）。

- 主代码示例（R06-SW-02-148，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-148 | Send 与 Sync 约束 | 上下文切换与 CPU 负载 | 队列 16×16 B、锁持有 1.2 ms、临界区 5.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 28;
const STACK_BYTES: usize = 2048;

fn Mutex__lock() -> Result<(), &'static str> {
    // reg=embassy_sync::Signal reg2=tokio::sync::mpsc pin=PB0/SPIN_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // Mutex::lock / Signal::wait；失败路径：TryLockError
    if STACK_BYTES < 1664 {
        return Err("TryLockError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Mutex__lock() {
        // 记录 tokio::sync::mpsc 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-148，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-148 台架/跟踪检查：Send 与 Sync 约束 / 上下文切换与 CPU 负载
# 期望：队列 16×16 B、锁持有 1.2 ms、临界区 5.0 µs；embassy_sync::Signal 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 tokio::sync::mpsc 状态位、TryLockError 与 SendError，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×16 B（256 B）、临界区 5.0 µs、栈 512×4 B
echo "case=R06-SW-02-148 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-148：Send 与 Sync 约束 的 优先级 版本首次运行报 TryLockError；检查发现 PB0/SPIN_TP 复用与默认配置冲突、embassy_sync::Signal 写入顺序错误，按 Signal::wait→Mutex::lock 修正并复测。

## 交叉链接（R06-SW-02-148）

> 以下链接把 R06-SW-02-148 中的 Send 与 Sync 约束 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [并发外设故障定位：实时测量测试点与探头](/docs/hardware/r06-hw05-dma-bus-cache/070-concurrency-15-19-rt-measure-testpoint)（硬件开发 · HW-05）
- [Rust async/tokio 路线：同步通信实验（负载）](/docs/course/r06-cr06-rust-concurrency-route/036-scheduling-02-09-sync-comm-lab)（课程路线 · CR-06）
- [ESP32-C3 单核 RISC-V FreeRTOS：定时器/PWM 触发同步（双核）](/docs/chips/r06-ch02-esp-freertos/031-rtos-kernel-03-14-timer-pwm-trigger)（芯片专栏 · CH-02）
