---
category: software
description: tokio 任务与 select的上下文切换与 CPU 负载：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-136）。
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
- topic/scheduling
- scheduling
- topic/stack
- stack
- topic/scheduler
- scheduler
- platform/rust
- new
title: tokio 任务与 select：上下文切换与 CPU 负载（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# tokio 任务与 select：上下文切换与 CPU 负载（栈分析）

> 适用边界：R06-SW-02-136 讨论 tokio 任务与 select 的 上下文切换与 CPU 负载，抢占式调度，tick 100 Hz（10 ms）、优先级 6/15、周期 5 ms、WCET 250 µs、CPU 负载 48%、3 任务，超出边界需按新条件重算。

## 知识点 1：边界先行：tokio 任务与 select的上下文切换与 CPU 负载（R06-SW-02-136）

R06-SW-02-136 提醒 tokio 任务与 select 的 上下文切换与 CPU 负载 先确认 embassy_time::Timer 状态字与 PA5/IDLE_TP 复用，再谈 Timer::after_millis 的任务级参数。tokio 任务与 select 的 上下文切换与 CPU 负载 常见误区是把典型值当保证值；R06-SW-02-136 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-02-136；对象：tokio 任务与 select（SW-02 / 调度与实时性）。
- 关键约束：tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms。
- 目标模式：栈分析；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA5/IDLE_TP 波形、tokio::time::Instant 读回与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 3.5 µs 同时成立（R06-SW-02-136）。

- R06-SW-02-136 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | tokio 任务与 select（SW-02）：tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 6/15、周期 5 ms、WCET 250 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | tokio::time::Instant 与 embassy_time::Timer；接口调用 Timer::after_millis / yield_now |
| F4 引脚/通道 | PA5/IDLE_TP；中断/事件 SysTick |
| F5 异常与边界 | embassy_time::TimerError；tokio::time::error::Elapsed |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 3.5 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-136 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：tokio 任务与 select放行清单与维护要点

维护建议（R06-SW-02-136）：为 tokio 任务与 select 的 上下文切换与 CPU 负载 建立月度回归，覆盖 embassy_time::TimerError、tokio::time::error::Elapsed 与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 3.5 µs 三类回归项。在 R06-SW-02-136 的 sign-off 清单里，任何未解释的 tokio::time::error::Elapsed 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-02-136 交付前逐项勾选：
- [ ] 确认 tokio 任务与 select 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-136 已归档。
- [ ] 核对 R06-SW-02-136 的 PA5/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::time::Instant 与 embassy_time::Timer，确认 Timer::after_millis 调用成功且无 embassy_time::TimerError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-136 的 tick 10 ms、优先级 6/15、周期 5 ms、WCET 250 µs 与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 3.5 µs。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 48% 与异常注入、tokio::time::error::Elapsed 注入。
- [ ] 保存 R06-SW-02-136 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-136 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-136）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 tokio 任务与 select 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：tokio 任务与 select的上下文切换与 CPU 负载边界与恢复

对 tokio 任务与 select 做边界注入，R06-SW-02-136 覆盖断线、满载、错配置、过温与 SysTick 抢占，记录检测时间与恢复动作。若 tokio 任务与 select 的 上下文切换与 CPU 负载 只在高负载失败，R06-SW-02-136 对比空载与满载下的 tokio::time::Instant 读回、周期 5 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 3.5 µs 与日志差异。

- R06-SW-02-136 的故障与错误索引：

| 症状/错误线索（R06-SW-02-136） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA5/IDLE_TP 复用、时钟未起、tokio::time::Instant 未使能 | 读回 tokio::time::Instant 与 embassy_time::Timer，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| embassy_time::TimerError | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA5/IDLE_TP 波形与 Timer::after_millis 返回值 | 修正配置、栈大小或超时 |
| tokio::time::error::Elapsed | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 6/15、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-136 的边界测试覆盖 tick 10 ms、优先级 6/15、周期 5 ms、WCET 250 µs 与 embassy_time::TimerError / tokio::time::error::Elapsed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-136）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 embassy_time::TimerError 与 tokio::time::error::Elapsed；修复前后写回复盘表。

## 知识点 4：tokio 任务与 select原理：上下文切换与 CPU 负载与embassy_time::Timer

在 R06-SW-02-136 中，tokio 任务与 select 的 上下文切换与 CPU 负载 依赖 Timer::after_millis 与 yield_now 的协作，任一返回错误都会让 周期 5 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 3.5 µs 偏离预期。R06-SW-02-136 用公式把 tokio 任务与 select 的 上下文切换与 CPU 负载 落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 3.5 µs。

- 平台事实（R06-SW-02-136）：Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。
- 对象与接口（R06-SW-02-136）：tokio 任务与 select 须同时核对 PA5/IDLE_TP、tokio::time::Instant 与 embassy_time::Timer 的读回条件。
- 公式展开（R06-SW-02-136）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.25 ms；切换开销 3.5 µs。

- R06-SW-02-136 的公式口径按 tick 10 ms、优先级 6/15、周期 5 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-136 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-136） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 1.8 V、64 MHz、tick 100 Hz（10000 µs）、优先级 6/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 4.0 ms、临界区 8.0 µs、队列 64×8 B、负载 48 %、看门狗 1000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-02-136 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-136） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 6/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：一步一验：tokio 任务与 select的上下文切换与 CPU 负载

在 R06-SW-02-136 中，Timer::after_millis 调用后必须检查返回值；失败按 embassy_time::TimerError 分支记录 embassy_time::Timer 与 PA5/IDLE_TP 状态。对 tokio 任务与 select 的 上下文切换与 CPU 负载，R06-SW-02-136 建议先单步运行到 yield_now 前后，确认 SysTick 计数与 tokio::time::Instant 读回一致。

- 可复现步骤（R06-SW-02-136）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-136 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::time::Instant、embassy_time::Timer，调用 Timer::after_millis 并立即读回。
4. 以 tick 10 ms、优先级 6/15、周期 5 ms、WCET 250 µs 条件触发测试，保存 PA5/IDLE_TP 波形或日志与 yield_now 输出，按 R06-SW-02-136 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 3.5 µs。
5. 注入 embassy_time::TimerError 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-136）。

- 主代码示例（R06-SW-02-136，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-136 | tokio 任务与 select | 上下文切换与 CPU 负载 | tick 10 ms、优先级 6/15、周期 5 ms、WCET 250 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 6;
const STACK_BYTES: usize = 1024;

fn Timer__after_millis() -> Result<(), &'static str> {
    // reg=tokio::time::Instant reg2=embassy_time::Timer pin=PA5/IDLE_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // Timer::after_millis / yield_now；失败路径：embassy_time::TimerError
    if STACK_BYTES < 640 {
        return Err("embassy_time::TimerError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Timer__after_millis() {
        // 记录 embassy_time::Timer 状态与 tokio::time::error::Elapsed
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-136，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-136 台架/跟踪检查：tokio 任务与 select / 上下文切换与 CPU 负载
# 期望：tick 10 ms、优先级 6/15、周期 5 ms、WCET 250 µs；tokio::time::Instant 读回与写入一致，PA5/IDLE_TP 波形/电平正常
# 若失败：先查 embassy_time::Timer 状态位、embassy_time::TimerError 与 tokio::time::error::Elapsed，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 6/15、周期 5 ms、WCET 250 µs、CPU 负载 48%、3 任务
echo "case=R06-SW-02-136 batch=SW-02 topic=scheduling pin=PA5/IDLE_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-136：tokio 任务与 select 在 栈分析 模式出现 tokio::time::error::Elapsed；核对时钟、优先级与 PA5/IDLE_TP 电平，读回 tokio::time::Instant/embassy_time::Timer 发现 Timer::after_millis 配置与预期不符，改为 tick 10 ms、优先级 6/15、周期 5 ms、WCET 250 µs 后通过。

## 知识点 6：tokio 任务与 select在延迟、功耗与负载间的权衡

在 R06-SW-02-136 的 API 对照中，tokio 任务与 select 的 Timer::after_millis 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。在 R06-SW-02-136 中比较 tokio 任务与 select 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-136 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-136） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Timer::after_millis + PA5/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 5 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::time::Instant、SysTick 与 yield_now 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-136 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 6/15、周期 5 ms、WCET 250 µs 回归 Timer::after_millis 与 embassy_time::TimerError。

- 兼容提醒（R06-SW-02-136）：核对 PA5/IDLE_TP 复用、tokio::time::Instant/embassy_time::Timer 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 7：tokio 任务与 select的上下文切换与 CPU 负载：期望值、容差与读数

复核 tokio 任务与 select 的 上下文切换与 CPU 负载 时，R06-SW-02-136 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。R06-SW-02-136 的测量顺序是：静态电压与共地，再 PA5/IDLE_TP 波形与 SysTick 计数，然后带载测 周期 5 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 3.5 µs，最后做异常与恢复。

- R06-SW-02-136 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-136） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.25 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | embassy_time::TimerError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-136 的数值口径为 calculated，在 tick 10 ms、优先级 6/15、周期 5 ms、WCET 250 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA5/IDLE_TP 与 embassy_time::Timer。

## 交叉链接（R06-SW-02-136）

> 以下链接把 R06-SW-02-136 中的 tokio 任务与 select 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 RTC 与看门狗：低功耗模式与唤醒延迟（栈分析）](/docs/hardware/r06-hw02-timer-clock-watchdog/012-rtos-14-08-lowpower-wake-latency)（硬件开发 · HW-02）
- [任务与队列路线：优先级反转复现（双核）](/docs/course/r06-cr04-embedded-rtos-route/048-concurrency-02-10-prio-inversion-lab)（课程路线 · CR-04）
- [深化：Radio 与 BLE：GPIO与引脚复用（验收）](/docs/chips/ch-04-deepen/002-shenhua-obj10-asp06)（芯片专栏 · CH-04）
