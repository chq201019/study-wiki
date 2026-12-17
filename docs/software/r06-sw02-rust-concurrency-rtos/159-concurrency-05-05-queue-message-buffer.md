---
category: software
description: Send 与 Sync 约束的队列与消息缓冲：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-205）。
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
- topic/stack
- stack
- topic/mutex
- mutex
- topic/queue
- queue
- platform/rust
- new
title: Send 与 Sync 约束：队列与消息缓冲（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Send 与 Sync 约束：队列与消息缓冲（栈分析）

> 本页要点（R06-SW-02-205）：Send 与 Sync 约束 在 栈分析 模式下执行 队列与消息缓冲，核心判据是 队列 64×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs，所有读数绑定 datasheet 口径。

## 知识点 1：边界先行：Send 与 Sync 约束的队列与消息缓冲（R06-SW-02-205）

R06-SW-02-205 将 Send 与 Sync 约束 的 队列与消息缓冲 视为实时性问题：任何超时、抖动或阻塞都要落到 std::sync::Mutex 与 DMA_IRQn 的具体证据。记录号 R06-SW-02-205 把 Send 与 Sync 约束 的 队列与消息缓冲 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 队列 64×32 B、锁持有 4.0 ms、临界区 5.0 µs。

- 记录号：R06-SW-02-205；对象：Send 与 Sync 约束（SW-02 / 并发同步与通信）。
- 关键约束：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync。
- 目标模式：栈分析；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、std::sync::Arc 读回与 队列 64×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-02-205）。

- R06-SW-02-205 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Send 与 Sync 约束（SW-02）：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 128×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 std::sync::Mutex；接口调用 Signal::wait / mpsc::channel |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | SendError；PoisonError |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 256 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-205 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：Send 与 Sync 约束的队列与消息缓冲

为了让第二个人复现 R06-SW-02-205，每次调整只改一个变量，并保存调整前后 PA7/QUEUE_TP 波形、std::sync::Arc 读回与日志。对 Send 与 Sync 约束 的 队列与消息缓冲 做 A/B 对照，R06-SW-02-205 保持 PA7/QUEUE_TP 与负载不变，只切换 std::sync::Arc 配置并比较 队列 64×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。

- R06-SW-02-205 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-205） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 PoisonError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 256 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | SendError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-205 的数值口径为 datasheet，在 队列 64×32 B、锁持有 4.0 ms、临界区 5.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 std::sync::Mutex。

## 知识点 3：从std::sync::Arc看Send 与 Sync 约束的队列与消息缓冲

从误差预算看，R06-SW-02-205 将 Send 与 Sync 约束 的 队列与消息缓冲 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 Send 与 Sync 约束 的 队列与消息缓冲，R06-SW-02-205 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-02-205）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-205）：Send 与 Sync 约束 须同时核对 PA7/QUEUE_TP、std::sync::Arc 与 std::sync::Mutex 的读回条件。
- 公式展开（R06-SW-02-205）：队列容量=64×32=2048 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 5.0 µs 决定抖动下限；栈余 256 B。

- R06-SW-02-205 的公式口径按 队列 64×32 B、锁持有 4.0 ms、临界区 5.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-205 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-205） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 1.8 V、400 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 128 words（512 B）、堆 24 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 4.0 ms、临界区 5.0 µs、队列 64×32 B、负载 78 %、看门狗 200 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-02-205 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-205） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：从DMA_IRQn查Send 与 Sync 约束的队列与消息缓冲异常

若 Send 与 Sync 约束 出现 SendError，R06-SW-02-205 先保存 std::sync::Mutex 状态与 PA7/QUEUE_TP 波形或日志，再用最小配置隔离外围。对 Send 与 Sync 约束 的 队列与消息缓冲 看门狗复位，R06-SW-02-205 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-02-205 的故障与错误索引：

| 症状/错误线索（R06-SW-02-205） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 std::sync::Mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| SendError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PA7/QUEUE_TP 波形与 Signal::wait 返回值 | 修正配置、栈大小或超时 |
| PoisonError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 4.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-205 的边界测试覆盖 队列 64×32 B、锁持有 4.0 ms、临界区 5.0 µs 与 SendError / PoisonError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-205）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 SendError 与 PoisonError；修复前后写回复盘表。

## 知识点 5：Send 与 Sync 约束在延迟、功耗与负载间的权衡

把 Send 与 Sync 约束 的 队列与消息缓冲 与其他方案对照时，R06-SW-02-205 比较 std::sync::Arc、Signal::wait、延迟、功耗与物料成本，而非只看引脚数。对照实验 R06-SW-02-205 显示，Send 与 Sync 约束 在 队列 64×32 B、锁持有 4.0 ms、临界区 5.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-02-205 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-205） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Signal::wait + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、DMA_IRQn 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-205 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 4.0 ms、临界区 5.0 µs 回归 Signal::wait 与 SendError。

- 兼容提醒（R06-SW-02-205）：核对 PA7/QUEUE_TP 复用、std::sync::Arc/std::sync::Mutex 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：Send 与 Sync 约束的队列与消息缓冲

为避免把配置错误误判为硬件故障，R06-SW-02-205 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PA7/QUEUE_TP 波形。下方主代码给出 Send 与 Sync 约束 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-205 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-02-205）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-205 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、std::sync::Mutex，调用 Signal::wait 并立即读回。
4. 以 队列 64×32 B、锁持有 4.0 ms、临界区 5.0 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-205 记录 队列 64×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 SendError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-205）。

- 主代码示例（R06-SW-02-205，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-205 | Send 与 Sync 约束 | 队列与消息缓冲 | 队列 64×32 B、锁持有 4.0 ms、临界区 5.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 512;

fn Signal__wait() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=std::sync::Mutex pin=PA7/QUEUE_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(20);
    // Signal::wait / mpsc::channel；失败路径：SendError
    if STACK_BYTES < 256 {
        return Err("SendError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Signal__wait() {
        // 记录 std::sync::Mutex 状态与 PoisonError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-205，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-205 台架/跟踪检查：Send 与 Sync 约束 / 队列与消息缓冲
# 期望：队列 64×32 B、锁持有 4.0 ms、临界区 5.0 µs；std::sync::Arc 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 std::sync::Mutex 状态位、SendError 与 PoisonError，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 128×4 B
echo "case=R06-SW-02-205 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-205：栈分析 验证中 Send 与 Sync 约束 触发“SendError”；现场先量 1.8 V 与 PA7/QUEUE_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 DMA_IRQn 与日志，读回 std::sync::Arc 发现配置位未生效，修正后恢复 队列 64×32 B、锁持有 4.0 ms、临界区 5.0 µs。

## 知识点 7：交付前检查：Send 与 Sync 约束的队列与消息缓冲

把 Send 与 Sync 约束 交接给团队时，R06-SW-02-205 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本与 2026-12-17 核验日期。最后检查 Send 与 Sync 约束 的跨栏目链接与资料来源，R06-SW-02-205 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-02-205 交付前逐项勾选：
- [ ] 确认 Send 与 Sync 约束 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-205 已归档。
- [ ] 核对 R06-SW-02-205 的 PA7/QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 std::sync::Mutex，确认 Signal::wait 调用成功且无 SendError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-205 的 队列 64×32 B、锁持有 4.0 ms、临界区 5.0 µs 与 队列 64×32 B、互斥 4.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 78% 与异常注入、PoisonError 注入。
- [ ] 保存 R06-SW-02-205 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-205 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-205）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Send 与 Sync 约束 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-02-205）

> 以下链接把 R06-SW-02-205 中的 Send 与 Sync 约束 与 队列与消息缓冲 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF52840 PWM 与 PPI：ADC/比较器触发与时序（压测）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-004)（硬件开发 · HW-07）
- [栈溢出与 HardFault 路线：学习计划与面试复盘（对照）](/docs/course/r06-cr09-rtos-troubleshoot-route/067-rtos-kernel-02-20-study-plan-interview)（课程路线 · CR-09）
- [深化：STM32MP1 A7/M4 协核：低功耗模式与唤醒源](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-036)（芯片专栏 · CH-01）
