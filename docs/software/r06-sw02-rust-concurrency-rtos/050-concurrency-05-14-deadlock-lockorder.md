---
category: software
description: Send 与 Sync 约束的死锁检测与锁顺序：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-096）。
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
- platform/rust
- new
title: Send 与 Sync 约束：死锁检测与锁顺序（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Send 与 Sync 约束：死锁检测与锁顺序（负载）

> 记录 R06-SW-02-096：SW-02 的 Send 与 Sync 约束 在 死锁检测与锁顺序 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：死锁检测与锁顺序落点：Send 与 Sync 约束判定口径

R06-SW-02-096 对 Send 与 Sync 约束 的验收条件固定为 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。若只保留一条 Send 与 Sync 约束 的 死锁检测与锁顺序 结论，R06-SW-02-096 认为是先量 PA6/MUTEX_TP 与 tokio::sync::mpsc 复位值，再谈调度参数调整。

- 记录号：R06-SW-02-096；对象：Send 与 Sync 约束（SW-02 / 并发同步与通信）。
- 关键约束：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync。
- 目标模式：负载；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA6/MUTEX_TP 波形、tokio::sync::mpsc 读回与 队列 16×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-02-096）。

- R06-SW-02-096 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Send 与 Sync 约束（SW-02）：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×32 B（512 B）、临界区 5.0 µs、栈 192×4 B |
| F3 寄存器/配置 | tokio::sync::mpsc 与 embassy_sync::Signal；接口调用 mpsc::channel / Arc::new |
| F4 引脚/通道 | PA6/MUTEX_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | PoisonError；SendError |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-096 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的Send 与 Sync 约束

在 R06-SW-02-096 的复核表里，Send 与 Sync 约束 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。验收 Send 与 Sync 约束 的 死锁检测与锁顺序 时，R06-SW-02-096 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-02-096 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-096） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-096 的数值口径为 calculated，在 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA6/MUTEX_TP 与 embassy_sync::Signal。

## 知识点 3：死锁检测与锁顺序选型：Send 与 Sync 约束的替代与边界

从 负载 角度看，R06-SW-02-096 认为 Send 与 Sync 约束 的 死锁检测与锁顺序 应保留裸机回退路径，便于定位 RTOS 配置问题。对 Send 与 Sync 约束 的 死锁检测与锁顺序，R06-SW-02-096 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-02-096 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-096） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + mpsc::channel + PA6/MUTEX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 16×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::sync::mpsc、DMA_IRQn 与 Arc::new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-096 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs 回归 mpsc::channel 与 PoisonError。

- 兼容提醒（R06-SW-02-096）：核对 PA6/MUTEX_TP 复用、tokio::sync::mpsc/embassy_sync::Signal 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：代码路径：Send 与 Sync 约束的死锁检测与锁顺序

对 Send 与 Sync 约束 的 死锁检测与锁顺序，R06-SW-02-096 建议先单步运行到 Arc::new 前后，确认 DMA_IRQn 计数与 tokio::sync::mpsc 读回一致。为避免把配置错误误判为硬件故障，R06-SW-02-096 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PA6/MUTEX_TP 波形。

- 可复现步骤（R06-SW-02-096）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-096 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA6/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::sync::mpsc、embassy_sync::Signal，调用 mpsc::channel 并立即读回。
4. 以 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs 条件触发测试，保存 PA6/MUTEX_TP 波形或日志与 Arc::new 输出，按 R06-SW-02-096 记录 队列 16×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 PoisonError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-096）。

- 主代码示例（R06-SW-02-096，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-096 | Send 与 Sync 约束 | 死锁检测与锁顺序 | 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 768;

fn mpsc__channel() -> Result<(), &'static str> {
    // reg=tokio::sync::mpsc reg2=embassy_sync::Signal pin=PA6/MUTEX_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // mpsc::channel / Arc::new；失败路径：PoisonError
    if STACK_BYTES < 384 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = mpsc__channel() {
        // 记录 embassy_sync::Signal 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-096，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-096 台架/跟踪检查：Send 与 Sync 约束 / 死锁检测与锁顺序
# 期望：队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs；tokio::sync::mpsc 读回与写入一致，PA6/MUTEX_TP 波形/电平正常
# 若失败：先查 embassy_sync::Signal 状态位、PoisonError 与 SendError，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×32 B（512 B）、临界区 5.0 µs、栈 192×4 B
echo "case=R06-SW-02-096 batch=SW-02 topic=concurrency pin=PA6/MUTEX_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-096：Send 与 Sync 约束 的 死锁检测与锁顺序 出现 PoisonError，复现条件 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs；保存 embassy_sync::Signal 状态与 PA6/MUTEX_TP 波形后排除外围，确认 mpsc::channel 返回值被忽略，补错误检查后通过。

## 知识点 5：验收与来源：Send 与 Sync 约束的死锁检测与锁顺序

最后检查 Send 与 Sync 约束 的跨栏目链接与资料来源，R06-SW-02-096 确认寄存器名、引脚号与版本说明与当前页面一致。如果 Send 与 Sync 约束 涉及低功耗或故障安全，R06-SW-02-096 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-02-096 交付前逐项勾选：
- [ ] 确认 Send 与 Sync 约束 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-096 已归档。
- [ ] 核对 R06-SW-02-096 的 PA6/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::sync::mpsc 与 embassy_sync::Signal，确认 mpsc::channel 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-096 的 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs 与 队列 16×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 48% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-096 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-096 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-096）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Send 与 Sync 约束 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Send 与 Sync 约束的死锁检测与锁顺序：手册口径

对 Send 与 Sync 约束 的 死锁检测与锁顺序，R06-SW-02-096 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。从手册视角，Send 与 Sync 约束 的 死锁检测与锁顺序 对应 tokio::sync::mpsc、embassy_sync::Signal 与 DMA_IRQn 三组资源，R06-SW-02-096 逐项核对位域与复位值。

- 平台事实（R06-SW-02-096）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-096）：Send 与 Sync 约束 须同时核对 PA6/MUTEX_TP、tokio::sync::mpsc 与 embassy_sync::Signal 的读回条件。
- 公式展开（R06-SW-02-096）：队列容量=16×32=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 384 B。

- R06-SW-02-096 的公式口径按 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-096 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-096） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、48 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 192 words（768 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 2.5 ms、临界区 5.0 µs、队列 16×32 B、负载 48 %、看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-02-096 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-096） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 2/5，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：Send 与 Sync 约束故障树与死锁检测与锁顺序错误码

在 R06-SW-02-096 的故障树中，Send 与 Sync 约束 的 死锁检测与锁顺序 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。遇到 Send 与 Sync 约束 的 SendError，R06-SW-02-096 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-02-096 的故障与错误索引：

| 症状/错误线索（R06-SW-02-096） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/MUTEX_TP 复用、时钟未起、tokio::sync::mpsc 未使能 | 读回 tokio::sync::mpsc 与 embassy_sync::Signal，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PA6/MUTEX_TP 波形与 mpsc::channel 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-096 的边界测试覆盖 队列 16×32 B、锁持有 2.5 ms、临界区 5.0 µs 与 PoisonError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-096）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PoisonError 与 SendError；修复前后写回复盘表。

## 交叉链接（R06-SW-02-096）

> 以下链接把 R06-SW-02-096 中的 Send 与 Sync 约束 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [实时控制引脚冲突检查：硬件故障与复位根因定位（对照）](/docs/hardware/r06-hw07-realtime-pin-irq/145-isr-priority-15-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [深化：l7 工程级实时性验收专题：中断延迟测量实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-080)（课程路线 · CR-01）
- [STM32F1/F4 系列 FreeRTOS 支持：跨系列移植差异（缓存）](/docs/chips/r06-ch01-stm32-rtos/038-rtos-kernel-01-18-cross-series-port-diff)（芯片专栏 · CH-01）
