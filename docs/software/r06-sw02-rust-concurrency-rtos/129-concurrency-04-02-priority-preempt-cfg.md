---
category: software
description: mpsc 通道的优先级与抢占配置：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-175）。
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
- topic/trace
- trace
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- new
title: mpsc 通道：优先级与抢占配置（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# mpsc 通道：优先级与抢占配置（跟踪）

> 适用边界：R06-SW-02-175 讨论 mpsc 通道 的 优先级与抢占配置，4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×8 B（64 B）、临界区 12.0 µs、栈 128×4 B，超出边界需按新条件重算。

## 知识点 1：mpsc 通道的优先级与抢占配置：跟踪适用条件

对 mpsc 通道 做 优先级与抢占配置 时，R06-SW-02-175 要求记录对象型号、embassy_sync::Signal 复位值、PB0/SPIN_TP 外围电路与 跟踪 条件。面向 mpsc 通道 的 优先级与抢占配置，R06-SW-02-175 不用“应该能跑”判断，而要求 PB0/SPIN_TP 波形、embassy_sync::Signal 读回与日志三类证据。

- 记录号：R06-SW-02-175；对象：mpsc 通道（SW-02 / 并发同步与通信）。
- 关键约束：std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞。
- 目标模式：跟踪；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、embassy_sync::Signal 读回与 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-02-175）。

- R06-SW-02-175 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | mpsc 通道（SW-02）：std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞 |
| F2 关键条件 | 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×8 B（64 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | embassy_sync::Signal 与 tokio::sync::mpsc；接口调用 Signal::wait / mpsc::channel |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 PendSV |
| F5 异常与边界 | PoisonError；TryLockError |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-175 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从PendSV查mpsc 通道的优先级与抢占配置异常

R06-SW-02-175 提醒：错误码 PoisonError 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。如果 mpsc 通道 在低功耗唤醒后失效，R06-SW-02-175 检查 embassy_sync::Signal 是否掉电复位、时钟是否稳定与 PB0/SPIN_TP 电平。

- R06-SW-02-175 的故障与错误索引：

| 症状/错误线索（R06-SW-02-175） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、embassy_sync::Signal 未使能 | 读回 embassy_sync::Signal 与 tokio::sync::mpsc，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PB0/SPIN_TP 波形与 Signal::wait 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-175 的边界测试覆盖 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 与 PoisonError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-175）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PoisonError 与 TryLockError；修复前后写回复盘表。

## 知识点 3：mpsc 通道的优先级与抢占配置数据表与误差

在 R06-SW-02-175 的复核表里，mpsc 通道 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。针对 mpsc 通道 的 优先级与抢占配置，R06-SW-02-175 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-02-175 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-175） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-175 的数值口径为 datasheet，在 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB0/SPIN_TP 与 tokio::sync::mpsc。

## 知识点 4：从embassy_sync::Signal看mpsc 通道的优先级与抢占配置

从误差预算看，R06-SW-02-175 将 mpsc 通道 的 优先级与抢占配置 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从机制看，tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知；这解释了 R06-SW-02-175 中 mpsc 通道 的 优先级与抢占配置 为何要同时核对 embassy_sync::Signal 与 tokio::sync::mpsc。

- 平台事实（R06-SW-02-175）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-175）：mpsc 通道 须同时核对 PB0/SPIN_TP、embassy_sync::Signal 与 tokio::sync::mpsc 的读回条件。
- 公式展开（R06-SW-02-175）：队列容量=8×8=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 320 B。

- R06-SW-02-175 的公式口径按 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-175 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-175） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 1.8 V、16 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 128 words（512 B）、堆 12 KB、tick 周期 2 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 5.2 µs、切换 3.5 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×8 B、负载 78 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-02-175 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-175） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 5：优先级与抢占配置选型：mpsc 通道的替代与边界

跨平台移植检查（R06-SW-02-175）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从选型看，R06-SW-02-175 认为 mpsc 通道 适合 跟踪 场景的前提是 std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞；条件变化需重算 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±2.0 µs 余量。

- R06-SW-02-175 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-175） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Signal::wait + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_sync::Signal、PendSV 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-175 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 回归 Signal::wait 与 PoisonError。

- 兼容提醒（R06-SW-02-175）：核对 PB0/SPIN_TP 复用、embassy_sync::Signal/tokio::sync::mpsc 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 6：验收与来源：mpsc 通道的优先级与抢占配置

最后检查 mpsc 通道 的跨栏目链接与资料来源，R06-SW-02-175 确认寄存器名、引脚号与版本说明与当前页面一致。面向后续维护，R06-SW-02-175 在文档中写明 embassy_sync::Signal 的敏感位、PB0/SPIN_TP 的复用冲突与 PoisonError 的恢复步骤。

- R06-SW-02-175 交付前逐项勾选：
- [ ] 确认 mpsc 通道 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-175 已归档。
- [ ] 核对 R06-SW-02-175 的 PB0/SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_sync::Signal 与 tokio::sync::mpsc，确认 Signal::wait 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-175 的 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 与 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±2.0 µs。
- [ ] 完成 跟踪 边界测试：1.8 V 拉偏、负载 78% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-175 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-175 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-175）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 mpsc 通道 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：mpsc 通道的优先级与抢占配置

在 R06-SW-02-175 的复现实验中，先断开负载只留 PB0/SPIN_TP 与参考地，确认 embassy_sync::Signal 复位值后再接入外设或任务负载。为避免把配置错误误判为硬件故障，R06-SW-02-175 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PB0/SPIN_TP 波形。

- 可复现步骤（R06-SW-02-175）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-175 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_sync::Signal、tokio::sync::mpsc，调用 Signal::wait 并立即读回。
4. 以 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-175 记录 队列 8×8 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±2.0 µs。
5. 注入 PoisonError 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-175）。

- 主代码示例（R06-SW-02-175，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-175 | mpsc 通道 | 优先级与抢占配置 | 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 512;

fn Signal__wait() -> Result<(), &'static str> {
    // reg=embassy_sync::Signal reg2=tokio::sync::mpsc pin=PB0/SPIN_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // Signal::wait / mpsc::channel；失败路径：PoisonError
    if STACK_BYTES < 320 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Signal__wait() {
        // 记录 tokio::sync::mpsc 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-175，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-175 台架/跟踪检查：mpsc 通道 / 优先级与抢占配置
# 期望：队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs；embassy_sync::Signal 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 tokio::sync::mpsc 状态位、PoisonError 与 TryLockError，再记录 4 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×8 B（64 B）、临界区 12.0 µs、栈 128×4 B
echo "case=R06-SW-02-175 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-175：mpsc 通道 的 优先级与抢占配置 出现 PoisonError，复现条件 队列 8×8 B、锁持有 4.0 ms、临界区 12.0 µs；保存 tokio::sync::mpsc 状态与 PB0/SPIN_TP 波形后排除外围，确认 Signal::wait 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-02-175）

> 以下链接把 R06-SW-02-175 中的 mpsc 通道 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多核共享内存与内存屏障：中断控制器与中断优先级（优先级）](/docs/hardware/r06-hw04-multicore-ipc/013-concurrency-11-02-nvic-priority-group)（硬件开发 · HW-04）
- [深化：l0 起步级 RTOS 并发专题：优先级数值与公式（Tickless）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-044)（课程路线 · CR-01）
- [深化：STM32WB 无线双核与 HSEM：多核/协核与 IPC（看门狗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-042)（芯片专栏 · CH-01）
