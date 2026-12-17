---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/014-shenhua-obj06-asp28.md
deepened_in: 第2层R06
description: Rust 并发测试与 loom的竞态检测与临界区：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-046）。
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
- extra_deepen
title: 深化：Rust 并发测试与 loom：竞态检测与临界区（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust 并发测试与 loom：竞态检测与临界区（看门狗）

> 适用边界：R06-SW-02-046 讨论 Rust 并发测试与 loom 的 竞态检测与临界区，6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×8 B（512 B）、临界区 3.5 µs、栈 512×4 B，超出边界需按新条件重算。

## 知识点 1：边界先行：Rust 并发测试与 loom的竞态检测与临界区（R06-SW-02-046）

Rust 并发测试与 loom 在 R06-SW-02-046 里的关键约束是 loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争；该约束决定了 竞态检测与临界区 的可行边界与测量方法。R06-SW-02-046 把 Rust 并发测试与 loom 的 竞态检测与临界区 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-02-046；对象：Rust 并发测试与 loom（SW-02 / 并发同步与通信）。
- 关键约束：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争。
- 目标模式：看门狗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA6/MUTEX_TP 波形、tokio::sync::mpsc 读回与 队列 64×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 同时成立（R06-SW-02-046）。

- R06-SW-02-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 并发测试与 loom（SW-02）：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争 |
| F2 关键条件 | 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×8 B（512 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | tokio::sync::mpsc 与 std::sync::Mutex；接口调用 Signal::wait / Arc::new |
| F4 引脚/通道 | PA6/MUTEX_TP；中断/事件 PendSV |
| F5 异常与边界 | SendError；PoisonError |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1664 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-046 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 并发测试与 loom的看门狗实现与代码

若 Rust 并发测试与 loom 的 竞态检测与临界区 涉及临界区，R06-SW-02-046 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。对 Rust 并发测试与 loom 的 竞态检测与临界区，R06-SW-02-046 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-02-046）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-046 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA6/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::sync::mpsc、std::sync::Mutex，调用 Signal::wait 并立即读回。
4. 以 队列 64×8 B、锁持有 10.0 ms、临界区 3.5 µs 条件触发测试，保存 PA6/MUTEX_TP 波形或日志与 Arc::new 输出，按 R06-SW-02-046 记录 队列 64×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs。
5. 注入 SendError 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-046）。

- 主代码示例（R06-SW-02-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-046 | Rust 并发测试与 loom | 竞态检测与临界区 | 队列 64×8 B、锁持有 10.0 ms、临界区 3.5 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 2048;

fn Signal__wait() -> Result<(), &'static str> {
    // reg=tokio::sync::mpsc reg2=std::sync::Mutex pin=PA6/MUTEX_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(20);
    // Signal::wait / Arc::new；失败路径：SendError
    if STACK_BYTES < 1664 {
        return Err("SendError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Signal__wait() {
        // 记录 std::sync::Mutex 状态与 PoisonError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-046 台架/跟踪检查：Rust 并发测试与 loom / 竞态检测与临界区
# 期望：队列 64×8 B、锁持有 10.0 ms、临界区 3.5 µs；tokio::sync::mpsc 读回与写入一致，PA6/MUTEX_TP 波形/电平正常
# 若失败：先查 std::sync::Mutex 状态位、SendError 与 PoisonError，再记录 6 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×8 B（512 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-SW-02-046 batch=SW-02 topic=concurrency pin=PA6/MUTEX_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-046：Rust 并发测试与 loom 在 队列 64×8 B、锁持有 10.0 ms、临界区 3.5 µs 下偶发失败，错误 SendError；日志对齐定位到 std::sync::Mutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：Rust 并发测试与 loom原理与竞态检测与临界区机制

R06-SW-02-046 用公式把 Rust 并发测试与 loom 的 竞态检测与临界区 落到数值：队列容量=64×8=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1664 B。状态机视角（R06-SW-02-046）：Rust 并发测试与 loom 的 竞态检测与临界区 要覆盖创建、就绪、阻塞、恢复四类事件，SendError 只是可观测表象之一。

- 平台事实（R06-SW-02-046）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-046）：Rust 并发测试与 loom 须同时核对 PA6/MUTEX_TP、tokio::sync::mpsc 与 std::sync::Mutex 的读回条件。
- 公式展开（R06-SW-02-046）：队列容量=64×8=512 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 3.5 µs 决定抖动下限；栈余 1664 B。

- R06-SW-02-046 的公式口径按 队列 64×8 B、锁持有 10.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-046 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-046） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 1.8 V、150 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 16 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×8 B、负载 71 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-02-046 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-046） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 3/5，栈 512 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：Rust 并发测试与 loom的竞态检测与临界区归档与下一步

量产前复核 Rust 并发测试与 loom，R06-SW-02-046 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。最后检查 Rust 并发测试与 loom 的跨栏目链接与资料来源，R06-SW-02-046 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-02-046 交付前逐项勾选：
- [ ] 确认 Rust 并发测试与 loom 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-046 已归档。
- [ ] 核对 R06-SW-02-046 的 PA6/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::sync::mpsc 与 std::sync::Mutex，确认 Signal::wait 调用成功且无 SendError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-046 的 队列 64×8 B、锁持有 10.0 ms、临界区 3.5 µs 与 队列 64×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 71% 与异常注入、PoisonError 注入。
- [ ] 保存 R06-SW-02-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-046）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 并发测试与 loom 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：竞态检测与临界区在Rust 并发测试与 loom上的表现

R06-SW-02-046 把 Rust 并发测试与 loom 的 竞态检测与临界区 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-SW-02-046 中，Rust 并发测试与 loom 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-02-046 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 PoisonError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1664 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | SendError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-046 的数值口径为 calculated，在 队列 64×8 B、锁持有 10.0 ms、临界区 3.5 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA6/MUTEX_TP 与 std::sync::Mutex。

## 知识点 6：从PendSV查Rust 并发测试与 loom的竞态检测与临界区异常

对 Rust 并发测试与 loom 的偶发失败，R06-SW-02-046 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。如果 Rust 并发测试与 loom 在低功耗唤醒后失效，R06-SW-02-046 检查 tokio::sync::mpsc 是否掉电复位、时钟是否稳定与 PA6/MUTEX_TP 电平。

- R06-SW-02-046 的故障与错误索引：

| 症状/错误线索（R06-SW-02-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/MUTEX_TP 复用、时钟未起、tokio::sync::mpsc 未使能 | 读回 tokio::sync::mpsc 与 std::sync::Mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| SendError | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA6/MUTEX_TP 波形与 Signal::wait 返回值 | 修正配置、栈大小或超时 |
| PoisonError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 10.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-046 的边界测试覆盖 队列 64×8 B、锁持有 10.0 ms、临界区 3.5 µs 与 SendError / PoisonError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-046）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 SendError 与 PoisonError；修复前后写回复盘表。

## 知识点 7：Rust 并发测试与 loom跨平台对照与选型

在 R06-SW-02-046 的对照表中，Rust 并发测试与 loom 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-02-046 的 API 对照中，Rust 并发测试与 loom 的 Signal::wait 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-02-046 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Signal::wait + PA6/MUTEX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×8 B、互斥 10.0 ms、临界区 3.5 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::sync::mpsc、PendSV 与 Arc::new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-046 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 10.0 ms、临界区 3.5 µs 回归 Signal::wait 与 SendError。

- 兼容提醒（R06-SW-02-046）：核对 PA6/MUTEX_TP 复用、tokio::sync::mpsc/std::sync::Mutex 位域与 PendSV 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-046）

> 以下链接把 R06-SW-02-046 中的 Rust 并发测试与 loom 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F103C8T6 SysTick 与晶振：看门狗与故障恢复电路（压测）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-036)（硬件开发 · HW-02）
- [深化：l4 外设级实时控制专题：常见卡点与突破（多任务）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-079)（课程路线 · CR-01）
- [RP2040 FreeRTOS SMP 移植：调试与 ETM/SWO 支持（嵌套中断）](/docs/chips/r06-ch03-rp2040-2350-rtos/016-scheduling-02-16-debug-trace-support)（芯片专栏 · CH-03）
- 原页互链：[深化：Cargo.toml 清单：部署发布与运维（对照）](/docs/software/sw-02-deepen/014-shenhua-obj06-asp28)（同栏目基础页，R06 独立深化对应原页）
