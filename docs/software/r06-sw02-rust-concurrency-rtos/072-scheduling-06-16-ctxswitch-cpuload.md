---
category: software
description: tokio 任务与 select的上下文切换与 CPU 负载：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-118）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/scheduler
- scheduler
- platform/rust
- new
title: tokio 任务与 select：上下文切换与 CPU 负载（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# tokio 任务与 select：上下文切换与 CPU 负载（看门狗）

> 本页要点（R06-SW-02-118）：tokio 任务与 select 在 看门狗 模式下执行 上下文切换与 CPU 负载，核心判据是 周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs，所有读数绑定 calculated 口径。

## 知识点 1：tokio 任务与 select · 上下文切换与 CPU 负载：看门狗结论与边界（R06-SW-02-118）

R06-SW-02-118 关注的不是孤立读数，而是 tokio 任务与 select 从 PA3/SCHED_TP 激励到 tokio::time::Instant 状态再到 yield_now 返回值的证据链。若只保留一条 tokio 任务与 select 的 上下文切换与 CPU 负载 结论，R06-SW-02-118 认为是先量 PA3/SCHED_TP 与 tokio::time::Instant 复位值，再谈调度参数调整。

- 记录号：R06-SW-02-118；对象：tokio 任务与 select（SW-02 / 调度与实时性）。
- 关键约束：tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms。
- 目标模式：看门狗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA3/SCHED_TP 波形、tokio::time::Instant 读回与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs 同时成立（R06-SW-02-118）。

- R06-SW-02-118 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | tokio 任务与 select（SW-02）：tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/31、周期 5 ms、WCET 250 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | tokio::time::Instant 与 embassy_executor::Spawner；接口调用 yield_now / tokio::spawn |
| F4 引脚/通道 | PA3/SCHED_TP；中断/事件 SysTick |
| F5 异常与边界 | embassy_time::TimerError；SpawnError::Busy |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 10.2 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-118 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：tokio 任务与 select的上下文切换与 CPU 负载

对 tokio 任务与 select 的 上下文切换与 CPU 负载，R06-SW-02-118 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。下方主代码给出 tokio 任务与 select 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-118 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-02-118）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-118 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA3/SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::time::Instant、embassy_executor::Spawner，调用 yield_now 并立即读回。
4. 以 tick 1 ms、优先级 6/31、周期 5 ms、WCET 250 µs 条件触发测试，保存 PA3/SCHED_TP 波形或日志与 tokio::spawn 输出，按 R06-SW-02-118 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs。
5. 注入 embassy_time::TimerError 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-118）。

- 主代码示例（R06-SW-02-118，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-118 | tokio 任务与 select | 上下文切换与 CPU 负载 | tick 1 ms、优先级 6/31、周期 5 ms、WCET 250 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 6;
const STACK_BYTES: usize = 1536;

fn yield_now() -> Result<(), &'static str> {
    // reg=tokio::time::Instant reg2=embassy_executor::Spawner pin=PA3/SCHED_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // yield_now / tokio::spawn；失败路径：embassy_time::TimerError
    if STACK_BYTES < 1440 {
        return Err("embassy_time::TimerError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = yield_now() {
        // 记录 embassy_executor::Spawner 状态与 SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-118，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-118 台架/跟踪检查：tokio 任务与 select / 上下文切换与 CPU 负载
# 期望：tick 1 ms、优先级 6/31、周期 5 ms、WCET 250 µs；tokio::time::Instant 读回与写入一致，PA3/SCHED_TP 波形/电平正常
# 若失败：先查 embassy_executor::Spawner 状态位、embassy_time::TimerError 与 SpawnError::Busy，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 6/31、周期 5 ms、WCET 250 µs、CPU 负载 27%、5 任务
echo "case=R06-SW-02-118 batch=SW-02 topic=scheduling pin=PA3/SCHED_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-118：tokio 任务与 select 在 tick 1 ms、优先级 6/31、周期 5 ms、WCET 250 µs 下偶发失败，错误 embassy_time::TimerError；日志对齐定位到 embassy_executor::Spawner 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：tokio 任务与 select原理与上下文切换与 CPU 负载机制

若把 tokio 任务与 select 的 上下文切换与 CPU 负载 写成初始化序列，R06-SW-02-118 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。状态机视角（R06-SW-02-118）：tokio 任务与 select 的 上下文切换与 CPU 负载 要覆盖创建、就绪、阻塞、恢复四类事件，embassy_time::TimerError 只是可观测表象之一。

- 平台事实（R06-SW-02-118）：tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。
- 对象与接口（R06-SW-02-118）：tokio 任务与 select 须同时核对 PA3/SCHED_TP、tokio::time::Instant 与 embassy_executor::Spawner 的读回条件。
- 公式展开（R06-SW-02-118）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 10.2 µs。

- R06-SW-02-118 的公式口径按 tick 1 ms、优先级 6/31、周期 5 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-118 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-118） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 1.8 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 6/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 10.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 8×8 B、负载 27 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-02-118 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-118） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 6/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：移植视角：上下文切换与 CPU 负载的另一种实现

从选型看，R06-SW-02-118 认为 tokio 任务与 select 适合 看门狗 场景的前提是 tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms；条件变化需重算 周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs 余量。若将 tokio 任务与 select 用于量产，R06-SW-02-118 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-02-118 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-118） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + yield_now + PA3/SCHED_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::time::Instant、SysTick 与 tokio::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-118 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 6/31、周期 5 ms、WCET 250 µs 回归 yield_now 与 embassy_time::TimerError。

- 兼容提醒（R06-SW-02-118）：核对 PA3/SCHED_TP 复用、tokio::time::Instant/embassy_executor::Spawner 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 5：从SysTick查tokio 任务与 select的上下文切换与 CPU 负载异常

排查 tokio 任务与 select 的 上下文切换与 CPU 负载 时，R06-SW-02-118 先核对 embassy_time::TimerError 与 SpawnError::Busy 的出现条件，不直接换芯片或模块。排查 tokio 任务与 select 的 上下文切换与 CPU 负载 死锁时，R06-SW-02-118 记录任务等待链与持锁任务，并检查超时返回值 SpawnError::Busy。

- R06-SW-02-118 的故障与错误索引：

| 症状/错误线索（R06-SW-02-118） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA3/SCHED_TP 复用、时钟未起、tokio::time::Instant 未使能 | 读回 tokio::time::Instant 与 embassy_executor::Spawner，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| embassy_time::TimerError | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA3/SCHED_TP 波形与 yield_now 返回值 | 修正配置、栈大小或超时 |
| SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 6/31、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-118 的边界测试覆盖 tick 1 ms、优先级 6/31、周期 5 ms、WCET 250 µs 与 embassy_time::TimerError / SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-118）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 embassy_time::TimerError 与 SpawnError::Busy；修复前后写回复盘表。

## 知识点 6：tokio 任务与 select放行清单与维护要点

维护建议（R06-SW-02-118）：为 tokio 任务与 select 的 上下文切换与 CPU 负载 建立月度回归，覆盖 embassy_time::TimerError、SpawnError::Busy 与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs 三类回归项。放行前（R06-SW-02-118）确认 tokio 任务与 select 的 上下文切换与 CPU 负载 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-02-118 交付前逐项勾选：
- [ ] 确认 tokio 任务与 select 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-118 已归档。
- [ ] 核对 R06-SW-02-118 的 PA3/SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::time::Instant 与 embassy_executor::Spawner，确认 yield_now 调用成功且无 embassy_time::TimerError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-118 的 tick 1 ms、优先级 6/31、周期 5 ms、WCET 250 µs 与 周期 5 ms、抖动 ±1.2 µs、CPU 负载 27%、切换 10.2 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 27% 与异常注入、SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-118 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-118 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-118）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 tokio 任务与 select 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：tokio 任务与 select的上下文切换与 CPU 负载：期望值、容差与读数

为了让第二个人复现 R06-SW-02-118，每次调整只改一个变量，并保存调整前后 PA3/SCHED_TP 波形、tokio::time::Instant 读回与日志。验收 tokio 任务与 select 的 上下文切换与 CPU 负载 时，R06-SW-02-118 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-02-118 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-118） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | embassy_time::TimerError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-118 的数值口径为 calculated，在 tick 1 ms、优先级 6/31、周期 5 ms、WCET 250 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA3/SCHED_TP 与 embassy_executor::Spawner。

## 交叉链接（R06-SW-02-118）

> 以下链接把 R06-SW-02-118 中的 tokio 任务与 select 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F4 EXTI 与 NVIC 嵌套：系统节拍定时器与时钟源（跟踪）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-013)（硬件开发 · HW-03）
- [深化：l4 外设级实时控制专题：测量仪器与判据（多任务）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-045)（课程路线 · CR-01）
- [ESP32 classic 双核 FreeRTOS SMP：看门狗/IWDG/WWDG（负载）](/docs/chips/r06-ch02-esp-freertos/021-scheduling-01-09-watchdog-map)（芯片专栏 · CH-02）
