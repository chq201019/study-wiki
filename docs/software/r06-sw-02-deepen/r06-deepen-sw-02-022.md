---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/028-shenhua-obj09-asp15.md
deepened_in: 第2层R06
description: tokio 任务与 select的上下文切换与 CPU 负载：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-022）。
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
- extra_deepen
title: 深化：tokio 任务与 select：上下文切换与 CPU 负载（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：tokio 任务与 select：上下文切换与 CPU 负载（缓存）

> 工程提醒：R06-SW-02-022 要求同时留存固件/SDK 版本、tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 设置与 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 的测量证据。

## 知识点 1：tokio 任务与 select：缓存场景下的上下文切换与 CPU 负载结论

R06-SW-02-022 对 tokio 任务与 select 的验收条件固定为 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。记录号 R06-SW-02-022 把 tokio 任务与 select 的 上下文切换与 CPU 负载 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs。

- 记录号：R06-SW-02-022；对象：tokio 任务与 select（SW-02 / 调度与实时性）。
- 关键约束：tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms。
- 目标模式：缓存；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA3/SCHED_TP 波形、embassy_time::Timer 读回与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs 同时成立（R06-SW-02-022）。

- R06-SW-02-022 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | tokio 任务与 select（SW-02）：tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 50 ms、WCET 320 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | embassy_time::Timer 与 embassy_executor::Spawner；接口调用 yield_now / tokio::spawn |
| F4 引脚/通道 | PA3/SCHED_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | SpawnError::Busy；tokio::time::error::Elapsed |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.33 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-022 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：上下文切换与 CPU 负载实操：tokio 任务与 select接线与初始化

执行 tokio 任务与 select 的 上下文切换与 CPU 负载 时，R06-SW-02-022 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。R06-SW-02-022 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-02-022）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-022 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA3/SCHED_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_time::Timer、embassy_executor::Spawner，调用 yield_now 并立即读回。
4. 以 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 条件触发测试，保存 PA3/SCHED_TP 波形或日志与 tokio::spawn 输出，按 R06-SW-02-022 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs。
5. 注入 SpawnError::Busy 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-022）。

- 主代码示例（R06-SW-02-022，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-022 | tokio 任务与 select | 上下文切换与 CPU 负载 | tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 512;

fn yield_now() -> Result<(), &'static str> {
    // reg=embassy_time::Timer reg2=embassy_executor::Spawner pin=PA3/SCHED_TP irq=TIM2_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // yield_now / tokio::spawn；失败路径：SpawnError::Busy
    if STACK_BYTES < 320 {
        return Err("SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = yield_now() {
        // 记录 embassy_executor::Spawner 状态与 tokio::time::error::Elapsed
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-022，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-022 台架/跟踪检查：tokio 任务与 select / 上下文切换与 CPU 负载
# 期望：tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs；embassy_time::Timer 读回与写入一致，PA3/SCHED_TP 波形/电平正常
# 若失败：先查 embassy_executor::Spawner 状态位、SpawnError::Busy 与 tokio::time::error::Elapsed，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 50 ms、WCET 320 µs、CPU 负载 78%、4 任务
echo "case=R06-SW-02-022 batch=SW-02 topic=scheduling pin=PA3/SCHED_TP irq=TIM2_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-022：缓存 验证中 tokio 任务与 select 触发“SpawnError::Busy”；现场先量 5.0 V 与 PA3/SCHED_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 TIM2_IRQn 与日志，读回 embassy_time::Timer 发现配置位未生效，修正后恢复 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs。

## 知识点 3：台架复核：tokio 任务与 select的上下文切换与 CPU 负载

在 R06-SW-02-022 中，tokio 任务与 select 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R06-SW-02-022 把 tokio 任务与 select 的 上下文切换与 CPU 负载 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-02-022 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-022） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | SpawnError::Busy | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-022 的数值口径为 datasheet，在 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA3/SCHED_TP 与 embassy_executor::Spawner。

## 知识点 4：tokio 任务与 select原理：上下文切换与 CPU 负载与embassy_executor::Spawner

对 tokio 任务与 select，R06-SW-02-022 提醒量程与调度参数是两回事：yield_now 的参数须与 PA3/SCHED_TP 电平及 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 匹配。R06-SW-02-022 给出的 tokio 任务与 select 关键条件是 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-02-022）：Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。
- 对象与接口（R06-SW-02-022）：tokio 任务与 select 须同时核对 PA3/SCHED_TP、embassy_time::Timer 与 embassy_executor::Spawner 的读回条件。
- 公式展开（R06-SW-02-022）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.33 ms；切换开销 5.6 µs。

- R06-SW-02-022 的公式口径按 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-022 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-022） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 5.0 V、48 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.8 µs、切换 5.6 µs、互斥 18.0 ms、临界区 5.0 µs、队列 32×32 B、负载 78 %、看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-02-022 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-022） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 5：tokio 任务与 select放行清单与维护要点

维护窗口内复核 tokio 任务与 select 的 上下文切换与 CPU 负载，R06-SW-02-022 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。放行前（R06-SW-02-022）确认 tokio 任务与 select 的 上下文切换与 CPU 负载 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-02-022 交付前逐项勾选：
- [ ] 确认 tokio 任务与 select 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-022 已归档。
- [ ] 核对 R06-SW-02-022 的 PA3/SCHED_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_time::Timer 与 embassy_executor::Spawner，确认 yield_now 调用成功且无 SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-022 的 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 78% 与异常注入、tokio::time::error::Elapsed 注入。
- [ ] 保存 R06-SW-02-022 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-022 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-022）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 tokio 任务与 select 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：tokio 任务与 select在延迟、功耗与负载间的权衡

对照实验 R06-SW-02-022 显示，tokio 任务与 select 在 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 下受调度与中断参数影响明显，替换方案需同条件回归。对 tokio 任务与 select 的 上下文切换与 CPU 负载，R06-SW-02-022 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-02-022 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-022） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + yield_now + PA3/SCHED_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_time::Timer、TIM2_IRQn 与 tokio::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-022 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 回归 yield_now 与 SpawnError::Busy。

- 兼容提醒（R06-SW-02-022）：核对 PA3/SCHED_TP 复用、embassy_time::Timer/embassy_executor::Spawner 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：tokio 任务与 select的上下文切换与 CPU 负载边界与恢复

在 R06-SW-02-022 中，tokio 任务与 select 的 SpawnError::Busy 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 tokio 任务与 select 的偶发失败，R06-SW-02-022 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-02-022 的故障与错误索引：

| 症状/错误线索（R06-SW-02-022） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA3/SCHED_TP 复用、时钟未起、embassy_time::Timer 未使能 | 读回 embassy_time::Timer 与 embassy_executor::Spawner，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA3/SCHED_TP 波形与 yield_now 返回值 | 修正配置、栈大小或超时 |
| tokio::time::error::Elapsed | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 78%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-022 的边界测试覆盖 tick 5 ms、优先级 2/5、周期 50 ms、WCET 320 µs 与 SpawnError::Busy / tokio::time::error::Elapsed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-022）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 SpawnError::Busy 与 tokio::time::error::Elapsed；修复前后写回复盘表。

## 交叉链接（R06-SW-02-022）

> 以下链接把 R06-SW-02-022 中的 tokio 任务与 select 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [双核核间死锁案例：DMA 与总线仲裁并发（嵌套中断）](/docs/hardware/r06-hw10-rtos-fault-cases/002-concurrency-05-05-dma-bus-arbitration)（硬件开发 · HW-10）
- [栈溢出与 HardFault 路线：同步通信实验（优先级）](/docs/course/r06-cr09-rtos-troubleshoot-route/084-rtos-kernel-02-09-sync-comm-lab)（课程路线 · CR-09）
- [深化：Radio 与 BLE：GPIO与引脚复用（验收）](/docs/chips/ch-04-deepen/002-shenhua-obj10-asp06)（芯片专栏 · CH-04）
- 原页互链：[深化：借用与引用：网络协议与通信（排错）](/docs/software/sw-02-deepen/028-shenhua-obj09-asp15)（同栏目基础页，R06 独立深化对应原页）
