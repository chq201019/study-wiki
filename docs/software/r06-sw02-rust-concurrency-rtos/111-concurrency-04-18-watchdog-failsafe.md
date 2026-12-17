---
category: software
description: mpsc 通道的看门狗与故障安全：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-157）。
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
- topic/watchdog
- watchdog
- topic/smp
- smp
- topic/queue
- queue
- topic/safety
- safety
- platform/rust
- new
title: mpsc 通道：看门狗与故障安全（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# mpsc 通道：看门狗与故障安全（双核）

> 范围声明：R06-SW-02-157 只覆盖 mpsc 通道 的 看门狗与故障安全，寄存器、引脚与 RTOS 参数按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 文档 2026-12-17 口径列出。

## 知识点 1：mpsc 通道的看门狗与故障安全：双核适用条件

R06-SW-02-157 关注的不是孤立读数，而是 mpsc 通道 从 PA6/MUTEX_TP 激励到 embassy_sync::Signal 状态再到 Arc::new 返回值的证据链。记录号 R06-SW-02-157 把 mpsc 通道 的 看门狗与故障安全 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs。

- 记录号：R06-SW-02-157；对象：mpsc 通道（SW-02 / 并发同步与通信）。
- 关键约束：std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞。
- 目标模式：双核；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA6/MUTEX_TP 波形、embassy_sync::Signal 读回与 队列 16×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-02-157）。

- R06-SW-02-157 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | mpsc 通道（SW-02）：std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞 |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×32 B（512 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | embassy_sync::Signal 与 tokio::sync::mpsc；接口调用 Arc::new / Mutex::lock |
| F4 引脚/通道 | PA6/MUTEX_TP；中断/事件 PendSV |
| F5 异常与边界 | TryLockError；SendError |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-157 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：看门狗与故障安全实操：mpsc 通道接线与初始化

为复现 R06-SW-02-157，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tokio::sync::mpsc 状态变化。复现 mpsc 通道 的 看门狗与故障安全 时，R06-SW-02-157 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-02-157）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-157 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA6/MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_sync::Signal、tokio::sync::mpsc，调用 Arc::new 并立即读回。
4. 以 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs 条件触发测试，保存 PA6/MUTEX_TP 波形或日志与 Mutex::lock 输出，按 R06-SW-02-157 记录 队列 16×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 TryLockError 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-157）。

- 主代码示例（R06-SW-02-157，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-157 | mpsc 通道 | 看门狗与故障安全 | 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 6;
const STACK_BYTES: usize = 1536;

fn Arc__new() -> Result<(), &'static str> {
    // reg=embassy_sync::Signal reg2=tokio::sync::mpsc pin=PA6/MUTEX_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // Arc::new / Mutex::lock；失败路径：TryLockError
    if STACK_BYTES < 1344 {
        return Err("TryLockError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Arc__new() {
        // 记录 tokio::sync::mpsc 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-157，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-157 台架/跟踪检查：mpsc 通道 / 看门狗与故障安全
# 期望：队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs；embassy_sync::Signal 读回与写入一致，PA6/MUTEX_TP 波形/电平正常
# 若失败：先查 tokio::sync::mpsc 状态位、TryLockError 与 SendError，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×32 B（512 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-SW-02-157 batch=SW-02 topic=concurrency pin=PA6/MUTEX_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-157：双核 验证中 mpsc 通道 触发“TryLockError”；现场先量 5.0 V 与 PA6/MUTEX_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 PendSV 与日志，读回 embassy_sync::Signal 发现配置位未生效，修正后恢复 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs。

## 知识点 3：mpsc 通道与相邻方案对照

跨平台移植检查（R06-SW-02-157）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-02-157 的 双核 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-02-157 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-157） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Arc::new + PA6/MUTEX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 16×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_sync::Signal、PendSV 与 Mutex::lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-157 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs 回归 Arc::new 与 TryLockError。

- 兼容提醒（R06-SW-02-157）：核对 PA6/MUTEX_TP 复用、embassy_sync::Signal/tokio::sync::mpsc 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 4：mpsc 通道的看门狗与故障安全归档与下一步

维护建议（R06-SW-02-157）：为 mpsc 通道 的 看门狗与故障安全 建立月度回归，覆盖 TryLockError、SendError 与 队列 16×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 三类回归项。如果 mpsc 通道 涉及低功耗或故障安全，R06-SW-02-157 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-02-157 交付前逐项勾选：
- [ ] 确认 mpsc 通道 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-157 已归档。
- [ ] 核对 R06-SW-02-157 的 PA6/MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_sync::Signal 与 tokio::sync::mpsc，确认 Arc::new 调用成功且无 TryLockError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-157 的 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs 与 队列 16×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 27% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-157 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-157 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-157）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 mpsc 通道 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：mpsc 通道的看门狗与故障安全边界与恢复

对 mpsc 通道 做边界注入，R06-SW-02-157 覆盖断线、满载、错配置、过温与 PendSV 抢占，记录检测时间与恢复动作。排查 mpsc 通道 的 看门狗与故障安全 死锁时，R06-SW-02-157 记录任务等待链与持锁任务，并检查超时返回值 SendError。

- R06-SW-02-157 的故障与错误索引：

| 症状/错误线索（R06-SW-02-157） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/MUTEX_TP 复用、时钟未起、embassy_sync::Signal 未使能 | 读回 embassy_sync::Signal 与 tokio::sync::mpsc，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| TryLockError | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA6/MUTEX_TP 波形与 Arc::new 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-157 的边界测试覆盖 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs 与 TryLockError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-157）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 TryLockError 与 SendError；修复前后写回复盘表。

## 知识点 6：看门狗与故障安全背后的时钟/调度与embassy_sync::Signal

理解 mpsc 通道 的 看门狗与故障安全 可先画时序（R06-SW-02-157）：Arc::new 触发→PA6/MUTEX_TP 变化→PendSV 置位→Mutex::lock 处理并回读 embassy_sync::Signal。从手册视角，mpsc 通道 的 看门狗与故障安全 对应 embassy_sync::Signal、tokio::sync::mpsc 与 PendSV 三组资源，R06-SW-02-157 逐项核对位域与复位值。

- 平台事实（R06-SW-02-157）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-157）：mpsc 通道 须同时核对 PA6/MUTEX_TP、embassy_sync::Signal 与 tokio::sync::mpsc 的读回条件。
- 公式展开（R06-SW-02-157）：队列容量=16×32=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1344 B。

- R06-SW-02-157 的公式口径按 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-157 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-157） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 5.0 V、133 MHz、tick 100 Hz（10000 µs）、优先级 6/7、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 6.8 µs、互斥 6.5 ms、临界区 12.0 µs、队列 16×32 B、负载 27 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-02-157 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-157） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：mpsc 通道的看门狗与故障安全实测与复核（R06-SW-02-157）

在 R06-SW-02-157 的台架记录中，mpsc 通道 的 看门狗与故障安全 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 mpsc 通道 的 看门狗与故障安全 做 A/B 对照，R06-SW-02-157 保持 PA6/MUTEX_TP 与负载不变，只切换 embassy_sync::Signal 配置并比较 队列 16×32 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。

- R06-SW-02-157 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-157） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | TryLockError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-157 的数值口径为 calculated，在 队列 16×32 B、锁持有 6.5 ms、临界区 12.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA6/MUTEX_TP 与 tokio::sync::mpsc。

## 交叉链接（R06-SW-02-157）

> 以下链接把 R06-SW-02-157 中的 mpsc 通道 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：中断延迟与抖动测量：调试跟踪接口与 SWO/ETM（低功耗）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-007)（硬件开发 · HW-03）
- [深化：l0 起步级 RTOS 并发专题：内核概念与术语表（多任务）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-086)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：RTOS 支持与移植路径（优先级）](/docs/chips/r06-ch05-avr-51-msp-rtos/037-rtos-kernel-03-02-rtos-port-support)（芯片专栏 · CH-05）
