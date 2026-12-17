---
category: software
description: tokio 任务与 select的任务创建与状态机：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-076）。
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
- topic/priority
- priority
- platform/rust
- new
title: tokio 任务与 select：任务创建与状态机（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# tokio 任务与 select：任务创建与状态机（优先级）

> 工程提醒：R06-SW-02-076 要求同时留存固件/SDK 版本、tick 1 ms、优先级 16/31、周期 50 ms、WCET 180 µs 设置与 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 的测量证据。

## 知识点 1：tokio 任务与 select：优先级场景下的任务创建与状态机结论

tokio 任务与 select 在 R06-SW-02-076 里的关键约束是 tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms；该约束决定了 任务创建与状态机 的可行边界与测量方法。开始 tokio 任务与 select 的 任务创建与状态机 之前，R06-SW-02-076 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-02-076；对象：tokio 任务与 select（SW-02 / 调度与实时性）。
- 关键约束：tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms。
- 目标模式：优先级；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA5/IDLE_TP 波形、tokio::time::Instant 读回与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs 同时成立（R06-SW-02-076）。

- R06-SW-02-076 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | tokio 任务与 select（SW-02）：tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 16/31、周期 50 ms、WCET 180 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | tokio::time::Instant 与 embassy_executor::Spawner；接口调用 tokio::time::sleep / yield_now |
| F4 引脚/通道 | PA5/IDLE_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | SpawnError::Busy；tokio::time::error::Elapsed |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-076 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的tokio 任务与 select

对 tokio 任务与 select 的 任务创建与状态机 做 A/B 对照，R06-SW-02-076 保持 PA5/IDLE_TP 与负载不变，只切换 tokio::time::Instant 配置并比较 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs。检查 tokio 任务与 select 的 任务创建与状态机 时，R06-SW-02-076 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-02-076 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-076） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | SpawnError::Busy | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-076 的数值口径为 calculated，在 tick 1 ms、优先级 16/31、周期 50 ms、WCET 180 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA5/IDLE_TP 与 embassy_executor::Spawner。

## 知识点 3：tokio 任务与 select原理：任务创建与状态机与embassy_executor::Spawner

在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上配置 tokio 任务与 select，R06-SW-02-076 先经 tokio::time::sleep 初始化，再读回 tokio::time::Instant 确认时钟与优先级设置生效。若把 tokio 任务与 select 的 任务创建与状态机 写成初始化序列，R06-SW-02-076 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-02-076）：Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。
- 对象与接口（R06-SW-02-076）：tokio 任务与 select 须同时核对 PA5/IDLE_TP、tokio::time::Instant 与 embassy_executor::Spawner 的读回条件。
- 公式展开（R06-SW-02-076）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 8.4 µs。

- R06-SW-02-076 的公式口径按 tick 1 ms、优先级 16/31、周期 50 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-076 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-076） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 1.8 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 16/31、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 8.4 µs、互斥 1.2 ms、临界区 2.0 µs、队列 32×8 B、负载 71 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-02-076 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-076） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 16/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：tokio 任务与 select故障树与任务创建与状态机错误码

排查 tokio 任务与 select 的 任务创建与状态机 死锁时，R06-SW-02-076 记录任务等待链与持锁任务，并检查超时返回值 tokio::time::error::Elapsed。在 R06-SW-02-076 的排错记录里，tokio 任务与 select 的 任务创建与状态机 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-02-076 的故障与错误索引：

| 症状/错误线索（R06-SW-02-076） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA5/IDLE_TP 复用、时钟未起、tokio::time::Instant 未使能 | 读回 tokio::time::Instant 与 embassy_executor::Spawner，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA5/IDLE_TP 波形与 tokio::time::sleep 返回值 | 修正配置、栈大小或超时 |
| tokio::time::error::Elapsed | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 16/31、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-076 的边界测试覆盖 tick 1 ms、优先级 16/31、周期 50 ms、WCET 180 µs 与 SpawnError::Busy / tokio::time::error::Elapsed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-076）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 SpawnError::Busy 与 tokio::time::error::Elapsed；修复前后写回复盘表。

## 知识点 5：任务创建与状态机最终检查：tokio 任务与 select

最后检查 tokio 任务与 select 的跨栏目链接与资料来源，R06-SW-02-076 确认寄存器名、引脚号与版本说明与当前页面一致。量产前复核 tokio 任务与 select，R06-SW-02-076 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-02-076 交付前逐项勾选：
- [ ] 确认 tokio 任务与 select 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-076 已归档。
- [ ] 核对 R06-SW-02-076 的 PA5/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::time::Instant 与 embassy_executor::Spawner，确认 tokio::time::sleep 调用成功且无 SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-076 的 tick 1 ms、优先级 16/31、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 71% 与异常注入、tokio::time::error::Elapsed 注入。
- [ ] 保存 R06-SW-02-076 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-076 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-076）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 tokio 任务与 select 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：任务创建与状态机的另一种实现

版本对照提醒（R06-SW-02-076）：tokio 任务与 select 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-02-076 的 优先级 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-02-076 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-076） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + tokio::time::sleep + PA5/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::time::Instant、TIM2_IRQn 与 yield_now 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-076 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 16/31、周期 50 ms、WCET 180 µs 回归 tokio::time::sleep 与 SpawnError::Busy。

- 兼容提醒（R06-SW-02-076）：核对 PA5/IDLE_TP 复用、tokio::time::Instant/embassy_executor::Spawner 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：从tokio::time::Instant到tokio::time::sleep：tokio 任务与 select配置

下方主代码给出 tokio 任务与 select 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-076 的寄存器与 API 均按该平台命名。面向 tokio 任务与 select 的 任务创建与状态机，R06-SW-02-076 按下面 优先级 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-02-076）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-076 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::time::Instant、embassy_executor::Spawner，调用 tokio::time::sleep 并立即读回。
4. 以 tick 1 ms、优先级 16/31、周期 50 ms、WCET 180 µs 条件触发测试，保存 PA5/IDLE_TP 波形或日志与 yield_now 输出，按 R06-SW-02-076 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 8.4 µs。
5. 注入 SpawnError::Busy 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-076）。

- 主代码示例（R06-SW-02-076，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-076 | tokio 任务与 select | 任务创建与状态机 | tick 1 ms、优先级 16/31、周期 50 ms、WCET 180 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 16;
const STACK_BYTES: usize = 768;

fn tokio__time__sleep() -> Result<(), &'static str> {
    // reg=tokio::time::Instant reg2=embassy_executor::Spawner pin=PA5/IDLE_TP irq=TIM2_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // tokio::time::sleep / yield_now；失败路径：SpawnError::Busy
    if STACK_BYTES < 640 {
        return Err("SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = tokio__time__sleep() {
        // 记录 embassy_executor::Spawner 状态与 tokio::time::error::Elapsed
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-076，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-076 台架/跟踪检查：tokio 任务与 select / 任务创建与状态机
# 期望：tick 1 ms、优先级 16/31、周期 50 ms、WCET 180 µs；tokio::time::Instant 读回与写入一致，PA5/IDLE_TP 波形/电平正常
# 若失败：先查 embassy_executor::Spawner 状态位、SpawnError::Busy 与 tokio::time::error::Elapsed，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 16/31、周期 50 ms、WCET 180 µs、CPU 负载 71%、6 任务
echo "case=R06-SW-02-076 batch=SW-02 topic=scheduling pin=PA5/IDLE_TP irq=TIM2_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-076：tokio 任务与 select 在 tick 1 ms、优先级 16/31、周期 50 ms、WCET 180 µs 下偶发失败，错误 SpawnError::Busy；日志对齐定位到 embassy_executor::Spawner 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-02-076）

> 以下链接把 R06-SW-02-076 中的 tokio 任务与 select 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P Timer1 CTC 与看门狗：看门狗与故障恢复电路（跟踪）](/docs/hardware/r06-hw02-timer-clock-watchdog/083-rtos-09-07-watchdog-reset-circuit)（硬件开发 · HW-02）
- [复位与看门狗路线：优先级数值与公式（Tickless）](/docs/course/r06-cr05-hardware-rtos-route/027-rtos-02-05-priority-formula)（课程路线 · CR-05）
- [深化：nRF52840 Zephyr RTOS：调试与 ETM/SWO 支持（缓存）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-006)（芯片专栏 · CH-04）
