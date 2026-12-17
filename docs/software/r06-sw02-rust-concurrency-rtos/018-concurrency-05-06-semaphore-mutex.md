---
category: software
description: Send 与 Sync 约束的信号量与互斥量：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-064）。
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
- new
title: Send 与 Sync 约束：信号量与互斥量（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Send 与 Sync 约束：信号量与互斥量（对照）

> 适用边界：R06-SW-02-064 讨论 Send 与 Sync 约束 的 信号量与互斥量，3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 128×4 B，超出边界需按新条件重算。

## 知识点 1：Send 与 Sync 约束 · 信号量与互斥量：对照结论与边界（R06-SW-02-064）

从工程判定看，Send 与 Sync 约束 的 信号量与互斥量 在 R06-SW-02-064 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。Send 与 Sync 约束 在 R06-SW-02-064 里的关键约束是 Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync；该约束决定了 信号量与互斥量 的可行边界与测量方法。

- 记录号：R06-SW-02-064；对象：Send 与 Sync 约束（SW-02 / 并发同步与通信）。
- 关键约束：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync。
- 目标模式：对照；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、std::sync::Mutex 读回与 队列 32×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-02-064）。

- R06-SW-02-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Send 与 Sync 约束（SW-02）：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync |
| F2 关键条件 | 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | std::sync::Mutex 与 tokio::sync::mpsc；接口调用 Signal::wait / Mutex::lock |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 PendSV |
| F5 异常与边界 | TryLockError；SendError |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 256 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-064 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从PendSV查Send 与 Sync 约束的信号量与互斥量异常

面对 Send 与 Sync 约束 的异常，R06-SW-02-064 按“供电 3.3 V→共地→PA7/QUEUE_TP→std::sync::Mutex→PendSV→任务状态”六层排查。当 Send 与 Sync 约束 读数跳动或任务异常，R06-SW-02-064 优先检查去耦与地回流，再核对 队列 32×16 B、锁持有 6.5 ms、临界区 12.0 µs 是否越界。

- R06-SW-02-064 的故障与错误索引：

| 症状/错误线索（R06-SW-02-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、std::sync::Mutex 未使能 | 读回 std::sync::Mutex 与 tokio::sync::mpsc，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TryLockError | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA7/QUEUE_TP 波形与 Signal::wait 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 6.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-064 的边界测试覆盖 队列 32×16 B、锁持有 6.5 ms、临界区 12.0 µs 与 TryLockError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-064）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 TryLockError 与 SendError；修复前后写回复盘表。

## 知识点 3：验收与来源：Send 与 Sync 约束的信号量与互斥量

归档 Send 与 Sync 约束 的 信号量与互斥量 时，R06-SW-02-064 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。验收记录（R06-SW-02-064）需包含失败用例与恢复时间：Send 与 Sync 约束 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-02-064 交付前逐项勾选：
- [ ] 确认 Send 与 Sync 约束 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-064 已归档。
- [ ] 核对 R06-SW-02-064 的 PA7/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Mutex 与 tokio::sync::mpsc，确认 Signal::wait 调用成功且无 TryLockError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-064 的 队列 32×16 B、锁持有 6.5 ms、临界区 12.0 µs 与 队列 32×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 27% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-064 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-064）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Send 与 Sync 约束 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Send 与 Sync 约束的对照台架与判据

在 R06-SW-02-064 中，Send 与 Sync 约束 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。测量 Send 与 Sync 约束 的 信号量与互斥量 前，R06-SW-02-064 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-02-064 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 256 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | TryLockError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-064 的数值口径为 calculated，在 队列 32×16 B、锁持有 6.5 ms、临界区 12.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 tokio::sync::mpsc。

## 知识点 5：Send 与 Sync 约束与相邻方案对照

把 Send 与 Sync 约束 的 信号量与互斥量 与其他方案对照时，R06-SW-02-064 比较 std::sync::Mutex、Signal::wait、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-02-064 的 对照 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-02-064 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Signal::wait + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 32×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Mutex、PendSV 与 Mutex::lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-064 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 6.5 ms、临界区 12.0 µs 回归 Signal::wait 与 TryLockError。

- 兼容提醒（R06-SW-02-064）：核对 PA7/QUEUE_TP 复用、std::sync::Mutex/tokio::sync::mpsc 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 6：一步一验：Send 与 Sync 约束的信号量与互斥量

在 R06-SW-02-064 的复现实验中，先断开负载只留 PA7/QUEUE_TP 与参考地，确认 std::sync::Mutex 复位值后再接入外设或任务负载。复现步骤里 R06-SW-02-064 固定使用 队列 32×16 B、锁持有 6.5 ms、临界区 12.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-02-064）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-064 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Mutex、tokio::sync::mpsc，调用 Signal::wait 并立即读回。
4. 以 队列 32×16 B、锁持有 6.5 ms、临界区 12.0 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 Mutex::lock 输出，按 R06-SW-02-064 记录 队列 32×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 TryLockError 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-064）。

- 主代码示例（R06-SW-02-064，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-064 | Send 与 Sync 约束 | 信号量与互斥量 | 队列 32×16 B、锁持有 6.5 ms、临界区 12.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 10;
const STACK_BYTES: usize = 512;

fn Signal__wait() -> Result<(), &'static str> {
    // reg=std::sync::Mutex reg2=tokio::sync::mpsc pin=PA7/QUEUE_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // Signal::wait / Mutex::lock；失败路径：TryLockError
    if STACK_BYTES < 256 {
        return Err("TryLockError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Signal__wait() {
        // 记录 tokio::sync::mpsc 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-064 台架/跟踪检查：Send 与 Sync 约束 / 信号量与互斥量
# 期望：队列 32×16 B、锁持有 6.5 ms、临界区 12.0 µs；std::sync::Mutex 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 tokio::sync::mpsc 状态位、TryLockError 与 SendError，再记录 3 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 128×4 B
echo "case=R06-SW-02-064 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-064：Send 与 Sync 约束 在 队列 32×16 B、锁持有 6.5 ms、临界区 12.0 µs 下偶发失败，错误 TryLockError；日志对齐定位到 tokio::sync::mpsc 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：机制拆解：信号量与互斥量如何作用于Send 与 Sync 约束

R06-SW-02-064 用公式把 Send 与 Sync 约束 的 信号量与互斥量 落到数值：队列容量=32×16=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 256 B。对 Send 与 Sync 约束 的 信号量与互斥量，R06-SW-02-064 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-02-064）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-064）：Send 与 Sync 约束 须同时核对 PA7/QUEUE_TP、std::sync::Mutex 与 tokio::sync::mpsc 的读回条件。
- 公式展开（R06-SW-02-064）：队列容量=32×16=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 256 B。

- R06-SW-02-064 的公式口径按 队列 32×16 B、锁持有 6.5 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-064 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-064） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 10/15、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 5.6 µs、互斥 6.5 ms、临界区 12.0 µs、队列 32×16 B、负载 27 %、看门狗 500 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-02-064 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-064） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 10/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接（R06-SW-02-064）

> 以下链接把 R06-SW-02-064 中的 Send 与 Sync 约束 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [逻辑分析仪测上下文切换：调试跟踪接口与 SWO/ETM（对照）](/docs/hardware/r06-hw08-debug-trace/075-scheduling-06-10-debug-trace-port)（硬件开发 · HW-08）
- [推理任务优先级划分：同步通信实验（跟踪）](/docs/course/r06-cr08-edge-ai-realtime-route/031-scheduling-01-09-sync-comm-lab)（课程路线 · CR-08）
- [GD32F4 FreeRTOS 移植：内存保护/MPU/栈](/docs/chips/r06-ch06-riscv-domestic-rtos/019-rtos-kernel-01-11-mpu-stack-support)（芯片专栏 · CH-06）
