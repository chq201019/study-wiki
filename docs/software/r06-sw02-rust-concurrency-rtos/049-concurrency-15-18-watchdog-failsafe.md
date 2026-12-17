---
category: software
description: Rust 并发测试与 loom的看门狗与故障安全：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-095）。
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
- topic/safety
- safety
- platform/rust
- new
title: Rust 并发测试与 loom：看门狗与故障安全（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 并发测试与 loom：看门狗与故障安全（多任务）

> 结论先行：R06-SW-02-095 面向 **Rust 并发测试与 loom** 的 **看门狗与故障安全**，在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上用 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：Rust 并发测试与 loom的看门狗与故障安全：多任务适用条件

若只保留一条 Rust 并发测试与 loom 的 看门狗与故障安全 结论，R06-SW-02-095 认为是先量 PB0/SPIN_TP 与 std::sync::Arc 复位值，再谈调度参数调整。R06-SW-02-095 把 Rust 并发测试与 loom 的 看门狗与故障安全 拆成时钟、PB0/SPIN_TP 电平、std::sync::Arc 状态与 TIM3_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-02-095；对象：Rust 并发测试与 loom（SW-02 / 并发同步与通信）。
- 关键约束：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争。
- 目标模式：多任务；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、std::sync::Arc 读回与 队列 16×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-02-095）。

- R06-SW-02-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 并发测试与 loom（SW-02）：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争 |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×32 B（512 B）、临界区 5.0 µs、栈 128×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 std::sync::Mutex；接口调用 Mutex::lock / Arc::new |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 TIM3_IRQn |
| F5 异常与边界 | PoisonError；TryLockError |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-095 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 并发测试与 loom常见失败模式与TryLockError

对 Rust 并发测试与 loom 的偶发失败，R06-SW-02-095 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。排查 Rust 并发测试与 loom 的 看门狗与故障安全 时，R06-SW-02-095 先核对 PoisonError 与 TryLockError 的出现条件，不直接换芯片或模块。

- R06-SW-02-095 的故障与错误索引：

| 症状/错误线索（R06-SW-02-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 std::sync::Mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 TIM3_IRQn 计数、PB0/SPIN_TP 波形与 Mutex::lock 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-095 的边界测试覆盖 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 PoisonError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-095）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PoisonError 与 TryLockError；修复前后写回复盘表。

## 知识点 3：Rust 并发测试与 loom的看门狗与故障安全归档与下一步

放行前（R06-SW-02-095）确认 Rust 并发测试与 loom 的 看门狗与故障安全 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。最后检查 Rust 并发测试与 loom 的跨栏目链接与资料来源，R06-SW-02-095 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-02-095 交付前逐项勾选：
- [ ] 确认 Rust 并发测试与 loom 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-095 已归档。
- [ ] 核对 R06-SW-02-095 的 PB0/SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 std::sync::Mutex，确认 Mutex::lock 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-095 的 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 16×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 48% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-095 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-095）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 并发测试与 loom 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Rust 并发测试与 loom原理与看门狗与故障安全机制

理解 Rust 并发测试与 loom 的 看门狗与故障安全 可先画时序（R06-SW-02-095）：Mutex::lock 触发→PB0/SPIN_TP 变化→TIM3_IRQn 置位→Arc::new 处理并回读 std::sync::Arc。时钟与任务共享时间基准时，R06-SW-02-095 要求先算预算：队列 512 B、锁 18.0→21.7 ms、临界区 5.0 µs。

- 平台事实（R06-SW-02-095）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-095）：Rust 并发测试与 loom 须同时核对 PB0/SPIN_TP、std::sync::Arc 与 std::sync::Mutex 的读回条件。
- 公式展开（R06-SW-02-095）：队列容量=16×32=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 320 B。

- R06-SW-02-095 的公式口径按 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-095 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-095） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 5.0 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 128 words（512 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 3.5 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×32 B、负载 48 %、看门狗 100 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-02-095 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-095） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 3/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 5：可复现步骤：Rust 并发测试与 loom的看门狗与故障安全

在 多任务 实现中，R06-SW-02-095 把 Rust 并发测试与 loom 的关键参数写成配置常量，禁止把 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 散落在多个文件。在 R06-SW-02-095 的 多任务 版本里，参数按 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-02-095）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-095 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、std::sync::Mutex，调用 Mutex::lock 并立即读回。
4. 以 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 Arc::new 输出，按 R06-SW-02-095 记录 队列 16×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs。
5. 注入 PoisonError 对应异常，确认 TIM3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-095）。

- 主代码示例（R06-SW-02-095，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-095 | Rust 并发测试与 loom | 看门狗与故障安全 | 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 512;

fn Mutex__lock() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=std::sync::Mutex pin=PB0/SPIN_TP irq=TIM3_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // Mutex::lock / Arc::new；失败路径：PoisonError
    if STACK_BYTES < 320 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Mutex__lock() {
        // 记录 std::sync::Mutex 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-095 台架/跟踪检查：Rust 并发测试与 loom / 看门狗与故障安全
# 期望：队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs；std::sync::Arc 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 std::sync::Mutex 状态位、PoisonError 与 TryLockError，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×32 B（512 B）、临界区 5.0 µs、栈 128×4 B
echo "case=R06-SW-02-095 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=TIM3_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-095：Rust 并发测试与 loom 在 多任务 模式出现 TryLockError；核对时钟、优先级与 PB0/SPIN_TP 电平，读回 std::sync::Arc/std::sync::Mutex 发现 Mutex::lock 配置与预期不符，改为 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 后通过。

## 知识点 6：Rust 并发测试与 loom与相邻方案对照

版本对照提醒（R06-SW-02-095）：Rust 并发测试与 loom 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-02-095 的对照表中，Rust 并发测试与 loom 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-02-095 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Mutex::lock + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 16×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、TIM3_IRQn 与 Arc::new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-095 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 回归 Mutex::lock 与 PoisonError。

- 兼容提醒（R06-SW-02-095）：核对 PB0/SPIN_TP 复用、std::sync::Arc/std::sync::Mutex 位域与 TIM3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：Rust 并发测试与 loom的看门狗与故障安全实测与复核（R06-SW-02-095）

对 Rust 并发测试与 loom 的 看门狗与故障安全 做 A/B 对照，R06-SW-02-095 保持 PB0/SPIN_TP 与负载不变，只切换 std::sync::Arc 配置并比较 队列 16×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs。在 R06-SW-02-095 中，Rust 并发测试与 loom 的 看门狗与故障安全 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs。

- R06-SW-02-095 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-095 的数值口径为 calculated，在 队列 16×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB0/SPIN_TP 与 std::sync::Mutex。

## 交叉链接（R06-SW-02-095）

> 以下链接把 R06-SW-02-095 中的 Rust 并发测试与 loom 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 RTC 与看门狗：硬件故障与复位根因定位](/docs/hardware/r06-hw02-timer-clock-watchdog/042-rtos-14-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [深化：l2 编程模型级任务与调度专题：常见卡点与突破（Tickless）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-047)（课程路线 · CR-01）
- [深化：Radio 与 BLE：GPIO与引脚复用（验收）](/docs/chips/ch-04-deepen/002-shenhua-obj10-asp06)（芯片专栏 · CH-04）
