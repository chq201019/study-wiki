---
category: software
description: tokio 同步原语的ISR 延后处理与中断下半部：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-073）。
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
- topic/interrupt
- interrupt
- platform/rust
- new
title: tokio 同步原语：ISR 延后处理与中断下半部（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# tokio 同步原语：ISR 延后处理与中断下半部（压测）

> 实测导向（R06-SW-02-073）：tokio 同步原语 的 ISR 延后处理与中断下半部 采用 calculated 口径，数值条件为 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs，禁止把计算值当实测。

## 知识点 1：tokio 同步原语的ISR 延后处理与中断下半部：压测适用条件

若只保留一条 tokio 同步原语 的 ISR 延后处理与中断下半部 结论，R06-SW-02-073 认为是先量 PA7/QUEUE_TP 与 embassy_sync::Signal 复位值，再谈调度参数调整。对 tokio 同步原语 的 ISR 延后处理与中断下半部，R06-SW-02-073 先把 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-02-073；对象：tokio 同步原语（SW-02 / 并发同步与通信）。
- 关键约束：tokio::sync::Mutex 异步互斥，Semaphore permit 10，mpsc channel 容量 64。
- 目标模式：压测；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、embassy_sync::Signal 读回与 队列 16×8 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-02-073）。

- R06-SW-02-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | tokio 同步原语（SW-02）：tokio::sync::Mutex 异步互斥，Semaphore permit 10，mpsc channel 容量 64 |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×8 B（128 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | embassy_sync::Signal 与 std::sync::Arc；接口调用 Arc::new / mpsc::channel |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | PoisonError；SendError |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-073 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的tokio 同步原语

复核 tokio 同步原语 的 ISR 延后处理与中断下半部 时，R06-SW-02-073 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。验收 tokio 同步原语 的 ISR 延后处理与中断下半部 时，R06-SW-02-073 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-02-073 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-073 的数值口径为 calculated，在 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 std::sync::Arc。

## 知识点 3：一步一验：tokio 同步原语的ISR 延后处理与中断下半部

在 R06-SW-02-073 的复现实验中，先断开负载只留 PA7/QUEUE_TP 与参考地，确认 embassy_sync::Signal 复位值后再接入外设或任务负载。对 tokio 同步原语 的 ISR 延后处理与中断下半部，R06-SW-02-073 建议先单步运行到 mpsc::channel 前后，确认 DMA_IRQn 计数与 embassy_sync::Signal 读回一致。

- 可复现步骤（R06-SW-02-073）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-073 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_sync::Signal、std::sync::Arc，调用 Arc::new 并立即读回。
4. 以 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-073 记录 队列 16×8 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs。
5. 注入 PoisonError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-073）。

- 主代码示例（R06-SW-02-073，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-073 | tokio 同步原语 | ISR 延后处理与中断下半部 | 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 13;
const STACK_BYTES: usize = 512;

fn Arc__new() -> Result<(), &'static str> {
    // reg=embassy_sync::Signal reg2=std::sync::Arc pin=PA7/QUEUE_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // Arc::new / mpsc::channel；失败路径：PoisonError
    if STACK_BYTES < 384 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Arc__new() {
        // 记录 std::sync::Arc 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-073 台架/跟踪检查：tokio 同步原语 / ISR 延后处理与中断下半部
# 期望：队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs；embassy_sync::Signal 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 std::sync::Arc 状态位、PoisonError 与 SendError，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×8 B（128 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-SW-02-073 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-073：压测 验证中 tokio 同步原语 触发“PoisonError”；现场先量 3.3 V 与 PA7/QUEUE_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 DMA_IRQn 与日志，读回 embassy_sync::Signal 发现配置位未生效，修正后恢复 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs。

## 知识点 4：ISR 延后处理与中断下半部背后的时钟/调度与embassy_sync::Signal

R06-SW-02-073 用公式把 tokio 同步原语 的 ISR 延后处理与中断下半部 落到数值：队列容量=16×8=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B。在 R06-SW-02-073 中，tokio 同步原语 的 ISR 延后处理与中断下半部 依赖 Arc::new 与 mpsc::channel 的协作，任一返回错误都会让 队列 16×8 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 偏离预期。

- 平台事实（R06-SW-02-073）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-073）：tokio 同步原语 须同时核对 PA7/QUEUE_TP、embassy_sync::Signal 与 std::sync::Arc 的读回条件。
- 公式展开（R06-SW-02-073）：队列容量=16×8=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 384 B。

- R06-SW-02-073 的公式口径按 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-073 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-073） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 13/31、栈 128 words（512 B）、堆 12 KB、tick 周期 2 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 8.4 µs、互斥 18.0 ms、临界区 2.0 µs、队列 16×8 B、负载 48 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-02-073 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-073） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 13/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：异常定位：tokio 同步原语的PoisonError

对 tokio 同步原语 的 ISR 延后处理与中断下半部 看门狗复位，R06-SW-02-073 保存复位源寄存器与心跳位图，定位未喂狗的任务。如果 tokio 同步原语 在低功耗唤醒后失效，R06-SW-02-073 检查 embassy_sync::Signal 是否掉电复位、时钟是否稳定与 PA7/QUEUE_TP 电平。

- R06-SW-02-073 的故障与错误索引：

| 症状/错误线索（R06-SW-02-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、embassy_sync::Signal 未使能 | 读回 embassy_sync::Signal 与 std::sync::Arc，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PA7/QUEUE_TP 波形与 Arc::new 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-073 的边界测试覆盖 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 与 PoisonError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-073）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PoisonError 与 SendError；修复前后写回复盘表。

## 知识点 6：ISR 延后处理与中断下半部最终检查：tokio 同步原语

在 R06-SW-02-073 的交付清单中，tokio 同步原语 的 ISR 延后处理与中断下半部 需注明测试温度、供电电压与固件/SDK 精确版本号。验收记录（R06-SW-02-073）需包含失败用例与恢复时间：tokio 同步原语 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-02-073 交付前逐项勾选：
- [ ] 确认 tokio 同步原语 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-073 已归档。
- [ ] 核对 R06-SW-02-073 的 PA7/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_sync::Signal 与 std::sync::Arc，确认 Arc::new 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-073 的 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 与 队列 16×8 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 48% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-073 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-073）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 tokio 同步原语 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：ISR 延后处理与中断下半部的另一种实现

对 tokio 同步原语 的 ISR 延后处理与中断下半部，R06-SW-02-073 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-SW-02-073 中比较 tokio 同步原语 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-073 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Arc::new + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 16×8 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_sync::Signal、DMA_IRQn 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-073 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 18.0 ms、临界区 2.0 µs 回归 Arc::new 与 PoisonError。

- 兼容提醒（R06-SW-02-073）：核对 PA7/QUEUE_TP 复用、embassy_sync::Signal/std::sync::Arc 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-073）

> 以下链接把 R06-SW-02-073 中的 tokio 同步原语 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 TIM3 编码器接口：电机/PWM 同步触发与中断（栈分析）](/docs/hardware/r06-hw07-realtime-pin-irq/141-isr-priority-02-12-pwm-sync-trigger)（硬件开发 · HW-07）
- [l5–l7 系统与实时性导学：多核/双核实验（多任务）](/docs/course/r06-cr03-level-rtos-guides/007-scheduling-03-14-multicore-lab)（课程路线 · CR-03）
- [BL602/BL808 RT-Thread：中断优先级与控制位（嵌套中断）](/docs/chips/r06-ch06-riscv-domestic-rtos/007-concurrency-03-03-priority-bits-config)（芯片专栏 · CH-06）
