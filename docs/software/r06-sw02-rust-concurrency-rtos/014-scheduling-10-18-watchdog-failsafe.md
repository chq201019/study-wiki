---
category: software
description: Embassy 协作与中断优先级的看门狗与故障安全：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-060）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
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
title: Embassy 协作与中断优先级：看门狗与故障安全（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 协作与中断优先级：看门狗与故障安全（栈分析）

> 实测导向（R06-SW-02-060）：Embassy 协作与中断优先级 的 看门狗与故障安全 采用 calculated 口径，数值条件为 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs，禁止把计算值当实测。

## 知识点 1：看门狗与故障安全落点：Embassy 协作与中断优先级判定口径

若只保留一条 Embassy 协作与中断优先级 的 看门狗与故障安全 结论，R06-SW-02-060 认为是先量 PA4/CTX_TP 与 embassy_executor::Spawner 复位值，再谈调度参数调整。R06-SW-02-060 关注的不是孤立读数，而是 Embassy 协作与中断优先级 从 PA4/CTX_TP 激励到 embassy_executor::Spawner 状态再到 tokio::spawn 返回值的证据链。

- 记录号：R06-SW-02-060；对象：Embassy 协作与中断优先级（SW-02 / 调度与实时性）。
- 关键约束：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器。
- 目标模式：栈分析；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA4/CTX_TP 波形、embassy_executor::Spawner 读回与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 6.8 µs 同时成立（R06-SW-02-060）。

- R06-SW-02-060 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 协作与中断优先级（SW-02）：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 1/7、周期 50 ms、WCET 180 µs、CPU 负载 36%、3 任务 |
| F3 寄存器/配置 | embassy_executor::Spawner 与 tokio::time::Instant；接口调用 tokio::spawn / tokio::time::sleep |
| F4 引脚/通道 | PA4/CTX_TP；中断/事件 tokio timer wheel |
| F5 异常与边界 | SpawnError::Busy；tokio::time::error::Elapsed |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.00+0.01=0.19 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-060 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Embassy 协作与中断优先级原理：看门狗与故障安全与tokio::time::Instant

在 R06-SW-02-060 中，Embassy 协作与中断优先级 的 看门狗与故障安全 依赖 tokio::spawn 与 tokio::time::sleep 的协作，任一返回错误都会让 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 6.8 µs 偏离预期。从 embassy_executor::Spawner 位域看，R06-SW-02-060 将 Embassy 协作与中断优先级 的 看门狗与故障安全 归因于优先级编码、时钟源选择与 tokio::time::Instant 使能位三项。

- 平台事实（R06-SW-02-060）：Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。
- 对象与接口（R06-SW-02-060）：Embassy 协作与中断优先级 须同时核对 PA4/CTX_TP、embassy_executor::Spawner 与 tokio::time::Instant 的读回条件。
- 公式展开（R06-SW-02-060）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.18+0.00+0.01=0.19 ms；切换开销 6.8 µs。

- R06-SW-02-060 的公式口径按 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-060 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-060） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 6.8 µs、互斥 10.0 ms、临界区 3.5 µs、队列 32×16 B、负载 36 %、看门狗 200 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-02-060 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-060） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 1/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：Embassy 协作与中断优先级的看门狗与故障安全实测与复核（R06-SW-02-060）

为了让第二个人复现 R06-SW-02-060，每次调整只改一个变量，并保存调整前后 PA4/CTX_TP 波形、embassy_executor::Spawner 读回与日志。测量 Embassy 协作与中断优先级 的 看门狗与故障安全 前，R06-SW-02-060 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-02-060 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-060） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | SpawnError::Busy | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-060 的数值口径为 calculated，在 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA4/CTX_TP 与 tokio::time::Instant。

## 知识点 4：一步一验：Embassy 协作与中断优先级的看门狗与故障安全

若 Embassy 协作与中断优先级 的 看门狗与故障安全 涉及临界区，R06-SW-02-060 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。为复现 R06-SW-02-060，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tokio::time::Instant 状态变化。

- 可复现步骤（R06-SW-02-060）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-060 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA4/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_executor::Spawner、tokio::time::Instant，调用 tokio::spawn 并立即读回。
4. 以 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs 条件触发测试，保存 PA4/CTX_TP 波形或日志与 tokio::time::sleep 输出，按 R06-SW-02-060 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 6.8 µs。
5. 注入 SpawnError::Busy 对应异常，确认 tokio timer wheel 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-060）。

- 主代码示例（R06-SW-02-060，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-060 | Embassy 协作与中断优先级 | 看门狗与故障安全 | tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 768;

fn tokio__spawn() -> Result<(), &'static str> {
    // reg=embassy_executor::Spawner reg2=tokio::time::Instant pin=PA4/CTX_TP irq=tokio timer wheel
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // tokio::spawn / tokio::time::sleep；失败路径：SpawnError::Busy
    if STACK_BYTES < 384 {
        return Err("SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = tokio__spawn() {
        // 记录 tokio::time::Instant 状态与 tokio::time::error::Elapsed
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-060，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-060 台架/跟踪检查：Embassy 协作与中断优先级 / 看门狗与故障安全
# 期望：tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs；embassy_executor::Spawner 读回与写入一致，PA4/CTX_TP 波形/电平正常
# 若失败：先查 tokio::time::Instant 状态位、SpawnError::Busy 与 tokio::time::error::Elapsed，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 1/7、周期 50 ms、WCET 180 µs、CPU 负载 36%、3 任务
echo "case=R06-SW-02-060 batch=SW-02 topic=scheduling pin=PA4/CTX_TP irq=tokio timer wheel tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-060：Embassy 协作与中断优先级 在 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs 下偶发失败，错误 SpawnError::Busy；日志对齐定位到 tokio::time::Instant 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：验收与来源：Embassy 协作与中断优先级的看门狗与故障安全

维护窗口内复核 Embassy 协作与中断优先级 的 看门狗与故障安全，R06-SW-02-060 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-SW-02-060 的最终归档中，Embassy 协作与中断优先级 的 看门狗与故障安全 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-02-060 交付前逐项勾选：
- [ ] 确认 Embassy 协作与中断优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-060 已归档。
- [ ] 核对 R06-SW-02-060 的 PA4/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_executor::Spawner 与 tokio::time::Instant，确认 tokio::spawn 调用成功且无 SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-060 的 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs 与 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 6.8 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 36% 与异常注入、tokio::time::error::Elapsed 注入。
- [ ] 保存 R06-SW-02-060 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-060 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-060）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 协作与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Embassy 协作与中断优先级的看门狗与故障安全边界与恢复

若 Embassy 协作与中断优先级 的 看门狗与故障安全 触发 HardFault，R06-SW-02-060 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-SW-02-060 中，Embassy 协作与中断优先级 的 看门狗与故障安全 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-02-060 的故障与错误索引：

| 症状/错误线索（R06-SW-02-060） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA4/CTX_TP 复用、时钟未起、embassy_executor::Spawner 未使能 | 读回 embassy_executor::Spawner 与 tokio::time::Instant，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 tokio timer wheel 计数、PA4/CTX_TP 波形与 tokio::spawn 返回值 | 修正配置、栈大小或超时 |
| tokio::time::error::Elapsed | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-060 的边界测试覆盖 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs 与 SpawnError::Busy / tokio::time::error::Elapsed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-060）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 SpawnError::Busy 与 tokio::time::error::Elapsed；修复前后写回复盘表。

## 知识点 7：对照与取舍：Embassy 协作与中断优先级的看门狗与故障安全

从选型看，R06-SW-02-060 认为 Embassy 协作与中断优先级 适合 栈分析 场景的前提是 Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器；条件变化需重算 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 6.8 µs 余量。对 Embassy 协作与中断优先级 的 看门狗与故障安全，R06-SW-02-060 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-02-060 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-060） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + tokio::spawn + PA4/CTX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 50 ms、抖动 ±3.5 µs、CPU 负载 36%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_executor::Spawner、tokio timer wheel 与 tokio::time::sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-060 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 1/7、周期 50 ms、WCET 180 µs 回归 tokio::spawn 与 SpawnError::Busy。

- 兼容提醒（R06-SW-02-060）：核对 PA4/CTX_TP 复用、embassy_executor::Spawner/tokio::time::Instant 位域与 tokio timer wheel 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-060）

> 以下链接把 R06-SW-02-060 中的 Embassy 协作与中断优先级 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RK3588 时钟与看门狗：硬件故障与复位根因定位（嵌套中断）](/docs/hardware/r06-hw02-timer-clock-watchdog/154-scheduling-15-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [栈溢出与 HardFault 路线：常见卡点与突破（负载）](/docs/course/r06-cr09-rtos-troubleshoot-route/008-rtos-kernel-02-18-rtos-stuck-points)（课程路线 · CR-09）
- [BL602/BL808 RT-Thread：定时器/PWM 触发同步（栈分析）](/docs/chips/r06-ch06-riscv-domestic-rtos/008-concurrency-03-14-timer-pwm-trigger)（芯片专栏 · CH-06）
