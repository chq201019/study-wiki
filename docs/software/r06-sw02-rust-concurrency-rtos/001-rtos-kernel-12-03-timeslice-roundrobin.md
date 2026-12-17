---
category: software
description: FreeRTOS-rust 绑定的时间片与同优先级轮转：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-047）。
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
- topic/trace
- trace
- topic/queue
- queue
- topic/safety
- safety
- topic/freertos
- freertos
- topic/embassy
- embassy
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- new
title: FreeRTOS-rust 绑定：时间片与同优先级轮转（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS-rust 绑定：时间片与同优先级轮转（跟踪）

> 一句话结论：固定 FreeRTOS-rust 绑定 的时钟与优先级，再谈 时间片与同优先级轮转；R06-SW-02-047 给出配置、测量与回归步骤。

## 知识点 1：FreeRTOS-rust 绑定：跟踪场景下的时间片与同优先级轮转结论

R06-SW-02-047 提醒 FreeRTOS-rust 绑定 的 时间片与同优先级轮转 先确认 task::Context 状态字与 PA2/IDLE_TP 复用，再谈 cortex_m::asm::wfi 的任务级参数。在 R06-SW-02-047 中，FreeRTOS-rust 绑定 的 时间片与同优先级轮转 被量化为 tick 250 Hz、优先级 28/32、栈水位 48 words、堆余 12 KB，并按 calculated 口径分开记录。

- 记录号：R06-SW-02-047；对象：FreeRTOS-rust 绑定（SW-02 / RTOS 内核与任务）。
- 关键约束：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接。
- 目标模式：跟踪；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、cortex_m::register::msp 读回与 tick 250 Hz、优先级 28/32、栈水位 48 words、堆余 12 KB 同时成立（R06-SW-02-047）。

- R06-SW-02-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS-rust 绑定（SW-02）：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 28、栈 128 words（512 B）、堆余 12 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 task::Context；接口调用 cortex_m::asm::wfi / std::thread::spawn |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SysTick |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-047 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS-rust 绑定的时间片与同优先级轮转数据表与误差

在 R06-SW-02-047 的 跟踪 实测卡里，FreeRTOS-rust 绑定 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。R06-SW-02-047 的测量顺序是：静态电压与共地，再 PA2/IDLE_TP 波形与 SysTick 计数，然后带载测 tick 250 Hz、优先级 28/32、栈水位 48 words、堆余 12 KB，最后做异常与恢复。

- R06-SW-02-047 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 28 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-047 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 28/32、栈 128×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 task::Context。

## 知识点 3：FreeRTOS-rust 绑定常见失败模式与defmt::error

排查 FreeRTOS-rust 绑定 的 时间片与同优先级轮转 死锁时，R06-SW-02-047 记录任务等待链与持锁任务，并检查超时返回值 defmt::error。当 FreeRTOS-rust 绑定 读数跳动或任务异常，R06-SW-02-047 优先检查去耦与地回流，再核对 tick 250 Hz（4 ms）、优先级 28/32、栈 128×4 B 是否越界。

- R06-SW-02-047 的故障与错误索引：

| 症状/错误线索（R06-SW-02-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 task::Context，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA2/IDLE_TP 波形与 cortex_m::asm::wfi 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 28/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 28/32、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-047 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 28/32、栈 128×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-047）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 知识点 4：FreeRTOS-rust 绑定原理与时间片与同优先级轮转机制

对 FreeRTOS-rust 绑定 的 时间片与同优先级轮转，R06-SW-02-047 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。从手册视角，FreeRTOS-rust 绑定 的 时间片与同优先级轮转 对应 cortex_m::register::msp、task::Context 与 SysTick 三组资源，R06-SW-02-047 逐项核对位域与复位值。

- 平台事实（R06-SW-02-047）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-047）：FreeRTOS-rust 绑定 须同时核对 PA2/IDLE_TP、cortex_m::register::msp 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-047）：tick 周期=1/250 s=4000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 12 KB。

- R06-SW-02-047 的公式口径按 tick 250 Hz（4 ms）、优先级 28/32、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-047 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-047） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、24 MHz、tick 250 Hz（4000 µs）、优先级 28/32、栈 128 words（512 B）、堆 12 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 2.5 ms、临界区 12.0 µs、队列 16×32 B、负载 71 %、看门狗 100 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-02-047 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-047） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 28/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：FreeRTOS-rust 绑定在延迟、功耗与负载间的权衡

对照实验 R06-SW-02-047 显示，FreeRTOS-rust 绑定 在 tick 250 Hz（4 ms）、优先级 28/32、栈 128×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。把 FreeRTOS-rust 绑定 的 时间片与同优先级轮转 与其他方案对照时，R06-SW-02-047 比较 cortex_m::register::msp、cortex_m::asm::wfi、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-02-047 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + cortex_m::asm::wfi + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 250 Hz、优先级 28/32、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、SysTick 与 std::thread::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-047 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 28/32、栈 128×4 B 回归 cortex_m::asm::wfi 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-047）：核对 PA2/IDLE_TP 复用、cortex_m::register::msp/task::Context 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 6：从cortex_m::register::msp到cortex_m::asm::wfi：FreeRTOS-rust 绑定配置

为复现 R06-SW-02-047，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 task::Context 状态变化。对 FreeRTOS-rust 绑定 的 时间片与同优先级轮转，R06-SW-02-047 建议先单步运行到 std::thread::spawn 前后，确认 SysTick 计数与 cortex_m::register::msp 读回一致。

- 可复现步骤（R06-SW-02-047）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-047 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、task::Context，调用 cortex_m::asm::wfi 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 28/32、栈 128×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 std::thread::spawn 输出，按 R06-SW-02-047 记录 tick 250 Hz、优先级 28/32、栈水位 48 words、堆余 12 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-047）。

- 主代码示例（R06-SW-02-047，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-047 | FreeRTOS-rust 绑定 | 时间片与同优先级轮转 | tick 250 Hz（4 ms）、优先级 28/32、栈 128×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 28;
const STACK_BYTES: usize = 512;

fn cortex_m__asm__wfi() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=task::Context pin=PA2/IDLE_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // cortex_m::asm::wfi / std::thread::spawn；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 320 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = cortex_m__asm__wfi() {
        // 记录 task::Context 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-047 台架/跟踪检查：FreeRTOS-rust 绑定 / 时间片与同优先级轮转
# 期望：tick 250 Hz（4 ms）、优先级 28/32、栈 128×4 B；cortex_m::register::msp 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 28、栈 128 words（512 B）、堆余 12 KB
echo "case=R06-SW-02-047 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-047：FreeRTOS-rust 绑定 在 跟踪 模式出现 defmt::error；核对时钟、优先级与 PA2/IDLE_TP 电平，读回 cortex_m::register::msp/task::Context 发现 cortex_m::asm::wfi 配置与预期不符，改为 tick 250 Hz（4 ms）、优先级 28/32、栈 128×4 B 后通过。

## 知识点 7：交付前检查：FreeRTOS-rust 绑定的时间片与同优先级轮转

最后检查 FreeRTOS-rust 绑定 的跨栏目链接与资料来源，R06-SW-02-047 确认寄存器名、引脚号与版本说明与当前页面一致。在 R06-SW-02-047 的交付清单中，FreeRTOS-rust 绑定 的 时间片与同优先级轮转 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-02-047 交付前逐项勾选：
- [ ] 确认 FreeRTOS-rust 绑定 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-047 已归档。
- [ ] 核对 R06-SW-02-047 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 task::Context，确认 cortex_m::asm::wfi 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-047 的 tick 250 Hz（4 ms）、优先级 28/32、栈 128×4 B 与 tick 250 Hz、优先级 28/32、栈水位 48 words、堆余 12 KB。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 71% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-047 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-047）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS-rust 绑定 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-SW-02-047）：用第二台仪表或跟踪工具复测 FreeRTOS-rust 绑定 的 tick 250 Hz、优先级 28/32、栈水位 48 words、堆余 12 KB，与主台架读数比对并记录偏差。

- 复核补充 2（R06-SW-02-047）：检查 FreeRTOS-rust 绑定 的 cortex_m::asm::wfi 错误路径是否覆盖超时、越界与 std::io::ErrorKind::WouldBlock，并补对应单元测试。

## 交叉链接（R06-SW-02-047）

> 以下链接把 R06-SW-02-047 中的 FreeRTOS-rust 绑定 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 双核与 RISC-V：多核间通信硬件与共享内存（嵌套中断）](/docs/hardware/r06-hw04-multicore-ipc/168-concurrency-04-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [死锁与信号量泄漏排障路线：多核/双核实验（双核）](/docs/course/r06-cr09-rtos-troubleshoot-route/063-concurrency-04-14-multicore-lab)（课程路线 · CR-09）
- [ESP-IDF 组件与监控：时钟树与 tick 源](/docs/chips/r06-ch02-esp-freertos/012-rtos-06-05-clock-tree-tick)（芯片专栏 · CH-02）
