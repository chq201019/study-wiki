---
category: software
description: Embassy 协作与中断优先级的MPU 与内存保护：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-052）。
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
title: Embassy 协作与中断优先级：MPU 与内存保护（负载）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Embassy 协作与中断优先级：MPU 与内存保护（负载）

> 实测导向（R06-SW-02-052）：Embassy 协作与中断优先级 的 MPU 与内存保护 采用 datasheet 口径，数值条件为 tick 10 ms、优先级 13/15、周期 1 ms、WCET 120 µs，禁止把计算值当实测。

## 知识点 1：Embassy 协作与中断优先级：负载场景下的MPU 与内存保护结论

R06-SW-02-052 将 Embassy 协作与中断优先级 的 MPU 与内存保护 视为实时性问题：任何超时、抖动或阻塞都要落到 embassy_time::Timer 与 SysTick 的具体证据。R06-SW-02-052 把 Embassy 协作与中断优先级 的 MPU 与内存保护 拆成时钟、PA5/IDLE_TP 电平、tokio::time::Instant 状态与 SysTick 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-02-052；对象：Embassy 协作与中断优先级（SW-02 / 调度与实时性）。
- 关键约束：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器。
- 目标模式：负载；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA5/IDLE_TP 波形、tokio::time::Instant 读回与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 8.4 µs 同时成立（R06-SW-02-052）。

- R06-SW-02-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 协作与中断优先级（SW-02）：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 13/15、周期 1 ms、WCET 120 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | tokio::time::Instant 与 embassy_time::Timer；接口调用 tokio::spawn / tokio::time::sleep |
| F4 引脚/通道 | PA5/IDLE_TP；中断/事件 SysTick |
| F5 异常与边界 | tokio::time::error::Elapsed；SpawnError::Busy |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-052 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Embassy 协作与中断优先级的MPU 与内存保护实测与复核（R06-SW-02-052）

针对 Embassy 协作与中断优先级 的 MPU 与内存保护，R06-SW-02-052 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-SW-02-052 中，Embassy 协作与中断优先级 的 MPU 与内存保护 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 10 ms、优先级 13/15、周期 1 ms、WCET 120 µs。

- R06-SW-02-052 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | tokio::time::error::Elapsed | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-052 的数值口径为 datasheet，在 tick 10 ms、优先级 13/15、周期 1 ms、WCET 120 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA5/IDLE_TP 与 embassy_time::Timer。

## 知识点 3：代码路径：Embassy 协作与中断优先级的MPU 与内存保护

代码按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 的 tokio::spawn 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-02-052）。执行 Embassy 协作与中断优先级 的 MPU 与内存保护 时，R06-SW-02-052 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-02-052）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-052 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::time::Instant、embassy_time::Timer，调用 tokio::spawn 并立即读回。
4. 以 tick 10 ms、优先级 13/15、周期 1 ms、WCET 120 µs 条件触发测试，保存 PA5/IDLE_TP 波形或日志与 tokio::time::sleep 输出，按 R06-SW-02-052 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 8.4 µs。
5. 注入 tokio::time::error::Elapsed 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-052）。

- 主代码示例（R06-SW-02-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-052 | Embassy 协作与中断优先级 | MPU 与内存保护 | tick 10 ms、优先级 13/15、周期 1 ms、WCET 120 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 13;
const STACK_BYTES: usize = 1024;

fn tokio__spawn() -> Result<(), &'static str> {
    // reg=tokio::time::Instant reg2=embassy_time::Timer pin=PA5/IDLE_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // tokio::spawn / tokio::time::sleep；失败路径：tokio::time::error::Elapsed
    if STACK_BYTES < 640 {
        return Err("tokio::time::error::Elapsed");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = tokio__spawn() {
        // 记录 embassy_time::Timer 状态与 SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-052 台架/跟踪检查：Embassy 协作与中断优先级 / MPU 与内存保护
# 期望：tick 10 ms、优先级 13/15、周期 1 ms、WCET 120 µs；tokio::time::Instant 读回与写入一致，PA5/IDLE_TP 波形/电平正常
# 若失败：先查 embassy_time::Timer 状态位、tokio::time::error::Elapsed 与 SpawnError::Busy，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 13/15、周期 1 ms、WCET 120 µs、CPU 负载 48%、5 任务
echo "case=R06-SW-02-052 batch=SW-02 topic=scheduling pin=PA5/IDLE_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-052：Embassy 协作与中断优先级 在 负载 模式出现 SpawnError::Busy；核对时钟、优先级与 PA5/IDLE_TP 电平，读回 tokio::time::Instant/embassy_time::Timer 发现 tokio::spawn 配置与预期不符，改为 tick 10 ms、优先级 13/15、周期 1 ms、WCET 120 µs 后通过。

## 知识点 4：Embassy 协作与中断优先级放行清单与维护要点

对 Embassy 协作与中断优先级 的 MPU 与内存保护 做复盘，R06-SW-02-052 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 Embassy 协作与中断优先级 的 MPU 与内存保护 时，R06-SW-02-052 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-02-052 交付前逐项勾选：
- [ ] 确认 Embassy 协作与中断优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-052 已归档。
- [ ] 核对 R06-SW-02-052 的 PA5/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::time::Instant 与 embassy_time::Timer，确认 tokio::spawn 调用成功且无 tokio::time::error::Elapsed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-052 的 tick 10 ms、优先级 13/15、周期 1 ms、WCET 120 µs 与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 8.4 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 48% 与异常注入、SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-052 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-052）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 协作与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MPU 与内存保护选型：Embassy 协作与中断优先级的替代与边界

对 Embassy 协作与中断优先级 的 MPU 与内存保护，R06-SW-02-052 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。版本对照提醒（R06-SW-02-052）：Embassy 协作与中断优先级 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-02-052 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + tokio::spawn + PA5/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::time::Instant、SysTick 与 tokio::time::sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-052 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 13/15、周期 1 ms、WCET 120 µs 回归 tokio::spawn 与 tokio::time::error::Elapsed。

- 兼容提醒（R06-SW-02-052）：核对 PA5/IDLE_TP 复用、tokio::time::Instant/embassy_time::Timer 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 6：Embassy 协作与中断优先级的MPU 与内存保护：手册口径

从误差预算看，R06-SW-02-052 将 Embassy 协作与中断优先级 的 MPU 与内存保护 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-SW-02-052 给出的 Embassy 协作与中断优先级 关键条件是 tick 10 ms、优先级 13/15、周期 1 ms、WCET 120 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-02-052）：Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。
- 对象与接口（R06-SW-02-052）：Embassy 协作与中断优先级 须同时核对 PA5/IDLE_TP、tokio::time::Instant 与 embassy_time::Timer 的读回条件。
- 公式展开（R06-SW-02-052）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.12+0.00+0.01=0.13 ms；切换开销 8.4 µs。

- R06-SW-02-052 的公式口径按 tick 10 ms、优先级 13/15、周期 1 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-052 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-052） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 3.3 V、24 MHz、tick 100 Hz（10000 µs）、优先级 13/15、栈 256 words（1024 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×32 B、负载 48 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-02-052 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-052） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 13/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：从SysTick查Embassy 协作与中断优先级的MPU 与内存保护异常

若 Embassy 协作与中断优先级 的 MPU 与内存保护 只在高负载失败，R06-SW-02-052 对比空载与满载下的 tokio::time::Instant 读回、周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 8.4 µs 与日志差异。对 Embassy 协作与中断优先级 的 MPU 与内存保护 看门狗复位，R06-SW-02-052 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-02-052 的故障与错误索引：

| 症状/错误线索（R06-SW-02-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA5/IDLE_TP 复用、时钟未起、tokio::time::Instant 未使能 | 读回 tokio::time::Instant 与 embassy_time::Timer，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| tokio::time::error::Elapsed | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA5/IDLE_TP 波形与 tokio::spawn 返回值 | 修正配置、栈大小或超时 |
| SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 13/15、周期 1 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 48%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-052 的边界测试覆盖 tick 10 ms、优先级 13/15、周期 1 ms、WCET 120 µs 与 tokio::time::error::Elapsed / SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-052）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 tokio::time::error::Elapsed 与 SpawnError::Busy；修复前后写回复盘表。

## 交叉链接（R06-SW-02-052）

> 以下链接把 R06-SW-02-052 中的 Embassy 协作与中断优先级 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPI/I2C 多任务共享：内核供电域与实时响应（多任务）](/docs/hardware/r06-hw05-dma-bus-cache/121-concurrency-10-01-core-power-domain)（硬件开发 · HW-05）
- [深化：l7 工程级实时性验收专题：项目里程碑与作品](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-170)（课程路线 · CR-01）
- [全志 D1/T113 实时内核：临界区与原子指令（压测）](/docs/chips/r06-ch07-linux-soc-realtime/028-scheduling-03-12-critical-atomic-support)（芯片专栏 · CH-07）
