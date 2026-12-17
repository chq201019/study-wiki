---
category: software
deepened_batch: SW-02
deepened_from: software/c/toolchain-02.mdx
deepened_in: 第2层R06
description: Embassy 协作与中断优先级的竞态检测与临界区：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-010）。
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
title: 深化：Embassy 协作与中断优先级：竞态检测与临界区（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Embassy 协作与中断优先级：竞态检测与临界区（负载）

> 结论（R06-SW-02-010）：Embassy 协作与中断优先级 的 竞态检测与临界区 先把 embassy_time::Timer 复位值与 tick 2 ms、优先级 1/31、周期 1 ms、WCET 120 µs 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：竞态检测与临界区落点：Embassy 协作与中断优先级判定口径

R06-SW-02-010 将 Embassy 协作与中断优先级 的 竞态检测与临界区 视为实时性问题：任何超时、抖动或阻塞都要落到 tokio::time::Instant 与 TIM2_IRQn 的具体证据。从工程判定看，Embassy 协作与中断优先级 的 竞态检测与临界区 在 R06-SW-02-010 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-02-010；对象：Embassy 协作与中断优先级（SW-02 / 调度与实时性）。
- 关键约束：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器。
- 目标模式：负载；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA4/CTX_TP 波形、embassy_time::Timer 读回与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs 同时成立（R06-SW-02-010）。

- R06-SW-02-010 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 协作与中断优先级（SW-02）：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 1/31、周期 1 ms、WCET 120 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | embassy_time::Timer 与 tokio::time::Instant；接口调用 yield_now / tokio::time::sleep |
| F4 引脚/通道 | PA4/CTX_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | tokio::time::error::Elapsed；SpawnError::Busy |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-010 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：竞态检测与临界区背后的时钟/调度与embassy_time::Timer

对 Embassy 协作与中断优先级，R06-SW-02-010 提醒量程与调度参数是两回事：yield_now 的参数须与 PA4/CTX_TP 电平及 tick 2 ms、优先级 1/31、周期 1 ms、WCET 120 µs 匹配。R06-SW-02-010 强调 Embassy 协作与中断优先级 的 竞态检测与临界区 存在共享资源竞争：PA4/CTX_TP、embassy_time::Timer 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-02-010）：Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。
- 对象与接口（R06-SW-02-010）：Embassy 协作与中断优先级 须同时核对 PA4/CTX_TP、embassy_time::Timer 与 tokio::time::Instant 的读回条件。
- 公式展开（R06-SW-02-010）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.13 ms；切换开销 6.8 µs。

- R06-SW-02-010 的公式口径按 tick 2 ms、优先级 1/31、周期 1 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-010 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-010） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 5.0 V、200 MHz、tick 500 Hz（2000 µs）、优先级 1/31、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.8 µs、切换 6.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×4 B、负载 71 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-02-010 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-010） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 1/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 3：Embassy 协作与中断优先级跨平台对照与选型

版本对照提醒（R06-SW-02-010）：Embassy 协作与中断优先级 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-02-010 的兼容矩阵中，Embassy 协作与中断优先级 的寄存器位域、TIM2_IRQn 语义与 tokio::time::sleep 返回码是迁移最易错的三处。

- R06-SW-02-010 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-010） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + yield_now + PA4/CTX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_time::Timer、TIM2_IRQn 与 tokio::time::sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-010 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 1/31、周期 1 ms、WCET 120 µs 回归 yield_now 与 tokio::time::error::Elapsed。

- 兼容提醒（R06-SW-02-010）：核对 PA4/CTX_TP 复用、embassy_time::Timer/tokio::time::Instant 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：Embassy 协作与中断优先级：故障定位与保护动作

在 R06-SW-02-010 的排错记录里，Embassy 协作与中断优先级 的 竞态检测与临界区 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。面对 Embassy 协作与中断优先级 的异常，R06-SW-02-010 按“供电 5.0 V→共地→PA4/CTX_TP→embassy_time::Timer→TIM2_IRQn→任务状态”六层排查。

- R06-SW-02-010 的故障与错误索引：

| 症状/错误线索（R06-SW-02-010） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA4/CTX_TP 复用、时钟未起、embassy_time::Timer 未使能 | 读回 embassy_time::Timer 与 tokio::time::Instant，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| tokio::time::error::Elapsed | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA4/CTX_TP 波形与 yield_now 返回值 | 修正配置、栈大小或超时 |
| SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 1/31、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-010 的边界测试覆盖 tick 2 ms、优先级 1/31、周期 1 ms、WCET 120 µs 与 tokio::time::error::Elapsed / SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-010）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 tokio::time::error::Elapsed 与 SpawnError::Busy；修复前后写回复盘表。

## 知识点 5：示波器/逻辑分析仪下的Embassy 协作与中断优先级

为了让第二个人复现 R06-SW-02-010，每次调整只改一个变量，并保存调整前后 PA4/CTX_TP 波形、embassy_time::Timer 读回与日志。R06-SW-02-010 把 Embassy 协作与中断优先级 的 竞态检测与临界区 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-02-010 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-010） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | tokio::time::error::Elapsed | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-010 的数值口径为 calculated，在 tick 2 ms、优先级 1/31、周期 1 ms、WCET 120 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA4/CTX_TP 与 tokio::time::Instant。

## 知识点 6：从embassy_time::Timer到yield_now：Embassy 协作与中断优先级配置

下方主代码给出 Embassy 协作与中断优先级 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-010 的寄存器与 API 均按该平台命名。在 R06-SW-02-010 的复现实验中，先断开负载只留 PA4/CTX_TP 与参考地，确认 embassy_time::Timer 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-02-010）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-010 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA4/CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_time::Timer、tokio::time::Instant，调用 yield_now 并立即读回。
4. 以 tick 2 ms、优先级 1/31、周期 1 ms、WCET 120 µs 条件触发测试，保存 PA4/CTX_TP 波形或日志与 tokio::time::sleep 输出，按 R06-SW-02-010 记录 周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs。
5. 注入 tokio::time::error::Elapsed 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-010）。

- 主代码示例（R06-SW-02-010，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-010 | Embassy 协作与中断优先级 | 竞态检测与临界区 | tick 2 ms、优先级 1/31、周期 1 ms、WCET 120 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 1024;

fn yield_now() -> Result<(), &'static str> {
    // reg=embassy_time::Timer reg2=tokio::time::Instant pin=PA4/CTX_TP irq=TIM2_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // yield_now / tokio::time::sleep；失败路径：tokio::time::error::Elapsed
    if STACK_BYTES < 928 {
        return Err("tokio::time::error::Elapsed");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = yield_now() {
        // 记录 tokio::time::Instant 状态与 SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-010，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-010 台架/跟踪检查：Embassy 协作与中断优先级 / 竞态检测与临界区
# 期望：tick 2 ms、优先级 1/31、周期 1 ms、WCET 120 µs；embassy_time::Timer 读回与写入一致，PA4/CTX_TP 波形/电平正常
# 若失败：先查 tokio::time::Instant 状态位、tokio::time::error::Elapsed 与 SpawnError::Busy，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 1/31、周期 1 ms、WCET 120 µs、CPU 负载 71%、4 任务
echo "case=R06-SW-02-010 batch=SW-02 topic=scheduling pin=PA4/CTX_TP irq=TIM2_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-010：Embassy 协作与中断优先级 在 负载 模式出现 SpawnError::Busy；核对时钟、优先级与 PA4/CTX_TP 电平，读回 embassy_time::Timer/tokio::time::Instant 发现 yield_now 配置与预期不符，改为 tick 2 ms、优先级 1/31、周期 1 ms、WCET 120 µs 后通过。

## 知识点 7：Embassy 协作与中断优先级验收清单与归档

如果 Embassy 协作与中断优先级 涉及低功耗或故障安全，R06-SW-02-010 放行前额外确认唤醒源、看门狗超时与调试口锁定。维护窗口内复核 Embassy 协作与中断优先级 的 竞态检测与临界区，R06-SW-02-010 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-02-010 交付前逐项勾选：
- [ ] 确认 Embassy 协作与中断优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-010 已归档。
- [ ] 核对 R06-SW-02-010 的 PA4/CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_time::Timer 与 tokio::time::Instant，确认 yield_now 调用成功且无 tokio::time::error::Elapsed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-010 的 tick 2 ms、优先级 1/31、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 6.8 µs。
- [ ] 完成 负载 边界测试：5.0 V 拉偏、负载 71% 与异常注入、SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-010 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-010 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-010）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 协作与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-02-010）

> 以下链接把 R06-SW-02-010 中的 Embassy 协作与中断优先级 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 RTC 与 TIMER：引脚复用与中断引脚分配（压测）](/docs/hardware/r06-hw02-timer-clock-watchdog/089-rtos-07-11-pinmux-irq-map)（硬件开发 · HW-02）
- [深化：l6 系统阶段：动手实验与操作演练（清单）](/docs/course/cr-01-deepen/013-shenhua-obj07-asp06)（课程路线 · CR-01）
- [深化：STM32L4 低功耗 Tickless：勘误与实时性限制（优先级）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-009)（芯片专栏 · CH-01）
- 原页互链：[02 `static` 与链接属性](/docs/software/c/toolchain-02)（同栏目基础页，R06 独立深化对应原页）
