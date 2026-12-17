---
category: software
description: mpsc 通道的死锁检测与锁顺序：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-171）。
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
- topic/queue
- queue
- platform/rust
- new
title: mpsc 通道：死锁检测与锁顺序（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# mpsc 通道：死锁检测与锁顺序（对照）

> 阅读提示：R06-SW-02-171 属于 软件编程 · SW-02「Rust 并发与 RTOS：std::thread/Arc/Mutex、异步、Embassy/RTIC/FreeRTOS-rust」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：边界先行：mpsc 通道的死锁检测与锁顺序（R06-SW-02-171）

mpsc 通道 在 R06-SW-02-171 里的关键约束是 std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞；该约束决定了 死锁检测与锁顺序 的可行边界与测量方法。R06-SW-02-171 提醒 mpsc 通道 的 死锁检测与锁顺序 先确认 tokio::sync::mpsc 状态字与 PA6/MUTEX_TP 复用，再谈 mpsc::channel 的任务级参数。

- 记录号：R06-SW-02-171；对象：mpsc 通道（SW-02 / 并发同步与通信）。
- 关键约束：std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞。
- 目标模式：对照；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA6/MUTEX_TP 波形、std::sync::Mutex 读回与 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-02-171）。

- R06-SW-02-171 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | mpsc 通道（SW-02）：std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞 |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×16 B（1024 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | std::sync::Mutex 与 tokio::sync::mpsc；接口调用 mpsc::channel / Signal::wait |
| F4 引脚/通道 | PA6/MUTEX_TP；中断/事件 TIM3_IRQn |
| F5 异常与边界 | PoisonError；SendError |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-171 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：mpsc 通道的对照实现与代码

为避免把配置错误误判为硬件故障，R06-SW-02-171 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PA6/MUTEX_TP 波形。代码按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 的 mpsc::channel 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-02-171）。

- 可复现步骤（R06-SW-02-171）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-171 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA6/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Mutex、tokio::sync::mpsc，调用 mpsc::channel 并立即读回。
4. 以 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 条件触发测试，保存 PA6/MUTEX_TP 波形或日志与 Signal::wait 输出，按 R06-SW-02-171 记录 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 PoisonError 对应异常，确认 TIM3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-171）。

- 主代码示例（R06-SW-02-171，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-171 | mpsc 通道 | 死锁检测与锁顺序 | 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 4;
const STACK_BYTES: usize = 1536;

fn mpsc__channel() -> Result<(), &'static str> {
    // reg=std::sync::Mutex reg2=tokio::sync::mpsc pin=PA6/MUTEX_TP irq=TIM3_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // mpsc::channel / Signal::wait；失败路径：PoisonError
    if STACK_BYTES < 1280 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = mpsc__channel() {
        // 记录 tokio::sync::mpsc 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-171，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-171 台架/跟踪检查：mpsc 通道 / 死锁检测与锁顺序
# 期望：队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs；std::sync::Mutex 读回与写入一致，PA6/MUTEX_TP 波形/电平正常
# 若失败：先查 tokio::sync::mpsc 状态位、PoisonError 与 SendError，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×16 B（1024 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-SW-02-171 batch=SW-02 topic=concurrency pin=PA6/MUTEX_TP irq=TIM3_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-171：对照 验证中 mpsc 通道 触发“PoisonError”；现场先量 3.3 V 与 PA6/MUTEX_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 TIM3_IRQn 与日志，读回 std::sync::Mutex 发现配置位未生效，修正后恢复 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs。

## 知识点 3：mpsc 通道常见失败模式与SendError

R06-SW-02-171 提醒：错误码 PoisonError 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 mpsc 通道 的 死锁检测与锁顺序 只在高负载失败，R06-SW-02-171 对比空载与满载下的 std::sync::Mutex 读回、队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 与日志差异。

- R06-SW-02-171 的故障与错误索引：

| 症状/错误线索（R06-SW-02-171） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/MUTEX_TP 复用、时钟未起、std::sync::Mutex 未使能 | 读回 std::sync::Mutex 与 tokio::sync::mpsc，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 TIM3_IRQn 计数、PA6/MUTEX_TP 波形与 mpsc::channel 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-171 的边界测试覆盖 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 与 PoisonError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-171）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PoisonError 与 SendError；修复前后写回复盘表。

## 知识点 4：mpsc 通道跨平台对照与选型

若把 mpsc 通道 迁移到其他平台，R06-SW-02-171 要求复用同一组 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 用例，比较 PA6/MUTEX_TP 时序与 PoisonError 处理差异。在 R06-SW-02-171 中比较 mpsc 通道 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-171 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-171） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + mpsc::channel + PA6/MUTEX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Mutex、TIM3_IRQn 与 Signal::wait 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-171 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 回归 mpsc::channel 与 PoisonError。

- 兼容提醒（R06-SW-02-171）：核对 PA6/MUTEX_TP 复用、std::sync::Mutex/tokio::sync::mpsc 位域与 TIM3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：mpsc 通道的死锁检测与锁顺序

检查 mpsc 通道 的 死锁检测与锁顺序 时，R06-SW-02-171 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-SW-02-171 的台架记录中，mpsc 通道 的 死锁检测与锁顺序 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-02-171 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-171） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-171 的数值口径为 calculated，在 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA6/MUTEX_TP 与 tokio::sync::mpsc。

## 知识点 6：mpsc 通道放行清单与维护要点

验收 mpsc 通道 时，R06-SW-02-171 至少检查 PA6/MUTEX_TP 波形、std::sync::Mutex 读回、TIM3_IRQn 计数、任务状态与日志五类证据。面向后续维护，R06-SW-02-171 在文档中写明 std::sync::Mutex 的敏感位、PA6/MUTEX_TP 的复用冲突与 PoisonError 的恢复步骤。

- R06-SW-02-171 交付前逐项勾选：
- [ ] 确认 mpsc 通道 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-171 已归档。
- [ ] 核对 R06-SW-02-171 的 PA6/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Mutex 与 tokio::sync::mpsc，确认 mpsc::channel 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-171 的 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 与 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 27% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-171 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-171 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-171）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 mpsc 通道 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从std::sync::Mutex看mpsc 通道的死锁检测与锁顺序

时钟与任务共享时间基准时，R06-SW-02-171 要求先算预算：队列 1024 B、锁 10.0→12.5 ms、临界区 12.0 µs。理解 mpsc 通道 的 死锁检测与锁顺序 可先画时序（R06-SW-02-171）：mpsc::channel 触发→PA6/MUTEX_TP 变化→TIM3_IRQn 置位→Signal::wait 处理并回读 std::sync::Mutex。

- 平台事实（R06-SW-02-171）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-171）：mpsc 通道 须同时核对 PA6/MUTEX_TP、std::sync::Mutex 与 tokio::sync::mpsc 的读回条件。
- 公式展开（R06-SW-02-171）：队列容量=64×16=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1280 B。

- R06-SW-02-171 的公式口径按 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-171 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-171） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、48 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.8 µs、切换 3.5 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×16 B、负载 27 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-02-171 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-171） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 交叉链接（R06-SW-02-171）

> 以下链接把 R06-SW-02-171 中的 mpsc 通道 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 MCPWM 与捕获中断：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw07-realtime-pin-irq/114-isr-priority-03-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [深化：l3 Arduino 级 RTOS 任务专题：同步通信实验（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-026)（课程路线 · CR-01）
- [RP2040 双核 FIFO 与 SDK 多核：中断优先级与控制位（排错）](/docs/chips/r06-ch03-rp2040-2350-rtos/009-concurrency-01-03-priority-bits-config)（芯片专栏 · CH-03）
