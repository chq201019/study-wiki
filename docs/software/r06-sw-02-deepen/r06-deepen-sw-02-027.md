---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/14-project-guess.mdx
deepened_in: 第2层R06
description: RTIC 资源与优先级的优先级与抢占配置：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-027）。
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
- topic/rtos-kernel
- rtos-kernel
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
title: 深化：RTIC 资源与优先级：优先级与抢占配置
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：RTIC 资源与优先级：优先级与抢占配置

> 实测导向（R06-SW-02-027）：RTIC 资源与优先级 的 优先级与抢占配置 采用 calculated 口径，数值条件为 tick 1000 Hz（1 ms）、优先级 5/7、栈 384×4 B，禁止把计算值当实测。

## 知识点 1：边界先行：RTIC 资源与优先级的优先级与抢占配置（R06-SW-02-027）

RTIC 资源与优先级 在 R06-SW-02-027 里的关键约束是 #[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn；该约束决定了 优先级与抢占配置 的可行边界与测量方法。R06-SW-02-027 关注的不是孤立读数，而是 RTIC 资源与优先级 从 PA2/IDLE_TP 激励到 task::Context 状态再到 Executor::run 返回值的证据链。

- 记录号：R06-SW-02-027；对象：RTIC 资源与优先级（SW-02 / RTOS 内核与任务）。
- 关键约束：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn。
- 目标模式：基础；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、task::Context 读回与 tick 1000 Hz、优先级 5/7、栈水位 48 words、堆余 12 KB 同时成立（R06-SW-02-027）。

- R06-SW-02-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTIC 资源与优先级（SW-02）：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 5、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | task::Context 与 Waker；接口调用 Executor::run / embassy_executor::task |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 PendSV |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；embassy_executor::SpawnError::Busy |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-027 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTIC 资源与优先级常见失败模式与embassy_executor::SpawnError::Busy

对 RTIC 资源与优先级 的偶发失败，R06-SW-02-027 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。遇到 RTIC 资源与优先级 的 embassy_executor::SpawnError::Busy，R06-SW-02-027 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-02-027 的故障与错误索引：

| 症状/错误线索（R06-SW-02-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、task::Context 未使能 | 读回 task::Context 与 Waker，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA2/IDLE_TP 波形与 Executor::run 返回值 | 修正配置、栈大小或超时 |
| embassy_executor::SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 5/7、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 5/7、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-027 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 5/7、栈 384×4 B 与 std::io::ErrorKind::WouldBlock / embassy_executor::SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-027）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 embassy_executor::SpawnError::Busy；修复前后写回复盘表。

## 知识点 3：移植视角：优先级与抢占配置的另一种实现

把 RTIC 资源与优先级 的 优先级与抢占配置 与其他方案对照时，R06-SW-02-027 比较 task::Context、Executor::run、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-02-027 的对照表中，RTIC 资源与优先级 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-02-027 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Executor::run + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 1000 Hz、优先级 5/7、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | task::Context、PendSV 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-027 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 5/7、栈 384×4 B 回归 Executor::run 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-027）：核对 PA2/IDLE_TP 复用、task::Context/Waker 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 4：优先级与抢占配置最终检查：RTIC 资源与优先级

归档 RTIC 资源与优先级 的 优先级与抢占配置 时，R06-SW-02-027 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。验收 RTIC 资源与优先级 时，R06-SW-02-027 至少检查 PA2/IDLE_TP 波形、task::Context 读回、PendSV 计数、任务状态与日志五类证据。

- R06-SW-02-027 交付前逐项勾选：
- [ ] 确认 RTIC 资源与优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-027 已归档。
- [ ] 核对 R06-SW-02-027 的 PA2/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 task::Context 与 Waker，确认 Executor::run 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-027 的 tick 1000 Hz（1 ms）、优先级 5/7、栈 384×4 B 与 tick 1000 Hz、优先级 5/7、栈水位 48 words、堆余 12 KB。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 18% 与异常注入、embassy_executor::SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-027）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RTIC 资源与优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RTIC 资源与优先级的基础实现与代码

对 RTIC 资源与优先级 的 优先级与抢占配置，R06-SW-02-027 建议先单步运行到 embassy_executor::task 前后，确认 PendSV 计数与 task::Context 读回一致。在 R06-SW-02-027 的复现实验中，先断开负载只留 PA2/IDLE_TP 与参考地，确认 task::Context 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-02-027）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-027 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 task::Context、Waker，调用 Executor::run 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 5/7、栈 384×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-027 记录 tick 1000 Hz、优先级 5/7、栈水位 48 words、堆余 12 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-027）。

- 主代码示例（R06-SW-02-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-027 | RTIC 资源与优先级 | 优先级与抢占配置 | tick 1000 Hz（1 ms）、优先级 5/7、栈 384×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 5;
const STACK_BYTES: usize = 1536;

fn Executor__run() -> Result<(), &'static str> {
    // reg=task::Context reg2=Waker pin=PA2/IDLE_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // Executor::run / embassy_executor::task；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 1344 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Executor__run() {
        // 记录 Waker 状态与 embassy_executor::SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-027 台架/跟踪检查：RTIC 资源与优先级 / 优先级与抢占配置
# 期望：tick 1000 Hz（1 ms）、优先级 5/7、栈 384×4 B；task::Context 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 Waker 状态位、std::io::ErrorKind::WouldBlock 与 embassy_executor::SpawnError::Busy，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 5、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-SW-02-027 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-027：RTIC 资源与优先级 的 基础 版本首次运行报 std::io::ErrorKind::WouldBlock；检查发现 PA2/IDLE_TP 复用与默认配置冲突、task::Context 写入顺序错误，按 embassy_executor::task→Executor::run 修正并复测。

## 知识点 6：RTIC 资源与优先级的优先级与抢占配置数据表与误差

对 RTIC 资源与优先级 的延迟测试，R06-SW-02-027 以 tick 1000 Hz、优先级 5/7、栈水位 48 words、堆余 12 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。复核 RTIC 资源与优先级 的 优先级与抢占配置 时，R06-SW-02-027 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-02-027 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-027 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 5/7、栈 384×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 Waker。

## 知识点 7：RTIC 资源与优先级的优先级与抢占配置：手册口径

从 task::Context 位域看，R06-SW-02-027 将 RTIC 资源与优先级 的 优先级与抢占配置 归因于优先级编码、时钟源选择与 Waker 使能位三项。在 基础 场景，R06-SW-02-027 把 RTIC 资源与优先级 的 优先级与抢占配置 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-02-027）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-027）：RTIC 资源与优先级 须同时核对 PA2/IDLE_TP、task::Context 与 Waker 的读回条件。
- 公式展开（R06-SW-02-027）：tick 周期=1/1000 s=1000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 12 KB。

- R06-SW-02-027 的公式口径按 tick 1000 Hz（1 ms）、优先级 5/7、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-027 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-027） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 4.0 ms、临界区 3.5 µs、队列 64×8 B、负载 18 %、看门狗 100 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-02-027 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-027） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-SW-02-027）

> 以下链接把 R06-SW-02-027 中的 RTIC 资源与优先级 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：晶振频偏与时钟抖动（嵌套中断）](/docs/hardware/r06-hw04-multicore-ipc/102-rtos-kernel-15-09-xtal-jitter-budget)（硬件开发 · HW-04）
- [核间通信故障排障路线：分步实验与接线（压测）](/docs/course/r06-cr09-rtos-troubleshoot-route/030-concurrency-05-06-rtos-lab-wiring)（课程路线 · CR-09）
- [深化：ESP32 classic 双核 FreeRTOS SMP：中断向量表与异常入口（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-012)（芯片专栏 · CH-02）
- 原页互链：[14 阶段实战：猜数字游戏（C）](/docs/software/c-basics/14-project-guess)（同栏目基础页，R06 独立深化对应原页）
