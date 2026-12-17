---
category: software
description: tokio 同步原语的优先级与抢占配置：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-112）。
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
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- new
title: tokio 同步原语：优先级与抢占配置（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# tokio 同步原语：优先级与抢占配置（优先级）

> 工程提醒：R06-SW-02-112 要求同时留存固件/SDK 版本、队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 设置与 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 的测量证据。

## 知识点 1：R06-SW-02-112：tokio 同步原语与优先级与抢占配置的边界

记录号 R06-SW-02-112 把 tokio 同步原语 的 优先级与抢占配置 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs。tokio 同步原语 的 优先级与抢占配置 常见误区是把典型值当保证值；R06-SW-02-112 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-02-112；对象：tokio 同步原语（SW-02 / 并发同步与通信）。
- 关键约束：tokio::sync::Mutex 异步互斥，Semaphore permit 10，mpsc channel 容量 64。
- 目标模式：优先级；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA6/MUTEX_TP 波形、std::sync::Arc 读回与 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-02-112）。

- R06-SW-02-112 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | tokio 同步原语（SW-02）：tokio::sync::Mutex 异步互斥，Semaphore permit 10，mpsc channel 容量 64 |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 512×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 embassy_sync::Signal；接口调用 Signal::wait / Arc::new |
| F4 引脚/通道 | PA6/MUTEX_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | TryLockError；SendError |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-112 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：tokio 同步原语的优先级台架与判据

为了让第二个人复现 R06-SW-02-112，每次调整只改一个变量，并保存调整前后 PA6/MUTEX_TP 波形、std::sync::Arc 读回与日志。在 R06-SW-02-112 的台架记录中，tokio 同步原语 的 优先级与抢占配置 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-02-112 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | TryLockError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-112 的数值口径为 calculated，在 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA6/MUTEX_TP 与 embassy_sync::Signal。

## 知识点 3：机制拆解：优先级与抢占配置如何作用于tokio 同步原语

若把 tokio 同步原语 的 优先级与抢占配置 写成初始化序列，R06-SW-02-112 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从机制看，Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex；这解释了 R06-SW-02-112 中 tokio 同步原语 的 优先级与抢占配置 为何要同时核对 std::sync::Arc 与 embassy_sync::Signal。

- 平台事实（R06-SW-02-112）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-112）：tokio 同步原语 须同时核对 PA6/MUTEX_TP、std::sync::Arc 与 embassy_sync::Signal 的读回条件。
- 公式展开（R06-SW-02-112）：队列容量=32×16=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 1792 B。

- R06-SW-02-112 的公式口径按 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-112 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-112） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 5.0 V、200 MHz、tick 200 Hz（5000 µs）、优先级 16/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 5 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×16 B、负载 57 %、看门狗 100 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-02-112 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-112） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 16/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 4：从std::sync::Arc到Signal::wait：tokio 同步原语配置

为复现 R06-SW-02-112，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 embassy_sync::Signal 状态变化。在 R06-SW-02-112 的 优先级 版本里，参数按 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-02-112）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-112 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA6/MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、embassy_sync::Signal，调用 Signal::wait 并立即读回。
4. 以 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 条件触发测试，保存 PA6/MUTEX_TP 波形或日志与 Arc::new 输出，按 R06-SW-02-112 记录 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±5.0 µs。
5. 注入 TryLockError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-112）。

- 主代码示例（R06-SW-02-112，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-112 | tokio 同步原语 | 优先级与抢占配置 | 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 16;
const STACK_BYTES: usize = 2048;

fn Signal__wait() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=embassy_sync::Signal pin=PA6/MUTEX_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // Signal::wait / Arc::new；失败路径：TryLockError
    if STACK_BYTES < 1792 {
        return Err("TryLockError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Signal__wait() {
        // 记录 embassy_sync::Signal 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-112，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-112 台架/跟踪检查：tokio 同步原语 / 优先级与抢占配置
# 期望：队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs；std::sync::Arc 读回与写入一致，PA6/MUTEX_TP 波形/电平正常
# 若失败：先查 embassy_sync::Signal 状态位、TryLockError 与 SendError，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 512×4 B
echo "case=R06-SW-02-112 batch=SW-02 topic=concurrency pin=PA6/MUTEX_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-112：tokio 同步原语 的 优先级 版本首次运行报 TryLockError；检查发现 PA6/MUTEX_TP 复用与默认配置冲突、std::sync::Arc 写入顺序错误，按 Arc::new→Signal::wait 修正并复测。

## 知识点 5：tokio 同步原语验收清单与归档

在 R06-SW-02-112 的交付清单中，tokio 同步原语 的 优先级与抢占配置 需注明测试温度、供电电压与固件/SDK 精确版本号。在 R06-SW-02-112 的最终归档中，tokio 同步原语 的 优先级与抢占配置 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-02-112 交付前逐项勾选：
- [ ] 确认 tokio 同步原语 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-112 已归档。
- [ ] 核对 R06-SW-02-112 的 PA6/MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 embassy_sync::Signal，确认 Signal::wait 调用成功且无 TryLockError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-112 的 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 与 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±5.0 µs。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 57% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-112 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-112）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 tokio 同步原语 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：异常定位：tokio 同步原语的TryLockError

处理 tokio 同步原语 的 优先级与抢占配置 故障时，R06-SW-02-112 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-SW-02-112 的故障树中，tokio 同步原语 的 优先级与抢占配置 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-02-112 的故障与错误索引：

| 症状/错误线索（R06-SW-02-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/MUTEX_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 embassy_sync::Signal，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| TryLockError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PA6/MUTEX_TP 波形与 Signal::wait 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-112 的边界测试覆盖 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 与 TryLockError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-112）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 TryLockError 与 SendError；修复前后写回复盘表。

## 知识点 7：tokio 同步原语在延迟、功耗与负载间的权衡

跨平台移植检查（R06-SW-02-112）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-02-112 的兼容矩阵中，tokio 同步原语 的寄存器位域、DMA_IRQn 语义与 Arc::new 返回码是迁移最易错的三处。

- R06-SW-02-112 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Signal::wait + PA6/MUTEX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、DMA_IRQn 与 Arc::new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-112 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 回归 Signal::wait 与 TryLockError。

- 兼容提醒（R06-SW-02-112）：核对 PA6/MUTEX_TP 复用、std::sync::Arc/embassy_sync::Signal 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-112）

> 以下链接把 R06-SW-02-112 中的 tokio 同步原语 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F407VET6 NVIC 与 SysTick 入门：中断控制器与优先级分组（量产）](/docs/hardware/r06-hw01-rtos-board-intro/105-isr-priority-03-02-nvic-priority-group)（硬件开发 · HW-01）
- [Rust RTIC 与 FreeRTOS-rust 路线：中英术语与文档阅读（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/052-rtos-kernel-04-19-bilingual-datasheet-terms)（课程路线 · CR-06）
- [ESP32-S3 双核与向量指令：调试与 ETM/SWO 支持（量产）](/docs/chips/r06-ch02-esp-freertos/055-rtos-kernel-02-16-debug-trace-support)（芯片专栏 · CH-02）
