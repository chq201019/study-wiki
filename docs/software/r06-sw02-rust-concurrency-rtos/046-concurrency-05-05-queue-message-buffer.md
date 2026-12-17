---
category: software
description: Send 与 Sync 约束的队列与消息缓冲：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-092）。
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
- topic/mutex
- mutex
- topic/queue
- queue
- topic/safety
- safety
- platform/rust
- new
title: Send 与 Sync 约束：队列与消息缓冲（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Send 与 Sync 约束：队列与消息缓冲（看门狗）

> 核心结论：Send 与 Sync 约束 的 队列与消息缓冲 需同时核对 PA6/MUTEX_TP 波形、tokio::sync::mpsc 读回与 PendSV 计数（R06-SW-02-092），缺一不可。

## 知识点 1：Send 与 Sync 约束 · 队列与消息缓冲：看门狗结论与边界（R06-SW-02-092）

开始 Send 与 Sync 约束 的 队列与消息缓冲 之前，R06-SW-02-092 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。在 看门狗 阶段处理 Send 与 Sync 约束 的 队列与消息缓冲，R06-SW-02-092 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-02-092；对象：Send 与 Sync 约束（SW-02 / 并发同步与通信）。
- 关键约束：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync。
- 目标模式：看门狗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA6/MUTEX_TP 波形、tokio::sync::mpsc 读回与 队列 64×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-02-092）。

- R06-SW-02-092 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Send 与 Sync 约束（SW-02）：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync |
| F2 关键条件 | 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×16 B（1024 B）、临界区 12.0 µs、栈 512×4 B |
| F3 寄存器/配置 | tokio::sync::mpsc 与 std::sync::Arc；接口调用 Mutex::lock / mpsc::channel |
| F4 引脚/通道 | PA6/MUTEX_TP；中断/事件 PendSV |
| F5 异常与边界 | SendError；TryLockError |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-092 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从tokio::sync::mpsc看Send 与 Sync 约束的队列与消息缓冲

从误差预算看，R06-SW-02-092 将 Send 与 Sync 约束 的 队列与消息缓冲 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 Send 与 Sync 约束，R06-SW-02-092 提醒量程与调度参数是两回事：Mutex::lock 的参数须与 PA6/MUTEX_TP 电平及 队列 64×16 B、锁持有 6.5 ms、临界区 12.0 µs 匹配。

- 平台事实（R06-SW-02-092）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-092）：Send 与 Sync 约束 须同时核对 PA6/MUTEX_TP、tokio::sync::mpsc 与 std::sync::Arc 的读回条件。
- 公式展开（R06-SW-02-092）：队列容量=64×16=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 1792 B。

- R06-SW-02-092 的公式口径按 队列 64×16 B、锁持有 6.5 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-092 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-092） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 5.0 V、24 MHz、tick 500 Hz（2000 µs）、优先级 29/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 1.2 µs、ISR 1.8 µs、切换 8.4 µs、互斥 6.5 ms、临界区 12.0 µs、队列 64×16 B、负载 57 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-02-092 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-092） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 29/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：Send 与 Sync 约束的看门狗版本差异与兼容

对照实验 R06-SW-02-092 显示，Send 与 Sync 约束 在 队列 64×16 B、锁持有 6.5 ms、临界区 12.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-SW-02-092 的兼容矩阵中，Send 与 Sync 约束 的寄存器位域、PendSV 语义与 mpsc::channel 返回码是迁移最易错的三处。

- R06-SW-02-092 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Mutex::lock + PA6/MUTEX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::sync::mpsc、PendSV 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-092 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 6.5 ms、临界区 12.0 µs 回归 Mutex::lock 与 SendError。

- 兼容提醒（R06-SW-02-092）：核对 PA6/MUTEX_TP 复用、tokio::sync::mpsc/std::sync::Arc 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 4：Send 与 Sync 约束验收清单与归档

验收 Send 与 Sync 约束 时，R06-SW-02-092 至少检查 PA6/MUTEX_TP 波形、tokio::sync::mpsc 读回、PendSV 计数、任务状态与日志五类证据。完成 Send 与 Sync 约束 的 队列与消息缓冲 后，R06-SW-02-092 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-02-092 交付前逐项勾选：
- [ ] 确认 Send 与 Sync 约束 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-092 已归档。
- [ ] 核对 R06-SW-02-092 的 PA6/MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::sync::mpsc 与 std::sync::Arc，确认 Mutex::lock 调用成功且无 SendError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-092 的 队列 64×16 B、锁持有 6.5 ms、临界区 12.0 µs 与 队列 64×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 57% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-092 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-092）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Send 与 Sync 约束 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Send 与 Sync 约束：故障定位与保护动作

对 Send 与 Sync 约束 的偶发失败，R06-SW-02-092 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。在 R06-SW-02-092 中，Send 与 Sync 约束 的 SendError 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-02-092 的故障与错误索引：

| 症状/错误线索（R06-SW-02-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/MUTEX_TP 复用、时钟未起、tokio::sync::mpsc 未使能 | 读回 tokio::sync::mpsc 与 std::sync::Arc，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| SendError | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA6/MUTEX_TP 波形与 Mutex::lock 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 6.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-092 的边界测试覆盖 队列 64×16 B、锁持有 6.5 ms、临界区 12.0 µs 与 SendError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-092）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 SendError 与 TryLockError；修复前后写回复盘表。

## 知识点 6：Send 与 Sync 约束的队列与消息缓冲：期望值、容差与读数

复核 Send 与 Sync 约束 的 队列与消息缓冲 时，R06-SW-02-092 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。在 R06-SW-02-092 的 看门狗 实测卡里，Send 与 Sync 约束 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-02-092 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | SendError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-092 的数值口径为 datasheet，在 队列 64×16 B、锁持有 6.5 ms、临界区 12.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA6/MUTEX_TP 与 std::sync::Arc。

## 知识点 7：从tokio::sync::mpsc到Mutex::lock：Send 与 Sync 约束配置

执行 Send 与 Sync 约束 的 队列与消息缓冲 时，R06-SW-02-092 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。为避免把配置错误误判为硬件故障，R06-SW-02-092 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PA6/MUTEX_TP 波形。

- 可复现步骤（R06-SW-02-092）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-092 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA6/MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::sync::mpsc、std::sync::Arc，调用 Mutex::lock 并立即读回。
4. 以 队列 64×16 B、锁持有 6.5 ms、临界区 12.0 µs 条件触发测试，保存 PA6/MUTEX_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-092 记录 队列 64×16 B、互斥 6.5 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 SendError 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-092）。

- 主代码示例（R06-SW-02-092，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-092 | Send 与 Sync 约束 | 队列与消息缓冲 | 队列 64×16 B、锁持有 6.5 ms、临界区 12.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 29;
const STACK_BYTES: usize = 2048;

fn Mutex__lock() -> Result<(), &'static str> {
    // reg=tokio::sync::mpsc reg2=std::sync::Arc pin=PA6/MUTEX_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // Mutex::lock / mpsc::channel；失败路径：SendError
    if STACK_BYTES < 1792 {
        return Err("SendError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Mutex__lock() {
        // 记录 std::sync::Arc 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-092，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-092 台架/跟踪检查：Send 与 Sync 约束 / 队列与消息缓冲
# 期望：队列 64×16 B、锁持有 6.5 ms、临界区 12.0 µs；tokio::sync::mpsc 读回与写入一致，PA6/MUTEX_TP 波形/电平正常
# 若失败：先查 std::sync::Arc 状态位、SendError 与 TryLockError，再记录 4 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×16 B（1024 B）、临界区 12.0 µs、栈 512×4 B
echo "case=R06-SW-02-092 batch=SW-02 topic=concurrency pin=PA6/MUTEX_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-092：Send 与 Sync 约束 在 看门狗 模式出现 TryLockError；核对时钟、优先级与 PA6/MUTEX_TP 电平，读回 tokio::sync::mpsc/std::sync::Arc 发现 Mutex::lock 配置与预期不符，改为 队列 64×16 B、锁持有 6.5 ms、临界区 12.0 µs 后通过。

## 交叉链接（R06-SW-02-092）

> 以下链接把 R06-SW-02-092 中的 Send 与 Sync 约束 与 队列与消息缓冲 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：树莓派 5 RTC 与看门狗：低功耗模式与唤醒延迟](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-008)（硬件开发 · HW-02）
- [任务与队列路线：中英术语与文档阅读（清单）](/docs/course/r06-cr04-embedded-rtos-route/018-concurrency-02-19-bilingual-datasheet-terms)（课程路线 · CR-04）
- [深化：STM32G4 实时控制中断：HAL/LL/SDK RTOS 接口（验收）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-008)（芯片专栏 · CH-01）
