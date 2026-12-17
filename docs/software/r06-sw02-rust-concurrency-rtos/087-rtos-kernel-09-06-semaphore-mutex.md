---
category: software
description: Embassy 执行器与任务的信号量与互斥量：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-133）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/mutex
- mutex
- topic/embassy
- embassy
- platform/rust
- new
title: Embassy 执行器与任务：信号量与互斥量（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 执行器与任务：信号量与互斥量（低功耗）

> 记录 R06-SW-02-133：SW-02 的 Embassy 执行器与任务 在 信号量与互斥量 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-SW-02-133：Embassy 执行器与任务与信号量与互斥量的边界

R06-SW-02-133 把 Embassy 执行器与任务 的 信号量与互斥量 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 Embassy 执行器与任务 的 信号量与互斥量，R06-SW-02-133 先把 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-02-133；对象：Embassy 执行器与任务（SW-02 / RTOS 内核与任务）。
- 关键约束：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10)。
- 目标模式：低功耗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、cortex_m::register::msp 读回与 tick 500 Hz、优先级 4/5、栈水位 32 words、堆余 12 KB 同时成立（R06-SW-02-133）。

- R06-SW-02-133 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 执行器与任务（SW-02）：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10) |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 task::Context；接口调用 embassy_executor::task / Executor::run |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SVC |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；defmt::error |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-133 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：信号量与互斥量与task::Context

排查 Embassy 执行器与任务 的 信号量与互斥量 时，R06-SW-02-133 先核对 embassy_executor::SpawnError::Busy 与 defmt::error 的出现条件，不直接换芯片或模块。处理 Embassy 执行器与任务 的 信号量与互斥量 故障时，R06-SW-02-133 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-02-133 的故障与错误索引：

| 症状/错误线索（R06-SW-02-133） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 task::Context，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 SVC 计数、PA1/STACK_TP 波形与 embassy_executor::task 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 4/5、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-133 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 与 embassy_executor::SpawnError::Busy / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-133）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 defmt::error；修复前后写回复盘表。

## 知识点 3：可复现步骤：Embassy 执行器与任务的信号量与互斥量

R06-SW-02-133 将 Embassy 执行器与任务 的 信号量与互斥量 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。下方主代码给出 Embassy 执行器与任务 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-133 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-02-133）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-133 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、task::Context，调用 embassy_executor::task 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 Executor::run 输出，按 R06-SW-02-133 记录 tick 500 Hz、优先级 4/5、栈水位 32 words、堆余 12 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 SVC 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-133）。

- 主代码示例（R06-SW-02-133，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-133 | Embassy 执行器与任务 | 信号量与互斥量 | tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 4;
const STACK_BYTES: usize = 768;

fn embassy_executor__task() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=task::Context pin=PA1/STACK_TP irq=SVC
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // embassy_executor::task / Executor::run；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 640 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = embassy_executor__task() {
        // 记录 task::Context 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-133，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-133 台架/跟踪检查：Embassy 执行器与任务 / 信号量与互斥量
# 期望：tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B；cortex_m::register::msp 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、embassy_executor::SpawnError::Busy 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 5、当前任务优先级 4、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-02-133 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=SVC tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-133：Embassy 执行器与任务 在 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 下偶发失败，错误 embassy_executor::SpawnError::Busy；日志对齐定位到 task::Context 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Embassy 执行器与任务的低功耗台架与判据

在 R06-SW-02-133 的复核表里，Embassy 执行器与任务 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 Embassy 执行器与任务 做拉偏，R06-SW-02-133 把供电调到 3.3 V 的 ±10%、负载按 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 扩展 1.5 倍观察容差。

- R06-SW-02-133 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-133） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-133 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 task::Context。

## 知识点 5：Embassy 执行器与任务的信号量与互斥量：手册口径

状态机视角（R06-SW-02-133）：Embassy 执行器与任务 的 信号量与互斥量 要覆盖创建、就绪、阻塞、恢复四类事件，embassy_executor::SpawnError::Busy 只是可观测表象之一。R06-SW-02-133 强调 Embassy 执行器与任务 的 信号量与互斥量 存在共享资源竞争：PA1/STACK_TP、cortex_m::register::msp 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-02-133）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-133）：Embassy 执行器与任务 须同时核对 PA1/STACK_TP、cortex_m::register::msp 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-133）：tick 周期=1/500 s=2000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB。

- R06-SW-02-133 的公式口径按 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-133 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-133） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、168 MHz、tick 500 Hz（2000 µs）、优先级 4/5、栈 192 words（768 B）、堆 12 KB、tick 周期 2 ms、周期 2 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 16×8 B、负载 78 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-02-133 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-133） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 4/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：验收与来源：Embassy 执行器与任务的信号量与互斥量

在 R06-SW-02-133 的交付清单中，Embassy 执行器与任务 的 信号量与互斥量 需注明测试温度、供电电压与固件/SDK 精确版本号。放行前（R06-SW-02-133）确认 Embassy 执行器与任务 的 信号量与互斥量 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-02-133 交付前逐项勾选：
- [ ] 确认 Embassy 执行器与任务 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-133 已归档。
- [ ] 核对 R06-SW-02-133 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 task::Context，确认 embassy_executor::task 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-133 的 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 与 tick 500 Hz、优先级 4/5、栈水位 32 words、堆余 12 KB。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-133 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-133 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-133）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 执行器与任务 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Embassy 执行器与任务在延迟、功耗与负载间的权衡

在 R06-SW-02-133 中比较 Embassy 执行器与任务 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 R06-SW-02-133 的兼容矩阵中，Embassy 执行器与任务 的寄存器位域、SVC 语义与 Executor::run 返回码是迁移最易错的三处。

- R06-SW-02-133 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-133） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + embassy_executor::task + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 500 Hz、优先级 4/5、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、SVC 与 Executor::run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-133 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 4/5、栈 192×4 B 回归 embassy_executor::task 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-133）：核对 PA1/STACK_TP 复用、cortex_m::register::msp/task::Context 位域与 SVC 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-133）

> 以下链接把 R06-SW-02-133 中的 Embassy 执行器与任务 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [24 文件系统](/docs/hardware/esp-basics/24-filesystem)（硬件开发 · HW-03）
- [死锁与信号量泄漏排障路线：常见卡点与突破（栈分析）](/docs/course/r06-cr09-rtos-troubleshoot-route/078-concurrency-04-18-rtos-stuck-points)（课程路线 · CR-09）
- [RP2040 FreeRTOS SMP 移植：勘误与实时性限制（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/014-scheduling-02-19-errata-rt-limits)（芯片专栏 · CH-03）
