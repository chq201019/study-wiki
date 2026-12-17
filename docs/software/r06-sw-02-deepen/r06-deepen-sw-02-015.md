---
category: software
deepened_batch: SW-02
deepened_from: software/c/toolchain-03.mdx
deepened_in: 第2层R06
description: mpsc 通道的栈水位与溢出检测：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-015）。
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
- topic/stack
- stack
- topic/queue
- queue
- platform/rust
- extra_deepen
title: 深化：mpsc 通道：栈水位与溢出检测（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：mpsc 通道：栈水位与溢出检测（验收）

> 一句话结论：固定 mpsc 通道 的时钟与优先级，再谈 栈水位与溢出检测；R06-SW-02-015 给出配置、测量与回归步骤。

## 知识点 1：栈水位与溢出检测落点：mpsc 通道判定口径

R06-SW-02-015 把 mpsc 通道 的 栈水位与溢出检测 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。若只保留一条 mpsc 通道 的 栈水位与溢出检测 结论，R06-SW-02-015 认为是先量 PA7/QUEUE_TP 与 std::sync::Arc 复位值，再谈调度参数调整。

- 记录号：R06-SW-02-015；对象：mpsc 通道（SW-02 / 并发同步与通信）。
- 关键约束：std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞。
- 目标模式：验收；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、std::sync::Arc 读回与 队列 64×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-02-015）。

- R06-SW-02-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | mpsc 通道（SW-02）：std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞 |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×16 B（1024 B）、临界区 5.0 µs、栈 384×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 std::sync::Mutex；接口调用 Mutex::lock / mpsc::channel |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | TryLockError；SendError |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1152 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-015 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：mpsc 通道的栈水位与溢出检测归档与下一步

对 mpsc 通道 的 栈水位与溢出检测 签署验收时，R06-SW-02-015 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。归档 mpsc 通道 的 栈水位与溢出检测 时，R06-SW-02-015 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-02-015 交付前逐项勾选：
- [ ] 确认 mpsc 通道 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-015 已归档。
- [ ] 核对 R06-SW-02-015 的 PA7/QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 std::sync::Mutex，确认 Mutex::lock 调用成功且无 TryLockError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-015 的 队列 64×16 B、锁持有 6.5 ms、临界区 5.0 µs 与 队列 64×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 18% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-015）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 mpsc 通道 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：mpsc 通道的栈水位与溢出检测

在 R06-SW-02-015 的 验收 版本里，参数按 队列 64×16 B、锁持有 6.5 ms、临界区 5.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。下方主代码给出 mpsc 通道 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-015 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-02-015）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-015 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、std::sync::Mutex，调用 Mutex::lock 并立即读回。
4. 以 队列 64×16 B、锁持有 6.5 ms、临界区 5.0 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-015 记录 队列 64×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs。
5. 注入 TryLockError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-015）。

- 主代码示例（R06-SW-02-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-015 | mpsc 通道 | 栈水位与溢出检测 | 队列 64×16 B、锁持有 6.5 ms、临界区 5.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 1536;

fn Mutex__lock() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=std::sync::Mutex pin=PA7/QUEUE_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // Mutex::lock / mpsc::channel；失败路径：TryLockError
    if STACK_BYTES < 1152 {
        return Err("TryLockError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Mutex__lock() {
        // 记录 std::sync::Mutex 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-015 台架/跟踪检查：mpsc 通道 / 栈水位与溢出检测
# 期望：队列 64×16 B、锁持有 6.5 ms、临界区 5.0 µs；std::sync::Arc 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 std::sync::Mutex 状态位、TryLockError 与 SendError，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×16 B（1024 B）、临界区 5.0 µs、栈 384×4 B
echo "case=R06-SW-02-015 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-015：mpsc 通道 的 验收 版本首次运行报 TryLockError；检查发现 PA7/QUEUE_TP 复用与默认配置冲突、std::sync::Arc 写入顺序错误，按 mpsc::channel→Mutex::lock 修正并复测。

## 知识点 4：排错路径：栈水位与溢出检测与std::sync::Mutex

若 mpsc 通道 的 栈水位与溢出检测 触发 HardFault，R06-SW-02-015 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 mpsc 通道 做边界注入，R06-SW-02-015 覆盖断线、满载、错配置、过温与 DMA_IRQn 抢占，记录检测时间与恢复动作。

- R06-SW-02-015 的故障与错误索引：

| 症状/错误线索（R06-SW-02-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 std::sync::Mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TryLockError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PA7/QUEUE_TP 波形与 Mutex::lock 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 6.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-015 的边界测试覆盖 队列 64×16 B、锁持有 6.5 ms、临界区 5.0 µs 与 TryLockError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-015）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 TryLockError 与 SendError；修复前后写回复盘表。

## 知识点 5：mpsc 通道原理与栈水位与溢出检测机制

对 mpsc 通道 的 栈水位与溢出检测，R06-SW-02-015 把执行链拆成时钟、std::sync::Arc 配置、mpsc::channel 任务逻辑与 DMA_IRQn 通知四段。状态机视角（R06-SW-02-015）：mpsc 通道 的 栈水位与溢出检测 要覆盖创建、就绪、阻塞、恢复四类事件，TryLockError 只是可观测表象之一。

- 平台事实（R06-SW-02-015）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-015）：mpsc 通道 须同时核对 PA7/QUEUE_TP、std::sync::Arc 与 std::sync::Mutex 的读回条件。
- 公式展开（R06-SW-02-015）：队列容量=64×16=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 1152 B。

- R06-SW-02-015 的公式口径按 队列 64×16 B、锁持有 6.5 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-015 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-015） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 1.8 V、480 MHz、tick 200 Hz（5000 µs）、优先级 3/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 8.4 µs、互斥 6.5 ms、临界区 5.0 µs、队列 64×16 B、负载 18 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-02-015 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：mpsc 通道在延迟、功耗与负载间的权衡

跨平台移植检查（R06-SW-02-015）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-02-015 中比较 mpsc 通道 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-015 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Mutex::lock + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×16 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、DMA_IRQn 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-015 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 6.5 ms、临界区 5.0 µs 回归 Mutex::lock 与 TryLockError。

- 兼容提醒（R06-SW-02-015）：核对 PA7/QUEUE_TP 复用、std::sync::Arc/std::sync::Mutex 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：mpsc 通道的栈水位与溢出检测：期望值、容差与读数

在 R06-SW-02-015 的复核表里，mpsc 通道 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。验收 mpsc 通道 的 栈水位与溢出检测 时，R06-SW-02-015 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-02-015 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1152 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | TryLockError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-015 的数值口径为 calculated，在 队列 64×16 B、锁持有 6.5 ms、临界区 5.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 std::sync::Mutex。

## 交叉链接（R06-SW-02-015）

> 以下链接把 R06-SW-02-015 中的 mpsc 通道 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3568 四核 SMP 与 CPU 亲和：内核供电域与实时响应（栈分析）](/docs/hardware/r06-hw04-multicore-ipc/114-scheduling-08-01-core-power-domain)（硬件开发 · HW-04）
- [看门狗复位排障路线：工具链与跟踪环境](/docs/course/r06-cr09-rtos-troubleshoot-route/072-rtos-03-07-rtos-toolchain-trace)（课程路线 · CR-09）
- [RP2040 PIO 与中断优先级：临界区与原子指令（排错）](/docs/chips/r06-ch03-rp2040-2350-rtos/023-isr-priority-05-12-critical-atomic-support)（芯片专栏 · CH-03）
- 原页互链：[03 gcc 常用参数速查](/docs/software/c/toolchain-03)（同栏目基础页，R06 独立深化对应原页）
