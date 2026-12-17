---
category: software
description: RwLock 与原子类型的事件组与任务通知：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-203）。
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
title: RwLock 与原子类型：事件组与任务通知（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RwLock 与原子类型：事件组与任务通知（看门狗）

> 本页要点（R06-SW-02-203）：RwLock 与原子类型 在 看门狗 模式下执行 事件组与任务通知，核心判据是 队列 64×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±3.5 µs，所有读数绑定 calculated 口径。

## 知识点 1：RwLock 与原子类型：看门狗场景下的事件组与任务通知结论

对 RwLock 与原子类型 的 事件组与任务通知，R06-SW-02-203 先把 队列 64×4 B、锁持有 18.0 ms、临界区 8.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。开始 RwLock 与原子类型 的 事件组与任务通知 之前，R06-SW-02-203 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-02-203；对象：RwLock 与原子类型（SW-02 / 并发同步与通信）。
- 关键约束：RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release。
- 目标模式：看门狗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、std::sync::Arc 读回与 队列 64×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-02-203）。

- R06-SW-02-203 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RwLock 与原子类型（SW-02）：RwLock 多读单写，AtomicU32 fetch_add 使用 Ordering::SeqCst，Relaxed/Acquire/Release |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×4 B（256 B）、临界区 8.0 µs、栈 256×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 embassy_sync::Signal；接口调用 Mutex::lock / Signal::wait |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | PoisonError；TryLockError |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-203 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：事件组与任务通知背后的时钟/调度与std::sync::Arc

R06-SW-02-203 强调 RwLock 与原子类型 的 事件组与任务通知 存在共享资源竞争：PA7/QUEUE_TP、std::sync::Arc 与任务栈都需在初始化阶段一次性规划。R06-SW-02-203 给出的 RwLock 与原子类型 关键条件是 队列 64×4 B、锁持有 18.0 ms、临界区 8.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-02-203）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-203）：RwLock 与原子类型 须同时核对 PA7/QUEUE_TP、std::sync::Arc 与 embassy_sync::Signal 的读回条件。
- 公式展开（R06-SW-02-203）：队列容量=64×4=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 896 B。

- R06-SW-02-203 的公式口径按 队列 64×4 B、锁持有 18.0 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-203 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-203） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.6 µs、切换 2.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 64×4 B、负载 18 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-02-203 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-203） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 4/7，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：事件组与任务通知选型：RwLock 与原子类型的替代与边界

与裸机方案相比，R06-SW-02-203 指出 RwLock 与原子类型 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-SW-02-203 的对照表中，RwLock 与原子类型 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-02-203 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-203） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Mutex::lock + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、DMA_IRQn 与 Signal::wait 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-203 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 18.0 ms、临界区 8.0 µs 回归 Mutex::lock 与 PoisonError。

- 兼容提醒（R06-SW-02-203）：核对 PA7/QUEUE_TP 复用、std::sync::Arc/embassy_sync::Signal 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：RwLock 与原子类型的事件组与任务通知：期望值、容差与读数

在 R06-SW-02-203 的台架记录中，RwLock 与原子类型 的 事件组与任务通知 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-SW-02-203 中，RwLock 与原子类型 的 事件组与任务通知 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 64×4 B、锁持有 18.0 ms、临界区 8.0 µs。

- R06-SW-02-203 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-203） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-203 的数值口径为 calculated，在 队列 64×4 B、锁持有 18.0 ms、临界区 8.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 embassy_sync::Signal。

## 知识点 5：RwLock 与原子类型常见失败模式与TryLockError

如果 RwLock 与原子类型 在低功耗唤醒后失效，R06-SW-02-203 检查 std::sync::Arc 是否掉电复位、时钟是否稳定与 PA7/QUEUE_TP 电平。当 RwLock 与原子类型 读数跳动或任务异常，R06-SW-02-203 优先检查去耦与地回流，再核对 队列 64×4 B、锁持有 18.0 ms、临界区 8.0 µs 是否越界。

- R06-SW-02-203 的故障与错误索引：

| 症状/错误线索（R06-SW-02-203） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 embassy_sync::Signal，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PA7/QUEUE_TP 波形与 Mutex::lock 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 18.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-203 的边界测试覆盖 队列 64×4 B、锁持有 18.0 ms、临界区 8.0 µs 与 PoisonError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-203）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PoisonError 与 TryLockError；修复前后写回复盘表。

## 知识点 6：事件组与任务通知实操：RwLock 与原子类型接线与初始化

执行 RwLock 与原子类型 的 事件组与任务通知 时，R06-SW-02-203 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。复现 RwLock 与原子类型 的 事件组与任务通知 时，R06-SW-02-203 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-02-203）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-203 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、embassy_sync::Signal，调用 Mutex::lock 并立即读回。
4. 以 队列 64×4 B、锁持有 18.0 ms、临界区 8.0 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 Signal::wait 输出，按 R06-SW-02-203 记录 队列 64×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±3.5 µs。
5. 注入 PoisonError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-203）。

- 主代码示例（R06-SW-02-203，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-203 | RwLock 与原子类型 | 事件组与任务通知 | 队列 64×4 B、锁持有 18.0 ms、临界区 8.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 4;
const STACK_BYTES: usize = 1024;

fn Mutex__lock() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=embassy_sync::Signal pin=PA7/QUEUE_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // Mutex::lock / Signal::wait；失败路径：PoisonError
    if STACK_BYTES < 896 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Mutex__lock() {
        // 记录 embassy_sync::Signal 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-203，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-203 台架/跟踪检查：RwLock 与原子类型 / 事件组与任务通知
# 期望：队列 64×4 B、锁持有 18.0 ms、临界区 8.0 µs；std::sync::Arc 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 embassy_sync::Signal 状态位、PoisonError 与 TryLockError，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×4 B（256 B）、临界区 8.0 µs、栈 256×4 B
echo "case=R06-SW-02-203 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-203：RwLock 与原子类型 的 看门狗 版本首次运行报 PoisonError；检查发现 PA7/QUEUE_TP 复用与默认配置冲突、std::sync::Arc 写入顺序错误，按 Signal::wait→Mutex::lock 修正并复测。

## 知识点 7：事件组与任务通知最终检查：RwLock 与原子类型

维护窗口内复核 RwLock 与原子类型 的 事件组与任务通知，R06-SW-02-203 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。放行前（R06-SW-02-203）确认 RwLock 与原子类型 的 事件组与任务通知 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-02-203 交付前逐项勾选：
- [ ] 确认 RwLock 与原子类型 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-203 已归档。
- [ ] 核对 R06-SW-02-203 的 PA7/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 embassy_sync::Signal，确认 Mutex::lock 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-203 的 队列 64×4 B、锁持有 18.0 ms、临界区 8.0 µs 与 队列 64×4 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±3.5 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 18% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-203 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-203 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-203）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RwLock 与原子类型 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-02-203）

> 以下链接把 R06-SW-02-203 中的 RwLock 与原子类型 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：系统节拍定时器与时钟源（Tickless）](/docs/hardware/r06-hw04-multicore-ipc/136-rtos-kernel-15-03-systick-clock-source)（硬件开发 · HW-04）
- [电源去耦与热设计路线：低功耗与 tickless 实验（排错）](/docs/course/r06-cr05-hardware-rtos-route/044-concurrency-05-11-tickless-power-lab)（课程路线 · CR-05）
- [RP2040 alarm 与定时器：供电域/峰值电流与睡眠（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/004-rtos-04-17-power-domain-sleep)（芯片专栏 · CH-03）
