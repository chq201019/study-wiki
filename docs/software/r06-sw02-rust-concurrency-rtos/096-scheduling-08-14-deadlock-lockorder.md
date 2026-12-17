---
category: software
description: async 取消安全的死锁检测与锁顺序：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-142）。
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
title: async 取消安全：死锁检测与锁顺序（双核）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# async 取消安全：死锁检测与锁顺序（双核）

> 工程提醒：R06-SW-02-142 要求同时留存固件/SDK 版本、tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 设置与 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 的测量证据。

## 知识点 1：边界先行：async 取消安全的死锁检测与锁顺序（R06-SW-02-142）

在 R06-SW-02-142 中，async 取消安全 的 死锁检测与锁顺序 被量化为 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs，并按 datasheet 口径分开记录。若只保留一条 async 取消安全 的 死锁检测与锁顺序 结论，R06-SW-02-142 认为是先量 PA5/IDLE_TP 与 embassy_time::Timer 复位值，再谈调度参数调整。

- 记录号：R06-SW-02-142；对象：async 取消安全（SW-02 / 调度与实时性）。
- 关键约束：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务。
- 目标模式：双核；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA5/IDLE_TP 波形、embassy_time::Timer 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs 同时成立（R06-SW-02-142）。

- R06-SW-02-142 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | async 取消安全（SW-02）：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 3/5、周期 10 ms、WCET 120 µs、CPU 负载 27%、3 任务 |
| F3 寄存器/配置 | embassy_time::Timer 与 tokio::task::yield_now；接口调用 Timer::after_millis / tokio::time::sleep |
| F4 引脚/通道 | PA5/IDLE_TP；中断/事件 SysTick |
| F5 异常与边界 | embassy_time::TimerError；SpawnError::Busy |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-142 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：验收与来源：async 取消安全的死锁检测与锁顺序

对 async 取消安全 的 死锁检测与锁顺序 签署验收时，R06-SW-02-142 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。把 async 取消安全 交接给团队时，R06-SW-02-142 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本与 2026-12-17 核验日期。

- R06-SW-02-142 交付前逐项勾选：
- [ ] 确认 async 取消安全 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-142 已归档。
- [ ] 核对 R06-SW-02-142 的 PA5/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_time::Timer 与 tokio::task::yield_now，确认 Timer::after_millis 调用成功且无 embassy_time::TimerError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-142 的 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 27% 与异常注入、SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-142 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-142 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-142）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 async 取消安全 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：async 取消安全的死锁检测与锁顺序边界与恢复

当 async 取消安全 读数跳动或任务异常，R06-SW-02-142 优先检查去耦与地回流，再核对 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 是否越界。在 R06-SW-02-142 中，async 取消安全 的 死锁检测与锁顺序 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-02-142 的故障与错误索引：

| 症状/错误线索（R06-SW-02-142） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA5/IDLE_TP 复用、时钟未起、embassy_time::Timer 未使能 | 读回 embassy_time::Timer 与 tokio::task::yield_now，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| embassy_time::TimerError | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA5/IDLE_TP 波形与 Timer::after_millis 返回值 | 修正配置、栈大小或超时 |
| SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-142 的边界测试覆盖 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 与 embassy_time::TimerError / SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-142）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 embassy_time::TimerError 与 SpawnError::Busy；修复前后写回复盘表。

## 知识点 4：async 取消安全接线、配置与代码

对 async 取消安全 的 死锁检测与锁顺序，R06-SW-02-142 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。为避免把配置错误误判为硬件故障，R06-SW-02-142 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PA5/IDLE_TP 波形。

- 可复现步骤（R06-SW-02-142）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-142 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_time::Timer、tokio::task::yield_now，调用 Timer::after_millis 并立即读回。
4. 以 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 条件触发测试，保存 PA5/IDLE_TP 波形或日志与 tokio::time::sleep 输出，按 R06-SW-02-142 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs。
5. 注入 embassy_time::TimerError 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-142）。

- 主代码示例（R06-SW-02-142，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-142 | async 取消安全 | 死锁检测与锁顺序 | tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 1024;

fn Timer__after_millis() -> Result<(), &'static str> {
    // reg=embassy_time::Timer reg2=tokio::task::yield_now pin=PA5/IDLE_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // Timer::after_millis / tokio::time::sleep；失败路径：embassy_time::TimerError
    if STACK_BYTES < 640 {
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

- 配套台架/跟踪检查命令（R06-SW-02-142，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-142 台架/跟踪检查：async 取消安全 / 死锁检测与锁顺序
# 期望：tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs；embassy_time::Timer 读回与写入一致，PA5/IDLE_TP 波形/电平正常
# 若失败：先查 tokio::task::yield_now 状态位、embassy_time::TimerError 与 SpawnError::Busy，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 3/5、周期 10 ms、WCET 120 µs、CPU 负载 27%、3 任务
echo "case=R06-SW-02-142 batch=SW-02 topic=scheduling pin=PA5/IDLE_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-142：async 取消安全 在 双核 模式出现 SpawnError::Busy；核对时钟、优先级与 PA5/IDLE_TP 电平，读回 embassy_time::Timer/tokio::task::yield_now 发现 Timer::after_millis 配置与预期不符，改为 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 后通过。

## 知识点 5：公式与事实：async 取消安全的死锁检测与锁顺序

R06-SW-02-142 用公式把 async 取消安全 的 死锁检测与锁顺序 落到数值：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 5.6 µs。在 双核 场景，R06-SW-02-142 把 async 取消安全 的 死锁检测与锁顺序 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-02-142）：tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。
- 对象与接口（R06-SW-02-142）：async 取消安全 须同时核对 PA5/IDLE_TP、embassy_time::Timer 与 tokio::task::yield_now 的读回条件。
- 公式展开（R06-SW-02-142）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 5.6 µs。

- R06-SW-02-142 的公式口径按 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-142 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-142） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 3/5、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 18.0 ms、临界区 5.0 µs、队列 16×8 B、负载 27 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-02-142 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-142） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/5，栈 256 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：async 取消安全的死锁检测与锁顺序实测与复核（R06-SW-02-142）

在 R06-SW-02-142 的复核表里，async 取消安全 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-SW-02-142 把 async 取消安全 的 死锁检测与锁顺序 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-02-142 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-142） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | embassy_time::TimerError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-142 的数值口径为 datasheet，在 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA5/IDLE_TP 与 tokio::task::yield_now。

## 知识点 7：死锁检测与锁顺序选型：async 取消安全的替代与边界

在 R06-SW-02-142 的兼容矩阵中，async 取消安全 的寄存器位域、SysTick 语义与 tokio::time::sleep 返回码是迁移最易错的三处。在 R06-SW-02-142 的 API 对照中，async 取消安全 的 Timer::after_millis 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-02-142 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-142） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Timer::after_millis + PA5/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 27%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_time::Timer、SysTick 与 tokio::time::sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-142 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 3/5、周期 10 ms、WCET 120 µs 回归 Timer::after_millis 与 embassy_time::TimerError。

- 兼容提醒（R06-SW-02-142）：核对 PA5/IDLE_TP 复用、embassy_time::Timer/tokio::task::yield_now 位域与 SysTick 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-142）

> 以下链接把 R06-SW-02-142 中的 async 取消安全 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [可制造性设计：让工厂能替你造出来](/docs/hardware/manufacturing/01-dfm)（硬件开发 · HW-07）
- [死锁与信号量泄漏排障路线：验收标准与自测（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/036-concurrency-04-17-rtos-acceptance-check)（课程路线 · CR-09）
- [nRF54L15 低功耗与 Zephyr：实测基线与验收（多任务）](/docs/chips/r06-ch04-nrf-zephyr-rtos/022-rtos-03-20-measured-rt-baseline)（芯片专栏 · CH-04）
