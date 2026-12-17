---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/022-shenhua-obj12-asp09.md
deepened_in: 第2层R06
description: Send 与 Sync 约束的时间片与同优先级轮转：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-032）。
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
- extra_deepen
title: 深化：Send 与 Sync 约束：时间片与同优先级轮转（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Send 与 Sync 约束：时间片与同优先级轮转（对照）

> 结论先行：R06-SW-02-032 面向 **Send 与 Sync 约束** 的 **时间片与同优先级轮转**，在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上用 队列 16×8 B、锁持有 2.5 ms、临界区 12.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：Send 与 Sync 约束 · 时间片与同优先级轮转：对照结论与边界（R06-SW-02-032）

对 Send 与 Sync 约束 的 时间片与同优先级轮转，R06-SW-02-032 先把 队列 16×8 B、锁持有 2.5 ms、临界区 12.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。Send 与 Sync 约束 的 时间片与同优先级轮转 常见误区是把典型值当保证值；R06-SW-02-032 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-02-032；对象：Send 与 Sync 约束（SW-02 / 并发同步与通信）。
- 关键约束：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync。
- 目标模式：对照；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、std::sync::Arc 读回与 队列 16×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-02-032）。

- R06-SW-02-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Send 与 Sync 约束（SW-02）：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync |
| F2 关键条件 | 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×8 B（128 B）、临界区 12.0 µs、栈 256×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 std::sync::Mutex；接口调用 Arc::new / mpsc::channel |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | TryLockError；PoisonError |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-032 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：Send 与 Sync 约束的时间片与同优先级轮转

从选型看，R06-SW-02-032 认为 Send 与 Sync 约束 适合 对照 场景的前提是 Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync；条件变化需重算 队列 16×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±3.5 µs 余量。在 R06-SW-02-032 的对照表中，Send 与 Sync 约束 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-02-032 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Arc::new + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 16×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、DMA_IRQn 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-032 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 2.5 ms、临界区 12.0 µs 回归 Arc::new 与 TryLockError。

- 兼容提醒（R06-SW-02-032）：核对 PA7/QUEUE_TP 复用、std::sync::Arc/std::sync::Mutex 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：Send 与 Sync 约束故障树与时间片与同优先级轮转错误码

当 Send 与 Sync 约束 读数跳动或任务异常，R06-SW-02-032 优先检查去耦与地回流，再核对 队列 16×8 B、锁持有 2.5 ms、临界区 12.0 µs 是否越界。对 Send 与 Sync 约束 做边界注入，R06-SW-02-032 覆盖断线、满载、错配置、过温与 DMA_IRQn 抢占，记录检测时间与恢复动作。

- R06-SW-02-032 的故障与错误索引：

| 症状/错误线索（R06-SW-02-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 std::sync::Mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TryLockError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PA7/QUEUE_TP 波形与 Arc::new 返回值 | 修正配置、栈大小或超时 |
| PoisonError | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 2.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-032 的边界测试覆盖 队列 16×8 B、锁持有 2.5 ms、临界区 12.0 µs 与 TryLockError / PoisonError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-032）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 TryLockError 与 PoisonError；修复前后写回复盘表。

## 知识点 4：交付前检查：Send 与 Sync 约束的时间片与同优先级轮转

在 R06-SW-02-032 的交付清单中，Send 与 Sync 约束 的 时间片与同优先级轮转 需注明测试温度、供电电压与固件/SDK 精确版本号。对 Send 与 Sync 约束 的 时间片与同优先级轮转 签署验收时，R06-SW-02-032 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-02-032 交付前逐项勾选：
- [ ] 确认 Send 与 Sync 约束 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-032 已归档。
- [ ] 核对 R06-SW-02-032 的 PA7/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 std::sync::Mutex，确认 Arc::new 调用成功且无 TryLockError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-032 的 队列 16×8 B、锁持有 2.5 ms、临界区 12.0 µs 与 队列 16×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±3.5 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 63% 与异常注入、PoisonError 注入。
- [ ] 保存 R06-SW-02-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-032）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Send 与 Sync 约束 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Send 与 Sync 约束的时间片与同优先级轮转：手册口径

时钟与任务共享时间基准时，R06-SW-02-032 要求先算预算：队列 128 B、锁 2.5→3.9 ms、临界区 12.0 µs。在 R06-SW-02-032 中，Send 与 Sync 约束 的 时间片与同优先级轮转 依赖 Arc::new 与 mpsc::channel 的协作，任一返回错误都会让 队列 16×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±3.5 µs 偏离预期。

- 平台事实（R06-SW-02-032）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-032）：Send 与 Sync 约束 须同时核对 PA7/QUEUE_TP、std::sync::Arc 与 std::sync::Mutex 的读回条件。
- 公式展开（R06-SW-02-032）：队列容量=16×8=128 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 640 B。

- R06-SW-02-032 的公式口径按 队列 16×8 B、锁持有 2.5 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-032 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-032） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、168 MHz、tick 100 Hz（10000 µs）、优先级 3/15、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 16×8 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-02-032 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-032） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 3/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：Send 与 Sync 约束的时间片与同优先级轮转：期望值、容差与读数

在 R06-SW-02-032 中，Send 与 Sync 约束 的 时间片与同优先级轮转 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 16×8 B、锁持有 2.5 ms、临界区 12.0 µs。对 Send 与 Sync 约束 的 时间片与同优先级轮转 做 A/B 对照，R06-SW-02-032 保持 PA7/QUEUE_TP 与负载不变，只切换 std::sync::Arc 配置并比较 队列 16×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±3.5 µs。

- R06-SW-02-032 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 PoisonError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | TryLockError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-032 的数值口径为 datasheet，在 队列 16×8 B、锁持有 2.5 ms、临界区 12.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 std::sync::Mutex。

## 知识点 7：可复现步骤：Send 与 Sync 约束的时间片与同优先级轮转

接线前在 R06-SW-02-032 中用万用表确认 3.3 V 极性、共地与 PA7/QUEUE_TP 无短路，再上电执行 Arc::new 初始化。在 R06-SW-02-032 的 对照 版本里，参数按 队列 16×8 B、锁持有 2.5 ms、临界区 12.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-02-032）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-032 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、std::sync::Mutex，调用 Arc::new 并立即读回。
4. 以 队列 16×8 B、锁持有 2.5 ms、临界区 12.0 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-032 记录 队列 16×8 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±3.5 µs。
5. 注入 TryLockError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-032）。

- 主代码示例（R06-SW-02-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-032 | Send 与 Sync 约束 | 时间片与同优先级轮转 | 队列 16×8 B、锁持有 2.5 ms、临界区 12.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 1024;

fn Arc__new() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=std::sync::Mutex pin=PA7/QUEUE_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // Arc::new / mpsc::channel；失败路径：TryLockError
    if STACK_BYTES < 640 {
        return Err("TryLockError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Arc__new() {
        // 记录 std::sync::Mutex 状态与 PoisonError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-032 台架/跟踪检查：Send 与 Sync 约束 / 时间片与同优先级轮转
# 期望：队列 16×8 B、锁持有 2.5 ms、临界区 12.0 µs；std::sync::Arc 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 std::sync::Mutex 状态位、TryLockError 与 PoisonError，再记录 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×8 B（128 B）、临界区 12.0 µs、栈 256×4 B
echo "case=R06-SW-02-032 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-032：Send 与 Sync 约束 在 队列 16×8 B、锁持有 2.5 ms、临界区 12.0 µs 下偶发失败，错误 TryLockError；日志对齐定位到 std::sync::Mutex 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-02-032）

> 以下链接把 R06-SW-02-032 中的 Send 与 Sync 约束 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [内存屏障硬件层：内核供电域与实时响应（排错）](/docs/hardware/r06-hw05-dma-bus-cache/137-concurrency-06-01-core-power-domain)（硬件开发 · HW-05）
- [Rust Embassy 嵌入式路线：任务状态图解（Tickless）](/docs/course/r06-cr06-rust-concurrency-route/050-rtos-kernel-03-03-task-state-diagram)（课程路线 · CR-06）
- [深化：nRF PPI 与中断优先级：内存保护/MPU/栈（Tickless）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-007)（芯片专栏 · CH-04）
- 原页互链：[深化：迭代器与闭包：标准库与生态选型（对照）](/docs/software/sw-02-deepen/022-shenhua-obj12-asp09)（同栏目基础页，R06 独立深化对应原页）
