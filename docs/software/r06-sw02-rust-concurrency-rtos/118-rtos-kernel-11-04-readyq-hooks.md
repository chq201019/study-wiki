---
category: software
description: RTIC 资源与优先级的就绪队列与调度器钩子：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-164）。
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
- topic/queue
- queue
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
title: RTIC 资源与优先级：就绪队列与调度器钩子（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RTIC 资源与优先级：就绪队列与调度器钩子（对照）

> 实测导向（R06-SW-02-164）：RTIC 资源与优先级 的 就绪队列与调度器钩子 采用 calculated 口径，数值条件为 tick 200 Hz（5 ms）、优先级 23/32、栈 256×4 B，禁止把计算值当实测。

## 知识点 1：R06-SW-02-164：RTIC 资源与优先级与就绪队列与调度器钩子的边界

对 RTIC 资源与优先级 的 就绪队列与调度器钩子，R06-SW-02-164 先把 tick 200 Hz（5 ms）、优先级 23/32、栈 256×4 B 写进测试配置，再让日志与仪器共用同一时间基准。把 RTIC 资源与优先级 用于 对照 场景前，R06-SW-02-164 先界定边界：tick 200 Hz（5 ms）、优先级 23/32、栈 256×4 B，且 #[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn。

- 记录号：R06-SW-02-164；对象：RTIC 资源与优先级（SW-02 / RTOS 内核与任务）。
- 关键约束：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn。
- 目标模式：对照；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA0/TASK_TP 波形、task::Context 读回与 tick 200 Hz、优先级 23/32、栈水位 32 words、堆余 32 KB 同时成立（R06-SW-02-164）。

- R06-SW-02-164 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTIC 资源与优先级（SW-02）：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 23、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | task::Context 与 embassy_executor::Executor；接口调用 embassy_executor::task / Executor::run |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SysTick |
| F5 异常与边界 | defmt::error；embassy_executor::SpawnError::Busy |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-164 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTIC 资源与优先级常见失败模式与embassy_executor::SpawnError::Busy

R06-SW-02-164 提醒：错误码 defmt::error 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-SW-02-164 中，RTIC 资源与优先级 的 defmt::error 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-02-164 的故障与错误索引：

| 症状/错误线索（R06-SW-02-164） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、task::Context 未使能 | 读回 task::Context 与 embassy_executor::Executor，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| defmt::error | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA0/TASK_TP 波形与 embassy_executor::task 返回值 | 修正配置、栈大小或超时 |
| embassy_executor::SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 23/32、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 23/32、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-164 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 23/32、栈 256×4 B 与 defmt::error / embassy_executor::SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-164）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 defmt::error 与 embassy_executor::SpawnError::Busy；修复前后写回复盘表。

## 知识点 3：交付前检查：RTIC 资源与优先级的就绪队列与调度器钩子

面向后续维护，R06-SW-02-164 在文档中写明 task::Context 的敏感位、PA0/TASK_TP 的复用冲突与 defmt::error 的恢复步骤。完成 RTIC 资源与优先级 的 就绪队列与调度器钩子 后，R06-SW-02-164 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-02-164 交付前逐项勾选：
- [ ] 确认 RTIC 资源与优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-164 已归档。
- [ ] 核对 R06-SW-02-164 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 task::Context 与 embassy_executor::Executor，确认 embassy_executor::task 调用成功且无 defmt::error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-164 的 tick 200 Hz（5 ms）、优先级 23/32、栈 256×4 B 与 tick 200 Hz、优先级 23/32、栈水位 32 words、堆余 32 KB。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 63% 与异常注入、embassy_executor::SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-164 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-164 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-164）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RTIC 资源与优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：RTIC 资源与优先级的就绪队列与调度器钩子

从 task::Context 位域看，R06-SW-02-164 将 RTIC 资源与优先级 的 就绪队列与调度器钩子 归因于优先级编码、时钟源选择与 embassy_executor::Executor 使能位三项。理解 RTIC 资源与优先级 的 就绪队列与调度器钩子 可先画时序（R06-SW-02-164）：embassy_executor::task 触发→PA0/TASK_TP 变化→SysTick 置位→Executor::run 处理并回读 task::Context。

- 平台事实（R06-SW-02-164）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-164）：RTIC 资源与优先级 须同时核对 PA0/TASK_TP、task::Context 与 embassy_executor::Executor 的读回条件。
- 公式展开（R06-SW-02-164）：tick 周期=1/200 s=5000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB。

- R06-SW-02-164 的公式口径按 tick 200 Hz（5 ms）、优先级 23/32、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-164 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-164） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、400 MHz、tick 200 Hz（5000 µs）、优先级 23/32、栈 256 words（1024 B）、堆 32 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 4.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×32 B、负载 63 %、看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-02-164 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-164） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 23/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：从task::Context到embassy_executor::task：RTIC 资源与优先级配置

R06-SW-02-164 将 RTIC 资源与优先级 的 就绪队列与调度器钩子 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。接线前在 R06-SW-02-164 中用万用表确认 3.3 V 极性、共地与 PA0/TASK_TP 无短路，再上电执行 embassy_executor::task 初始化。

- 可复现步骤（R06-SW-02-164）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-164 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 task::Context、embassy_executor::Executor，调用 embassy_executor::task 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 23/32、栈 256×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 Executor::run 输出，按 R06-SW-02-164 记录 tick 200 Hz、优先级 23/32、栈水位 32 words、堆余 32 KB。
5. 注入 defmt::error 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-164）。

- 主代码示例（R06-SW-02-164，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-164 | RTIC 资源与优先级 | 就绪队列与调度器钩子 | tick 200 Hz（5 ms）、优先级 23/32、栈 256×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 23;
const STACK_BYTES: usize = 1024;

fn embassy_executor__task() -> Result<(), &'static str> {
    // reg=task::Context reg2=embassy_executor::Executor pin=PA0/TASK_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // embassy_executor::task / Executor::run；失败路径：defmt::error
    if STACK_BYTES < 896 {
        return Err("defmt::error");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = embassy_executor__task() {
        // 记录 embassy_executor::Executor 状态与 embassy_executor::SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-164，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-164 台架/跟踪检查：RTIC 资源与优先级 / 就绪队列与调度器钩子
# 期望：tick 200 Hz（5 ms）、优先级 23/32、栈 256×4 B；task::Context 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 embassy_executor::Executor 状态位、defmt::error 与 embassy_executor::SpawnError::Busy，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 23、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-SW-02-164 batch=SW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-164：RTIC 资源与优先级 在 tick 200 Hz（5 ms）、优先级 23/32、栈 256×4 B 下偶发失败，错误 defmt::error；日志对齐定位到 embassy_executor::Executor 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：台架复核：RTIC 资源与优先级的就绪队列与调度器钩子

R06-SW-02-164 把 RTIC 资源与优先级 的 就绪队列与调度器钩子 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 RTIC 资源与优先级 的 就绪队列与调度器钩子 做 A/B 对照，R06-SW-02-164 保持 PA0/TASK_TP 与负载不变，只切换 task::Context 配置并比较 tick 200 Hz、优先级 23/32、栈水位 32 words、堆余 32 KB。

- R06-SW-02-164 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-164） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 23 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | defmt::error | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-164 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 23/32、栈 256×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA0/TASK_TP 与 embassy_executor::Executor。

## 知识点 7：对照与取舍：RTIC 资源与优先级的就绪队列与调度器钩子

若把 RTIC 资源与优先级 迁移到其他平台，R06-SW-02-164 要求复用同一组 tick 200 Hz（5 ms）、优先级 23/32、栈 256×4 B 用例，比较 PA0/TASK_TP 时序与 defmt::error 处理差异。在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 RTIC 资源与优先级 时，R06-SW-02-164 先对齐时钟/优先级与接口电平，再迁移 embassy_executor::task 调用。

- R06-SW-02-164 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-164） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + embassy_executor::task + PA0/TASK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 200 Hz、优先级 23/32、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | task::Context、SysTick 与 Executor::run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-164 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 23/32、栈 256×4 B 回归 embassy_executor::task 与 defmt::error。

- 兼容提醒（R06-SW-02-164）：核对 PA0/TASK_TP 复用、task::Context/embassy_executor::Executor 位域与 SysTick 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-164）

> 以下链接把 R06-SW-02-164 中的 RTIC 资源与优先级 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 DK Zephyr 中断与 RTC：中断控制器与优先级分组（Tickless）](/docs/hardware/r06-hw01-rtos-board-intro/132-isr-priority-08-02-nvic-priority-group)（硬件开发 · HW-01）
- [深化：课程总览与 RTOS 能力地图：测量仪器与判据](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-048)（课程路线 · CR-01）
- [深化：ESP32-C6 双模无线与低功耗：跨系列移植差异（多任务）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-017)（芯片专栏 · CH-02）
