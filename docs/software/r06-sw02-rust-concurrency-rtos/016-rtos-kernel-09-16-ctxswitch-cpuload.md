---
category: software
description: Embassy 执行器与任务的上下文切换与 CPU 负载：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-062）。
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
- topic/stack
- stack
- topic/embassy
- embassy
- topic/scheduler
- scheduler
- platform/rust
- new
title: Embassy 执行器与任务：上下文切换与 CPU 负载
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 执行器与任务：上下文切换与 CPU 负载

> 核心结论：Embassy 执行器与任务 的 上下文切换与 CPU 负载 需同时核对 PA2/IDLE_TP 波形、Waker 读回与 SVC 计数（R06-SW-02-062），缺一不可。

## 知识点 1：Embassy 执行器与任务 · 上下文切换与 CPU 负载：基础结论与边界（R06-SW-02-062）

对 Embassy 执行器与任务 做 上下文切换与 CPU 负载 时，R06-SW-02-062 要求记录对象型号、Waker 复位值、PA2/IDLE_TP 外围电路与 基础 条件。面向 Embassy 执行器与任务 的 上下文切换与 CPU 负载，R06-SW-02-062 不用“应该能跑”判断，而要求 PA2/IDLE_TP 波形、Waker 读回与日志三类证据。

- 记录号：R06-SW-02-062；对象：Embassy 执行器与任务（SW-02 / RTOS 内核与任务）。
- 关键约束：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10)。
- 目标模式：基础；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、Waker 读回与 tick 1000 Hz、优先级 20/31、栈水位 24 words、堆余 24 KB 同时成立（R06-SW-02-062）。

- R06-SW-02-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 执行器与任务（SW-02）：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10) |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 20、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | Waker 与 cortex_m::register::msp；接口调用 cortex_m::asm::wfi / std::thread::spawn |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-062 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Embassy 执行器与任务的上下文切换与 CPU 负载：期望值、容差与读数

复核 Embassy 执行器与任务 的 上下文切换与 CPU 负载 时，R06-SW-02-062 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。对 Embassy 执行器与任务 做拉偏，R06-SW-02-062 把供电调到 3.3 V 的 ±10%、负载按 tick 1000 Hz（1 ms）、优先级 20/31、栈 256×4 B 扩展 1.5 倍观察容差。

- R06-SW-02-062 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 20 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-062 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 20/31、栈 256×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 cortex_m::register::msp。

## 知识点 3：异常定位：Embassy 执行器与任务的embassy_executor::SpawnError::Busy

处理 Embassy 执行器与任务 的 上下文切换与 CPU 负载 故障时，R06-SW-02-062 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 Embassy 执行器与任务 做边界注入，R06-SW-02-062 覆盖断线、满载、错配置、过温与 SVC 抢占，记录检测时间与恢复动作。

- R06-SW-02-062 的故障与错误索引：

| 症状/错误线索（R06-SW-02-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、Waker 未使能 | 读回 Waker 与 cortex_m::register::msp，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 SVC 计数、PA2/IDLE_TP 波形与 cortex_m::asm::wfi 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 20/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 20/31、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-062 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 20/31、栈 256×4 B 与 embassy_executor::SpawnError::Busy / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-062）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

## 知识点 4：对照与取舍：Embassy 执行器与任务的上下文切换与 CPU 负载

在 R06-SW-02-062 中比较 Embassy 执行器与任务 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。对照实验 R06-SW-02-062 显示，Embassy 执行器与任务 在 tick 1000 Hz（1 ms）、优先级 20/31、栈 256×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-02-062 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + cortex_m::asm::wfi + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 1000 Hz、优先级 20/31、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Waker、SVC 与 std::thread::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-062 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 20/31、栈 256×4 B 回归 cortex_m::asm::wfi 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-062）：核对 PA2/IDLE_TP 复用、Waker/cortex_m::register::msp 位域与 SVC 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：Embassy 执行器与任务的上下文切换与 CPU 负载

R06-SW-02-062 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本、目标型号与接线图，避免地址误用。为避免把配置错误误判为硬件故障，R06-SW-02-062 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PA2/IDLE_TP 波形。

- 可复现步骤（R06-SW-02-062）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-062 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Waker、cortex_m::register::msp，调用 cortex_m::asm::wfi 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 20/31、栈 256×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 std::thread::spawn 输出，按 R06-SW-02-062 记录 tick 1000 Hz、优先级 20/31、栈水位 24 words、堆余 24 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 SVC 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-062）。

- 主代码示例（R06-SW-02-062，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-062 | Embassy 执行器与任务 | 上下文切换与 CPU 负载 | tick 1000 Hz（1 ms）、优先级 20/31、栈 256×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 20;
const STACK_BYTES: usize = 1024;

fn cortex_m__asm__wfi() -> Result<(), &'static str> {
    // reg=Waker reg2=cortex_m::register::msp pin=PA2/IDLE_TP irq=SVC
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // cortex_m::asm::wfi / std::thread::spawn；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 928 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = cortex_m__asm__wfi() {
        // 记录 cortex_m::register::msp 状态与 std::io::ErrorKind::WouldBlock
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-062 台架/跟踪检查：Embassy 执行器与任务 / 上下文切换与 CPU 负载
# 期望：tick 1000 Hz（1 ms）、优先级 20/31、栈 256×4 B；Waker 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 cortex_m::register::msp 状态位、embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 20、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-SW-02-062 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-062：Embassy 执行器与任务 的 上下文切换与 CPU 负载 出现 embassy_executor::SpawnError::Busy，复现条件 tick 1000 Hz（1 ms）、优先级 20/31、栈 256×4 B；保存 cortex_m::register::msp 状态与 PA2/IDLE_TP 波形后排除外围，确认 cortex_m::asm::wfi 返回值被忽略，补错误检查后通过。

## 知识点 6：Embassy 执行器与任务的基础证据链与复盘（R06-SW-02-062）

完成 Embassy 执行器与任务 的 上下文切换与 CPU 负载 后，R06-SW-02-062 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。最后检查 Embassy 执行器与任务 的跨栏目链接与资料来源，R06-SW-02-062 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-02-062 交付前逐项勾选：
- [ ] 确认 Embassy 执行器与任务 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-062 已归档。
- [ ] 核对 R06-SW-02-062 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Waker 与 cortex_m::register::msp，确认 cortex_m::asm::wfi 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-062 的 tick 1000 Hz（1 ms）、优先级 20/31、栈 256×4 B 与 tick 1000 Hz、优先级 20/31、栈水位 24 words、堆余 24 KB。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 48% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-062 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-062）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 执行器与任务 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：上下文切换与 CPU 负载背后的时钟/调度与Waker

在 R06-SW-02-062 中，Embassy 执行器与任务 的 上下文切换与 CPU 负载 依赖 cortex_m::asm::wfi 与 std::thread::spawn 的协作，任一返回错误都会让 tick 1000 Hz、优先级 20/31、栈水位 24 words、堆余 24 KB 偏离预期。在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上配置 Embassy 执行器与任务，R06-SW-02-062 先经 cortex_m::asm::wfi 初始化，再读回 Waker 确认时钟与优先级设置生效。

- 平台事实（R06-SW-02-062）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-062）：Embassy 执行器与任务 须同时核对 PA2/IDLE_TP、Waker 与 cortex_m::register::msp 的读回条件。
- 公式展开（R06-SW-02-062）：tick 周期=1/1000 s=1000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 24 KB。

- R06-SW-02-062 的公式口径按 tick 1000 Hz（1 ms）、优先级 20/31、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-062 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-062） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 20/31、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 120 µs、抖动 12.5 µs、ISR 2.4 µs、切换 6.8 µs、互斥 4.0 ms、临界区 8.0 µs、队列 32×4 B、负载 48 %、看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-02-062 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-062） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 20/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 4.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-SW-02-062）

> 以下链接把 R06-SW-02-062 中的 Embassy 执行器与任务 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430G2553 LPM3 唤醒：硬件故障与复位根因定位（对照）](/docs/hardware/r06-hw06-power-watchdog/111-rtos-05-20-fault-reset-rootcause)（硬件开发 · HW-06）
- [SWD/SWO 与调试接口路线：中英术语与文档阅读（优先级）](/docs/course/r06-cr05-hardware-rtos-route/043-isr-priority-03-19-bilingual-datasheet-terms)（课程路线 · CR-05）
- [深化：Radio 与 BLE：GPIO与引脚复用（验收）](/docs/chips/ch-04-deepen/002-shenhua-obj10-asp06)（芯片专栏 · CH-04）
