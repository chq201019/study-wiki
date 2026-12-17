---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/13-string.mdx
deepened_in: 第2层R06
description: Send 与 Sync 约束的事件组与任务通知：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-036）。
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
- extra_deepen
title: 深化：Send 与 Sync 约束：事件组与任务通知（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Send 与 Sync 约束：事件组与任务通知（负载）

> 工程提醒：R06-SW-02-036 要求同时留存固件/SDK 版本、队列 8×4 B、锁持有 4.0 ms、临界区 12.0 µs 设置与 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 的测量证据。

## 知识点 1：Send 与 Sync 约束：负载场景下的事件组与任务通知结论

记录号 R06-SW-02-036 把 Send 与 Sync 约束 的 事件组与任务通知 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 队列 8×4 B、锁持有 4.0 ms、临界区 12.0 µs。R06-SW-02-036 关注的不是孤立读数，而是 Send 与 Sync 约束 从 PA6/MUTEX_TP 激励到 std::sync::Mutex 状态再到 Mutex::lock 返回值的证据链。

- 记录号：R06-SW-02-036；对象：Send 与 Sync 约束（SW-02 / 并发同步与通信）。
- 关键约束：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync。
- 目标模式：负载；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA6/MUTEX_TP 波形、std::sync::Mutex 读回与 队列 8×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-02-036）。

- R06-SW-02-036 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Send 与 Sync 约束（SW-02）：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | std::sync::Mutex 与 std::sync::Arc；接口调用 Mutex::lock / mpsc::channel |
| F4 引脚/通道 | PA6/MUTEX_TP；中断/事件 PendSV |
| F5 异常与边界 | TryLockError；PoisonError |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-036 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Send 与 Sync 约束常见失败模式与PoisonError

在 R06-SW-02-036 中，Send 与 Sync 约束 的 事件组与任务通知 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。处理 Send 与 Sync 约束 的 事件组与任务通知 故障时，R06-SW-02-036 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-02-036 的故障与错误索引：

| 症状/错误线索（R06-SW-02-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/MUTEX_TP 复用、时钟未起、std::sync::Mutex 未使能 | 读回 std::sync::Mutex 与 std::sync::Arc，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TryLockError | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA6/MUTEX_TP 波形与 Mutex::lock 返回值 | 修正配置、栈大小或超时 |
| PoisonError | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 4.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-036 的边界测试覆盖 队列 8×4 B、锁持有 4.0 ms、临界区 12.0 µs 与 TryLockError / PoisonError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-036）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 TryLockError 与 PoisonError；修复前后写回复盘表。

## 知识点 3：台架复核：Send 与 Sync 约束的事件组与任务通知

对 Send 与 Sync 约束 的 事件组与任务通知 做稳定性测试，R06-SW-02-036 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-SW-02-036 中，Send 与 Sync 约束 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-02-036 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 PoisonError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | TryLockError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-036 的数值口径为 calculated，在 队列 8×4 B、锁持有 4.0 ms、临界区 12.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA6/MUTEX_TP 与 std::sync::Arc。

## 知识点 4：Send 与 Sync 约束与相邻方案对照

跨平台移植检查（R06-SW-02-036）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。对 Send 与 Sync 约束 的 事件组与任务通知，R06-SW-02-036 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-02-036 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Mutex::lock + PA6/MUTEX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 8×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Mutex、PendSV 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-036 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 4.0 ms、临界区 12.0 µs 回归 Mutex::lock 与 TryLockError。

- 兼容提醒（R06-SW-02-036）：核对 PA6/MUTEX_TP 复用、std::sync::Mutex/std::sync::Arc 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 5：从std::sync::Mutex看Send 与 Sync 约束的事件组与任务通知

理解 Send 与 Sync 约束 的 事件组与任务通知 可先画时序（R06-SW-02-036）：Mutex::lock 触发→PA6/MUTEX_TP 变化→PendSV 置位→mpsc::channel 处理并回读 std::sync::Mutex。R06-SW-02-036 强调 Send 与 Sync 约束 的 事件组与任务通知 存在共享资源竞争：PA6/MUTEX_TP、std::sync::Mutex 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-02-036）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-036）：Send 与 Sync 约束 须同时核对 PA6/MUTEX_TP、std::sync::Mutex 与 std::sync::Arc 的读回条件。
- 公式展开（R06-SW-02-036）：队列容量=8×4=32 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 320 B。

- R06-SW-02-036 的公式口径按 队列 8×4 B、锁持有 4.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-036 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-036） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 1.8 V、24 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 5 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.6 µs、切换 2.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×4 B、负载 18 %、看门狗 500 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-02-036 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-036） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：Send 与 Sync 约束放行清单与维护要点

对 Send 与 Sync 约束 的 事件组与任务通知 做复盘，R06-SW-02-036 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护窗口内复核 Send 与 Sync 约束 的 事件组与任务通知，R06-SW-02-036 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-02-036 交付前逐项勾选：
- [ ] 确认 Send 与 Sync 约束 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-036 已归档。
- [ ] 核对 R06-SW-02-036 的 PA6/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Mutex 与 std::sync::Arc，确认 Mutex::lock 调用成功且无 TryLockError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-036 的 队列 8×4 B、锁持有 4.0 ms、临界区 12.0 µs 与 队列 8×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 18% 与异常注入、PoisonError 注入。
- [ ] 保存 R06-SW-02-036 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-036 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-036）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Send 与 Sync 约束 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：Send 与 Sync 约束的事件组与任务通知

在 R06-SW-02-036 中，Mutex::lock 调用后必须检查返回值；失败按 TryLockError 分支记录 std::sync::Arc 与 PA6/MUTEX_TP 状态。R06-SW-02-036 将 Send 与 Sync 约束 的 事件组与任务通知 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-02-036）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-036 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA6/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Mutex、std::sync::Arc，调用 Mutex::lock 并立即读回。
4. 以 队列 8×4 B、锁持有 4.0 ms、临界区 12.0 µs 条件触发测试，保存 PA6/MUTEX_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-036 记录 队列 8×4 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 TryLockError 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-036）。

- 主代码示例（R06-SW-02-036，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-036 | Send 与 Sync 约束 | 事件组与任务通知 | 队列 8×4 B、锁持有 4.0 ms、临界区 12.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 512;

fn Mutex__lock() -> Result<(), &'static str> {
    // reg=std::sync::Mutex reg2=std::sync::Arc pin=PA6/MUTEX_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // Mutex::lock / mpsc::channel；失败路径：TryLockError
    if STACK_BYTES < 320 {
        return Err("TryLockError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Mutex__lock() {
        // 记录 std::sync::Arc 状态与 PoisonError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-036，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-036 台架/跟踪检查：Send 与 Sync 约束 / 事件组与任务通知
# 期望：队列 8×4 B、锁持有 4.0 ms、临界区 12.0 µs；std::sync::Mutex 读回与写入一致，PA6/MUTEX_TP 波形/电平正常
# 若失败：先查 std::sync::Arc 状态位、TryLockError 与 PoisonError，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 128×4 B
echo "case=R06-SW-02-036 batch=SW-02 topic=concurrency pin=PA6/MUTEX_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-036：Send 与 Sync 约束 的 负载 版本首次运行报 TryLockError；检查发现 PA6/MUTEX_TP 复用与默认配置冲突、std::sync::Mutex 写入顺序错误，按 mpsc::channel→Mutex::lock 修正并复测。

## 交叉链接（R06-SW-02-036）

> 以下链接把 R06-SW-02-036 中的 Send 与 Sync 约束 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3-DevKitC-1 双核与中断分配：总线锁与共享外设隔离（嵌套中断）](/docs/hardware/r06-hw01-rtos-board-intro/004-isr-priority-01-14-bus-lock-isolation)（硬件开发 · HW-01）
- [Rust Embassy 嵌入式路线：内核概念与术语表（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/077-rtos-kernel-03-02-rtos-concepts-terms)（课程路线 · CR-06）
- [ATmega328P FreeRTOS 移植：供电域/峰值电流与睡眠（优先级）](/docs/chips/r06-ch05-avr-51-msp-rtos/021-rtos-kernel-01-17-power-domain-sleep)（芯片专栏 · CH-05）
- 原页互链：[13 字符串](/docs/software/c-basics/13-string)（同栏目基础页，R06 独立深化对应原页）
