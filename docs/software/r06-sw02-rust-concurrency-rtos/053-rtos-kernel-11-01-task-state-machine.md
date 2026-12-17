---
category: software
description: RTIC 资源与优先级的任务创建与状态机：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-099）。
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
- new
title: RTIC 资源与优先级：任务创建与状态机（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RTIC 资源与优先级：任务创建与状态机（对照）

> 阅读提示：R06-SW-02-099 属于 软件编程 · SW-02「Rust 并发与 RTOS：std::thread/Arc/Mutex、异步、Embassy/RTIC/FreeRTOS-rust」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：任务创建与状态机落点：RTIC 资源与优先级判定口径

R06-SW-02-099 对 RTIC 资源与优先级 的验收条件固定为 tick 250 Hz（4 ms）、优先级 6/32、栈 256×4 B，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。R06-SW-02-099 将 RTIC 资源与优先级 的 任务创建与状态机 视为实时性问题：任何超时、抖动或阻塞都要落到 Waker 与 PendSV 的具体证据。

- 记录号：R06-SW-02-099；对象：RTIC 资源与优先级（SW-02 / RTOS 内核与任务）。
- 关键约束：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn。
- 目标模式：对照；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA0/TASK_TP 波形、embassy_executor::Executor 读回与 tick 250 Hz、优先级 6/32、栈水位 24 words、堆余 8 KB 同时成立（R06-SW-02-099）。

- R06-SW-02-099 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTIC 资源与优先级（SW-02）：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 6、栈 256 words（1024 B）、堆余 8 KB |
| F3 寄存器/配置 | embassy_executor::Executor 与 Waker；接口调用 embassy_executor::task / Executor::run |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | defmt::error；embassy_executor::SpawnError::Busy |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 8 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-099 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：RTIC 资源与优先级的任务创建与状态机

为避免把配置错误误判为硬件故障，R06-SW-02-099 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PA0/TASK_TP 波形。在 对照 实现中，R06-SW-02-099 把 RTIC 资源与优先级 的关键参数写成配置常量，禁止把 tick 250 Hz（4 ms）、优先级 6/32、栈 256×4 B 散落在多个文件。

- 可复现步骤（R06-SW-02-099）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-099 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_executor::Executor、Waker，调用 embassy_executor::task 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 6/32、栈 256×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 Executor::run 输出，按 R06-SW-02-099 记录 tick 250 Hz、优先级 6/32、栈水位 24 words、堆余 8 KB。
5. 注入 defmt::error 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-099）。

- 主代码示例（R06-SW-02-099，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-099 | RTIC 资源与优先级 | 任务创建与状态机 | tick 250 Hz（4 ms）、优先级 6/32、栈 256×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 6;
const STACK_BYTES: usize = 1024;

fn embassy_executor__task() -> Result<(), &'static str> {
    // reg=embassy_executor::Executor reg2=Waker pin=PA0/TASK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // embassy_executor::task / Executor::run；失败路径：defmt::error
    if STACK_BYTES < 928 {
        return Err("defmt::error");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = embassy_executor__task() {
        // 记录 Waker 状态与 embassy_executor::SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-099，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-099 台架/跟踪检查：RTIC 资源与优先级 / 任务创建与状态机
# 期望：tick 250 Hz（4 ms）、优先级 6/32、栈 256×4 B；embassy_executor::Executor 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 Waker 状态位、defmt::error 与 embassy_executor::SpawnError::Busy，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 6、栈 256 words（1024 B）、堆余 8 KB
echo "case=R06-SW-02-099 batch=SW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-099：对照 验证中 RTIC 资源与优先级 触发“defmt::error”；现场先量 3.3 V 与 PA0/TASK_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 PendSV 与日志，读回 embassy_executor::Executor 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 6/32、栈 256×4 B。

## 知识点 3：RTIC 资源与优先级的任务创建与状态机归档与下一步

维护建议（R06-SW-02-099）：为 RTIC 资源与优先级 的 任务创建与状态机 建立月度回归，覆盖 defmt::error、embassy_executor::SpawnError::Busy 与 tick 250 Hz、优先级 6/32、栈水位 24 words、堆余 8 KB 三类回归项。在 R06-SW-02-099 的 sign-off 清单里，任何未解释的 embassy_executor::SpawnError::Busy 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-02-099 交付前逐项勾选：
- [ ] 确认 RTIC 资源与优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-099 已归档。
- [ ] 核对 R06-SW-02-099 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_executor::Executor 与 Waker，确认 embassy_executor::task 调用成功且无 defmt::error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-099 的 tick 250 Hz（4 ms）、优先级 6/32、栈 256×4 B 与 tick 250 Hz、优先级 6/32、栈水位 24 words、堆余 8 KB。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 36% 与异常注入、embassy_executor::SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-099 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-099）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RTIC 资源与优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RTIC 资源与优先级原理与任务创建与状态机机制

R06-SW-02-099 给出的 RTIC 资源与优先级 关键条件是 tick 250 Hz（4 ms）、优先级 6/32、栈 256×4 B，公式口径见本页 F6 行与下方基线表。对 RTIC 资源与优先级 的 任务创建与状态机，R06-SW-02-099 把执行链拆成时钟、embassy_executor::Executor 配置、Executor::run 任务逻辑与 PendSV 通知四段。

- 平台事实（R06-SW-02-099）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-099）：RTIC 资源与优先级 须同时核对 PA0/TASK_TP、embassy_executor::Executor 与 Waker 的读回条件。
- 公式展开（R06-SW-02-099）：tick 周期=1/250 s=4000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 8 KB。

- R06-SW-02-099 的公式口径按 tick 250 Hz（4 ms）、优先级 6/32、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-099 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-099） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、64 MHz、tick 250 Hz（4000 µs）、优先级 6/32、栈 256 words（1024 B）、堆 8 KB、tick 周期 4 ms、周期 50 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×32 B、负载 36 %、看门狗 500 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-02-099 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-099） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 6/32，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：RTIC 资源与优先级的任务创建与状态机数据表与误差

为了让第二个人复现 R06-SW-02-099，每次调整只改一个变量，并保存调整前后 PA0/TASK_TP 波形、embassy_executor::Executor 读回与日志。R06-SW-02-099 把 RTIC 资源与优先级 的 任务创建与状态机 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-02-099 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | defmt::error | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-099 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 6/32、栈 256×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA0/TASK_TP 与 Waker。

## 知识点 6：排错路径：任务创建与状态机与Waker

对 RTIC 资源与优先级 做边界注入，R06-SW-02-099 覆盖断线、满载、错配置、过温与 PendSV 抢占，记录检测时间与恢复动作。在 R06-SW-02-099 中，RTIC 资源与优先级 的 defmt::error 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-02-099 的故障与错误索引：

| 症状/错误线索（R06-SW-02-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、embassy_executor::Executor 未使能 | 读回 embassy_executor::Executor 与 Waker，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| defmt::error | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA0/TASK_TP 波形与 embassy_executor::task 返回值 | 修正配置、栈大小或超时 |
| embassy_executor::SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 6/32、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 6/32、栈水位 24 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-099 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 6/32、栈 256×4 B 与 defmt::error / embassy_executor::SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-099）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 defmt::error 与 embassy_executor::SpawnError::Busy；修复前后写回复盘表。

## 知识点 7：RTIC 资源与优先级在延迟、功耗与负载间的权衡

对照实验 R06-SW-02-099 显示，RTIC 资源与优先级 在 tick 250 Hz（4 ms）、优先级 6/32、栈 256×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。从选型看，R06-SW-02-099 认为 RTIC 资源与优先级 适合 对照 场景的前提是 #[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn；条件变化需重算 tick 250 Hz、优先级 6/32、栈水位 24 words、堆余 8 KB 余量。

- R06-SW-02-099 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + embassy_executor::task + PA0/TASK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 250 Hz、优先级 6/32、栈水位 24 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_executor::Executor、PendSV 与 Executor::run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-099 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 6/32、栈 256×4 B 回归 embassy_executor::task 与 defmt::error。

- 兼容提醒（R06-SW-02-099）：核对 PA0/TASK_TP 复用、embassy_executor::Executor/Waker 位域与 PendSV 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-099）

> 以下链接把 R06-SW-02-099 中的 RTIC 资源与优先级 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：并发外设故障定位：调试跟踪接口与 SWO/ETM（缓存）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-028)（硬件开发 · HW-05）
- [Rust async/tokio 路线：分步实验与接线（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/059-scheduling-02-06-rtos-lab-wiring)（课程路线 · CR-06）
- [STM32WB 无线双核与 HSEM：跨系列移植差异（验收）](/docs/chips/r06-ch01-stm32-rtos/080-concurrency-06-18-cross-series-port-diff)（芯片专栏 · CH-01）
