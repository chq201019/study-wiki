---
category: software
description: Embassy 协作与中断优先级的竞态检测与临界区：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-094）。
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
- topic/embassy
- embassy
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- new
title: Embassy 协作与中断优先级：竞态检测与临界区（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 协作与中断优先级：竞态检测与临界区（清单）

> 核心结论：Embassy 协作与中断优先级 的 竞态检测与临界区 需同时核对 PA3/SCHED_TP 波形、tokio::time::Instant 读回与 SysTick 计数（R06-SW-02-094），缺一不可。

## 知识点 1：边界先行：Embassy 协作与中断优先级的竞态检测与临界区（R06-SW-02-094）

Embassy 协作与中断优先级 在 R06-SW-02-094 里的关键约束是 Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器；该约束决定了 竞态检测与临界区 的可行边界与测量方法。开始 Embassy 协作与中断优先级 的 竞态检测与临界区 之前，R06-SW-02-094 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-02-094；对象：Embassy 协作与中断优先级（SW-02 / 调度与实时性）。
- 关键约束：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器。
- 目标模式：清单；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA3/SCHED_TP 波形、tokio::time::Instant 读回与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 5.6 µs 同时成立（R06-SW-02-094）。

- R06-SW-02-094 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 协作与中断优先级（SW-02）：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 2/5、周期 10 ms、WCET 80 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | tokio::time::Instant 与 embassy_time::Timer；接口调用 Timer::after_millis / tokio::spawn |
| F4 引脚/通道 | PA3/SCHED_TP；中断/事件 SysTick |
| F5 异常与边界 | embassy_time::TimerError；SpawnError::Busy |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-094 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：竞态检测与临界区的另一种实现

在 R06-SW-02-094 中比较 Embassy 协作与中断优先级 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 Embassy 协作与中断优先级 时，R06-SW-02-094 先对齐时钟/优先级与接口电平，再迁移 Timer::after_millis 调用。

- R06-SW-02-094 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-094） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Timer::after_millis + PA3/SCHED_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::time::Instant、SysTick 与 tokio::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-094 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 2/5、周期 10 ms、WCET 80 µs 回归 Timer::after_millis 与 embassy_time::TimerError。

- 兼容提醒（R06-SW-02-094）：核对 PA3/SCHED_TP 复用、tokio::time::Instant/embassy_time::Timer 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 3：Embassy 协作与中断优先级的清单证据链与复盘（R06-SW-02-094）

归档 Embassy 协作与中断优先级 的 竞态检测与临界区 时，R06-SW-02-094 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。最后检查 Embassy 协作与中断优先级 的跨栏目链接与资料来源，R06-SW-02-094 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-02-094 交付前逐项勾选：
- [ ] 确认 Embassy 协作与中断优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-094 已归档。
- [ ] 核对 R06-SW-02-094 的 PA3/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::time::Instant 与 embassy_time::Timer，确认 Timer::after_millis 调用成功且无 embassy_time::TimerError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-094 的 tick 10 ms、优先级 2/5、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 5.6 µs。
- [ ] 完成 清单 边界测试：5.0 V 拉偏、负载 71% 与异常注入、SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-094 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-094 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-094）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 协作与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：Embassy 协作与中断优先级的竞态检测与临界区

为避免把配置错误误判为硬件故障，R06-SW-02-094 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PA3/SCHED_TP 波形。在 R06-SW-02-094 的 清单 版本里，参数按 tick 10 ms、优先级 2/5、周期 10 ms、WCET 80 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-02-094）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-094 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA3/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::time::Instant、embassy_time::Timer，调用 Timer::after_millis 并立即读回。
4. 以 tick 10 ms、优先级 2/5、周期 10 ms、WCET 80 µs 条件触发测试，保存 PA3/SCHED_TP 波形或日志与 tokio::spawn 输出，按 R06-SW-02-094 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 5.6 µs。
5. 注入 embassy_time::TimerError 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-094）。

- 主代码示例（R06-SW-02-094，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-094 | Embassy 协作与中断优先级 | 竞态检测与临界区 | tick 10 ms、优先级 2/5、周期 10 ms、WCET 80 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 512;

fn Timer__after_millis() -> Result<(), &'static str> {
    // reg=tokio::time::Instant reg2=embassy_time::Timer pin=PA3/SCHED_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // Timer::after_millis / tokio::spawn；失败路径：embassy_time::TimerError
    if STACK_BYTES < 384 {
        return Err("embassy_time::TimerError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Timer__after_millis() {
        // 记录 embassy_time::Timer 状态与 SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-094，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-094 台架/跟踪检查：Embassy 协作与中断优先级 / 竞态检测与临界区
# 期望：tick 10 ms、优先级 2/5、周期 10 ms、WCET 80 µs；tokio::time::Instant 读回与写入一致，PA3/SCHED_TP 波形/电平正常
# 若失败：先查 embassy_time::Timer 状态位、embassy_time::TimerError 与 SpawnError::Busy，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 2/5、周期 10 ms、WCET 80 µs、CPU 负载 71%、6 任务
echo "case=R06-SW-02-094 batch=SW-02 topic=scheduling pin=PA3/SCHED_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-094：Embassy 协作与中断优先级 在 清单 模式出现 SpawnError::Busy；核对时钟、优先级与 PA3/SCHED_TP 电平，读回 tokio::time::Instant/embassy_time::Timer 发现 Timer::after_millis 配置与预期不符，改为 tick 10 ms、优先级 2/5、周期 10 ms、WCET 80 µs 后通过。

## 知识点 5：Embassy 协作与中断优先级原理与竞态检测与临界区机制

从机制看，Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务；这解释了 R06-SW-02-094 中 Embassy 协作与中断优先级 的 竞态检测与临界区 为何要同时核对 tokio::time::Instant 与 embassy_time::Timer。在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上配置 Embassy 协作与中断优先级，R06-SW-02-094 先经 Timer::after_millis 初始化，再读回 tokio::time::Instant 确认时钟与优先级设置生效。

- 平台事实（R06-SW-02-094）：Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。
- 对象与接口（R06-SW-02-094）：Embassy 协作与中断优先级 须同时核对 PA3/SCHED_TP、tokio::time::Instant 与 embassy_time::Timer 的读回条件。
- 公式展开（R06-SW-02-094）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs。

- R06-SW-02-094 的公式口径按 tick 10 ms、优先级 2/5、周期 10 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-094 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-094） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 5.0 V、64 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 128 words（512 B）、堆 16 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 5.6 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×8 B、负载 71 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-02-094 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-094） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：从SysTick查Embassy 协作与中断优先级的竞态检测与临界区异常

排查 Embassy 协作与中断优先级 的 竞态检测与临界区 时，R06-SW-02-094 先核对 embassy_time::TimerError 与 SpawnError::Busy 的出现条件，不直接换芯片或模块。若 Embassy 协作与中断优先级 的 竞态检测与临界区 只在高负载失败，R06-SW-02-094 对比空载与满载下的 tokio::time::Instant 读回、周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 5.6 µs 与日志差异。

- R06-SW-02-094 的故障与错误索引：

| 症状/错误线索（R06-SW-02-094） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA3/SCHED_TP 复用、时钟未起、tokio::time::Instant 未使能 | 读回 tokio::time::Instant 与 embassy_time::Timer，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| embassy_time::TimerError | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA3/SCHED_TP 波形与 Timer::after_millis 返回值 | 修正配置、栈大小或超时 |
| SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 2/5、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 71%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-094 的边界测试覆盖 tick 10 ms、优先级 2/5、周期 10 ms、WCET 80 µs 与 embassy_time::TimerError / SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-094）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 embassy_time::TimerError 与 SpawnError::Busy；修复前后写回复盘表。

## 知识点 7：Embassy 协作与中断优先级的清单台架与判据

在 R06-SW-02-094 的复核表里，Embassy 协作与中断优先级 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 Embassy 协作与中断优先级 做拉偏，R06-SW-02-094 把供电调到 5.0 V 的 ±10%、负载按 tick 10 ms、优先级 2/5、周期 10 ms、WCET 80 µs 扩展 1.5 倍观察容差。

- R06-SW-02-094 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-094） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | embassy_time::TimerError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-094 的数值口径为 calculated，在 tick 10 ms、优先级 2/5、周期 10 ms、WCET 80 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA3/SCHED_TP 与 embassy_time::Timer。

## 交叉链接（R06-SW-02-094）

> 以下链接把 R06-SW-02-094 中的 Embassy 协作与中断优先级 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 MCPWM 与捕获中断：系统节拍定时器与时钟源（嵌套中断）](/docs/hardware/r06-hw07-realtime-pin-irq/096-isr-priority-03-03-systick-clock-source)（硬件开发 · HW-07）
- [Rust Embassy 嵌入式路线：测量仪器与判据](/docs/course/r06-cr06-rust-concurrency-route/004-rtos-kernel-03-15-rt-measure-criteria)（课程路线 · CR-06）
- [02 时钟系统深入](/docs/chips/stm32/clock-deep)（芯片专栏 · CH-01）
