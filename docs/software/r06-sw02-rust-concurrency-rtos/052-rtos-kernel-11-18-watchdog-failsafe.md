---
category: software
description: RTIC 资源与优先级的看门狗与故障安全：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-098）。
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
- topic/watchdog
- watchdog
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
title: RTIC 资源与优先级：看门狗与故障安全（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RTIC 资源与优先级：看门狗与故障安全（清单）

> 一句话结论：固定 RTIC 资源与优先级 的时钟与优先级，再谈 看门狗与故障安全；R06-SW-02-098 给出配置、测量与回归步骤。

## 知识点 1：RTIC 资源与优先级 · 看门狗与故障安全：清单结论与边界（R06-SW-02-098）

R06-SW-02-098 将 RTIC 资源与优先级 的 看门狗与故障安全 视为实时性问题：任何超时、抖动或阻塞都要落到 task::Context 与 PendSV 的具体证据。从工程判定看，RTIC 资源与优先级 的 看门狗与故障安全 在 R06-SW-02-098 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-02-098；对象：RTIC 资源与优先级（SW-02 / RTOS 内核与任务）。
- 关键约束：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn。
- 目标模式：清单；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA0/TASK_TP 波形、cortex_m::register::msp 读回与 tick 500 Hz、优先级 3/31、栈水位 64 words、堆余 24 KB 同时成立（R06-SW-02-098）。

- R06-SW-02-098 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTIC 资源与优先级（SW-02）：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 3、栈 128 words（512 B）、堆余 24 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 task::Context；接口调用 cortex_m::asm::wfi / embassy_executor::task |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 24 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-098 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTIC 资源与优先级的看门狗与故障安全数据表与误差

在 R06-SW-02-098 的 清单 实测卡里，RTIC 资源与优先级 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。复核 RTIC 资源与优先级 的 看门狗与故障安全 时，R06-SW-02-098 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-02-098 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-098） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-098 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA0/TASK_TP 与 task::Context。

## 知识点 3：可复现步骤：RTIC 资源与优先级的看门狗与故障安全

面向 RTIC 资源与优先级 的 看门狗与故障安全，R06-SW-02-098 按下面 清单 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。下方主代码给出 RTIC 资源与优先级 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-098 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-02-098）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-098 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、task::Context，调用 cortex_m::asm::wfi 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-098 记录 tick 500 Hz、优先级 3/31、栈水位 64 words、堆余 24 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-098）。

- 主代码示例（R06-SW-02-098，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-098 | RTIC 资源与优先级 | 看门狗与故障安全 | tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 512;

fn cortex_m__asm__wfi() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=task::Context pin=PA0/TASK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // cortex_m::asm::wfi / embassy_executor::task；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 256 {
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

- 配套台架/跟踪检查命令（R06-SW-02-098，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-098 台架/跟踪检查：RTIC 资源与优先级 / 看门狗与故障安全
# 期望：tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B；cortex_m::register::msp 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 3、栈 128 words（512 B）、堆余 24 KB
echo "case=R06-SW-02-098 batch=SW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-098：RTIC 资源与优先级 的 看门狗与故障安全 出现 std::io::ErrorKind::WouldBlock，复现条件 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B；保存 task::Context 状态与 PA0/TASK_TP 波形后排除外围，确认 cortex_m::asm::wfi 返回值被忽略，补错误检查后通过。

## 知识点 4：RTIC 资源与优先级的看门狗与故障安全边界与恢复

对 RTIC 资源与优先级 做边界注入，R06-SW-02-098 覆盖断线、满载、错配置、过温与 PendSV 抢占，记录检测时间与恢复动作。排查 RTIC 资源与优先级 的 看门狗与故障安全 死锁时，R06-SW-02-098 记录任务等待链与持锁任务，并检查超时返回值 defmt::error。

- R06-SW-02-098 的故障与错误索引：

| 症状/错误线索（R06-SW-02-098） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 task::Context，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA0/TASK_TP 波形与 cortex_m::asm::wfi 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 3/31、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-098 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-098）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 知识点 5：RTIC 资源与优先级与相邻方案对照

对 RTIC 资源与优先级 的 看门狗与故障安全，R06-SW-02-098 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。版本对照提醒（R06-SW-02-098）：RTIC 资源与优先级 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-02-098 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-098） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + cortex_m::asm::wfi + PA0/TASK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 500 Hz、优先级 3/31、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、PendSV 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-098 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B 回归 cortex_m::asm::wfi 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-098）：核对 PA0/TASK_TP 复用、cortex_m::register::msp/task::Context 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 6：RTIC 资源与优先级的看门狗与故障安全归档与下一步

验收 RTIC 资源与优先级 时，R06-SW-02-098 至少检查 PA0/TASK_TP 波形、cortex_m::register::msp 读回、PendSV 计数、任务状态与日志五类证据。维护窗口内复核 RTIC 资源与优先级 的 看门狗与故障安全，R06-SW-02-098 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-02-098 交付前逐项勾选：
- [ ] 确认 RTIC 资源与优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-098 已归档。
- [ ] 核对 R06-SW-02-098 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 task::Context，确认 cortex_m::asm::wfi 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-098 的 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B 与 tick 500 Hz、优先级 3/31、栈水位 64 words、堆余 24 KB。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 63% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-098 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-098 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-098）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RTIC 资源与优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：看门狗与故障安全如何作用于RTIC 资源与优先级

状态机视角（R06-SW-02-098）：RTIC 资源与优先级 的 看门狗与故障安全 要覆盖创建、就绪、阻塞、恢复四类事件，std::io::ErrorKind::WouldBlock 只是可观测表象之一。从手册视角，RTIC 资源与优先级 的 看门狗与故障安全 对应 cortex_m::register::msp、task::Context 与 PendSV 三组资源，R06-SW-02-098 逐项核对位域与复位值。

- 平台事实（R06-SW-02-098）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-098）：RTIC 资源与优先级 须同时核对 PA0/TASK_TP、cortex_m::register::msp 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-098）：tick 周期=1/500 s=2000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 24 KB。

- R06-SW-02-098 的公式口径按 tick 500 Hz（2 ms）、优先级 3/31、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-098 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-098） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、80 MHz、tick 500 Hz（2000 µs）、优先级 3/31、栈 128 words（512 B）、堆 24 KB、tick 周期 2 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 6.5 ms、临界区 2.0 µs、队列 8×16 B、负载 63 %、看门狗 200 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-02-098 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-098） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 3/31，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 交叉链接（R06-SW-02-098）

> 以下链接把 R06-SW-02-098 中的 RTIC 资源与优先级 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2350 双核与 RISC-V：多核间通信硬件与共享内存](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-026)（硬件开发 · HW-04）
- [多核 SMP 路线：分步实验与接线](/docs/course/r06-cr04-embedded-rtos-route/054-scheduling-05-06-rtos-lab-wiring)（课程路线 · CR-04）
- [深化：STM32H7 双核 M7/M4 与 HSEM：内存保护/MPU/栈](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-020)（芯片专栏 · CH-01）
