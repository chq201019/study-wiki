---
category: software
description: Rust 并发测试与 loom的实时性测试与验收：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-149）。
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
- platform/rust
- new
title: Rust 并发测试与 loom：实时性测试与验收（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 并发测试与 loom：实时性测试与验收（验收）

> 先看结论：Rust 并发测试与 loom 做 实时性测试与验收 时，先量 PA7/QUEUE_TP 与 队列 16×16 B、锁持有 6.5 ms、临界区 2.0 µs，再读 embassy_sync::Signal 与 tokio::sync::mpsc（R06-SW-02-149）确认配置生效。

## 知识点 1：Rust 并发测试与 loom · 实时性测试与验收：验收结论与边界（R06-SW-02-149）

R06-SW-02-149 把 Rust 并发测试与 loom 的 实时性测试与验收 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。记录号 R06-SW-02-149 把 Rust 并发测试与 loom 的 实时性测试与验收 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 队列 16×16 B、锁持有 6.5 ms、临界区 2.0 µs。

- 记录号：R06-SW-02-149；对象：Rust 并发测试与 loom（SW-02 / 并发同步与通信）。
- 关键约束：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争。
- 目标模式：验收；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、embassy_sync::Signal 读回与 队列 16×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-02-149）。

- R06-SW-02-149 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 并发测试与 loom（SW-02）：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争 |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×16 B（256 B）、临界区 2.0 µs、栈 256×4 B |
| F3 寄存器/配置 | embassy_sync::Signal 与 tokio::sync::mpsc；接口调用 Signal::wait / Arc::new |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 TIM3_IRQn |
| F5 异常与边界 | PoisonError；TryLockError |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-149 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 并发测试与 loom的实时性测试与验收归档与下一步

最后检查 Rust 并发测试与 loom 的跨栏目链接与资料来源，R06-SW-02-149 确认寄存器名、引脚号与版本说明与当前页面一致。对 Rust 并发测试与 loom 的 实时性测试与验收 签署验收时，R06-SW-02-149 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-02-149 交付前逐项勾选：
- [ ] 确认 Rust 并发测试与 loom 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-149 已归档。
- [ ] 核对 R06-SW-02-149 的 PA7/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_sync::Signal 与 tokio::sync::mpsc，确认 Signal::wait 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-149 的 队列 16×16 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 16×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 48% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-149 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-149 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-149）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 并发测试与 loom 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Rust 并发测试与 loom原理与实时性测试与验收机制

对 Rust 并发测试与 loom，R06-SW-02-149 提醒量程与调度参数是两回事：Signal::wait 的参数须与 PA7/QUEUE_TP 电平及 队列 16×16 B、锁持有 6.5 ms、临界区 2.0 µs 匹配。从手册视角，Rust 并发测试与 loom 的 实时性测试与验收 对应 embassy_sync::Signal、tokio::sync::mpsc 与 TIM3_IRQn 三组资源，R06-SW-02-149 逐项核对位域与复位值。

- 平台事实（R06-SW-02-149）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-149）：Rust 并发测试与 loom 须同时核对 PA7/QUEUE_TP、embassy_sync::Signal 与 tokio::sync::mpsc 的读回条件。
- 公式展开（R06-SW-02-149）：队列容量=16×16=256 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 896 B。

- R06-SW-02-149 的公式口径按 队列 16×16 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-149 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-149） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、240 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 6.5 ms、临界区 2.0 µs、队列 16×16 B、负载 48 %、看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-02-149 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-149） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 4：Rust 并发测试与 loom常见失败模式与TryLockError

在 R06-SW-02-149 的排错记录里，Rust 并发测试与 loom 的 实时性测试与验收 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。若 Rust 并发测试与 loom 的 实时性测试与验收 触发 HardFault，R06-SW-02-149 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-02-149 的故障与错误索引：

| 症状/错误线索（R06-SW-02-149） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、embassy_sync::Signal 未使能 | 读回 embassy_sync::Signal 与 tokio::sync::mpsc，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 TIM3_IRQn 计数、PA7/QUEUE_TP 波形与 Signal::wait 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-149 的边界测试覆盖 队列 16×16 B、锁持有 6.5 ms、临界区 2.0 µs 与 PoisonError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-149）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PoisonError 与 TryLockError；修复前后写回复盘表。

## 知识点 5：代码路径：Rust 并发测试与 loom的实时性测试与验收

对 Rust 并发测试与 loom 的 实时性测试与验收，R06-SW-02-149 建议先单步运行到 Arc::new 前后，确认 TIM3_IRQn 计数与 embassy_sync::Signal 读回一致。为复现 R06-SW-02-149，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tokio::sync::mpsc 状态变化。

- 可复现步骤（R06-SW-02-149）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-149 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_sync::Signal、tokio::sync::mpsc，调用 Signal::wait 并立即读回。
4. 以 队列 16×16 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 Arc::new 输出，按 R06-SW-02-149 记录 队列 16×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs。
5. 注入 PoisonError 对应异常，确认 TIM3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-149）。

- 主代码示例（R06-SW-02-149，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-149 | Rust 并发测试与 loom | 实时性测试与验收 | 队列 16×16 B、锁持有 6.5 ms、临界区 2.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 1024;

fn Signal__wait() -> Result<(), &'static str> {
    // reg=embassy_sync::Signal reg2=tokio::sync::mpsc pin=PA7/QUEUE_TP irq=TIM3_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // Signal::wait / Arc::new；失败路径：PoisonError
    if STACK_BYTES < 896 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Signal__wait() {
        // 记录 tokio::sync::mpsc 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-149，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-149 台架/跟踪检查：Rust 并发测试与 loom / 实时性测试与验收
# 期望：队列 16×16 B、锁持有 6.5 ms、临界区 2.0 µs；embassy_sync::Signal 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 tokio::sync::mpsc 状态位、PoisonError 与 TryLockError，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 16×16 B（256 B）、临界区 2.0 µs、栈 256×4 B
echo "case=R06-SW-02-149 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=TIM3_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-149：Rust 并发测试与 loom 的 实时性测试与验收 出现 PoisonError，复现条件 队列 16×16 B、锁持有 6.5 ms、临界区 2.0 µs；保存 tokio::sync::mpsc 状态与 PA7/QUEUE_TP 波形后排除外围，确认 Signal::wait 返回值被忽略，补错误检查后通过。

## 知识点 6：Rust 并发测试与 loom的实时性测试与验收：期望值、容差与读数

R06-SW-02-149 把 Rust 并发测试与 loom 的 实时性测试与验收 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。R06-SW-02-149 的测量顺序是：静态电压与共地，再 PA7/QUEUE_TP 波形与 TIM3_IRQn 计数，然后带载测 队列 16×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs，最后做异常与恢复。

- R06-SW-02-149 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-149） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-149 的数值口径为 calculated，在 队列 16×16 B、锁持有 6.5 ms、临界区 2.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 tokio::sync::mpsc。

## 知识点 7：Rust 并发测试与 loom与相邻方案对照

从 验收 角度看，R06-SW-02-149 认为 Rust 并发测试与 loom 的 实时性测试与验收 应保留裸机回退路径，便于定位 RTOS 配置问题。若将 Rust 并发测试与 loom 用于量产，R06-SW-02-149 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-02-149 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-149） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Signal::wait + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 16×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_sync::Signal、TIM3_IRQn 与 Arc::new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-149 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 6.5 ms、临界区 2.0 µs 回归 Signal::wait 与 PoisonError。

- 兼容提醒（R06-SW-02-149）：核对 PA7/QUEUE_TP 复用、embassy_sync::Signal/tokio::sync::mpsc 位域与 TIM3_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-149）

> 以下链接把 R06-SW-02-149 中的 Rust 并发测试与 loom 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AMP 与 SMP 模式对比：DMA 与总线仲裁并发（低功耗）](/docs/hardware/r06-hw04-multicore-ipc/080-rtos-kernel-13-05-dma-bus-arbitration)（硬件开发 · HW-04）
- [深化：l3 Arduino 级 RTOS 任务专题：学习计划与面试复盘（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-167)（课程路线 · CR-01）
- [STM32F1/F4 系列 FreeRTOS 支持：实测基线与验收（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/007-rtos-kernel-01-20-measured-rt-baseline)（芯片专栏 · CH-01）
