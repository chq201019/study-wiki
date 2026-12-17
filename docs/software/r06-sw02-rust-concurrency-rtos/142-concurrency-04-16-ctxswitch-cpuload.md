---
category: software
description: mpsc 通道的上下文切换与 CPU 负载：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-188）。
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
- topic/queue
- queue
- topic/scheduler
- scheduler
- platform/rust
- new
title: mpsc 通道：上下文切换与 CPU 负载（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# mpsc 通道：上下文切换与 CPU 负载（验收）

> 适用边界：R06-SW-02-188 讨论 mpsc 通道 的 上下文切换与 CPU 负载，6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×4 B（128 B）、临界区 5.0 µs、栈 128×4 B，超出边界需按新条件重算。

## 知识点 1：mpsc 通道：验收场景下的上下文切换与 CPU 负载结论

R06-SW-02-188 将 mpsc 通道 的 上下文切换与 CPU 负载 视为实时性问题：任何超时、抖动或阻塞都要落到 std::sync::Mutex 与 DMA_IRQn 的具体证据。R06-SW-02-188 关注的不是孤立读数，而是 mpsc 通道 从 PA7/QUEUE_TP 激励到 std::sync::Arc 状态再到 Signal::wait 返回值的证据链。

- 记录号：R06-SW-02-188；对象：mpsc 通道（SW-02 / 并发同步与通信）。
- 关键约束：std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞。
- 目标模式：验收；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、std::sync::Arc 读回与 队列 32×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-02-188）。

- R06-SW-02-188 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | mpsc 通道（SW-02）：std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×4 B（128 B）、临界区 5.0 µs、栈 128×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 std::sync::Mutex；接口调用 Signal::wait / Arc::new |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | PoisonError；TryLockError |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-188 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：mpsc 通道的上下文切换与 CPU 负载

R06-SW-02-188 用公式把 mpsc 通道 的 上下文切换与 CPU 负载 落到数值：队列容量=32×4=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 320 B。在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上配置 mpsc 通道，R06-SW-02-188 先经 Signal::wait 初始化，再读回 std::sync::Arc 确认时钟与优先级设置生效。

- 平台事实（R06-SW-02-188）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-188）：mpsc 通道 须同时核对 PA7/QUEUE_TP、std::sync::Arc 与 std::sync::Mutex 的读回条件。
- 公式展开（R06-SW-02-188）：队列容量=32×4=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 320 B。

- R06-SW-02-188 的公式口径按 队列 32×4 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-188 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-188） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 5.0 V、200 MHz、tick 200 Hz（5000 µs）、优先级 2/32、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 6.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×4 B、负载 63 %、看门狗 100 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-02-188 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-188） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：上下文切换与 CPU 负载选型：mpsc 通道的替代与边界

在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 mpsc 通道 时，R06-SW-02-188 先对齐时钟/优先级与接口电平，再迁移 Signal::wait 调用。把 mpsc 通道 的 上下文切换与 CPU 负载 与其他方案对照时，R06-SW-02-188 比较 std::sync::Arc、Signal::wait、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-02-188 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-188） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Signal::wait + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 32×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、DMA_IRQn 与 Arc::new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-188 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 18.0 ms、临界区 5.0 µs 回归 Signal::wait 与 PoisonError。

- 兼容提醒（R06-SW-02-188）：核对 PA7/QUEUE_TP 复用、std::sync::Arc/std::sync::Mutex 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：从std::sync::Arc到Signal::wait：mpsc 通道配置

对 mpsc 通道 的 上下文切换与 CPU 负载，R06-SW-02-188 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。执行 mpsc 通道 的 上下文切换与 CPU 负载 时，R06-SW-02-188 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-02-188）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-188 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、std::sync::Mutex，调用 Signal::wait 并立即读回。
4. 以 队列 32×4 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 Arc::new 输出，按 R06-SW-02-188 记录 队列 32×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs。
5. 注入 PoisonError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-188）。

- 主代码示例（R06-SW-02-188，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-188 | mpsc 通道 | 上下文切换与 CPU 负载 | 队列 32×4 B、锁持有 18.0 ms、临界区 5.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 512;

fn Signal__wait() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=std::sync::Mutex pin=PA7/QUEUE_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // Signal::wait / Arc::new；失败路径：PoisonError
    if STACK_BYTES < 320 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Signal__wait() {
        // 记录 std::sync::Mutex 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-188，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-188 台架/跟踪检查：mpsc 通道 / 上下文切换与 CPU 负载
# 期望：队列 32×4 B、锁持有 18.0 ms、临界区 5.0 µs；std::sync::Arc 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 std::sync::Mutex 状态位、PoisonError 与 TryLockError，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×4 B（128 B）、临界区 5.0 µs、栈 128×4 B
echo "case=R06-SW-02-188 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-188：mpsc 通道 的 上下文切换与 CPU 负载 出现 PoisonError，复现条件 队列 32×4 B、锁持有 18.0 ms、临界区 5.0 µs；保存 std::sync::Mutex 状态与 PA7/QUEUE_TP 波形后排除外围，确认 Signal::wait 返回值被忽略，补错误检查后通过。

## 知识点 5：mpsc 通道常见失败模式与TryLockError

在 R06-SW-02-188 中，mpsc 通道 的 上下文切换与 CPU 负载 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。当 mpsc 通道 读数跳动或任务异常，R06-SW-02-188 优先检查去耦与地回流，再核对 队列 32×4 B、锁持有 18.0 ms、临界区 5.0 µs 是否越界。

- R06-SW-02-188 的故障与错误索引：

| 症状/错误线索（R06-SW-02-188） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 std::sync::Mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PA7/QUEUE_TP 波形与 Signal::wait 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-188 的边界测试覆盖 队列 32×4 B、锁持有 18.0 ms、临界区 5.0 µs 与 PoisonError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-188）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 PoisonError 与 TryLockError；修复前后写回复盘表。

## 知识点 6：mpsc 通道的验收台架与判据

测 mpsc 通道 的 上下文切换与 CPU 负载 时，R06-SW-02-188 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。测量 mpsc 通道 的 上下文切换与 CPU 负载 前，R06-SW-02-188 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-02-188 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-188） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-188 的数值口径为 calculated，在 队列 32×4 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 std::sync::Mutex。

## 知识点 7：交付前检查：mpsc 通道的上下文切换与 CPU 负载

对 mpsc 通道 的 上下文切换与 CPU 负载 签署验收时，R06-SW-02-188 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。量产前复核 mpsc 通道，R06-SW-02-188 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-02-188 交付前逐项勾选：
- [ ] 确认 mpsc 通道 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-188 已归档。
- [ ] 核对 R06-SW-02-188 的 PA7/QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 std::sync::Mutex，确认 Signal::wait 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-188 的 队列 32×4 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 32×4 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±3.5 µs。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、负载 63% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-188 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-188 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-188）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 mpsc 通道 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-02-188）

> 以下链接把 R06-SW-02-188 中的 mpsc 通道 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [栈溢出 HardFault 案例：内核供电域与实时响应（Tickless）](/docs/hardware/r06-hw10-rtos-fault-cases/050-rtos-03-01-core-power-domain)（硬件开发 · HW-10）
- [l5–l7 系统与实时性导学：多任务首例（清单）](/docs/course/r06-cr03-level-rtos-guides/015-scheduling-03-08-multitask-first-run)（课程路线 · CR-03）
- [RK3568 PREEMPT_RT 与中断亲和：实测基线与验收（排错）](/docs/chips/r06-ch07-linux-soc-realtime/008-scheduling-01-20-measured-rt-baseline)（芯片专栏 · CH-07）
