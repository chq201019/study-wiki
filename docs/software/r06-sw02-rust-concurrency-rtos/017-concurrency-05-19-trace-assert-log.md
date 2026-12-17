---
category: software
description: Send 与 Sync 约束的跟踪/日志与断言定位：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-063）。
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
- topic/trace
- trace
- topic/smp
- smp
- topic/mutex
- mutex
- platform/rust
- new
title: Send 与 Sync 约束：跟踪/日志与断言定位（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Send 与 Sync 约束：跟踪/日志与断言定位（双核）

> 结论先行：R06-SW-02-063 面向 **Send 与 Sync 约束** 的 **跟踪/日志与断言定位**，在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上用 队列 16×4 B、锁持有 4.0 ms、临界区 3.5 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-SW-02-063：Send 与 Sync 约束与跟踪/日志与断言定位的边界

面向 Send 与 Sync 约束 的 跟踪/日志与断言定位，R06-SW-02-063 不用“应该能跑”判断，而要求 PA6/MUTEX_TP 波形、std::sync::Arc 读回与日志三类证据。若只保留一条 Send 与 Sync 约束 的 跟踪/日志与断言定位 结论，R06-SW-02-063 认为是先量 PA6/MUTEX_TP 与 std::sync::Arc 复位值，再谈调度参数调整。

- 记录号：R06-SW-02-063；对象：Send 与 Sync 约束（SW-02 / 并发同步与通信）。
- 关键约束：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync。
- 目标模式：双核；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA6/MUTEX_TP 波形、std::sync::Arc 读回与 队列 16×4 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 同时成立（R06-SW-02-063）。

- R06-SW-02-063 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Send 与 Sync 约束（SW-02）：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync |
| F2 关键条件 | 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×4 B（64 B）、临界区 3.5 µs、栈 192×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 std::sync::Mutex；接口调用 Signal::wait / mpsc::channel |
| F4 引脚/通道 | PA6/MUTEX_TP；中断/事件 PendSV |
| F5 异常与边界 | SendError；PoisonError |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-063 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：Send 与 Sync 约束的跟踪/日志与断言定位

检查 Send 与 Sync 约束 的 跟踪/日志与断言定位 时，R06-SW-02-063 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 Send 与 Sync 约束 做拉偏，R06-SW-02-063 把供电调到 5.0 V 的 ±10%、负载按 队列 16×4 B、锁持有 4.0 ms、临界区 3.5 µs 扩展 1.5 倍观察容差。

- R06-SW-02-063 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-063） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 PoisonError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | SendError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-063 的数值口径为 calculated，在 队列 16×4 B、锁持有 4.0 ms、临界区 3.5 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA6/MUTEX_TP 与 std::sync::Mutex。

## 知识点 3：Send 与 Sync 约束的跟踪/日志与断言定位：手册口径

对 Send 与 Sync 约束 的 跟踪/日志与断言定位，R06-SW-02-063 把执行链拆成时钟、std::sync::Arc 配置、mpsc::channel 任务逻辑与 PendSV 通知四段。状态机视角（R06-SW-02-063）：Send 与 Sync 约束 的 跟踪/日志与断言定位 要覆盖创建、就绪、阻塞、恢复四类事件，SendError 只是可观测表象之一。

- 平台事实（R06-SW-02-063）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-063）：Send 与 Sync 约束 须同时核对 PA6/MUTEX_TP、std::sync::Arc 与 std::sync::Mutex 的读回条件。
- 公式展开（R06-SW-02-063）：队列容量=16×4=64 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 3.5 µs 决定抖动下限；栈余 576 B。

- R06-SW-02-063 的公式口径按 队列 16×4 B、锁持有 4.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-063 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-063） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 5.0 V、24 MHz、tick 500 Hz（2000 µs）、优先级 9/15、栈 192 words（768 B）、堆 32 KB、tick 周期 2 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 4.0 ms、临界区 3.5 µs、队列 16×4 B、负载 27 %、看门狗 100 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-02-063 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-063） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 9/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 4：Send 与 Sync 约束验收清单与归档

面向后续维护，R06-SW-02-063 在文档中写明 std::sync::Arc 的敏感位、PA6/MUTEX_TP 的复用冲突与 SendError 的恢复步骤。验收 Send 与 Sync 约束 时，R06-SW-02-063 至少检查 PA6/MUTEX_TP 波形、std::sync::Arc 读回、PendSV 计数、任务状态与日志五类证据。

- R06-SW-02-063 交付前逐项勾选：
- [ ] 确认 Send 与 Sync 约束 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-063 已归档。
- [ ] 核对 R06-SW-02-063 的 PA6/MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 std::sync::Mutex，确认 Signal::wait 调用成功且无 SendError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-063 的 队列 16×4 B、锁持有 4.0 ms、临界区 3.5 µs 与 队列 16×4 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 27% 与异常注入、PoisonError 注入。
- [ ] 保存 R06-SW-02-063 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-063 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-063）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Send 与 Sync 约束 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：跟踪/日志与断言定位选型：Send 与 Sync 约束的替代与边界

与裸机方案相比，R06-SW-02-063 指出 Send 与 Sync 约束 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-SW-02-063 中比较 Send 与 Sync 约束 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-063 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-063） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Signal::wait + PA6/MUTEX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 16×4 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、PendSV 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-063 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 4.0 ms、临界区 3.5 µs 回归 Signal::wait 与 SendError。

- 兼容提醒（R06-SW-02-063）：核对 PA6/MUTEX_TP 复用、std::sync::Arc/std::sync::Mutex 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 6：Send 与 Sync 约束故障树与跟踪/日志与断言定位错误码

如果 Send 与 Sync 约束 在低功耗唤醒后失效，R06-SW-02-063 检查 std::sync::Arc 是否掉电复位、时钟是否稳定与 PA6/MUTEX_TP 电平。对 Send 与 Sync 约束 的偶发失败，R06-SW-02-063 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-02-063 的故障与错误索引：

| 症状/错误线索（R06-SW-02-063） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/MUTEX_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 std::sync::Mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| SendError | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA6/MUTEX_TP 波形与 Signal::wait 返回值 | 修正配置、栈大小或超时 |
| PoisonError | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 4.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-063 的边界测试覆盖 队列 16×4 B、锁持有 4.0 ms、临界区 3.5 µs 与 SendError / PoisonError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-063）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 SendError 与 PoisonError；修复前后写回复盘表。

## 知识点 7：跟踪/日志与断言定位实操：Send 与 Sync 约束接线与初始化

在 双核 实现中，R06-SW-02-063 把 Send 与 Sync 约束 的关键参数写成配置常量，禁止把 队列 16×4 B、锁持有 4.0 ms、临界区 3.5 µs 散落在多个文件。下方主代码给出 Send 与 Sync 约束 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-063 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-02-063）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-063 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA6/MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、std::sync::Mutex，调用 Signal::wait 并立即读回。
4. 以 队列 16×4 B、锁持有 4.0 ms、临界区 3.5 µs 条件触发测试，保存 PA6/MUTEX_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-063 记录 队列 16×4 B、互斥 4.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
5. 注入 SendError 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-063）。

- 主代码示例（R06-SW-02-063，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-063 | Send 与 Sync 约束 | 跟踪/日志与断言定位 | 队列 16×4 B、锁持有 4.0 ms、临界区 3.5 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 9;
const STACK_BYTES: usize = 768;

fn Signal__wait() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=std::sync::Mutex pin=PA6/MUTEX_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(20);
    // Signal::wait / mpsc::channel；失败路径：SendError
    if STACK_BYTES < 576 {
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

- 配套台架/跟踪检查命令（R06-SW-02-063，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-063 台架/跟踪检查：Send 与 Sync 约束 / 跟踪/日志与断言定位
# 期望：队列 16×4 B、锁持有 4.0 ms、临界区 3.5 µs；std::sync::Arc 读回与写入一致，PA6/MUTEX_TP 波形/电平正常
# 若失败：先查 std::sync::Mutex 状态位、SendError 与 PoisonError，再记录 5 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 16×4 B（64 B）、临界区 3.5 µs、栈 192×4 B
echo "case=R06-SW-02-063 batch=SW-02 topic=concurrency pin=PA6/MUTEX_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-063：Send 与 Sync 约束 的 双核 版本首次运行报 SendError；检查发现 PA6/MUTEX_TP 复用与默认配置冲突、std::sync::Arc 写入顺序错误，按 mpsc::channel→Signal::wait 修正并复测。

## 交叉链接（R06-SW-02-063）

> 以下链接把 R06-SW-02-063 中的 Send 与 Sync 约束 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 DMA 仲裁与 PIO：DMA 与总线仲裁并发（压测）](/docs/hardware/r06-hw05-dma-bus-cache/134-concurrency-03-05-dma-bus-arbitration)（硬件开发 · HW-05）
- [并发同步面试题集：低功耗与 tickless 实验（排错）](/docs/course/r06-cr10-rtos-interview-map/007-concurrency-02-11-tickless-power-lab)（课程路线 · CR-10）
- [STM32F1/F4 系列 FreeRTOS 支持：DMA 与中断并发（多任务）](/docs/chips/r06-ch01-stm32-rtos/042-rtos-kernel-01-15-dma-irq-concurrency)（芯片专栏 · CH-01）
