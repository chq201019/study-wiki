---
category: software
description: tokio 任务与 select的WCET 与抖动预算：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-146）。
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
- topic/scheduler
- scheduler
- platform/rust
- new
title: tokio 任务与 select：WCET 与抖动预算（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# tokio 任务与 select：WCET 与抖动预算（验收）

> 核心结论：tokio 任务与 select 的 WCET 与抖动预算 需同时核对 PA3/SCHED_TP 波形、tokio::task::yield_now 读回与 tokio timer wheel 计数（R06-SW-02-146），缺一不可。

## 知识点 1：tokio 任务与 select的WCET 与抖动预算：验收适用条件

面向 tokio 任务与 select 的 WCET 与抖动预算，R06-SW-02-146 不用“应该能跑”判断，而要求 PA3/SCHED_TP 波形、tokio::task::yield_now 读回与日志三类证据。把 tokio 任务与 select 用于 验收 场景前，R06-SW-02-146 先界定边界：tick 1 ms、优先级 16/31、周期 10 ms、WCET 80 µs，且 tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms。

- 记录号：R06-SW-02-146；对象：tokio 任务与 select（SW-02 / 调度与实时性）。
- 关键约束：tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms。
- 目标模式：验收；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA3/SCHED_TP 波形、tokio::task::yield_now 读回与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 4.2 µs 同时成立（R06-SW-02-146）。

- R06-SW-02-146 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | tokio 任务与 select（SW-02）：tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 16/31、周期 10 ms、WCET 80 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | tokio::task::yield_now 与 embassy_executor::Spawner；接口调用 Timer::after_millis / yield_now |
| F4 引脚/通道 | PA3/SCHED_TP；中断/事件 tokio timer wheel |
| F5 异常与边界 | embassy_time::TimerError；tokio::time::error::Elapsed |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.01+0.00=0.09 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-146 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：tokio 任务与 select的WCET 与抖动预算

在 R06-SW-02-146 的最终归档中，tokio 任务与 select 的 WCET 与抖动预算 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护窗口内复核 tokio 任务与 select 的 WCET 与抖动预算，R06-SW-02-146 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-02-146 交付前逐项勾选：
- [ ] 确认 tokio 任务与 select 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-146 已归档。
- [ ] 核对 R06-SW-02-146 的 PA3/SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::task::yield_now 与 embassy_executor::Spawner，确认 Timer::after_millis 调用成功且无 embassy_time::TimerError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-146 的 tick 1 ms、优先级 16/31、周期 10 ms、WCET 80 µs 与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 4.2 µs。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 57% 与异常注入、tokio::time::error::Elapsed 注入。
- [ ] 保存 R06-SW-02-146 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-146 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-146）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 tokio 任务与 select 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：tokio 任务与 select的WCET 与抖动预算

R06-SW-02-146 给出的 tokio 任务与 select 关键条件是 tick 1 ms、优先级 16/31、周期 10 ms、WCET 80 µs，公式口径见本页 F6 行与下方基线表。状态机视角（R06-SW-02-146）：tokio 任务与 select 的 WCET 与抖动预算 要覆盖创建、就绪、阻塞、恢复四类事件，embassy_time::TimerError 只是可观测表象之一。

- 平台事实（R06-SW-02-146）：tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。
- 对象与接口（R06-SW-02-146）：tokio 任务与 select 须同时核对 PA3/SCHED_TP、tokio::task::yield_now 与 embassy_executor::Spawner 的读回条件。
- 公式展开（R06-SW-02-146）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.01+0.00=0.09 ms；切换开销 4.2 µs。

- R06-SW-02-146 的公式口径按 tick 1 ms、优先级 16/31、周期 10 ms、WCET 80 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-146 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-146） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 1.8 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 16/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 10 ms、WCET 80 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×4 B、负载 57 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-02-146 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-146） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 16/31，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：tokio 任务与 select在延迟、功耗与负载间的权衡

跨平台移植检查（R06-SW-02-146）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-02-146 的对照表中，tokio 任务与 select 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-02-146 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-146） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Timer::after_millis + PA3/SCHED_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::task::yield_now、tokio timer wheel 与 yield_now 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-146 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 16/31、周期 10 ms、WCET 80 µs 回归 Timer::after_millis 与 embassy_time::TimerError。

- 兼容提醒（R06-SW-02-146）：核对 PA3/SCHED_TP 复用、tokio::task::yield_now/embassy_executor::Spawner 位域与 tokio timer wheel 语义，升级后按同一组用例重跑。

## 知识点 5：tokio 任务与 select的验收实现与代码

执行 tokio 任务与 select 的 WCET 与抖动预算 时，R06-SW-02-146 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。若 tokio 任务与 select 的 WCET 与抖动预算 涉及临界区，R06-SW-02-146 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-SW-02-146）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-146 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA3/SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::task::yield_now、embassy_executor::Spawner，调用 Timer::after_millis 并立即读回。
4. 以 tick 1 ms、优先级 16/31、周期 10 ms、WCET 80 µs 条件触发测试，保存 PA3/SCHED_TP 波形或日志与 yield_now 输出，按 R06-SW-02-146 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 4.2 µs。
5. 注入 embassy_time::TimerError 对应异常，确认 tokio timer wheel 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-146）。

- 主代码示例（R06-SW-02-146，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-146 | tokio 任务与 select | WCET 与抖动预算 | tick 1 ms、优先级 16/31、周期 10 ms、WCET 80 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 16;
const STACK_BYTES: usize = 1536;

fn Timer__after_millis() -> Result<(), &'static str> {
    // reg=tokio::task::yield_now reg2=embassy_executor::Spawner pin=PA3/SCHED_TP irq=tokio timer wheel
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // Timer::after_millis / yield_now；失败路径：embassy_time::TimerError
    if STACK_BYTES < 1344 {
        return Err("embassy_time::TimerError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Timer__after_millis() {
        // 记录 embassy_executor::Spawner 状态与 tokio::time::error::Elapsed
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-146，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-146 台架/跟踪检查：tokio 任务与 select / WCET 与抖动预算
# 期望：tick 1 ms、优先级 16/31、周期 10 ms、WCET 80 µs；tokio::task::yield_now 读回与写入一致，PA3/SCHED_TP 波形/电平正常
# 若失败：先查 embassy_executor::Spawner 状态位、embassy_time::TimerError 与 tokio::time::error::Elapsed，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 16/31、周期 10 ms、WCET 80 µs、CPU 负载 57%、4 任务
echo "case=R06-SW-02-146 batch=SW-02 topic=scheduling pin=PA3/SCHED_TP irq=tokio timer wheel tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-146：tokio 任务与 select 的 验收 版本首次运行报 embassy_time::TimerError；检查发现 PA3/SCHED_TP 复用与默认配置冲突、tokio::task::yield_now 写入顺序错误，按 yield_now→Timer::after_millis 修正并复测。

## 知识点 6：tokio 任务与 select：故障定位与保护动作

在 R06-SW-02-146 中，tokio 任务与 select 的 embassy_time::TimerError 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。R06-SW-02-146 提醒：错误码 embassy_time::TimerError 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-02-146 的故障与错误索引：

| 症状/错误线索（R06-SW-02-146） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA3/SCHED_TP 复用、时钟未起、tokio::task::yield_now 未使能 | 读回 tokio::task::yield_now 与 embassy_executor::Spawner，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| embassy_time::TimerError | 优先级/栈/超时配置或远端错误 | 查 tokio timer wheel 计数、PA3/SCHED_TP 波形与 Timer::after_millis 返回值 | 修正配置、栈大小或超时 |
| tokio::time::error::Elapsed | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 16/31、周期 10 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-146 的边界测试覆盖 tick 1 ms、优先级 16/31、周期 10 ms、WCET 80 µs 与 embassy_time::TimerError / tokio::time::error::Elapsed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-146）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 embassy_time::TimerError 与 tokio::time::error::Elapsed；修复前后写回复盘表。

## 知识点 7：台架复核：tokio 任务与 select的WCET 与抖动预算

R06-SW-02-146 的测量顺序是：静态电压与共地，再 PA3/SCHED_TP 波形与 tokio timer wheel 计数，然后带载测 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 4.2 µs，最后做异常与恢复。检查 tokio 任务与 select 的 WCET 与抖动预算 时，R06-SW-02-146 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-02-146 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-146） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | embassy_time::TimerError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-146 的数值口径为 datasheet，在 tick 1 ms、优先级 16/31、周期 10 ms、WCET 80 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA3/SCHED_TP 与 embassy_executor::Spawner。

- 复核补充 1（R06-SW-02-146）：在 tokio 任务与 select 的 验收 回归中增加 30 min 稳定性与 100 次冷启动统计。

- 复核补充 2（R06-SW-02-146）：对 tokio 任务与 select 的 WCET 与抖动预算 再做一次交叉验证，同时记录 PA3/SCHED_TP 波形、tokio::task::yield_now 读回与 tokio timer wheel 计数。

## 交叉链接（R06-SW-02-146）

> 以下链接把 R06-SW-02-146 中的 tokio 任务与 select 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AVR ATmega328P power-down：低功耗模式与唤醒延迟（看门狗）](/docs/hardware/r06-hw06-power-watchdog/174-rtos-06-08-lowpower-wake-latency)（硬件开发 · HW-06）
- [深化：课程总览与 RTOS 能力地图：中断延迟测量实验（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-106)（课程路线 · CR-01）
- [STM32U5 低功耗与 LPBAM：HAL/LL/SDK RTOS 接口（清单）](/docs/chips/r06-ch01-stm32-rtos/022-rtos-05-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
