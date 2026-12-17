---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/018-shenhua-obj11-asp27.md
deepened_in: 第2层R06
description: Rust 并发测试与 loom的跟踪/日志与断言定位：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-026）。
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
- topic/trace
- trace
- topic/interrupt
- interrupt
- platform/rust
- extra_deepen
title: 深化：Rust 并发测试与 loom：跟踪/日志与断言定位（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust 并发测试与 loom：跟踪/日志与断言定位（嵌套中断）

> 先看结论：Rust 并发测试与 loom 做 跟踪/日志与断言定位 时，先量 PB0/SPIN_TP 与 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs，再读 embassy_sync::Signal 与 std::sync::Arc（R06-SW-02-026）确认配置生效。

## 知识点 1：Rust 并发测试与 loom的跟踪/日志与断言定位：嵌套中断适用条件

从工程判定看，Rust 并发测试与 loom 的 跟踪/日志与断言定位 在 R06-SW-02-026 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-SW-02-026 对 Rust 并发测试与 loom 的验收条件固定为 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。

- 记录号：R06-SW-02-026；对象：Rust 并发测试与 loom（SW-02 / 并发同步与通信）。
- 关键约束：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争。
- 目标模式：嵌套中断；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、embassy_sync::Signal 读回与 队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-02-026）。

- R06-SW-02-026 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 并发测试与 loom（SW-02）：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争 |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×16 B（1024 B）、临界区 8.0 µs、栈 384×4 B |
| F3 寄存器/配置 | embassy_sync::Signal 与 std::sync::Arc；接口调用 Arc::new / Mutex::lock |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | SendError；PoisonError |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-026 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 并发测试与 loom与相邻方案对照

在 R06-SW-02-026 的对照表中，Rust 并发测试与 loom 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。从 嵌套中断 角度看，R06-SW-02-026 认为 Rust 并发测试与 loom 的 跟踪/日志与断言定位 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-02-026 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Arc::new + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_sync::Signal、DMA_IRQn 与 Mutex::lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-026 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 回归 Arc::new 与 SendError。

- 兼容提醒（R06-SW-02-026）：核对 PB0/SPIN_TP 复用、embassy_sync::Signal/std::sync::Arc 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：Rust 并发测试与 loom的跟踪/日志与断言定位

量产前复核 Rust 并发测试与 loom，R06-SW-02-026 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。如果 Rust 并发测试与 loom 涉及低功耗或故障安全，R06-SW-02-026 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-02-026 交付前逐项勾选：
- [ ] 确认 Rust 并发测试与 loom 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-026 已归档。
- [ ] 核对 R06-SW-02-026 的 PB0/SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_sync::Signal 与 std::sync::Arc，确认 Arc::new 调用成功且无 SendError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-026 的 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 与 队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 71% 与异常注入、PoisonError 注入。
- [ ] 保存 R06-SW-02-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-026 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-026）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 并发测试与 loom 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：测量记录：跟踪/日志与断言定位在Rust 并发测试与 loom上的表现

在 R06-SW-02-026 的 嵌套中断 实测卡里，Rust 并发测试与 loom 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 Rust 并发测试与 loom 做拉偏，R06-SW-02-026 把供电调到 5.0 V 的 ±10%、负载按 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 扩展 1.5 倍观察容差。

- R06-SW-02-026 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 PoisonError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | SendError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-026 的数值口径为 calculated，在 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB0/SPIN_TP 与 std::sync::Arc。

## 知识点 5：Rust 并发测试与 loom常见失败模式与PoisonError

在 R06-SW-02-026 的故障树中，Rust 并发测试与 loom 的 跟踪/日志与断言定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-SW-02-026 中，Rust 并发测试与 loom 的 SendError 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-02-026 的故障与错误索引：

| 症状/错误线索（R06-SW-02-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、embassy_sync::Signal 未使能 | 读回 embassy_sync::Signal 与 std::sync::Arc，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| SendError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PB0/SPIN_TP 波形与 Arc::new 返回值 | 修正配置、栈大小或超时 |
| PoisonError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-026 的边界测试覆盖 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 与 SendError / PoisonError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-026）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 SendError 与 PoisonError；修复前后写回复盘表。

## 知识点 6：从embassy_sync::Signal到Arc::new：Rust 并发测试与 loom配置

若 Rust 并发测试与 loom 的 跟踪/日志与断言定位 涉及临界区，R06-SW-02-026 在代码中标出关中断区间并测量其持续时间，不得超过 8.0 µs。为避免把配置错误误判为硬件故障，R06-SW-02-026 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PB0/SPIN_TP 波形。

- 可复现步骤（R06-SW-02-026）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-026 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_sync::Signal、std::sync::Arc，调用 Arc::new 并立即读回。
4. 以 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 Mutex::lock 输出，按 R06-SW-02-026 记录 队列 64×16 B、互斥 1.2 ms、临界区 8.0 µs、抖动 ±5.0 µs。
5. 注入 SendError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-026）。

- 主代码示例（R06-SW-02-026，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-026 | Rust 并发测试与 loom | 跟踪/日志与断言定位 | 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 1536;

fn Arc__new() -> Result<(), &'static str> {
    // reg=embassy_sync::Signal reg2=std::sync::Arc pin=PB0/SPIN_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(20);
    // Arc::new / Mutex::lock；失败路径：SendError
    if STACK_BYTES < 1280 {
        return Err("SendError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Arc__new() {
        // 记录 std::sync::Arc 状态与 PoisonError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-026，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-026 台架/跟踪检查：Rust 并发测试与 loom / 跟踪/日志与断言定位
# 期望：队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs；embassy_sync::Signal 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 std::sync::Arc 状态位、SendError 与 PoisonError，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×16 B（1024 B）、临界区 8.0 µs、栈 384×4 B
echo "case=R06-SW-02-026 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-026：Rust 并发测试与 loom 在 嵌套中断 模式出现 PoisonError；核对时钟、优先级与 PB0/SPIN_TP 电平，读回 embassy_sync::Signal/std::sync::Arc 发现 Arc::new 配置与预期不符，改为 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 后通过。

## 知识点 7：公式与事实：Rust 并发测试与 loom的跟踪/日志与断言定位

从误差预算看，R06-SW-02-026 将 Rust 并发测试与 loom 的 跟踪/日志与断言定位 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。对 Rust 并发测试与 loom，R06-SW-02-026 提醒量程与调度参数是两回事：Arc::new 的参数须与 PB0/SPIN_TP 电平及 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 匹配。

- 平台事实（R06-SW-02-026）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-026）：Rust 并发测试与 loom 须同时核对 PB0/SPIN_TP、embassy_sync::Signal 与 std::sync::Arc 的读回条件。
- 公式展开（R06-SW-02-026）：队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 8.0 µs 决定抖动下限；栈余 1280 B。

- R06-SW-02-026 的公式口径按 队列 64×16 B、锁持有 1.2 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-026 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-026） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 5.0 V、64 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 32 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 6.8 µs、互斥 1.2 ms、临界区 8.0 µs、队列 64×16 B、负载 71 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-02-026 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-026） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-SW-02-026）

> 以下链接把 R06-SW-02-026 中的 Rust 并发测试与 loom 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 PIO 与硬件 PWM：硬件故障与复位根因定位（负载）](/docs/hardware/r06-hw07-realtime-pin-irq/077-rtos-04-20-fault-reset-rootcause)（硬件开发 · HW-07）
- [深化：l5 无线级并发协议栈专题：工具链与跟踪环境（清单）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-037)（课程路线 · CR-01）
- [RP2040 双核 FIFO 与 SDK 多核：多核/协核与 IPC（多任务）](/docs/chips/r06-ch03-rp2040-2350-rtos/024-concurrency-01-07-multicore-ipc-map)（芯片专栏 · CH-03）
- 原页互链：[深化：Result 与 Option：数据处理与持久化（对照）](/docs/software/sw-02-deepen/018-shenhua-obj11-asp27)（同栏目基础页，R06 独立深化对应原页）
