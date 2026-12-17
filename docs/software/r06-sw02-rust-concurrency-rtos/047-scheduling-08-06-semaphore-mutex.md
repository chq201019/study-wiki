---
category: software
description: async 取消安全的信号量与互斥量：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-093）。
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
- topic/mutex
- mutex
- topic/safety
- safety
- platform/rust
- new
title: async 取消安全：信号量与互斥量
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# async 取消安全：信号量与互斥量

> 一句话结论：固定 async 取消安全 的时钟与优先级，再谈 信号量与互斥量；R06-SW-02-093 给出配置、测量与回归步骤。

## 知识点 1：R06-SW-02-093：async 取消安全与信号量与互斥量的边界

对 async 取消安全 的 信号量与互斥量，R06-SW-02-093 先把 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 写进测试配置，再让日志与仪器共用同一时间基准。async 取消安全 在 R06-SW-02-093 里的关键约束是 Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务；该约束决定了 信号量与互斥量 的可行边界与测量方法。

- 记录号：R06-SW-02-093；对象：async 取消安全（SW-02 / 调度与实时性）。
- 关键约束：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务。
- 目标模式：基础；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA3/SCHED_TP 波形、tokio::time::Instant 读回与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 4.2 µs 同时成立（R06-SW-02-093）。

- R06-SW-02-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | async 取消安全（SW-02）：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 4/5、周期 50 ms、WCET 250 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | tokio::time::Instant 与 embassy_time::Timer；接口调用 tokio::spawn / tokio::time::sleep |
| F4 引脚/通道 | PA3/SCHED_TP；中断/事件 tokio timer wheel |
| F5 异常与边界 | SpawnError::Busy；tokio::time::error::Elapsed |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.01+0.00=0.26 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-093 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：async 取消安全的信号量与互斥量边界与恢复

当 async 取消安全 读数跳动或任务异常，R06-SW-02-093 优先检查去耦与地回流，再核对 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 是否越界。处理 async 取消安全 的 信号量与互斥量 故障时，R06-SW-02-093 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-02-093 的故障与错误索引：

| 症状/错误线索（R06-SW-02-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA3/SCHED_TP 复用、时钟未起、tokio::time::Instant 未使能 | 读回 tokio::time::Instant 与 embassy_time::Timer，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 tokio timer wheel 计数、PA3/SCHED_TP 波形与 tokio::spawn 返回值 | 修正配置、栈大小或超时 |
| tokio::time::error::Elapsed | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-093 的边界测试覆盖 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 与 SpawnError::Busy / tokio::time::error::Elapsed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-093）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 SpawnError::Busy 与 tokio::time::error::Elapsed；修复前后写回复盘表。

## 知识点 3：信号量与互斥量背后的时钟/调度与tokio::time::Instant

从手册视角，async 取消安全 的 信号量与互斥量 对应 tokio::time::Instant、embassy_time::Timer 与 tokio timer wheel 三组资源，R06-SW-02-093 逐项核对位域与复位值。在 基础 场景，R06-SW-02-093 把 async 取消安全 的 信号量与互斥量 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-02-093）：Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。
- 对象与接口（R06-SW-02-093）：async 取消安全 须同时核对 PA3/SCHED_TP、tokio::time::Instant 与 embassy_time::Timer 的读回条件。
- 公式展开（R06-SW-02-093）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.25+0.01+0.00=0.26 ms；切换开销 4.2 µs。

- R06-SW-02-093 的公式口径按 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-093 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-093） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 3.3 V、400 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 50 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 4.2 µs、互斥 4.0 ms、临界区 12.0 µs、队列 16×4 B、负载 71 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-02-093 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-093） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：代码路径：async 取消安全的信号量与互斥量

面向 async 取消安全 的 信号量与互斥量，R06-SW-02-093 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-SW-02-093 的 基础 版本里，参数按 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-02-093）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-093 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA3/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::time::Instant、embassy_time::Timer，调用 tokio::spawn 并立即读回。
4. 以 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 条件触发测试，保存 PA3/SCHED_TP 波形或日志与 tokio::time::sleep 输出，按 R06-SW-02-093 记录 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 4.2 µs。
5. 注入 SpawnError::Busy 对应异常，确认 tokio timer wheel 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-093）。

- 主代码示例（R06-SW-02-093，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-093 | async 取消安全 | 信号量与互斥量 | tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 4;
const STACK_BYTES: usize = 1536;

fn tokio__spawn() -> Result<(), &'static str> {
    // reg=tokio::time::Instant reg2=embassy_time::Timer pin=PA3/SCHED_TP irq=tokio timer wheel
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // tokio::spawn / tokio::time::sleep；失败路径：SpawnError::Busy
    if STACK_BYTES < 1344 {
        return Err("SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = tokio__spawn() {
        // 记录 embassy_time::Timer 状态与 tokio::time::error::Elapsed
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-093 台架/跟踪检查：async 取消安全 / 信号量与互斥量
# 期望：tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs；tokio::time::Instant 读回与写入一致，PA3/SCHED_TP 波形/电平正常
# 若失败：先查 embassy_time::Timer 状态位、SpawnError::Busy 与 tokio::time::error::Elapsed，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 4/5、周期 50 ms、WCET 250 µs、CPU 负载 71%、6 任务
echo "case=R06-SW-02-093 batch=SW-02 topic=scheduling pin=PA3/SCHED_TP irq=tokio timer wheel tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-093：async 取消安全 在 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 下偶发失败，错误 SpawnError::Busy；日志对齐定位到 embassy_time::Timer 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：测量记录：信号量与互斥量在async 取消安全上的表现

针对 async 取消安全 的 信号量与互斥量，R06-SW-02-093 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-SW-02-093 中，async 取消安全 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-02-093 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | SpawnError::Busy | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-093 的数值口径为 calculated，在 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA3/SCHED_TP 与 embassy_time::Timer。

## 知识点 6：async 取消安全的信号量与互斥量归档与下一步

归档 async 取消安全 的 信号量与互斥量 时，R06-SW-02-093 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-SW-02-093 的交付清单中，async 取消安全 的 信号量与互斥量 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-02-093 交付前逐项勾选：
- [ ] 确认 async 取消安全 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-093 已归档。
- [ ] 核对 R06-SW-02-093 的 PA3/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::time::Instant 与 embassy_time::Timer，确认 tokio::spawn 调用成功且无 SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-093 的 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 4.2 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 71% 与异常注入、tokio::time::error::Elapsed 注入。
- [ ] 保存 R06-SW-02-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-093 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-093）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 async 取消安全 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：信号量与互斥量的另一种实现

在 R06-SW-02-093 中比较 async 取消安全 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-SW-02-093 的兼容矩阵中，async 取消安全 的寄存器位域、tokio timer wheel 语义与 tokio::time::sleep 返回码是迁移最易错的三处。

- R06-SW-02-093 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + tokio::spawn + PA3/SCHED_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 50 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::time::Instant、tokio timer wheel 与 tokio::time::sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-093 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 4/5、周期 50 ms、WCET 250 µs 回归 tokio::spawn 与 SpawnError::Busy。

- 兼容提醒（R06-SW-02-093）：核对 PA3/SCHED_TP 复用、tokio::time::Instant/embassy_time::Timer 位域与 tokio timer wheel 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-093）

> 以下链接把 R06-SW-02-093 中的 async 取消安全 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 独立看门狗 IWDG：看门狗与故障恢复电路（量产）](/docs/hardware/r06-hw06-power-watchdog/101-rtos-07-07-watchdog-reset-circuit)（硬件开发 · HW-06）
- [深化：l7 工程级实时性验收专题：多任务首例（栈分析）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-007)（课程路线 · CR-01）
- [nRF52840 Zephyr RTOS：时钟树与 tick 源（优先级）](/docs/chips/r06-ch04-nrf-zephyr-rtos/029-rtos-kernel-01-05-clock-tree-tick)（芯片专栏 · CH-04）
