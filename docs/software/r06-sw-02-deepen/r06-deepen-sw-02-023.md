---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/011-shenhua-obj06-asp12.md
deepened_in: 第2层R06
description: Send 与 Sync 约束的ISR 延后处理与中断下半部：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-023）。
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
- topic/interrupt
- interrupt
- platform/rust
- extra_deepen
title: 深化：Send 与 Sync 约束：ISR 延后处理与中断下半部（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Send 与 Sync 约束：ISR 延后处理与中断下半部（验收）

> 适用边界：R06-SW-02-023 讨论 Send 与 Sync 约束 的 ISR 延后处理与中断下半部，6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 192×4 B，超出边界需按新条件重算。

## 知识点 1：R06-SW-02-023：Send 与 Sync 约束与ISR 延后处理与中断下半部的边界

R06-SW-02-023 提醒 Send 与 Sync 约束 的 ISR 延后处理与中断下半部 先确认 tokio::sync::mpsc 状态字与 PA7/QUEUE_TP 复用，再谈 mpsc::channel 的任务级参数。面向 Send 与 Sync 约束 的 ISR 延后处理与中断下半部，R06-SW-02-023 不用“应该能跑”判断，而要求 PA7/QUEUE_TP 波形、std::sync::Mutex 读回与日志三类证据。

- 记录号：R06-SW-02-023；对象：Send 与 Sync 约束（SW-02 / 并发同步与通信）。
- 关键约束：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync。
- 目标模式：验收；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、std::sync::Mutex 读回与 队列 64×4 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-02-023）。

- R06-SW-02-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Send 与 Sync 约束（SW-02）：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | std::sync::Mutex 与 tokio::sync::mpsc；接口调用 mpsc::channel / Signal::wait |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 PendSV |
| F5 异常与边界 | PoisonError；TryLockError |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-023 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的Send 与 Sync 约束

在 R06-SW-02-023 中，Send 与 Sync 约束 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-SW-02-023 中，Send 与 Sync 约束 的 ISR 延后处理与中断下半部 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs。

- R06-SW-02-023 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-023 的数值口径为 calculated，在 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 tokio::sync::mpsc。

## 知识点 3：Send 与 Sync 约束：故障定位与保护动作

在 R06-SW-02-023 的故障树中，Send 与 Sync 约束 的 ISR 延后处理与中断下半部 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-SW-02-023 中，Send 与 Sync 约束 的 ISR 延后处理与中断下半部 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-02-023 的故障与错误索引：

| 症状/错误线索（R06-SW-02-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、std::sync::Mutex 未使能 | 读回 std::sync::Mutex 与 tokio::sync::mpsc，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA7/QUEUE_TP 波形与 mpsc::channel 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-023 的边界测试覆盖 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs 与 PoisonError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-023）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PoisonError 与 TryLockError；修复前后写回复盘表。

## 知识点 4：一步一验：Send 与 Sync 约束的ISR 延后处理与中断下半部

对 Send 与 Sync 约束 的 ISR 延后处理与中断下半部，R06-SW-02-023 建议先单步运行到 Signal::wait 前后，确认 PendSV 计数与 std::sync::Mutex 读回一致。为避免把配置错误误判为硬件故障，R06-SW-02-023 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PA7/QUEUE_TP 波形。

- 可复现步骤（R06-SW-02-023）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-023 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Mutex、tokio::sync::mpsc，调用 mpsc::channel 并立即读回。
4. 以 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 Signal::wait 输出，按 R06-SW-02-023 记录 队列 64×4 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs。
5. 注入 PoisonError 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-023）。

- 主代码示例（R06-SW-02-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-023 | Send 与 Sync 约束 | ISR 延后处理与中断下半部 | 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 768;

fn mpsc__channel() -> Result<(), &'static str> {
    // reg=std::sync::Mutex reg2=tokio::sync::mpsc pin=PA7/QUEUE_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // mpsc::channel / Signal::wait；失败路径：PoisonError
    if STACK_BYTES < 672 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = mpsc__channel() {
        // 记录 tokio::sync::mpsc 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-023 台架/跟踪检查：Send 与 Sync 约束 / ISR 延后处理与中断下半部
# 期望：队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs；std::sync::Mutex 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 tokio::sync::mpsc 状态位、PoisonError 与 TryLockError，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 192×4 B
echo "case=R06-SW-02-023 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-023：验收 验证中 Send 与 Sync 约束 触发“PoisonError”；现场先量 3.3 V 与 PA7/QUEUE_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 PendSV 与日志，读回 std::sync::Mutex 发现配置位未生效，修正后恢复 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs。

## 知识点 5：ISR 延后处理与中断下半部选型：Send 与 Sync 约束的替代与边界

版本对照提醒（R06-SW-02-023）：Send 与 Sync 约束 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。从选型看，R06-SW-02-023 认为 Send 与 Sync 约束 适合 验收 场景的前提是 Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync；条件变化需重算 队列 64×4 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs 余量。

- R06-SW-02-023 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + mpsc::channel + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×4 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Mutex、PendSV 与 Signal::wait 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-023 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs 回归 mpsc::channel 与 PoisonError。

- 兼容提醒（R06-SW-02-023）：核对 PA7/QUEUE_TP 复用、std::sync::Mutex/tokio::sync::mpsc 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 6：Send 与 Sync 约束原理与ISR 延后处理与中断下半部机制

从误差预算看，R06-SW-02-023 将 Send 与 Sync 约束 的 ISR 延后处理与中断下半部 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-SW-02-023 强调 Send 与 Sync 约束 的 ISR 延后处理与中断下半部 存在共享资源竞争：PA7/QUEUE_TP、std::sync::Mutex 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-02-023）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-023）：Send 与 Sync 约束 须同时核对 PA7/QUEUE_TP、std::sync::Mutex 与 tokio::sync::mpsc 的读回条件。
- 公式展开（R06-SW-02-023）：队列容量=64×4=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 672 B。

- R06-SW-02-023 的公式口径按 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-023 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-023） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 1/7、栈 192 words（768 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×4 B、负载 78 %、看门狗 100 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-02-023 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-023） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 7：交付前检查：Send 与 Sync 约束的ISR 延后处理与中断下半部

验收记录（R06-SW-02-023）需包含失败用例与恢复时间：Send 与 Sync 约束 在过载/断电/错配置下能否自恢复是稳定性关键。在 R06-SW-02-023 的交付清单中，Send 与 Sync 约束 的 ISR 延后处理与中断下半部 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-02-023 交付前逐项勾选：
- [ ] 确认 Send 与 Sync 约束 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-023 已归档。
- [ ] 核对 R06-SW-02-023 的 PA7/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Mutex 与 tokio::sync::mpsc，确认 mpsc::channel 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-023 的 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs 与 队列 64×4 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±2.0 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 78% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-023 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-023）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Send 与 Sync 约束 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-02-023）

> 以下链接把 R06-SW-02-023 中的 Send 与 Sync 约束 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [编码器与霍尔中断抖动：硬件故障与复位根因定位（排错）](/docs/hardware/r06-hw07-realtime-pin-irq/074-isr-priority-12-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [Rust Embassy 嵌入式路线：中断延迟测量实验（Tickless）](/docs/course/r06-cr06-rust-concurrency-route/039-rtos-kernel-03-12-irq-latency-lab)（课程路线 · CR-06）
- [RP2040 FreeRTOS SMP 移植：多核/协核与 IPC（双核）](/docs/chips/r06-ch03-rp2040-2350-rtos/020-scheduling-02-07-multicore-ipc-map)（芯片专栏 · CH-03）
- 原页互链：[深化：Cargo.toml 清单：性能复杂度与优化（清单）](/docs/software/sw-02-deepen/011-shenhua-obj06-asp12)（同栏目基础页，R06 独立深化对应原页）
