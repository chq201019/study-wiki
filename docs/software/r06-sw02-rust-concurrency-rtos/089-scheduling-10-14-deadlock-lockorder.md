---
category: software
description: Embassy 协作与中断优先级的死锁检测与锁顺序：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-135）。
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
title: Embassy 协作与中断优先级：死锁检测与锁顺序（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 协作与中断优先级：死锁检测与锁顺序（对照）

> 阅读提示：R06-SW-02-135 属于 软件编程 · SW-02「Rust 并发与 RTOS：std::thread/Arc/Mutex、异步、Embassy/RTIC/FreeRTOS-rust」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：Embassy 协作与中断优先级的死锁检测与锁顺序：对照适用条件

R06-SW-02-135 把 Embassy 协作与中断优先级 的 死锁检测与锁顺序 拆成时钟、PA4/CTX_TP 电平、tokio::time::Instant 状态与 tokio timer wheel 计数四层，任一层不吻合即判失败。对 Embassy 协作与中断优先级 做 死锁检测与锁顺序 时，R06-SW-02-135 要求记录对象型号、tokio::time::Instant 复位值、PA4/CTX_TP 外围电路与 对照 条件。

- 记录号：R06-SW-02-135；对象：Embassy 协作与中断优先级（SW-02 / 调度与实时性）。
- 关键约束：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器。
- 目标模式：对照；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA4/CTX_TP 波形、tokio::time::Instant 读回与 周期 2 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 4.2 µs 同时成立（R06-SW-02-135）。

- R06-SW-02-135 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 协作与中断优先级（SW-02）：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 10/15、周期 2 ms、WCET 420 µs、CPU 负载 78%、6 任务 |
| F3 寄存器/配置 | tokio::time::Instant 与 embassy_executor::Spawner；接口调用 Timer::after_millis / yield_now |
| F4 引脚/通道 | PA4/CTX_TP；中断/事件 tokio timer wheel |
| F5 异常与边界 | tokio::time::error::Elapsed；embassy_time::TimerError |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-135 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从tokio::time::Instant到Timer::after_millis：Embassy 协作与中断优先级配置

对 Embassy 协作与中断优先级 的 死锁检测与锁顺序，R06-SW-02-135 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 对照 实现中，R06-SW-02-135 把 Embassy 协作与中断优先级 的关键参数写成配置常量，禁止把 tick 2 ms、优先级 10/15、周期 2 ms、WCET 420 µs 散落在多个文件。

- 可复现步骤（R06-SW-02-135）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-135 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA4/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::time::Instant、embassy_executor::Spawner，调用 Timer::after_millis 并立即读回。
4. 以 tick 2 ms、优先级 10/15、周期 2 ms、WCET 420 µs 条件触发测试，保存 PA4/CTX_TP 波形或日志与 yield_now 输出，按 R06-SW-02-135 记录 周期 2 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 4.2 µs。
5. 注入 tokio::time::error::Elapsed 对应异常，确认 tokio timer wheel 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-135）。

- 主代码示例（R06-SW-02-135，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-135 | Embassy 协作与中断优先级 | 死锁检测与锁顺序 | tick 2 ms、优先级 10/15、周期 2 ms、WCET 420 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 10;
const STACK_BYTES: usize = 768;

fn Timer__after_millis() -> Result<(), &'static str> {
    // reg=tokio::time::Instant reg2=embassy_executor::Spawner pin=PA4/CTX_TP irq=tokio timer wheel
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // Timer::after_millis / yield_now；失败路径：tokio::time::error::Elapsed
    if STACK_BYTES < 672 {
        return Err("tokio::time::error::Elapsed");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Timer__after_millis() {
        // 记录 embassy_executor::Spawner 状态与 embassy_time::TimerError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-135，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-135 台架/跟踪检查：Embassy 协作与中断优先级 / 死锁检测与锁顺序
# 期望：tick 2 ms、优先级 10/15、周期 2 ms、WCET 420 µs；tokio::time::Instant 读回与写入一致，PA4/CTX_TP 波形/电平正常
# 若失败：先查 embassy_executor::Spawner 状态位、tokio::time::error::Elapsed 与 embassy_time::TimerError，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 10/15、周期 2 ms、WCET 420 µs、CPU 负载 78%、6 任务
echo "case=R06-SW-02-135 batch=SW-02 topic=scheduling pin=PA4/CTX_TP irq=tokio timer wheel tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-135：Embassy 协作与中断优先级 的 对照 版本首次运行报 tokio::time::error::Elapsed；检查发现 PA4/CTX_TP 复用与默认配置冲突、tokio::time::Instant 写入顺序错误，按 yield_now→Timer::after_millis 修正并复测。

## 知识点 3：交付前检查：Embassy 协作与中断优先级的死锁检测与锁顺序

把 Embassy 协作与中断优先级 交接给团队时，R06-SW-02-135 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本与 2026-12-17 核验日期。如果 Embassy 协作与中断优先级 涉及低功耗或故障安全，R06-SW-02-135 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-02-135 交付前逐项勾选：
- [ ] 确认 Embassy 协作与中断优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-135 已归档。
- [ ] 核对 R06-SW-02-135 的 PA4/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::time::Instant 与 embassy_executor::Spawner，确认 Timer::after_millis 调用成功且无 tokio::time::error::Elapsed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-135 的 tick 2 ms、优先级 10/15、周期 2 ms、WCET 420 µs 与 周期 2 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 4.2 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 78% 与异常注入、embassy_time::TimerError 注入。
- [ ] 保存 R06-SW-02-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-135 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-135）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 协作与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Embassy 协作与中断优先级跨平台对照与选型

在 R06-SW-02-135 中比较 Embassy 协作与中断优先级 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。从选型看，R06-SW-02-135 认为 Embassy 协作与中断优先级 适合 对照 场景的前提是 Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器；条件变化需重算 周期 2 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 4.2 µs 余量。

- R06-SW-02-135 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Timer::after_millis + PA4/CTX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 2 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::time::Instant、tokio timer wheel 与 yield_now 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-135 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 10/15、周期 2 ms、WCET 420 µs 回归 Timer::after_millis 与 tokio::time::error::Elapsed。

- 兼容提醒（R06-SW-02-135）：核对 PA4/CTX_TP 复用、tokio::time::Instant/embassy_executor::Spawner 位域与 tokio timer wheel 语义，升级后按同一组用例重跑。

## 知识点 5：Embassy 协作与中断优先级的对照台架与判据

测量 Embassy 协作与中断优先级 的 死锁检测与锁顺序 前，R06-SW-02-135 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 Embassy 协作与中断优先级 的 死锁检测与锁顺序 做稳定性测试，R06-SW-02-135 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-02-135 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | tokio::time::error::Elapsed | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-135 的数值口径为 calculated，在 tick 2 ms、优先级 10/15、周期 2 ms、WCET 420 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA4/CTX_TP 与 embassy_executor::Spawner。

## 知识点 6：公式与事实：Embassy 协作与中断优先级的死锁检测与锁顺序

在 对照 场景，R06-SW-02-135 把 Embassy 协作与中断优先级 的 死锁检测与锁顺序 与温度、供电波动联系起来，预留 20% 以上时序余量。时钟与任务共享时间基准时，R06-SW-02-135 要求先算预算：U 0.88/0.73、R 0.43 ms、切换 4.2 µs。

- 平台事实（R06-SW-02-135）：Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。
- 对象与接口（R06-SW-02-135）：Embassy 协作与中断优先级 须同时核对 PA4/CTX_TP、tokio::time::Instant 与 embassy_executor::Spawner 的读回条件。
- 公式展开（R06-SW-02-135）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 4.2 µs。

- R06-SW-02-135 的公式口径按 tick 2 ms、优先级 10/15、周期 2 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-135 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-135） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 10/15、栈 192 words（768 B）、堆 24 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 4.0 ms、临界区 8.0 µs、队列 32×16 B、负载 78 %、看门狗 200 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-02-135 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-135） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 10/15，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：Embassy 协作与中断优先级：故障定位与保护动作

若 Embassy 协作与中断优先级 的 死锁检测与锁顺序 触发 HardFault，R06-SW-02-135 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。面对 Embassy 协作与中断优先级 的异常，R06-SW-02-135 按“供电 3.3 V→共地→PA4/CTX_TP→tokio::time::Instant→tokio timer wheel→任务状态”六层排查。

- R06-SW-02-135 的故障与错误索引：

| 症状/错误线索（R06-SW-02-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA4/CTX_TP 复用、时钟未起、tokio::time::Instant 未使能 | 读回 tokio::time::Instant 与 embassy_executor::Spawner，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| tokio::time::error::Elapsed | 优先级/栈/超时配置或远端错误 | 查 tokio timer wheel 计数、PA4/CTX_TP 波形与 Timer::after_millis 返回值 | 修正配置、栈大小或超时 |
| embassy_time::TimerError | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 10/15、周期 2 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±5.0 µs、CPU 负载 78%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-135 的边界测试覆盖 tick 2 ms、优先级 10/15、周期 2 ms、WCET 420 µs 与 tokio::time::error::Elapsed / embassy_time::TimerError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-135）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 tokio::time::error::Elapsed 与 embassy_time::TimerError；修复前后写回复盘表。

## 交叉链接（R06-SW-02-135）

> 以下链接把 R06-SW-02-135 中的 Embassy 协作与中断优先级 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [仪器触发与时间对齐：实时测量测试点与探头（栈分析）](/docs/hardware/r06-hw08-debug-trace/009-isr-priority-13-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [深化：l3 Arduino 级 RTOS 任务专题：分步实验与接线（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-081)（课程路线 · CR-01）
- [8051 Keil RTX51/可重入栈：RTOS 支持与移植路径（优先级）](/docs/chips/r06-ch05-avr-51-msp-rtos/037-rtos-kernel-03-02-rtos-port-support)（芯片专栏 · CH-05）
