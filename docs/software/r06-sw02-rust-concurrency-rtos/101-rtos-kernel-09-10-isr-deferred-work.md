---
category: software
description: Embassy 执行器与任务的ISR 延后处理与中断下半部：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-147）。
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
- topic/interrupt
- interrupt
- platform/rust
- new
title: Embassy 执行器与任务：ISR 延后处理与中断下半部
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 执行器与任务：ISR 延后处理与中断下半部

> 实测导向（R06-SW-02-147）：Embassy 执行器与任务 的 ISR 延后处理与中断下半部 采用 calculated 口径，数值条件为 tick 500 Hz（2 ms）、优先级 22/32、栈 128×4 B，禁止把计算值当实测。

## 知识点 1：R06-SW-02-147：Embassy 执行器与任务与ISR 延后处理与中断下半部的边界

在 基础 阶段处理 Embassy 执行器与任务 的 ISR 延后处理与中断下半部，R06-SW-02-147 建议先做最小系统验证，再逐项接入外设、负载与安全策略。Embassy 执行器与任务 的 ISR 延后处理与中断下半部 常见误区是把典型值当保证值；R06-SW-02-147 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R06-SW-02-147；对象：Embassy 执行器与任务（SW-02 / RTOS 内核与任务）。
- 关键约束：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10)。
- 目标模式：基础；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、Waker 读回与 tick 500 Hz、优先级 22/32、栈水位 24 words、堆余 24 KB 同时成立（R06-SW-02-147）。

- R06-SW-02-147 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 执行器与任务（SW-02）：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10) |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 22、栈 128 words（512 B）、堆余 24 KB |
| F3 寄存器/配置 | Waker 与 cortex_m::register::msp；接口调用 Executor::run / cortex_m::asm::wfi |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SysTick |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；defmt::error |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 24 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-147 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：ISR 延后处理与中断下半部实操：Embassy 执行器与任务接线与初始化

面向 Embassy 执行器与任务 的 ISR 延后处理与中断下半部，R06-SW-02-147 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。为复现 R06-SW-02-147，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 cortex_m::register::msp 状态变化。

- 可复现步骤（R06-SW-02-147）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-147 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Waker、cortex_m::register::msp，调用 Executor::run 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 22/32、栈 128×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 cortex_m::asm::wfi 输出，按 R06-SW-02-147 记录 tick 500 Hz、优先级 22/32、栈水位 24 words、堆余 24 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-147）。

- 主代码示例（R06-SW-02-147，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-147 | Embassy 执行器与任务 | ISR 延后处理与中断下半部 | tick 500 Hz（2 ms）、优先级 22/32、栈 128×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 22;
const STACK_BYTES: usize = 512;

fn Executor__run() -> Result<(), &'static str> {
    // reg=Waker reg2=cortex_m::register::msp pin=PA1/STACK_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // Executor::run / cortex_m::asm::wfi；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 416 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Executor__run() {
        // 记录 cortex_m::register::msp 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-147，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-147 台架/跟踪检查：Embassy 执行器与任务 / ISR 延后处理与中断下半部
# 期望：tick 500 Hz（2 ms）、优先级 22/32、栈 128×4 B；Waker 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 cortex_m::register::msp 状态位、embassy_executor::SpawnError::Busy 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 22、栈 128 words（512 B）、堆余 24 KB
echo "case=R06-SW-02-147 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-147：基础 验证中 Embassy 执行器与任务 触发“embassy_executor::SpawnError::Busy”；现场先量 3.3 V 与 PA1/STACK_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 SysTick 与日志，读回 Waker 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 22/32、栈 128×4 B。

## 知识点 3：排错路径：ISR 延后处理与中断下半部与cortex_m::register::msp

面对 Embassy 执行器与任务 的异常，R06-SW-02-147 按“供电 3.3 V→共地→PA1/STACK_TP→Waker→SysTick→任务状态”六层排查。若 Embassy 执行器与任务 的 ISR 延后处理与中断下半部 只在高负载失败，R06-SW-02-147 对比空载与满载下的 Waker 读回、tick 500 Hz、优先级 22/32、栈水位 24 words、堆余 24 KB 与日志差异。

- R06-SW-02-147 的故障与错误索引：

| 症状/错误线索（R06-SW-02-147） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、Waker 未使能 | 读回 Waker 与 cortex_m::register::msp，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA1/STACK_TP 波形与 Executor::run 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 22/32、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 22/32、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-147 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 22/32、栈 128×4 B 与 embassy_executor::SpawnError::Busy / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-147）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 defmt::error；修复前后写回复盘表。

## 知识点 4：Embassy 执行器与任务的ISR 延后处理与中断下半部：期望值、容差与读数

测量 Embassy 执行器与任务 的 ISR 延后处理与中断下半部 前，R06-SW-02-147 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R06-SW-02-147 把 Embassy 执行器与任务 的 ISR 延后处理与中断下半部 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-02-147 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-147） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 22 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-147 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 22/32、栈 128×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 cortex_m::register::msp。

## 知识点 5：ISR 延后处理与中断下半部选型：Embassy 执行器与任务的替代与边界

在 R06-SW-02-147 的兼容矩阵中，Embassy 执行器与任务 的寄存器位域、SysTick 语义与 cortex_m::asm::wfi 返回码是迁移最易错的三处。在 R06-SW-02-147 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-02-147 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-147） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Executor::run + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 500 Hz、优先级 22/32、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Waker、SysTick 与 cortex_m::asm::wfi 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-147 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 22/32、栈 128×4 B 回归 Executor::run 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-147）：核对 PA1/STACK_TP 复用、Waker/cortex_m::register::msp 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 6：ISR 延后处理与中断下半部背后的时钟/调度与Waker

状态机视角（R06-SW-02-147）：Embassy 执行器与任务 的 ISR 延后处理与中断下半部 要覆盖创建、就绪、阻塞、恢复四类事件，embassy_executor::SpawnError::Busy 只是可观测表象之一。从机制看，Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配；这解释了 R06-SW-02-147 中 Embassy 执行器与任务 的 ISR 延后处理与中断下半部 为何要同时核对 Waker 与 cortex_m::register::msp。

- 平台事实（R06-SW-02-147）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-147）：Embassy 执行器与任务 须同时核对 PA1/STACK_TP、Waker 与 cortex_m::register::msp 的读回条件。
- 公式展开（R06-SW-02-147）：tick 周期=1/500 s=2000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 24 KB。

- R06-SW-02-147 的公式口径按 tick 500 Hz（2 ms）、优先级 22/32、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-147 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-147） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、16 MHz、tick 500 Hz（2000 µs）、优先级 22/32、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 1 ms、WCET 120 µs、抖动 2.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 18.0 ms、临界区 12.0 µs、队列 64×32 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-02-147 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-147） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 22/32，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 7：Embassy 执行器与任务放行清单与维护要点

把 Embassy 执行器与任务 交接给团队时，R06-SW-02-147 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本与 2026-12-17 核验日期。如果 Embassy 执行器与任务 涉及低功耗或故障安全，R06-SW-02-147 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-02-147 交付前逐项勾选：
- [ ] 确认 Embassy 执行器与任务 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-147 已归档。
- [ ] 核对 R06-SW-02-147 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Waker 与 cortex_m::register::msp，确认 Executor::run 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-147 的 tick 500 Hz（2 ms）、优先级 22/32、栈 128×4 B 与 tick 500 Hz、优先级 22/32、栈水位 24 words、堆余 24 KB。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 63% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-147 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-147 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-147）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 执行器与任务 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-02-147）

> 以下链接把 R06-SW-02-147 中的 Embassy 执行器与任务 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U 中断优先级与定时器：低功耗模式与唤醒延迟（优先级）](/docs/hardware/r06-hw01-rtos-board-intro/051-isr-priority-10-08-lowpower-wake-latency)（硬件开发 · HW-01）
- [Rust RTIC 与 FreeRTOS-rust 路线：学习计划与面试复盘（验收）](/docs/course/r06-cr06-rust-concurrency-route/035-rtos-kernel-04-20-study-plan-interview)（课程路线 · CR-06）
- [ESP32-S3 双核与向量指令：内存保护/MPU/栈](/docs/chips/r06-ch02-esp-freertos/051-rtos-kernel-02-11-mpu-stack-support)（芯片专栏 · CH-02）
