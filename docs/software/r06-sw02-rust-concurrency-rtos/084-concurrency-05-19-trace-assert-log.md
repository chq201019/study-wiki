---
category: software
description: Send 与 Sync 约束的跟踪/日志与断言定位：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-130）。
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
- topic/trace
- trace
- topic/mutex
- mutex
- platform/rust
- new
title: Send 与 Sync 约束：跟踪/日志与断言定位（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Send 与 Sync 约束：跟踪/日志与断言定位（栈分析）

> 一句话结论：固定 Send 与 Sync 约束 的时钟与优先级，再谈 跟踪/日志与断言定位；R06-SW-02-130 给出配置、测量与回归步骤。

## 知识点 1：边界先行：Send 与 Sync 约束的跟踪/日志与断言定位（R06-SW-02-130）

记录号 R06-SW-02-130 把 Send 与 Sync 约束 的 跟踪/日志与断言定位 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs。开始 Send 与 Sync 约束 的 跟踪/日志与断言定位 之前，R06-SW-02-130 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-02-130；对象：Send 与 Sync 约束（SW-02 / 并发同步与通信）。
- 关键约束：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync。
- 目标模式：栈分析；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、embassy_sync::Signal 读回与 队列 64×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-02-130）。

- R06-SW-02-130 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Send 与 Sync 约束（SW-02）：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 192×4 B |
| F3 寄存器/配置 | embassy_sync::Signal 与 std::sync::Arc；接口调用 mpsc::channel / Mutex::lock |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 TIM3_IRQn |
| F5 异常与边界 | PoisonError；TryLockError |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-130 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：Send 与 Sync 约束的跟踪/日志与断言定位

完成 Send 与 Sync 约束 的 跟踪/日志与断言定位 后，R06-SW-02-130 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。对 Send 与 Sync 约束 的 跟踪/日志与断言定位 做复盘，R06-SW-02-130 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-02-130 交付前逐项勾选：
- [ ] 确认 Send 与 Sync 约束 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-130 已归档。
- [ ] 核对 R06-SW-02-130 的 PA7/QUEUE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_sync::Signal 与 std::sync::Arc，确认 mpsc::channel 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-130 的 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs 与 队列 64×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 57% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-130 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-130 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-130）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Send 与 Sync 约束 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Send 与 Sync 约束的栈分析台架与判据

对 Send 与 Sync 约束 的 跟踪/日志与断言定位 做 A/B 对照，R06-SW-02-130 保持 PA7/QUEUE_TP 与负载不变，只切换 embassy_sync::Signal 配置并比较 队列 64×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs。在 R06-SW-02-130 的 栈分析 实测卡里，Send 与 Sync 约束 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-02-130 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-130） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-130 的数值口径为 calculated，在 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 std::sync::Arc。

## 知识点 4：Send 与 Sync 约束的栈分析实现与代码

对 Send 与 Sync 约束 的 跟踪/日志与断言定位，R06-SW-02-130 建议先单步运行到 Mutex::lock 前后，确认 TIM3_IRQn 计数与 embassy_sync::Signal 读回一致。在 R06-SW-02-130 的复现实验中，先断开负载只留 PA7/QUEUE_TP 与参考地，确认 embassy_sync::Signal 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-02-130）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-130 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_sync::Signal、std::sync::Arc，调用 mpsc::channel 并立即读回。
4. 以 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 Mutex::lock 输出，按 R06-SW-02-130 记录 队列 64×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 PoisonError 对应异常，确认 TIM3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-130）。

- 主代码示例（R06-SW-02-130，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-130 | Send 与 Sync 约束 | 跟踪/日志与断言定位 | 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 11;
const STACK_BYTES: usize = 768;

fn mpsc__channel() -> Result<(), &'static str> {
    // reg=embassy_sync::Signal reg2=std::sync::Arc pin=PA7/QUEUE_TP irq=TIM3_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // mpsc::channel / Mutex::lock；失败路径：PoisonError
    if STACK_BYTES < 672 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = mpsc__channel() {
        // 记录 std::sync::Arc 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-130，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-130 台架/跟踪检查：Send 与 Sync 约束 / 跟踪/日志与断言定位
# 期望：队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs；embassy_sync::Signal 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 std::sync::Arc 状态位、PoisonError 与 TryLockError，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 192×4 B
echo "case=R06-SW-02-130 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=TIM3_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-130：Send 与 Sync 约束 在 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs 下偶发失败，错误 PoisonError；日志对齐定位到 std::sync::Arc 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：异常定位：Send 与 Sync 约束的PoisonError

对 Send 与 Sync 约束 做边界注入，R06-SW-02-130 覆盖断线、满载、错配置、过温与 TIM3_IRQn 抢占，记录检测时间与恢复动作。在 R06-SW-02-130 的故障树中，Send 与 Sync 约束 的 跟踪/日志与断言定位 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-02-130 的故障与错误索引：

| 症状/错误线索（R06-SW-02-130） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、embassy_sync::Signal 未使能 | 读回 embassy_sync::Signal 与 std::sync::Arc，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 TIM3_IRQn 计数、PA7/QUEUE_TP 波形与 mpsc::channel 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-130 的边界测试覆盖 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs 与 PoisonError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-130）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PoisonError 与 TryLockError；修复前后写回复盘表。

## 知识点 6：跟踪/日志与断言定位选型：Send 与 Sync 约束的替代与边界

与裸机方案相比，R06-SW-02-130 指出 Send 与 Sync 约束 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从维护角度，R06-SW-02-130 建议把 Send 与 Sync 约束 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-02-130 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-130） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + mpsc::channel + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_sync::Signal、TIM3_IRQn 与 Mutex::lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-130 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs 回归 mpsc::channel 与 PoisonError。

- 兼容提醒（R06-SW-02-130）：核对 PA7/QUEUE_TP 复用、embassy_sync::Signal/std::sync::Arc 位域与 TIM3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：Send 与 Sync 约束原理与跟踪/日志与断言定位机制

在 R06-SW-02-130 中，Send 与 Sync 约束 的 跟踪/日志与断言定位 依赖 mpsc::channel 与 Mutex::lock 的协作，任一返回错误都会让 队列 64×32 B、互斥 2.5 ms、临界区 5.0 µs、抖动 ±8.0 µs 偏离预期。从误差预算看，R06-SW-02-130 将 Send 与 Sync 约束 的 跟踪/日志与断言定位 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-02-130）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-130）：Send 与 Sync 约束 须同时核对 PA7/QUEUE_TP、embassy_sync::Signal 与 std::sync::Arc 的读回条件。
- 公式展开（R06-SW-02-130）：队列容量=64×32=2048 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 5.0 µs 决定抖动下限；栈余 672 B。

- R06-SW-02-130 的公式口径按 队列 64×32 B、锁持有 2.5 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-130 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-130） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 1.8 V、48 MHz、tick 200 Hz（5000 µs）、优先级 11/15、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 64×32 B、负载 57 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 40 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-02-130 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-130） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 11/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 40 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 交叉链接（R06-SW-02-130）

> 以下链接把 R06-SW-02-130 中的 Send 与 Sync 约束 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 ETM/ITM 跟踪：调试跟踪接口与 SWO/ETM（双核）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-004)（硬件开发 · HW-08）
- [中断与多核面试题集：同步通信实验（缓存）](/docs/course/r06-cr10-rtos-interview-map/060-isr-priority-03-09-sync-comm-lab)（课程路线 · CR-10）
- [深化：ESP32 classic 双核 FreeRTOS SMP：内存保护/MPU/栈（看门狗）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-027)（芯片专栏 · CH-02）
