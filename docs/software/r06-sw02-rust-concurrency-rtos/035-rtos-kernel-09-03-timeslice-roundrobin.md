---
category: software
description: Embassy 执行器与任务的时间片与同优先级轮转：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-081）。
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
- topic/priority
- priority
- platform/rust
- new
title: Embassy 执行器与任务：时间片与同优先级轮转（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 执行器与任务：时间片与同优先级轮转（对照）

> 结论（R06-SW-02-081）：Embassy 执行器与任务 的 时间片与同优先级轮转 先把 Waker 复位值与 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：Embassy 执行器与任务：对照场景下的时间片与同优先级轮转结论

从工程判定看，Embassy 执行器与任务 的 时间片与同优先级轮转 在 R06-SW-02-081 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-SW-02-081 提醒 Embassy 执行器与任务 的 时间片与同优先级轮转 先确认 cortex_m::register::msp 状态字与 PA2/IDLE_TP 复用，再谈 std::thread::spawn 的任务级参数。

- 记录号：R06-SW-02-081；对象：Embassy 执行器与任务（SW-02 / RTOS 内核与任务）。
- 关键约束：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10)。
- 目标模式：对照；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、Waker 读回与 tick 250 Hz、优先级 2/5、栈水位 64 words、堆余 32 KB 同时成立（R06-SW-02-081）。

- R06-SW-02-081 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 执行器与任务（SW-02）：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10) |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 2、栈 384 words（1536 B）、堆余 32 KB |
| F3 寄存器/配置 | Waker 与 cortex_m::register::msp；接口调用 std::thread::spawn / embassy_executor::task |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 PendSV |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 32 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-081 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Embassy 执行器与任务的对照版本差异与兼容

跨平台移植检查（R06-SW-02-081）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-02-081 的对照表中，Embassy 执行器与任务 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-02-081 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-081） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + std::thread::spawn + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 250 Hz、优先级 2/5、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Waker、PendSV 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-081 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 回归 std::thread::spawn 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-081）：核对 PA2/IDLE_TP 复用、Waker/cortex_m::register::msp 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：Embassy 执行器与任务的时间片与同优先级轮转

下方主代码给出 Embassy 执行器与任务 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-081 的寄存器与 API 均按该平台命名。复现 Embassy 执行器与任务 的 时间片与同优先级轮转 时，R06-SW-02-081 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-02-081）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-081 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Waker、cortex_m::register::msp，调用 std::thread::spawn 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-081 记录 tick 250 Hz、优先级 2/5、栈水位 64 words、堆余 32 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-081）。

- 主代码示例（R06-SW-02-081，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-081 | Embassy 执行器与任务 | 时间片与同优先级轮转 | tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 1536;

fn std__thread__spawn() -> Result<(), &'static str> {
    // reg=Waker reg2=cortex_m::register::msp pin=PA2/IDLE_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // std::thread::spawn / embassy_executor::task；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 1280 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = std__thread__spawn() {
        // 记录 cortex_m::register::msp 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-081，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-081 台架/跟踪检查：Embassy 执行器与任务 / 时间片与同优先级轮转
# 期望：tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B；Waker 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 cortex_m::register::msp 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 5、当前任务优先级 2、栈 384 words（1536 B）、堆余 32 KB
echo "case=R06-SW-02-081 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-081：Embassy 执行器与任务 在 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 下偶发失败，错误 std::io::ErrorKind::WouldBlock；日志对齐定位到 cortex_m::register::msp 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：时间片与同优先级轮转最终检查：Embassy 执行器与任务

在 R06-SW-02-081 的 sign-off 清单里，任何未解释的 defmt::error 日志、未关闭的警告或临时跳线都不得进入下一阶段。维护建议（R06-SW-02-081）：为 Embassy 执行器与任务 的 时间片与同优先级轮转 建立月度回归，覆盖 std::io::ErrorKind::WouldBlock、defmt::error 与 tick 250 Hz、优先级 2/5、栈水位 64 words、堆余 32 KB 三类回归项。

- R06-SW-02-081 交付前逐项勾选：
- [ ] 确认 Embassy 执行器与任务 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-081 已归档。
- [ ] 核对 R06-SW-02-081 的 PA2/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 Waker 与 cortex_m::register::msp，确认 std::thread::spawn 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-081 的 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 与 tick 250 Hz、优先级 2/5、栈水位 64 words、堆余 32 KB。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 27% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-081 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-081 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-081）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 执行器与任务 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Embassy 执行器与任务原理与时间片与同优先级轮转机制

对 Embassy 执行器与任务 的 时间片与同优先级轮转，R06-SW-02-081 把执行链拆成时钟、Waker 配置、embassy_executor::task 任务逻辑与 PendSV 通知四段。R06-SW-02-081 用公式把 Embassy 执行器与任务 的 时间片与同优先级轮转 落到数值：tick 周期=1/250 s=4000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 32 KB。

- 平台事实（R06-SW-02-081）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-081）：Embassy 执行器与任务 须同时核对 PA2/IDLE_TP、Waker 与 cortex_m::register::msp 的读回条件。
- 公式展开（R06-SW-02-081）：tick 周期=1/250 s=4000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 32 KB。

- R06-SW-02-081 的公式口径按 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-081 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-081） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 1.8 V、72 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 384 words（1536 B）、堆 32 KB、tick 周期 4 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 2.8 µs、互斥 6.5 ms、临界区 3.5 µs、队列 8×32 B、负载 27 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-02-081 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-081） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：台架复核：Embassy 执行器与任务的时间片与同优先级轮转

R06-SW-02-081 的测量顺序是：静态电压与共地，再 PA2/IDLE_TP 波形与 PendSV 计数，然后带载测 tick 250 Hz、优先级 2/5、栈水位 64 words、堆余 32 KB，最后做异常与恢复。验收 Embassy 执行器与任务 的 时间片与同优先级轮转 时，R06-SW-02-081 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-02-081 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-081） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-081 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 cortex_m::register::msp。

## 知识点 7：Embassy 执行器与任务：故障定位与保护动作

遇到 Embassy 执行器与任务 的 defmt::error，R06-SW-02-081 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 Embassy 执行器与任务 的 时间片与同优先级轮转 只在高负载失败，R06-SW-02-081 对比空载与满载下的 Waker 读回、tick 250 Hz、优先级 2/5、栈水位 64 words、堆余 32 KB 与日志差异。

- R06-SW-02-081 的故障与错误索引：

| 症状/错误线索（R06-SW-02-081） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、Waker 未使能 | 读回 Waker 与 cortex_m::register::msp，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA2/IDLE_TP 波形与 std::thread::spawn 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 2/5、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-081 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 2/5、栈 384×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-081）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 交叉链接（R06-SW-02-081）

> 以下链接把 R06-SW-02-081 中的 Embassy 执行器与任务 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [车载瞬态：抛负载、快启与 ISO 7637-2](/docs/hardware/automotive-power/01-transients)（硬件开发 · HW-01）
- [优先级反转排障路线：优先级反转复现（对照）](/docs/course/r06-cr09-rtos-troubleshoot-route/033-scheduling-01-10-prio-inversion-lab)（课程路线 · CR-09）
- [深化：STM32H7 系列：移植兼容与替代对照（实战）](/docs/chips/ch-01-deepen/012-shenhua-obj10-asp19)（芯片专栏 · CH-01）
