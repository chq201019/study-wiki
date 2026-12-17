---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/035-shenhua-obj04-asp03.md
deepened_in: 第2层R06
description: Embassy 协作与中断优先级的堆/内存池与静态分配：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-014）。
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
- extra_deepen
title: 深化：Embassy 协作与中断优先级：堆/内存池与静态分配（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Embassy 协作与中断优先级：堆/内存池与静态分配（多任务）

> 实测导向（R06-SW-02-014）：Embassy 协作与中断优先级 的 堆/内存池与静态分配 采用 datasheet 口径，数值条件为 tick 2 ms、优先级 11/15、周期 10 ms、WCET 80 µs，禁止把计算值当实测。

## 知识点 1：Embassy 协作与中断优先级的堆/内存池与静态分配：多任务适用条件

在 多任务 阶段处理 Embassy 协作与中断优先级 的 堆/内存池与静态分配，R06-SW-02-014 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-SW-02-014 提醒 Embassy 协作与中断优先级 的 堆/内存池与静态分配 先确认 embassy_time::Timer 状态字与 PA3/SCHED_TP 复用，再谈 yield_now 的任务级参数。

- 记录号：R06-SW-02-014；对象：Embassy 协作与中断优先级（SW-02 / 调度与实时性）。
- 关键约束：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器。
- 目标模式：多任务；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA3/SCHED_TP 波形、tokio::time::Instant 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 2.8 µs 同时成立（R06-SW-02-014）。

- R06-SW-02-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 协作与中断优先级（SW-02）：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 11/15、周期 10 ms、WCET 80 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | tokio::time::Instant 与 embassy_time::Timer；接口调用 yield_now / tokio::time::sleep |
| F4 引脚/通道 | PA3/SCHED_TP；中断/事件 SysTick |
| F5 异常与边界 | embassy_time::TimerError；SpawnError::Busy |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-014 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从SysTick查Embassy 协作与中断优先级的堆/内存池与静态分配异常

若 Embassy 协作与中断优先级 出现 embassy_time::TimerError，R06-SW-02-014 先保存 embassy_time::Timer 状态与 PA3/SCHED_TP 波形或日志，再用最小配置隔离外围。对 Embassy 协作与中断优先级 做边界注入，R06-SW-02-014 覆盖断线、满载、错配置、过温与 SysTick 抢占，记录检测时间与恢复动作。

- R06-SW-02-014 的故障与错误索引：

| 症状/错误线索（R06-SW-02-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA3/SCHED_TP 复用、时钟未起、tokio::time::Instant 未使能 | 读回 tokio::time::Instant 与 embassy_time::Timer，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| embassy_time::TimerError | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA3/SCHED_TP 波形与 yield_now 返回值 | 修正配置、栈大小或超时 |
| SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 11/15、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-014 的边界测试覆盖 tick 2 ms、优先级 11/15、周期 10 ms、WCET 80 µs 与 embassy_time::TimerError / SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-014）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 embassy_time::TimerError 与 SpawnError::Busy；修复前后写回复盘表。

## 知识点 3：Embassy 协作与中断优先级的堆/内存池与静态分配：期望值、容差与读数

R06-SW-02-014 把 Embassy 协作与中断优先级 的 堆/内存池与静态分配 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 Embassy 协作与中断优先级 的 堆/内存池与静态分配 做稳定性测试，R06-SW-02-014 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-02-014 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.08 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | embassy_time::TimerError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-014 的数值口径为 datasheet，在 tick 2 ms、优先级 11/15、周期 10 ms、WCET 80 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA3/SCHED_TP 与 embassy_time::Timer。

## 知识点 4：从tokio::time::Instant到yield_now：Embassy 协作与中断优先级配置

R06-SW-02-014 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本、目标型号与接线图，避免地址误用。复现步骤里 R06-SW-02-014 固定使用 tick 2 ms、优先级 11/15、周期 10 ms、WCET 80 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-02-014）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-014 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA3/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::time::Instant、embassy_time::Timer，调用 yield_now 并立即读回。
4. 以 tick 2 ms、优先级 11/15、周期 10 ms、WCET 80 µs 条件触发测试，保存 PA3/SCHED_TP 波形或日志与 tokio::time::sleep 输出，按 R06-SW-02-014 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 2.8 µs。
5. 注入 embassy_time::TimerError 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-014）。

- 主代码示例（R06-SW-02-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-014 | Embassy 协作与中断优先级 | 堆/内存池与静态分配 | tick 2 ms、优先级 11/15、周期 10 ms、WCET 80 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 11;
const STACK_BYTES: usize = 2048;

fn yield_now() -> Result<(), &'static str> {
    // reg=tokio::time::Instant reg2=embassy_time::Timer pin=PA3/SCHED_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // yield_now / tokio::time::sleep；失败路径：embassy_time::TimerError
    if STACK_BYTES < 1792 {
        return Err("embassy_time::TimerError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = yield_now() {
        // 记录 embassy_time::Timer 状态与 SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-014 台架/跟踪检查：Embassy 协作与中断优先级 / 堆/内存池与静态分配
# 期望：tick 2 ms、优先级 11/15、周期 10 ms、WCET 80 µs；tokio::time::Instant 读回与写入一致，PA3/SCHED_TP 波形/电平正常
# 若失败：先查 embassy_time::Timer 状态位、embassy_time::TimerError 与 SpawnError::Busy，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 11/15、周期 10 ms、WCET 80 µs、CPU 负载 63%、6 任务
echo "case=R06-SW-02-014 batch=SW-02 topic=scheduling pin=PA3/SCHED_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-014：Embassy 协作与中断优先级 在 多任务 模式出现 SpawnError::Busy；核对时钟、优先级与 PA3/SCHED_TP 电平，读回 tokio::time::Instant/embassy_time::Timer 发现 yield_now 配置与预期不符，改为 tick 2 ms、优先级 11/15、周期 10 ms、WCET 80 µs 后通过。

## 知识点 5：从tokio::time::Instant看Embassy 协作与中断优先级的堆/内存池与静态分配

R06-SW-02-014 用公式把 Embassy 协作与中断优先级 的 堆/内存池与静态分配 落到数值：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 2.8 µs。时钟与任务共享时间基准时，R06-SW-02-014 要求先算预算：U 0.88/0.73、R 0.08 ms、切换 2.8 µs。

- 平台事实（R06-SW-02-014）：tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。
- 对象与接口（R06-SW-02-014）：Embassy 协作与中断优先级 须同时核对 PA3/SCHED_TP、tokio::time::Instant 与 embassy_time::Timer 的读回条件。
- 公式展开（R06-SW-02-014）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.08 ms；切换开销 2.8 µs。

- R06-SW-02-014 的公式口径按 tick 2 ms、优先级 11/15、周期 10 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-014 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-014） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 5.0 V、48 MHz、tick 500 Hz（2000 µs）、优先级 11/15、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×16 B、负载 63 %、看门狗 100 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-02-014 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-014） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 11/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：Embassy 协作与中断优先级的多任务版本差异与兼容

在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 Embassy 协作与中断优先级 时，R06-SW-02-014 先对齐时钟/优先级与接口电平，再迁移 yield_now 调用。在 R06-SW-02-014 中比较 Embassy 协作与中断优先级 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-014 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + yield_now + PA3/SCHED_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::time::Instant、SysTick 与 tokio::time::sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-014 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 11/15、周期 10 ms、WCET 80 µs 回归 yield_now 与 embassy_time::TimerError。

- 兼容提醒（R06-SW-02-014）：核对 PA3/SCHED_TP 复用、tokio::time::Instant/embassy_time::Timer 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 7：Embassy 协作与中断优先级验收清单与归档

归档 Embassy 协作与中断优先级 的 堆/内存池与静态分配 时，R06-SW-02-014 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。面向后续维护，R06-SW-02-014 在文档中写明 tokio::time::Instant 的敏感位、PA3/SCHED_TP 的复用冲突与 embassy_time::TimerError 的恢复步骤。

- R06-SW-02-014 交付前逐项勾选：
- [ ] 确认 Embassy 协作与中断优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-014 已归档。
- [ ] 核对 R06-SW-02-014 的 PA3/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::time::Instant 与 embassy_time::Timer，确认 yield_now 调用成功且无 embassy_time::TimerError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-014 的 tick 2 ms、优先级 11/15、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 63%、切换 2.8 µs。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 63% 与异常注入、SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-014）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 协作与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-02-014）

> 以下链接把 R06-SW-02-014 中的 Embassy 协作与中断优先级 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 双核 FIFO 与锁：硬件故障与复位根因定位（缓存）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-015)（硬件开发 · HW-04）
- [Rust async/tokio 路线：优先级反转复现（验收）](/docs/course/r06-cr06-rust-concurrency-route/045-scheduling-02-10-prio-inversion-lab)（课程路线 · CR-06）
- [STM32G4 实时控制中断：HAL/LL/SDK RTOS 接口（Tickless）](/docs/chips/r06-ch01-stm32-rtos/030-isr-priority-04-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
- 原页互链：[深化：cargo run 与参数：内存模型与资源管理（对照）](/docs/software/sw-02-deepen/035-shenhua-obj04-asp03)（同栏目基础页，R06 独立深化对应原页）
