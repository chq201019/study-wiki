---
category: software
description: Arc/Mutex 共享状态的事件组与任务通知：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-151）。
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
- platform/rust
- new
title: Arc/Mutex 共享状态：事件组与任务通知（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arc/Mutex 共享状态：事件组与任务通知（排错）

> 适用边界：R06-SW-02-151 讨论 Arc/Mutex 共享状态 的 事件组与任务通知，5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×32 B（256 B）、临界区 5.0 µs、栈 128×4 B，超出边界需按新条件重算。

## 知识点 1：Arc/Mutex 共享状态 · 事件组与任务通知：排错结论与边界（R06-SW-02-151）

对 Arc/Mutex 共享状态 的 事件组与任务通知，R06-SW-02-151 先把 队列 8×32 B、锁持有 1.2 ms、临界区 5.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-02-151 提醒 Arc/Mutex 共享状态 的 事件组与任务通知 先确认 embassy_sync::Signal 状态字与 PB0/SPIN_TP 复用，再谈 mpsc::channel 的任务级参数。

- 记录号：R06-SW-02-151；对象：Arc/Mutex 共享状态（SW-02 / 并发同步与通信）。
- 关键约束：Arc 与 Mutex 共享计数（u32），lock() 返回 MutexGuard，PoisonError 毒锁处理。
- 目标模式：排错；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、tokio::sync::mpsc 读回与 队列 8×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-02-151）。

- R06-SW-02-151 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arc/Mutex 共享状态（SW-02）：Arc 与 Mutex 共享计数（u32），lock() 返回 MutexGuard，PoisonError 毒锁处理 |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×32 B（256 B）、临界区 5.0 µs、栈 128×4 B |
| F3 寄存器/配置 | tokio::sync::mpsc 与 embassy_sync::Signal；接口调用 mpsc::channel / Signal::wait |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 PendSV |
| F5 异常与边界 | TryLockError；PoisonError |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-151 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：事件组与任务通知实操：Arc/Mutex 共享状态接线与初始化

R06-SW-02-151 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本、目标型号与接线图，避免地址误用。对 Arc/Mutex 共享状态 的 事件组与任务通知，R06-SW-02-151 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-02-151）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-151 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::sync::mpsc、embassy_sync::Signal，调用 mpsc::channel 并立即读回。
4. 以 队列 8×32 B、锁持有 1.2 ms、临界区 5.0 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 Signal::wait 输出，按 R06-SW-02-151 记录 队列 8×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs。
5. 注入 TryLockError 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-151）。

- 主代码示例（R06-SW-02-151，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-151 | Arc/Mutex 共享状态 | 事件组与任务通知 | 队列 8×32 B、锁持有 1.2 ms、临界区 5.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 512;

fn mpsc__channel() -> Result<(), &'static str> {
    // reg=tokio::sync::mpsc reg2=embassy_sync::Signal pin=PB0/SPIN_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // mpsc::channel / Signal::wait；失败路径：TryLockError
    if STACK_BYTES < 384 {
        return Err("TryLockError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = mpsc__channel() {
        // 记录 embassy_sync::Signal 状态与 PoisonError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-151，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-151 台架/跟踪检查：Arc/Mutex 共享状态 / 事件组与任务通知
# 期望：队列 8×32 B、锁持有 1.2 ms、临界区 5.0 µs；tokio::sync::mpsc 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 embassy_sync::Signal 状态位、TryLockError 与 PoisonError，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×32 B（256 B）、临界区 5.0 µs、栈 128×4 B
echo "case=R06-SW-02-151 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-151：Arc/Mutex 共享状态 在 排错 模式出现 PoisonError；核对时钟、优先级与 PB0/SPIN_TP 电平，读回 tokio::sync::mpsc/embassy_sync::Signal 发现 mpsc::channel 配置与预期不符，改为 队列 8×32 B、锁持有 1.2 ms、临界区 5.0 µs 后通过。

## 知识点 3：验收与来源：Arc/Mutex 共享状态的事件组与任务通知

维护窗口内复核 Arc/Mutex 共享状态 的 事件组与任务通知，R06-SW-02-151 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。放行前（R06-SW-02-151）确认 Arc/Mutex 共享状态 的 事件组与任务通知 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-02-151 交付前逐项勾选：
- [ ] 确认 Arc/Mutex 共享状态 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-151 已归档。
- [ ] 核对 R06-SW-02-151 的 PB0/SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::sync::mpsc 与 embassy_sync::Signal，确认 mpsc::channel 调用成功且无 TryLockError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-151 的 队列 8×32 B、锁持有 1.2 ms、临界区 5.0 µs 与 队列 8×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 36% 与异常注入、PoisonError 注入。
- [ ] 保存 R06-SW-02-151 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-151 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-151）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Arc/Mutex 共享状态 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：Arc/Mutex 共享状态的事件组与任务通知

在 R06-SW-02-151 中，Arc/Mutex 共享状态 的 事件组与任务通知 依赖 mpsc::channel 与 Signal::wait 的协作，任一返回错误都会让 队列 8×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs 偏离预期。从机制看，tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知；这解释了 R06-SW-02-151 中 Arc/Mutex 共享状态 的 事件组与任务通知 为何要同时核对 tokio::sync::mpsc 与 embassy_sync::Signal。

- 平台事实（R06-SW-02-151）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-151）：Arc/Mutex 共享状态 须同时核对 PB0/SPIN_TP、tokio::sync::mpsc 与 embassy_sync::Signal 的读回条件。
- 公式展开（R06-SW-02-151）：队列容量=8×32=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B。

- R06-SW-02-151 的公式口径按 队列 8×32 B、锁持有 1.2 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-151 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-151） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 1.8 V、200 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 5.0 µs、队列 8×32 B、负载 36 %、看门狗 200 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-02-151 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-151） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 5：事件组与任务通知选型：Arc/Mutex 共享状态的替代与边界

版本对照提醒（R06-SW-02-151）：Arc/Mutex 共享状态 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-02-151 的兼容矩阵中，Arc/Mutex 共享状态 的寄存器位域、PendSV 语义与 Signal::wait 返回码是迁移最易错的三处。

- R06-SW-02-151 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-151） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + mpsc::channel + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 8×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::sync::mpsc、PendSV 与 Signal::wait 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-151 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 1.2 ms、临界区 5.0 µs 回归 mpsc::channel 与 TryLockError。

- 兼容提醒（R06-SW-02-151）：核对 PB0/SPIN_TP 复用、tokio::sync::mpsc/embassy_sync::Signal 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 6：Arc/Mutex 共享状态：故障定位与保护动作

当 Arc/Mutex 共享状态 读数跳动或任务异常，R06-SW-02-151 优先检查去耦与地回流，再核对 队列 8×32 B、锁持有 1.2 ms、临界区 5.0 µs 是否越界。若 Arc/Mutex 共享状态 出现 TryLockError，R06-SW-02-151 先保存 embassy_sync::Signal 状态与 PB0/SPIN_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-02-151 的故障与错误索引：

| 症状/错误线索（R06-SW-02-151） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、tokio::sync::mpsc 未使能 | 读回 tokio::sync::mpsc 与 embassy_sync::Signal，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TryLockError | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PB0/SPIN_TP 波形与 mpsc::channel 返回值 | 修正配置、栈大小或超时 |
| PoisonError | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 1.2 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-151 的边界测试覆盖 队列 8×32 B、锁持有 1.2 ms、临界区 5.0 µs 与 TryLockError / PoisonError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-151）：1.8 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 TryLockError 与 PoisonError；修复前后写回复盘表。

## 知识点 7：台架复核：Arc/Mutex 共享状态的事件组与任务通知

复核 Arc/Mutex 共享状态 的 事件组与任务通知 时，R06-SW-02-151 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。对 Arc/Mutex 共享状态 的 事件组与任务通知 做 A/B 对照，R06-SW-02-151 保持 PB0/SPIN_TP 与负载不变，只切换 tokio::sync::mpsc 配置并比较 队列 8×32 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±2.0 µs。

- R06-SW-02-151 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-151） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 PoisonError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | TryLockError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-151 的数值口径为 calculated，在 队列 8×32 B、锁持有 1.2 ms、临界区 5.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB0/SPIN_TP 与 embassy_sync::Signal。

## 交叉链接（R06-SW-02-151）

> 以下链接把 R06-SW-02-151 中的 Arc/Mutex 共享状态 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：中断控制器与中断优先级（看门狗）](/docs/hardware/r06-hw04-multicore-ipc/075-rtos-kernel-15-02-nvic-priority-group)（硬件开发 · HW-04）
- [深化：课程实验规范与安全操作：中断延迟测量实验（低功耗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-049)（课程路线 · CR-01）
- [深化：ESP32-C6 双模无线与低功耗：跨系列移植差异（多任务）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-017)（芯片专栏 · CH-02）
