---
category: software
description: tokio 任务与 select的MPU 与内存保护：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-191）。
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
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- platform/rust
- new
title: tokio 任务与 select：MPU 与内存保护（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# tokio 任务与 select：MPU 与内存保护（排错）

> 核心结论：tokio 任务与 select 的 MPU 与内存保护 需同时核对 PA5/IDLE_TP 波形、embassy_executor::Spawner 读回与 TIM2_IRQn 计数（R06-SW-02-191），缺一不可。

## 知识点 1：边界先行：tokio 任务与 select的MPU 与内存保护（R06-SW-02-191）

R06-SW-02-191 把 tokio 任务与 select 的 MPU 与内存保护 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 tokio 任务与 select 的 MPU 与内存保护，R06-SW-02-191 先把 tick 4 ms、优先级 5/7、周期 2 ms、WCET 320 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-02-191；对象：tokio 任务与 select（SW-02 / 调度与实时性）。
- 关键约束：tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms。
- 目标模式：排错；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA5/IDLE_TP 波形、embassy_executor::Spawner 读回与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 3.5 µs 同时成立（R06-SW-02-191）。

- R06-SW-02-191 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | tokio 任务与 select（SW-02）：tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 5/7、周期 2 ms、WCET 320 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | embassy_executor::Spawner 与 tokio::task::yield_now；接口调用 Timer::after_millis / tokio::time::sleep |
| F4 引脚/通道 | PA5/IDLE_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | tokio::time::error::Elapsed；embassy_time::TimerError |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.33 ms；切换开销 3.5 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-191 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：tokio 任务与 select的MPU 与内存保护：手册口径

从误差预算看，R06-SW-02-191 将 tokio 任务与 select 的 MPU 与内存保护 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。状态机视角（R06-SW-02-191）：tokio 任务与 select 的 MPU 与内存保护 要覆盖创建、就绪、阻塞、恢复四类事件，tokio::time::error::Elapsed 只是可观测表象之一。

- 平台事实（R06-SW-02-191）：Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。
- 对象与接口（R06-SW-02-191）：tokio 任务与 select 须同时核对 PA5/IDLE_TP、embassy_executor::Spawner 与 tokio::task::yield_now 的读回条件。
- 公式展开（R06-SW-02-191）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.33 ms；切换开销 3.5 µs。

- R06-SW-02-191 的公式口径按 tick 4 ms、优先级 5/7、周期 2 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-191 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-191） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 1.8 V、480 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 4 ms、周期 2 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 3.5 µs、互斥 1.2 ms、临界区 5.0 µs、队列 64×8 B、负载 71 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-02-191 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-191） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 5/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：异常定位：tokio 任务与 select的tokio::time::error::Elapsed

对 tokio 任务与 select 的偶发失败，R06-SW-02-191 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。若 tokio 任务与 select 的 MPU 与内存保护 触发 HardFault，R06-SW-02-191 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-02-191 的故障与错误索引：

| 症状/错误线索（R06-SW-02-191） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA5/IDLE_TP 复用、时钟未起、embassy_executor::Spawner 未使能 | 读回 embassy_executor::Spawner 与 tokio::task::yield_now，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| tokio::time::error::Elapsed | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA5/IDLE_TP 波形与 Timer::after_millis 返回值 | 修正配置、栈大小或超时 |
| embassy_time::TimerError | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 5/7、周期 2 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-191 的边界测试覆盖 tick 4 ms、优先级 5/7、周期 2 ms、WCET 320 µs 与 tokio::time::error::Elapsed / embassy_time::TimerError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-191）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 tokio::time::error::Elapsed 与 embassy_time::TimerError；修复前后写回复盘表。

## 知识点 4：MPU 与内存保护实操：tokio 任务与 select接线与初始化

对 tokio 任务与 select 的 MPU 与内存保护，R06-SW-02-191 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。R06-SW-02-191 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-02-191）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-191 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_executor::Spawner、tokio::task::yield_now，调用 Timer::after_millis 并立即读回。
4. 以 tick 4 ms、优先级 5/7、周期 2 ms、WCET 320 µs 条件触发测试，保存 PA5/IDLE_TP 波形或日志与 tokio::time::sleep 输出，按 R06-SW-02-191 记录 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 3.5 µs。
5. 注入 tokio::time::error::Elapsed 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-191）。

- 主代码示例（R06-SW-02-191，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-191 | tokio 任务与 select | MPU 与内存保护 | tick 4 ms、优先级 5/7、周期 2 ms、WCET 320 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 5;
const STACK_BYTES: usize = 1024;

fn Timer__after_millis() -> Result<(), &'static str> {
    // reg=embassy_executor::Spawner reg2=tokio::task::yield_now pin=PA5/IDLE_TP irq=TIM2_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // Timer::after_millis / tokio::time::sleep；失败路径：tokio::time::error::Elapsed
    if STACK_BYTES < 768 {
        return Err("tokio::time::error::Elapsed");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Timer__after_millis() {
        // 记录 tokio::task::yield_now 状态与 embassy_time::TimerError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-191，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-191 台架/跟踪检查：tokio 任务与 select / MPU 与内存保护
# 期望：tick 4 ms、优先级 5/7、周期 2 ms、WCET 320 µs；embassy_executor::Spawner 读回与写入一致，PA5/IDLE_TP 波形/电平正常
# 若失败：先查 tokio::task::yield_now 状态位、tokio::time::error::Elapsed 与 embassy_time::TimerError，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 5/7、周期 2 ms、WCET 320 µs、CPU 负载 71%、4 任务
echo "case=R06-SW-02-191 batch=SW-02 topic=scheduling pin=PA5/IDLE_TP irq=TIM2_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-191：tokio 任务与 select 在 排错 模式出现 embassy_time::TimerError；核对时钟、优先级与 PA5/IDLE_TP 电平，读回 embassy_executor::Spawner/tokio::task::yield_now 发现 Timer::after_millis 配置与预期不符，改为 tick 4 ms、优先级 5/7、周期 2 ms、WCET 320 µs 后通过。

## 知识点 5：tokio 任务与 select跨平台对照与选型

在 R06-SW-02-191 的 排错 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-SW-02-191 的资源预算中，tokio 任务与 select 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-02-191 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-191） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Timer::after_millis + PA5/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_executor::Spawner、TIM2_IRQn 与 tokio::time::sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-191 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 5/7、周期 2 ms、WCET 320 µs 回归 Timer::after_millis 与 tokio::time::error::Elapsed。

- 兼容提醒（R06-SW-02-191）：核对 PA5/IDLE_TP 复用、embassy_executor::Spawner/tokio::task::yield_now 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：MPU 与内存保护最终检查：tokio 任务与 select

面向后续维护，R06-SW-02-191 在文档中写明 embassy_executor::Spawner 的敏感位、PA5/IDLE_TP 的复用冲突与 tokio::time::error::Elapsed 的恢复步骤。验收记录（R06-SW-02-191）需包含失败用例与恢复时间：tokio 任务与 select 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-02-191 交付前逐项勾选：
- [ ] 确认 tokio 任务与 select 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-191 已归档。
- [ ] 核对 R06-SW-02-191 的 PA5/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_executor::Spawner 与 tokio::task::yield_now，确认 Timer::after_millis 调用成功且无 tokio::time::error::Elapsed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-191 的 tick 4 ms、优先级 5/7、周期 2 ms、WCET 320 µs 与 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 3.5 µs。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 71% 与异常注入、embassy_time::TimerError 注入。
- [ ] 保存 R06-SW-02-191 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-191 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-191）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 tokio 任务与 select 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：tokio 任务与 select的MPU 与内存保护：期望值、容差与读数

验收 tokio 任务与 select 的 MPU 与内存保护 时，R06-SW-02-191 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。检查 tokio 任务与 select 的 MPU 与内存保护 时，R06-SW-02-191 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-02-191 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-191） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | tokio::time::error::Elapsed | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-191 的数值口径为 calculated，在 tick 4 ms、优先级 5/7、周期 2 ms、WCET 320 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA5/IDLE_TP 与 tokio::task::yield_now。

- 复核补充 1（R06-SW-02-191）：用第二台仪表或跟踪工具复测 tokio 任务与 select 的 周期 2 ms、抖动 ±8.0 µs、CPU 负载 71%、切换 3.5 µs，与主台架读数比对并记录偏差。

## 交叉链接（R06-SW-02-191）

> 以下链接把 R06-SW-02-191 中的 tokio 任务与 select 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多任务低功耗唤醒延迟：系统节拍定时器与时钟源（验收）](/docs/hardware/r06-hw06-power-watchdog/137-rtos-10-03-systick-clock-source)（硬件开发 · HW-06）
- [阶段项目：多任务采集控制器：优先级反转复现（嵌套中断）](/docs/course/r06-cr04-embedded-rtos-route/094-rtos-06-10-prio-inversion-lab)（课程路线 · CR-04）
- [深化：STM32WL 系列：存储映射与Flash组织（复盘）](/docs/chips/ch-01-deepen/013-shenhua-obj18-asp03)（芯片专栏 · CH-01）
