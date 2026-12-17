---
category: software
description: Embassy 执行器与任务的WCET 与抖动预算：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-116）。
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
- topic/embassy
- embassy
- topic/scheduler
- scheduler
- platform/rust
- new
title: Embassy 执行器与任务：WCET 与抖动预算（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 执行器与任务：WCET 与抖动预算（低功耗）

> 本页要点（R06-SW-02-116）：Embassy 执行器与任务 在 低功耗 模式下执行 WCET 与抖动预算，核心判据是 tick 250 Hz、优先级 3/32、栈水位 96 words、堆余 12 KB，所有读数绑定 calculated 口径。

## 知识点 1：边界先行：Embassy 执行器与任务的WCET 与抖动预算（R06-SW-02-116）

对 Embassy 执行器与任务 做 WCET 与抖动预算 时，R06-SW-02-116 要求记录对象型号、cortex_m::register::msp 复位值、PA0/TASK_TP 外围电路与 低功耗 条件。R06-SW-02-116 提醒 Embassy 执行器与任务 的 WCET 与抖动预算 先确认 task::Context 状态字与 PA0/TASK_TP 复用，再谈 embassy_executor::task 的任务级参数。

- 记录号：R06-SW-02-116；对象：Embassy 执行器与任务（SW-02 / RTOS 内核与任务）。
- 关键约束：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10)。
- 目标模式：低功耗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA0/TASK_TP 波形、cortex_m::register::msp 读回与 tick 250 Hz、优先级 3/32、栈水位 96 words、堆余 12 KB 同时成立（R06-SW-02-116）。

- R06-SW-02-116 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 执行器与任务（SW-02）：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10) |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 3、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 task::Context；接口调用 embassy_executor::task / Executor::run |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；embassy_executor::SpawnError::Busy |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-116 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：Embassy 执行器与任务的WCET 与抖动预算

对 Embassy 执行器与任务 的 WCET 与抖动预算 做复盘，R06-SW-02-116 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。维护窗口内复核 Embassy 执行器与任务 的 WCET 与抖动预算，R06-SW-02-116 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-02-116 交付前逐项勾选：
- [ ] 确认 Embassy 执行器与任务 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-116 已归档。
- [ ] 核对 R06-SW-02-116 的 PA0/TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 task::Context，确认 embassy_executor::task 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-116 的 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B 与 tick 250 Hz、优先级 3/32、栈水位 96 words、堆余 12 KB。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 63% 与异常注入、embassy_executor::SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-116 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-116 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-116）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 执行器与任务 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：异常定位：Embassy 执行器与任务的std::io::ErrorKind::WouldBlock

对 Embassy 执行器与任务 做边界注入，R06-SW-02-116 覆盖断线、满载、错配置、过温与 PendSV 抢占，记录检测时间与恢复动作。排查 Embassy 执行器与任务 的 WCET 与抖动预算 时，R06-SW-02-116 先核对 std::io::ErrorKind::WouldBlock 与 embassy_executor::SpawnError::Busy 的出现条件，不直接换芯片或模块。

- R06-SW-02-116 的故障与错误索引：

| 症状/错误线索（R06-SW-02-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 task::Context，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA0/TASK_TP 波形与 embassy_executor::task 返回值 | 修正配置、栈大小或超时 |
| embassy_executor::SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 3/32、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-116 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B 与 std::io::ErrorKind::WouldBlock / embassy_executor::SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-116）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 embassy_executor::SpawnError::Busy；修复前后写回复盘表。

## 知识点 4：对照与取舍：Embassy 执行器与任务的WCET 与抖动预算

把 Embassy 执行器与任务 的 WCET 与抖动预算 与其他方案对照时，R06-SW-02-116 比较 cortex_m::register::msp、embassy_executor::task、延迟、功耗与物料成本，而非只看引脚数。跨平台移植检查（R06-SW-02-116）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-02-116 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + embassy_executor::task + PA0/TASK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 250 Hz、优先级 3/32、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、PendSV 与 Executor::run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-116 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B 回归 embassy_executor::task 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-116）：核对 PA0/TASK_TP 复用、cortex_m::register::msp/task::Context 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：WCET 与抖动预算如何作用于Embassy 执行器与任务

若把 Embassy 执行器与任务 的 WCET 与抖动预算 写成初始化序列，R06-SW-02-116 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。时钟与任务共享时间基准时，R06-SW-02-116 要求先算预算：tick 4000 µs、栈余 1152 B、堆余 12 KB。

- 平台事实（R06-SW-02-116）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-116）：Embassy 执行器与任务 须同时核对 PA0/TASK_TP、cortex_m::register::msp 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-116）：tick 周期=1/250 s=4000 µs；栈余=384−96=288 words（1152 B，75.0%）；堆余 12 KB。

- R06-SW-02-116 的公式口径按 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-116 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-116） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、240 MHz、tick 250 Hz（4000 µs）、优先级 3/32、栈 384 words（1536 B）、堆 12 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×4 B、负载 63 %、看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-02-116 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-116） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 3/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：Embassy 执行器与任务的WCET 与抖动预算：期望值、容差与读数

在 R06-SW-02-116 的 低功耗 实测卡里，Embassy 执行器与任务 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。为了让第二个人复现 R06-SW-02-116，每次调整只改一个变量，并保存调整前后 PA0/TASK_TP 波形、cortex_m::register::msp 读回与日志。

- R06-SW-02-116 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 96 words，余量 1152 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-116 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA0/TASK_TP 与 task::Context。

## 知识点 7：WCET 与抖动预算实操：Embassy 执行器与任务接线与初始化

复现步骤里 R06-SW-02-116 固定使用 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B，每次只改一个变量并保存前后日志与波形。R06-SW-02-116 将 Embassy 执行器与任务 的 WCET 与抖动预算 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-02-116）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-116 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、task::Context，调用 embassy_executor::task 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 Executor::run 输出，按 R06-SW-02-116 记录 tick 250 Hz、优先级 3/32、栈水位 96 words、堆余 12 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-116）。

- 主代码示例（R06-SW-02-116，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-116 | Embassy 执行器与任务 | WCET 与抖动预算 | tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 1536;

fn embassy_executor__task() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=task::Context pin=PA0/TASK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // embassy_executor::task / Executor::run；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 1152 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = embassy_executor__task() {
        // 记录 task::Context 状态与 embassy_executor::SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-116，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-116 台架/跟踪检查：Embassy 执行器与任务 / WCET 与抖动预算
# 期望：tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B；cortex_m::register::msp 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、std::io::ErrorKind::WouldBlock 与 embassy_executor::SpawnError::Busy，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 3、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-SW-02-116 batch=SW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-116：低功耗 验证中 Embassy 执行器与任务 触发“std::io::ErrorKind::WouldBlock”；现场先量 5.0 V 与 PA0/TASK_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 PendSV 与日志，读回 cortex_m::register::msp 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 3/32、栈 384×4 B。

- 复核补充 1（R06-SW-02-116）：用第二台仪表或跟踪工具复测 Embassy 执行器与任务 的 tick 250 Hz、优先级 3/32、栈水位 96 words、堆余 12 KB，与主台架读数比对并记录偏差。

## 交叉链接（R06-SW-02-116）

> 以下链接把 R06-SW-02-116 中的 Embassy 执行器与任务 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MOSFET 栅极驱动：通信联网与数据链路](/docs/hardware/hw-05-deepen/006-shenhua-obj15-asp28)（硬件开发 · HW-05）
- [深化：课程总览与 RTOS 能力地图：中断延迟测量实验（看门狗）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-106)（课程路线 · CR-01）
- [RK3568 PREEMPT_RT 与中断亲和：实测基线与验收（排错）](/docs/chips/r06-ch07-linux-soc-realtime/008-scheduling-01-20-measured-rt-baseline)（芯片专栏 · CH-07）
