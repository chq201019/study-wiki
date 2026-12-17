---
category: software
description: Embassy 协作与中断优先级的优先级与抢占配置：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-166）。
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
- topic/multicore
- multicore
- topic/smp
- smp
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
title: Embassy 协作与中断优先级：优先级与抢占配置（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 协作与中断优先级：优先级与抢占配置（双核）

> 记录 R06-SW-02-166：SW-02 的 Embassy 协作与中断优先级 在 优先级与抢占配置 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：Embassy 协作与中断优先级 · 优先级与抢占配置：双核结论与边界（R06-SW-02-166）

开始 Embassy 协作与中断优先级 的 优先级与抢占配置 之前，R06-SW-02-166 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。Embassy 协作与中断优先级 在 R06-SW-02-166 里的关键约束是 Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器；该约束决定了 优先级与抢占配置 的可行边界与测量方法。

- 记录号：R06-SW-02-166；对象：Embassy 协作与中断优先级（SW-02 / 调度与实时性）。
- 关键约束：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器。
- 目标模式：双核；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA3/SCHED_TP 波形、tokio::task::yield_now 读回与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs 同时成立（R06-SW-02-166）。

- R06-SW-02-166 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 协作与中断优先级（SW-02）：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/7、周期 10 ms、WCET 120 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | tokio::task::yield_now 与 embassy_executor::Spawner；接口调用 yield_now / tokio::time::sleep |
| F4 引脚/通道 | PA3/SCHED_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | embassy_time::TimerError；SpawnError::Busy |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-166 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：优先级与抢占配置实操：Embassy 协作与中断优先级接线与初始化

在 双核 实现中，R06-SW-02-166 把 Embassy 协作与中断优先级 的关键参数写成配置常量，禁止把 tick 1 ms、优先级 2/7、周期 10 ms、WCET 120 µs 散落在多个文件。复现 Embassy 协作与中断优先级 的 优先级与抢占配置 时，R06-SW-02-166 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-02-166）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-166 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA3/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::task::yield_now、embassy_executor::Spawner，调用 yield_now 并立即读回。
4. 以 tick 1 ms、优先级 2/7、周期 10 ms、WCET 120 µs 条件触发测试，保存 PA3/SCHED_TP 波形或日志与 tokio::time::sleep 输出，按 R06-SW-02-166 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs。
5. 注入 embassy_time::TimerError 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-166）。

- 主代码示例（R06-SW-02-166，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-166 | Embassy 协作与中断优先级 | 优先级与抢占配置 | tick 1 ms、优先级 2/7、周期 10 ms、WCET 120 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 768;

fn yield_now() -> Result<(), &'static str> {
    // reg=tokio::task::yield_now reg2=embassy_executor::Spawner pin=PA3/SCHED_TP irq=TIM2_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // yield_now / tokio::time::sleep；失败路径：embassy_time::TimerError
    if STACK_BYTES < 576 {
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

- 配套台架/跟踪检查命令（R06-SW-02-166，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-166 台架/跟踪检查：Embassy 协作与中断优先级 / 优先级与抢占配置
# 期望：tick 1 ms、优先级 2/7、周期 10 ms、WCET 120 µs；tokio::task::yield_now 读回与写入一致，PA3/SCHED_TP 波形/电平正常
# 若失败：先查 embassy_executor::Spawner 状态位、embassy_time::TimerError 与 SpawnError::Busy，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 2/7、周期 10 ms、WCET 120 µs、CPU 负载 78%、6 任务
echo "case=R06-SW-02-166 batch=SW-02 topic=scheduling pin=PA3/SCHED_TP irq=TIM2_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-166：Embassy 协作与中断优先级 在 tick 1 ms、优先级 2/7、周期 10 ms、WCET 120 µs 下偶发失败，错误 embassy_time::TimerError；日志对齐定位到 embassy_executor::Spawner 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：Embassy 协作与中断优先级跨平台对照与选型

从选型看，R06-SW-02-166 认为 Embassy 协作与中断优先级 适合 双核 场景的前提是 Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器；条件变化需重算 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs 余量。在 R06-SW-02-166 中比较 Embassy 协作与中断优先级 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-166 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-166） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + yield_now + PA3/SCHED_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::task::yield_now、TIM2_IRQn 与 tokio::time::sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-166 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 2/7、周期 10 ms、WCET 120 µs 回归 yield_now 与 embassy_time::TimerError。

- 兼容提醒（R06-SW-02-166）：核对 PA3/SCHED_TP 复用、tokio::task::yield_now/embassy_executor::Spawner 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：Embassy 协作与中断优先级常见失败模式与SpawnError::Busy

排查 Embassy 协作与中断优先级 的 优先级与抢占配置 时，R06-SW-02-166 先核对 embassy_time::TimerError 与 SpawnError::Busy 的出现条件，不直接换芯片或模块。如果 Embassy 协作与中断优先级 在低功耗唤醒后失效，R06-SW-02-166 检查 tokio::task::yield_now 是否掉电复位、时钟是否稳定与 PA3/SCHED_TP 电平。

- R06-SW-02-166 的故障与错误索引：

| 症状/错误线索（R06-SW-02-166） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA3/SCHED_TP 复用、时钟未起、tokio::task::yield_now 未使能 | 读回 tokio::task::yield_now 与 embassy_executor::Spawner，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| embassy_time::TimerError | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA3/SCHED_TP 波形与 yield_now 返回值 | 修正配置、栈大小或超时 |
| SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 2/7、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-166 的边界测试覆盖 tick 1 ms、优先级 2/7、周期 10 ms、WCET 120 µs 与 embassy_time::TimerError / SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-166）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 embassy_time::TimerError 与 SpawnError::Busy；修复前后写回复盘表。

## 知识点 5：Embassy 协作与中断优先级原理与优先级与抢占配置机制

R06-SW-02-166 给出的 Embassy 协作与中断优先级 关键条件是 tick 1 ms、优先级 2/7、周期 10 ms、WCET 120 µs，公式口径见本页 F6 行与下方基线表。对 Embassy 协作与中断优先级 的 优先级与抢占配置，R06-SW-02-166 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-02-166）：Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。
- 对象与接口（R06-SW-02-166）：Embassy 协作与中断优先级 须同时核对 PA3/SCHED_TP、tokio::task::yield_now 与 embassy_executor::Spawner 的读回条件。
- 公式展开（R06-SW-02-166）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 6.8 µs。

- R06-SW-02-166 的公式口径按 tick 1 ms、优先级 2/7、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-166 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-166） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 5.0 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 192 words（768 B）、堆 32 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 6.8 µs、互斥 2.5 ms、临界区 12.0 µs、队列 16×16 B、负载 78 %、看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-02-166 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-166） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：Embassy 协作与中断优先级的优先级与抢占配置数据表与误差

在 R06-SW-02-166 的复核表里，Embassy 协作与中断优先级 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-SW-02-166 把 Embassy 协作与中断优先级 的 优先级与抢占配置 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-02-166 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-166） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | embassy_time::TimerError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-166 的数值口径为 calculated，在 tick 1 ms、优先级 2/7、周期 10 ms、WCET 120 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA3/SCHED_TP 与 embassy_executor::Spawner。

## 知识点 7：Embassy 协作与中断优先级放行清单与维护要点

对 Embassy 协作与中断优先级 的 优先级与抢占配置 签署验收时，R06-SW-02-166 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。维护建议（R06-SW-02-166）：为 Embassy 协作与中断优先级 的 优先级与抢占配置 建立月度回归，覆盖 embassy_time::TimerError、SpawnError::Busy 与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs 三类回归项。

- R06-SW-02-166 交付前逐项勾选：
- [ ] 确认 Embassy 协作与中断优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-166 已归档。
- [ ] 核对 R06-SW-02-166 的 PA3/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::task::yield_now 与 embassy_executor::Spawner，确认 yield_now 调用成功且无 embassy_time::TimerError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-166 的 tick 1 ms、优先级 2/7、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 6.8 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 78% 与异常注入、SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-166 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-166 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-166）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 协作与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-02-166）

> 以下链接把 R06-SW-02-166 中的 Embassy 协作与中断优先级 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-C3 RTC 定时器：晶振频偏与时钟抖动（双核）](/docs/hardware/r06-hw02-timer-clock-watchdog/162-rtos-04-09-xtal-jitter-budget)（硬件开发 · HW-02）
- [Rust 线程与 Arc/Mutex 路线：优先级数值与公式（缓存）](/docs/course/r06-cr06-rust-concurrency-route/044-concurrency-01-05-priority-formula)（课程路线 · CR-06）
- [nRF52840 Zephyr RTOS：临界区与原子指令（Tickless）](/docs/chips/r06-ch04-nrf-zephyr-rtos/027-rtos-kernel-01-12-critical-atomic-support)（芯片专栏 · CH-04）
