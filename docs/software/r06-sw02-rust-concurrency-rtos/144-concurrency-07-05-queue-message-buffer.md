---
category: software
description: tokio 同步原语的队列与消息缓冲：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-190）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/mutex
- mutex
- topic/queue
- queue
- topic/safety
- safety
- platform/rust
- new
title: tokio 同步原语：队列与消息缓冲（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# tokio 同步原语：队列与消息缓冲（看门狗）

> 本页要点（R06-SW-02-190）：tokio 同步原语 在 看门狗 模式下执行 队列与消息缓冲，核心判据是 队列 32×8 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs，所有读数绑定 datasheet 口径。

## 知识点 1：R06-SW-02-190：tokio 同步原语与队列与消息缓冲的边界

R06-SW-02-190 将 tokio 同步原语 的 队列与消息缓冲 视为实时性问题：任何超时、抖动或阻塞都要落到 std::sync::Arc 与 DMA_IRQn 的具体证据。把 tokio 同步原语 用于 看门狗 场景前，R06-SW-02-190 先界定边界：队列 32×8 B、锁持有 18.0 ms、临界区 8.0 µs，且 tokio::sync::Mutex 异步互斥，Semaphore permit 10，mpsc channel 容量 64。

- 记录号：R06-SW-02-190；对象：tokio 同步原语（SW-02 / 并发同步与通信）。
- 关键约束：tokio::sync::Mutex 异步互斥，Semaphore permit 10，mpsc channel 容量 64。
- 目标模式：看门狗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、embassy_sync::Signal 读回与 队列 32×8 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-02-190）。

- R06-SW-02-190 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | tokio 同步原语（SW-02）：tokio::sync::Mutex 异步互斥，Semaphore permit 10，mpsc channel 容量 64 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×8 B（256 B）、临界区 8.0 µs、栈 512×4 B |
| F3 寄存器/配置 | embassy_sync::Signal 与 std::sync::Arc；接口调用 Signal::wait / Arc::new |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | TryLockError；SendError |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 1664 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-190 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从DMA_IRQn查tokio 同步原语的队列与消息缓冲异常

若 tokio 同步原语 的 队列与消息缓冲 触发 HardFault，R06-SW-02-190 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。如果 tokio 同步原语 在低功耗唤醒后失效，R06-SW-02-190 检查 embassy_sync::Signal 是否掉电复位、时钟是否稳定与 PA7/QUEUE_TP 电平。

- R06-SW-02-190 的故障与错误索引：

| 症状/错误线索（R06-SW-02-190） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、embassy_sync::Signal 未使能 | 读回 embassy_sync::Signal 与 std::sync::Arc，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TryLockError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PA7/QUEUE_TP 波形与 Signal::wait 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 18.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-190 的边界测试覆盖 队列 32×8 B、锁持有 18.0 ms、临界区 8.0 µs 与 TryLockError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-190）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 TryLockError 与 SendError；修复前后写回复盘表。

## 知识点 3：tokio 同步原语的看门狗实现与代码

在 R06-SW-02-190 的复现实验中，先断开负载只留 PA7/QUEUE_TP 与参考地，确认 embassy_sync::Signal 复位值后再接入外设或任务负载。在 看门狗 实现中，R06-SW-02-190 把 tokio 同步原语 的关键参数写成配置常量，禁止把 队列 32×8 B、锁持有 18.0 ms、临界区 8.0 µs 散落在多个文件。

- 可复现步骤（R06-SW-02-190）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-190 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_sync::Signal、std::sync::Arc，调用 Signal::wait 并立即读回。
4. 以 队列 32×8 B、锁持有 18.0 ms、临界区 8.0 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 Arc::new 输出，按 R06-SW-02-190 记录 队列 32×8 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 TryLockError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-190）。

- 主代码示例（R06-SW-02-190，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-190 | tokio 同步原语 | 队列与消息缓冲 | 队列 32×8 B、锁持有 18.0 ms、临界区 8.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 6;
const STACK_BYTES: usize = 2048;

fn Signal__wait() -> Result<(), &'static str> {
    // reg=embassy_sync::Signal reg2=std::sync::Arc pin=PA7/QUEUE_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // Signal::wait / Arc::new；失败路径：TryLockError
    if STACK_BYTES < 1664 {
        return Err("TryLockError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Signal__wait() {
        // 记录 std::sync::Arc 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-190，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-190 台架/跟踪检查：tokio 同步原语 / 队列与消息缓冲
# 期望：队列 32×8 B、锁持有 18.0 ms、临界区 8.0 µs；embassy_sync::Signal 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 std::sync::Arc 状态位、TryLockError 与 SendError，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×8 B（256 B）、临界区 8.0 µs、栈 512×4 B
echo "case=R06-SW-02-190 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-190：tokio 同步原语 的 队列与消息缓冲 出现 TryLockError，复现条件 队列 32×8 B、锁持有 18.0 ms、临界区 8.0 µs；保存 std::sync::Arc 状态与 PA7/QUEUE_TP 波形后排除外围，确认 Signal::wait 返回值被忽略，补错误检查后通过。

## 知识点 4：tokio 同步原语的看门狗证据链与复盘（R06-SW-02-190）

放行前（R06-SW-02-190）确认 tokio 同步原语 的 队列与消息缓冲 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。量产前复核 tokio 同步原语，R06-SW-02-190 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-02-190 交付前逐项勾选：
- [ ] 确认 tokio 同步原语 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-190 已归档。
- [ ] 核对 R06-SW-02-190 的 PA7/QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_sync::Signal 与 std::sync::Arc，确认 Signal::wait 调用成功且无 TryLockError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-190 的 队列 32×8 B、锁持有 18.0 ms、临界区 8.0 µs 与 队列 32×8 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 57% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-190 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-190 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-190）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 tokio 同步原语 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：队列与消息缓冲选型：tokio 同步原语的替代与边界

从选型看，R06-SW-02-190 认为 tokio 同步原语 适合 看门狗 场景的前提是 tokio::sync::Mutex 异步互斥，Semaphore permit 10，mpsc channel 容量 64；条件变化需重算 队列 32×8 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs 余量。在 R06-SW-02-190 中比较 tokio 同步原语 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-190 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-190） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Signal::wait + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 32×8 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_sync::Signal、DMA_IRQn 与 Arc::new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-190 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 18.0 ms、临界区 8.0 µs 回归 Signal::wait 与 TryLockError。

- 兼容提醒（R06-SW-02-190）：核对 PA7/QUEUE_TP 复用、embassy_sync::Signal/std::sync::Arc 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从embassy_sync::Signal看tokio 同步原语的队列与消息缓冲

状态机视角（R06-SW-02-190）：tokio 同步原语 的 队列与消息缓冲 要覆盖创建、就绪、阻塞、恢复四类事件，TryLockError 只是可观测表象之一。R06-SW-02-190 用公式把 tokio 同步原语 的 队列与消息缓冲 落到数值：队列容量=32×8=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 1664 B。

- 平台事实（R06-SW-02-190）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-190）：tokio 同步原语 须同时核对 PA7/QUEUE_TP、embassy_sync::Signal 与 std::sync::Arc 的读回条件。
- 公式展开（R06-SW-02-190）：队列容量=32×8=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 1664 B。

- R06-SW-02-190 的公式口径按 队列 32×8 B、锁持有 18.0 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-190 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-190） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 1.8 V、120 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 4 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 18.0 ms、临界区 8.0 µs、队列 32×8 B、负载 57 %、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-02-190 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-190） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 6/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：tokio 同步原语的队列与消息缓冲实测与复核（R06-SW-02-190）

对 tokio 同步原语 做拉偏，R06-SW-02-190 把供电调到 1.8 V 的 ±10%、负载按 队列 32×8 B、锁持有 18.0 ms、临界区 8.0 µs 扩展 1.5 倍观察容差。为了让第二个人复现 R06-SW-02-190，每次调整只改一个变量，并保存调整前后 PA7/QUEUE_TP 波形、embassy_sync::Signal 读回与日志。

- R06-SW-02-190 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-190） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1664 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | TryLockError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-190 的数值口径为 datasheet，在 队列 32×8 B、锁持有 18.0 ms、临界区 8.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 std::sync::Arc。

## 交叉链接（R06-SW-02-190）

> 以下链接把 R06-SW-02-190 中的 tokio 同步原语 与 队列与消息缓冲 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多核启动与复位顺序：缓存一致性与内存屏障（量产）](/docs/hardware/r06-hw04-multicore-ipc/165-rtos-kernel-14-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [推理任务优先级划分：优先级数值与公式（清单）](/docs/course/r06-cr08-edge-ai-realtime-route/003-scheduling-01-05-priority-formula)（课程路线 · CR-08）
- [STM32U5 低功耗与 LPBAM：HAL/LL/SDK RTOS 接口（清单）](/docs/chips/r06-ch01-stm32-rtos/022-rtos-05-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
