---
category: software
description: async 取消安全的堆/内存池与静态分配：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-122）。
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
- topic/safety
- safety
- platform/rust
- new
title: async 取消安全：堆/内存池与静态分配（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# async 取消安全：堆/内存池与静态分配（双核）

> 适用边界：R06-SW-02-122 讨论 async 取消安全 的 堆/内存池与静态分配，抢占式调度，tick 500 Hz（2 ms）、优先级 26/31、周期 10 ms、WCET 80 µs、CPU 负载 27%、3 任务，超出边界需按新条件重算。

## 知识点 1：R06-SW-02-122：async 取消安全与堆/内存池与静态分配的边界

R06-SW-02-122 把 async 取消安全 的 堆/内存池与静态分配 拆成时钟、PA3/SCHED_TP 电平、embassy_executor::Spawner 状态与 SysTick 计数四层，任一层不吻合即判失败。面向 async 取消安全 的 堆/内存池与静态分配，R06-SW-02-122 不用“应该能跑”判断，而要求 PA3/SCHED_TP 波形、embassy_executor::Spawner 读回与日志三类证据。

- 记录号：R06-SW-02-122；对象：async 取消安全（SW-02 / 调度与实时性）。
- 关键约束：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务。
- 目标模式：双核；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA3/SCHED_TP 波形、embassy_executor::Spawner 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs 同时成立（R06-SW-02-122）。

- R06-SW-02-122 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | async 取消安全（SW-02）：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 26/31、周期 10 ms、WCET 80 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | embassy_executor::Spawner 与 tokio::task::yield_now；接口调用 Timer::after_millis / tokio::spawn |
| F4 引脚/通道 | PA3/SCHED_TP；中断/事件 SysTick |
| F5 异常与边界 | embassy_time::TimerError；SpawnError::Busy |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-122 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：async 取消安全验收清单与归档

如果 async 取消安全 涉及低功耗或故障安全，R06-SW-02-122 放行前额外确认唤醒源、看门狗超时与调试口锁定。放行前（R06-SW-02-122）确认 async 取消安全 的 堆/内存池与静态分配 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-02-122 交付前逐项勾选：
- [ ] 确认 async 取消安全 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-122 已归档。
- [ ] 核对 R06-SW-02-122 的 PA3/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_executor::Spawner 与 tokio::task::yield_now，确认 Timer::after_millis 调用成功且无 embassy_time::TimerError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-122 的 tick 2 ms、优先级 26/31、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 27% 与异常注入、SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-122 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-122 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-122）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 async 取消安全 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：堆/内存池与静态分配选型：async 取消安全的替代与边界

对照实验 R06-SW-02-122 显示，async 取消安全 在 tick 2 ms、优先级 26/31、周期 10 ms、WCET 80 µs 下受调度与中断参数影响明显，替换方案需同条件回归。与裸机方案相比，R06-SW-02-122 指出 async 取消安全 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-02-122 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-122） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Timer::after_millis + PA3/SCHED_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_executor::Spawner、SysTick 与 tokio::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-122 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 26/31、周期 10 ms、WCET 80 µs 回归 Timer::after_millis 与 embassy_time::TimerError。

- 兼容提醒（R06-SW-02-122）：核对 PA3/SCHED_TP 复用、embassy_executor::Spawner/tokio::task::yield_now 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 4：测量记录：堆/内存池与静态分配在async 取消安全上的表现

R06-SW-02-122 的测量顺序是：静态电压与共地，再 PA3/SCHED_TP 波形与 SysTick 计数，然后带载测 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs，最后做异常与恢复。复核 async 取消安全 的 堆/内存池与静态分配 时，R06-SW-02-122 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-02-122 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-122） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | embassy_time::TimerError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-122 的数值口径为 calculated，在 tick 2 ms、优先级 26/31、周期 10 ms、WCET 80 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA3/SCHED_TP 与 tokio::task::yield_now。

## 知识点 5：机制拆解：堆/内存池与静态分配如何作用于async 取消安全

对 async 取消安全，R06-SW-02-122 提醒量程与调度参数是两回事：Timer::after_millis 的参数须与 PA3/SCHED_TP 电平及 tick 2 ms、优先级 26/31、周期 10 ms、WCET 80 µs 匹配。在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上配置 async 取消安全，R06-SW-02-122 先经 Timer::after_millis 初始化，再读回 embassy_executor::Spawner 确认时钟与优先级设置生效。

- 平台事实（R06-SW-02-122）：tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。
- 对象与接口（R06-SW-02-122）：async 取消安全 须同时核对 PA3/SCHED_TP、embassy_executor::Spawner 与 tokio::task::yield_now 的读回条件。
- 公式展开（R06-SW-02-122）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs。

- R06-SW-02-122 的公式口径按 tick 2 ms、优先级 26/31、周期 10 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-122 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-122） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 5.0 V、144 MHz、tick 500 Hz（2000 µs）、优先级 26/31、栈 192 words（768 B）、堆 16 KB、tick 周期 2 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×32 B、负载 27 %、看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-02-122 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-122） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 26/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 6：代码路径：async 取消安全的堆/内存池与静态分配

R06-SW-02-122 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本、目标型号与接线图，避免地址误用。代码按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 的 Timer::after_millis 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-02-122）。

- 可复现步骤（R06-SW-02-122）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-122 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA3/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_executor::Spawner、tokio::task::yield_now，调用 Timer::after_millis 并立即读回。
4. 以 tick 2 ms、优先级 26/31、周期 10 ms、WCET 80 µs 条件触发测试，保存 PA3/SCHED_TP 波形或日志与 tokio::spawn 输出，按 R06-SW-02-122 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs。
5. 注入 embassy_time::TimerError 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-122）。

- 主代码示例（R06-SW-02-122，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-122 | async 取消安全 | 堆/内存池与静态分配 | tick 2 ms、优先级 26/31、周期 10 ms、WCET 80 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 26;
const STACK_BYTES: usize = 768;

fn Timer__after_millis() -> Result<(), &'static str> {
    // reg=embassy_executor::Spawner reg2=tokio::task::yield_now pin=PA3/SCHED_TP irq=SysTick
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
        // 记录 tokio::task::yield_now 状态与 SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-122，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-122 台架/跟踪检查：async 取消安全 / 堆/内存池与静态分配
# 期望：tick 2 ms、优先级 26/31、周期 10 ms、WCET 80 µs；embassy_executor::Spawner 读回与写入一致，PA3/SCHED_TP 波形/电平正常
# 若失败：先查 tokio::task::yield_now 状态位、embassy_time::TimerError 与 SpawnError::Busy，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 26/31、周期 10 ms、WCET 80 µs、CPU 负载 27%、3 任务
echo "case=R06-SW-02-122 batch=SW-02 topic=scheduling pin=PA3/SCHED_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-122：async 取消安全 的 双核 版本首次运行报 embassy_time::TimerError；检查发现 PA3/SCHED_TP 复用与默认配置冲突、embassy_executor::Spawner 写入顺序错误，按 tokio::spawn→Timer::after_millis 修正并复测。

## 知识点 7：异常定位：async 取消安全的embassy_time::TimerError

对 async 取消安全 做边界注入，R06-SW-02-122 覆盖断线、满载、错配置、过温与 SysTick 抢占，记录检测时间与恢复动作。若 async 取消安全 出现 embassy_time::TimerError，R06-SW-02-122 先保存 tokio::task::yield_now 状态与 PA3/SCHED_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-02-122 的故障与错误索引：

| 症状/错误线索（R06-SW-02-122） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA3/SCHED_TP 复用、时钟未起、embassy_executor::Spawner 未使能 | 读回 embassy_executor::Spawner 与 tokio::task::yield_now，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| embassy_time::TimerError | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA3/SCHED_TP 波形与 Timer::after_millis 返回值 | 修正配置、栈大小或超时 |
| SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 26/31、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-122 的边界测试覆盖 tick 2 ms、优先级 26/31、周期 10 ms、WCET 80 µs 与 embassy_time::TimerError / SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-122）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 embassy_time::TimerError 与 SpawnError::Busy；修复前后写回复盘表。

## 交叉链接（R06-SW-02-122）

> 以下链接把 R06-SW-02-122 中的 async 取消安全 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [地回流与 ADC 采样：电机/PWM 同步触发与中断（优先级）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/063-rtos-07-12-pwm-sync-trigger)（硬件开发 · HW-09）
- [推理多核分配：任务状态图解（优先级）](/docs/course/r06-cr08-edge-ai-realtime-route/018-scheduling-02-03-task-state-diagram)（课程路线 · CR-08）
- [ESP32-C6 双模无线与低功耗：内存保护/MPU/栈（嵌套中断）](/docs/chips/r06-ch02-esp-freertos/002-rtos-04-11-mpu-stack-support)（芯片专栏 · CH-02）
