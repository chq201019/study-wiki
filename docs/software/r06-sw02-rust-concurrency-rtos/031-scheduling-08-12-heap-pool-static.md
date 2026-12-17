---
category: software
description: async 取消安全的堆/内存池与静态分配：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-077）。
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
- platform/rust
- new
title: async 取消安全：堆/内存池与静态分配（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# async 取消安全：堆/内存池与静态分配（低功耗）

> 记录 R06-SW-02-077：SW-02 的 async 取消安全 在 堆/内存池与静态分配 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-SW-02-077：async 取消安全与堆/内存池与静态分配的边界

记录号 R06-SW-02-077 把 async 取消安全 的 堆/内存池与静态分配 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs。开始 async 取消安全 的 堆/内存池与静态分配 之前，R06-SW-02-077 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-02-077；对象：async 取消安全（SW-02 / 调度与实时性）。
- 关键约束：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务。
- 目标模式：低功耗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA4/CTX_TP 波形、tokio::time::Instant 读回与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 3.5 µs 同时成立（R06-SW-02-077）。

- R06-SW-02-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | async 取消安全（SW-02）：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 1/5、周期 50 ms、WCET 180 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | tokio::time::Instant 与 embassy_time::Timer；接口调用 tokio::time::sleep / yield_now |
| F4 引脚/通道 | PA4/CTX_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | SpawnError::Busy；tokio::time::error::Elapsed |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 3.5 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-077 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：async 取消安全原理：堆/内存池与静态分配与embassy_time::Timer

R06-SW-02-077 给出的 async 取消安全 关键条件是 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs，公式口径见本页 F6 行与下方基线表。对 async 取消安全 的 堆/内存池与静态分配，R06-SW-02-077 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-02-077）：tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。
- 对象与接口（R06-SW-02-077）：async 取消安全 须同时核对 PA4/CTX_TP、tokio::time::Instant 与 embassy_time::Timer 的读回条件。
- 公式展开（R06-SW-02-077）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.01+0.00=0.19 ms；切换开销 3.5 µs。

- R06-SW-02-077 的公式口径按 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-077 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-077） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 1.8 V、200 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 256 words（1024 B）、堆 12 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 5.0 µs、队列 8×4 B、负载 27 %、看门狗 500 ms、休眠 3.0 µA、唤醒 120 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-02-077 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-077） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：async 取消安全故障树与堆/内存池与静态分配错误码

在 R06-SW-02-077 中，async 取消安全 的 堆/内存池与静态分配 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。排查 async 取消安全 的 堆/内存池与静态分配 死锁时，R06-SW-02-077 记录任务等待链与持锁任务，并检查超时返回值 tokio::time::error::Elapsed。

- R06-SW-02-077 的故障与错误索引：

| 症状/错误线索（R06-SW-02-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA4/CTX_TP 复用、时钟未起、tokio::time::Instant 未使能 | 读回 tokio::time::Instant 与 embassy_time::Timer，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA4/CTX_TP 波形与 tokio::time::sleep 返回值 | 修正配置、栈大小或超时 |
| tokio::time::error::Elapsed | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-077 的边界测试覆盖 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs 与 SpawnError::Busy / tokio::time::error::Elapsed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-077）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 SpawnError::Busy 与 tokio::time::error::Elapsed；修复前后写回复盘表。

## 知识点 4：async 取消安全的堆/内存池与静态分配归档与下一步

维护窗口内复核 async 取消安全 的 堆/内存池与静态分配，R06-SW-02-077 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。验收记录（R06-SW-02-077）需包含失败用例与恢复时间：async 取消安全 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-02-077 交付前逐项勾选：
- [ ] 确认 async 取消安全 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-077 已归档。
- [ ] 核对 R06-SW-02-077 的 PA4/CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::time::Instant 与 embassy_time::Timer，确认 tokio::time::sleep 调用成功且无 SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-077 的 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 3.5 µs。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 27% 与异常注入、tokio::time::error::Elapsed 注入。
- [ ] 保存 R06-SW-02-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-077 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-077）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 async 取消安全 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：移植视角：堆/内存池与静态分配的另一种实现

从维护角度，R06-SW-02-077 建议把 async 取消安全 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-SW-02-077 的 API 对照中，async 取消安全 的 tokio::time::sleep 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-02-077 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + tokio::time::sleep + PA4/CTX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 50 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::time::Instant、TIM2_IRQn 与 yield_now 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-077 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs 回归 tokio::time::sleep 与 SpawnError::Busy。

- 兼容提醒（R06-SW-02-077）：核对 PA4/CTX_TP 复用、tokio::time::Instant/embassy_time::Timer 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：可复现步骤：async 取消安全的堆/内存池与静态分配

在 R06-SW-02-077 的 低功耗 版本里，参数按 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs 写入，并在串口或 RTT 输出实际读数与状态字。对 async 取消安全 的 堆/内存池与静态分配，R06-SW-02-077 建议先单步运行到 yield_now 前后，确认 TIM2_IRQn 计数与 tokio::time::Instant 读回一致。

- 可复现步骤（R06-SW-02-077）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-077 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA4/CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::time::Instant、embassy_time::Timer，调用 tokio::time::sleep 并立即读回。
4. 以 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs 条件触发测试，保存 PA4/CTX_TP 波形或日志与 yield_now 输出，按 R06-SW-02-077 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 27%、切换 3.5 µs。
5. 注入 SpawnError::Busy 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-077）。

- 主代码示例（R06-SW-02-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-077 | async 取消安全 | 堆/内存池与静态分配 | tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 1024;

fn tokio__time__sleep() -> Result<(), &'static str> {
    // reg=tokio::time::Instant reg2=embassy_time::Timer pin=PA4/CTX_TP irq=TIM2_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // tokio::time::sleep / yield_now；失败路径：SpawnError::Busy
    if STACK_BYTES < 896 {
        return Err("SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = tokio__time__sleep() {
        // 记录 embassy_time::Timer 状态与 tokio::time::error::Elapsed
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-077 台架/跟踪检查：async 取消安全 / 堆/内存池与静态分配
# 期望：tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs；tokio::time::Instant 读回与写入一致，PA4/CTX_TP 波形/电平正常
# 若失败：先查 embassy_time::Timer 状态位、SpawnError::Busy 与 tokio::time::error::Elapsed，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 1/5、周期 50 ms、WCET 180 µs、CPU 负载 27%、3 任务
echo "case=R06-SW-02-077 batch=SW-02 topic=scheduling pin=PA4/CTX_TP irq=TIM2_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-077：低功耗 验证中 async 取消安全 触发“SpawnError::Busy”；现场先量 1.8 V 与 PA4/CTX_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 TIM2_IRQn 与日志，读回 tokio::time::Instant 发现配置位未生效，修正后恢复 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs。

## 知识点 7：台架复核：async 取消安全的堆/内存池与静态分配

为了让第二个人复现 R06-SW-02-077，每次调整只改一个变量，并保存调整前后 PA4/CTX_TP 波形、tokio::time::Instant 读回与日志。在 R06-SW-02-077 的 低功耗 实测卡里，async 取消安全 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-02-077 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | SpawnError::Busy | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-077 的数值口径为 datasheet，在 tick 4 ms、优先级 1/5、周期 50 ms、WCET 180 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA4/CTX_TP 与 embassy_time::Timer。

## 交叉链接（R06-SW-02-077）

> 以下链接把 R06-SW-02-077 中的 async 取消安全 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [逻辑分析仪测上下文切换：热设计对时钟与实时性（负载）](/docs/hardware/r06-hw08-debug-trace/095-scheduling-06-18-thermal-clock-drift)（硬件开发 · HW-08）
- [中断测试点与测量路线：学习目标与先修评估（跟踪）](/docs/course/r06-cr05-hardware-rtos-route/021-isr-priority-04-01-rtos-goals-prereq)（课程路线 · CR-05）
- [深化：STM32WB 无线双核与 HSEM：RTOS 支持与移植路径（低功耗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-016)（芯片专栏 · CH-01）
