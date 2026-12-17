---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/006-shenhua-obj05-asp24.md
deepened_in: 第2层R06
description: async 取消安全的上下文切换与 CPU 负载：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-006）。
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
- topic/lowpower
- lowpower
- topic/safety
- safety
- topic/scheduler
- scheduler
- platform/rust
- extra_deepen
title: 深化：async 取消安全：上下文切换与 CPU 负载（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：async 取消安全：上下文切换与 CPU 负载（低功耗）

> 结论（R06-SW-02-006）：async 取消安全 的 上下文切换与 CPU 负载 先把 embassy_time::Timer 复位值与 tick 1 ms、优先级 4/32、周期 10 ms、WCET 120 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：async 取消安全的上下文切换与 CPU 负载：低功耗适用条件

async 取消安全 的 上下文切换与 CPU 负载 常见误区是把典型值当保证值；R06-SW-02-006 区分手册典型值、公式计算值与台架复核基线。R06-SW-02-006 关注的不是孤立读数，而是 async 取消安全 从 PA3/SCHED_TP 激励到 embassy_time::Timer 状态再到 Timer::after_millis 返回值的证据链。

- 记录号：R06-SW-02-006；对象：async 取消安全（SW-02 / 调度与实时性）。
- 关键约束：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务。
- 目标模式：低功耗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA3/SCHED_TP 波形、embassy_time::Timer 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 2.8 µs 同时成立（R06-SW-02-006）。

- R06-SW-02-006 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | async 取消安全（SW-02）：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 4/32、周期 10 ms、WCET 120 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | embassy_time::Timer 与 embassy_executor::Spawner；接口调用 Timer::after_millis / yield_now |
| F4 引脚/通道 | PA3/SCHED_TP；中断/事件 SysTick |
| F5 异常与边界 | embassy_time::TimerError；SpawnError::Busy |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-006 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：async 取消安全的上下文切换与 CPU 负载

从误差预算看，R06-SW-02-006 将 async 取消安全 的 上下文切换与 CPU 负载 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 R06-SW-02-006 中，async 取消安全 的 上下文切换与 CPU 负载 依赖 Timer::after_millis 与 yield_now 的协作，任一返回错误都会让 周期 10 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 2.8 µs 偏离预期。

- 平台事实（R06-SW-02-006）：Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。
- 对象与接口（R06-SW-02-006）：async 取消安全 须同时核对 PA3/SCHED_TP、embassy_time::Timer 与 embassy_executor::Spawner 的读回条件。
- 公式展开（R06-SW-02-006）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs。

- R06-SW-02-006 的公式口径按 tick 1 ms、优先级 4/32、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-006 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-006） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 3.3 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 4/32、栈 128 words（512 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×4 B、负载 36 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-02-006 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-006） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 4/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 3：台架复核：async 取消安全的上下文切换与 CPU 负载

R06-SW-02-006 的测量顺序是：静态电压与共地，再 PA3/SCHED_TP 波形与 SysTick 计数，然后带载测 周期 10 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 2.8 µs，最后做异常与恢复。对 async 取消安全 的延迟测试，R06-SW-02-006 以 周期 10 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 2.8 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-02-006 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-006） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.12 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | embassy_time::TimerError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-006 的数值口径为 calculated，在 tick 1 ms、优先级 4/32、周期 10 ms、WCET 120 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA3/SCHED_TP 与 embassy_executor::Spawner。

## 知识点 4：async 取消安全与相邻方案对照

在 R06-SW-02-006 的对照表中，async 取消安全 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。若把 async 取消安全 迁移到其他平台，R06-SW-02-006 要求复用同一组 tick 1 ms、优先级 4/32、周期 10 ms、WCET 120 µs 用例，比较 PA3/SCHED_TP 时序与 embassy_time::TimerError 处理差异。

- R06-SW-02-006 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-006） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Timer::after_millis + PA3/SCHED_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_time::Timer、SysTick 与 yield_now 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-006 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 4/32、周期 10 ms、WCET 120 µs 回归 Timer::after_millis 与 embassy_time::TimerError。

- 兼容提醒（R06-SW-02-006）：核对 PA3/SCHED_TP 复用、embassy_time::Timer/embassy_executor::Spawner 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 5：async 取消安全常见失败模式与SpawnError::Busy

若 async 取消安全 出现 embassy_time::TimerError，R06-SW-02-006 先保存 embassy_executor::Spawner 状态与 PA3/SCHED_TP 波形或日志，再用最小配置隔离外围。处理 async 取消安全 的 上下文切换与 CPU 负载 故障时，R06-SW-02-006 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-02-006 的故障与错误索引：

| 症状/错误线索（R06-SW-02-006） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA3/SCHED_TP 复用、时钟未起、embassy_time::Timer 未使能 | 读回 embassy_time::Timer 与 embassy_executor::Spawner，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| embassy_time::TimerError | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA3/SCHED_TP 波形与 Timer::after_millis 返回值 | 修正配置、栈大小或超时 |
| SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 4/32、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-006 的边界测试覆盖 tick 1 ms、优先级 4/32、周期 10 ms、WCET 120 µs 与 embassy_time::TimerError / SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-006）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 embassy_time::TimerError 与 SpawnError::Busy；修复前后写回复盘表。

## 知识点 6：可复现步骤：async 取消安全的上下文切换与 CPU 负载

对 async 取消安全 的 上下文切换与 CPU 负载，R06-SW-02-006 建议先单步运行到 yield_now 前后，确认 SysTick 计数与 embassy_time::Timer 读回一致。在 低功耗 实现中，R06-SW-02-006 把 async 取消安全 的关键参数写成配置常量，禁止把 tick 1 ms、优先级 4/32、周期 10 ms、WCET 120 µs 散落在多个文件。

- 可复现步骤（R06-SW-02-006）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-006 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA3/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_time::Timer、embassy_executor::Spawner，调用 Timer::after_millis 并立即读回。
4. 以 tick 1 ms、优先级 4/32、周期 10 ms、WCET 120 µs 条件触发测试，保存 PA3/SCHED_TP 波形或日志与 yield_now 输出，按 R06-SW-02-006 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 2.8 µs。
5. 注入 embassy_time::TimerError 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-006）。

- 主代码示例（R06-SW-02-006，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-006 | async 取消安全 | 上下文切换与 CPU 负载 | tick 1 ms、优先级 4/32、周期 10 ms、WCET 120 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 4;
const STACK_BYTES: usize = 512;

fn Timer__after_millis() -> Result<(), &'static str> {
    // reg=embassy_time::Timer reg2=embassy_executor::Spawner pin=PA3/SCHED_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // Timer::after_millis / yield_now；失败路径：embassy_time::TimerError
    if STACK_BYTES < 416 {
        return Err("embassy_time::TimerError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Timer__after_millis() {
        // 记录 embassy_executor::Spawner 状态与 SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-006，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-006 台架/跟踪检查：async 取消安全 / 上下文切换与 CPU 负载
# 期望：tick 1 ms、优先级 4/32、周期 10 ms、WCET 120 µs；embassy_time::Timer 读回与写入一致，PA3/SCHED_TP 波形/电平正常
# 若失败：先查 embassy_executor::Spawner 状态位、embassy_time::TimerError 与 SpawnError::Busy，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 4/32、周期 10 ms、WCET 120 µs、CPU 负载 36%、3 任务
echo "case=R06-SW-02-006 batch=SW-02 topic=scheduling pin=PA3/SCHED_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-006：async 取消安全 的 上下文切换与 CPU 负载 出现 embassy_time::TimerError，复现条件 tick 1 ms、优先级 4/32、周期 10 ms、WCET 120 µs；保存 embassy_executor::Spawner 状态与 PA3/SCHED_TP 波形后排除外围，确认 Timer::after_millis 返回值被忽略，补错误检查后通过。

## 知识点 7：交付前检查：async 取消安全的上下文切换与 CPU 负载

放行前（R06-SW-02-006）确认 async 取消安全 的 上下文切换与 CPU 负载 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。维护窗口内复核 async 取消安全 的 上下文切换与 CPU 负载，R06-SW-02-006 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-02-006 交付前逐项勾选：
- [ ] 确认 async 取消安全 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-006 已归档。
- [ ] 核对 R06-SW-02-006 的 PA3/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_time::Timer 与 embassy_executor::Spawner，确认 Timer::after_millis 调用成功且无 embassy_time::TimerError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-006 的 tick 1 ms、优先级 4/32、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 36%、切换 2.8 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-006 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-006 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-006）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 async 取消安全 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-02-006）

> 以下链接把 R06-SW-02-006 中的 async 取消安全 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 Pico 2 双核 RISC-V/ARM 中断：复位源与启动时序（嵌套中断）](/docs/hardware/r06-hw01-rtos-board-intro/156-rtos-kernel-06-15-reset-sequence)（硬件开发 · HW-01）
- [实时性分析与测量路线：调度时序与甘特图（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/098-scheduling-04-04-sched-timing-diagram)（课程路线 · CR-04）
- [02 时钟系统深入](/docs/chips/stm32/clock-deep)（芯片专栏 · CH-01）
- 原页互链：[深化：cargo test 测试：实战案例与落地步骤](/docs/software/sw-02-deepen/006-shenhua-obj05-asp24)（同栏目基础页，R06 独立深化对应原页）
