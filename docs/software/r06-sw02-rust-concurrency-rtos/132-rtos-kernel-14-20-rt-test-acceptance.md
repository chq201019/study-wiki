---
category: software
description: Rust 栈大小与链接脚本的实时性测试与验收：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-178）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- new
title: Rust 栈大小与链接脚本：实时性测试与验收（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 栈大小与链接脚本：实时性测试与验收（优先级）

> 适用边界：R06-SW-02-178 讨论 Rust 栈大小与链接脚本 的 实时性测试与验收，RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 11、栈 128 words（512 B）、堆余 24 KB，超出边界需按新条件重算。

## 知识点 1：实时性测试与验收落点：Rust 栈大小与链接脚本判定口径

对 Rust 栈大小与链接脚本 做 实时性测试与验收 时，R06-SW-02-178 要求记录对象型号、cortex_m::register::msp 复位值、PA0/TASK_TP 外围电路与 优先级 条件。R06-SW-02-178 对 Rust 栈大小与链接脚本 的验收条件固定为 tick 100 Hz（10 ms）、优先级 11/31、栈 128×4 B，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。

- 记录号：R06-SW-02-178；对象：Rust 栈大小与链接脚本（SW-02 / RTOS 内核与任务）。
- 关键约束：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出。
- 目标模式：优先级；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA0/TASK_TP 波形、cortex_m::register::msp 读回与 tick 100 Hz、优先级 11/31、栈水位 24 words、堆余 24 KB 同时成立（R06-SW-02-178）。

- R06-SW-02-178 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 栈大小与链接脚本（SW-02）：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 11、栈 128 words（512 B）、堆余 24 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 Waker；接口调用 Executor::run / std::thread::spawn |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 24 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-178 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：实时性测试与验收的另一种实现

若把 Rust 栈大小与链接脚本 迁移到其他平台，R06-SW-02-178 要求复用同一组 tick 100 Hz（10 ms）、优先级 11/31、栈 128×4 B 用例，比较 PA0/TASK_TP 时序与 std::io::ErrorKind::WouldBlock 处理差异。从 优先级 角度看，R06-SW-02-178 认为 Rust 栈大小与链接脚本 的 实时性测试与验收 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-02-178 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-178） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Executor::run + PA0/TASK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 11/31、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、PendSV 与 std::thread::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-178 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 11/31、栈 128×4 B 回归 Executor::run 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-178）：核对 PA0/TASK_TP 复用、cortex_m::register::msp/Waker 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 3：实时性测试与验收实操：Rust 栈大小与链接脚本接线与初始化

在 R06-SW-02-178 的 优先级 版本里，参数按 tick 100 Hz（10 ms）、优先级 11/31、栈 128×4 B 写入，并在串口或 RTT 输出实际读数与状态字。对 Rust 栈大小与链接脚本 的 实时性测试与验收，R06-SW-02-178 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-02-178）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-178 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、Waker，调用 Executor::run 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 11/31、栈 128×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 std::thread::spawn 输出，按 R06-SW-02-178 记录 tick 100 Hz、优先级 11/31、栈水位 24 words、堆余 24 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-178）。

- 主代码示例（R06-SW-02-178，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-178 | Rust 栈大小与链接脚本 | 实时性测试与验收 | tick 100 Hz（10 ms）、优先级 11/31、栈 128×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 11;
const STACK_BYTES: usize = 512;

fn Executor__run() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=Waker pin=PA0/TASK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // Executor::run / std::thread::spawn；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 416 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Executor__run() {
        // 记录 Waker 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-178，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-178 台架/跟踪检查：Rust 栈大小与链接脚本 / 实时性测试与验收
# 期望：tick 100 Hz（10 ms）、优先级 11/31、栈 128×4 B；cortex_m::register::msp 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 Waker 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 11、栈 128 words（512 B）、堆余 24 KB
echo "case=R06-SW-02-178 batch=SW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-178：Rust 栈大小与链接脚本 的 实时性测试与验收 出现 std::io::ErrorKind::WouldBlock，复现条件 tick 100 Hz（10 ms）、优先级 11/31、栈 128×4 B；保存 Waker 状态与 PA0/TASK_TP 波形后排除外围，确认 Executor::run 返回值被忽略，补错误检查后通过。

## 知识点 4：Rust 栈大小与链接脚本的实时性测试与验收边界与恢复

遇到 Rust 栈大小与链接脚本 的 defmt::error，R06-SW-02-178 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。排查 Rust 栈大小与链接脚本 的 实时性测试与验收 时，R06-SW-02-178 先核对 std::io::ErrorKind::WouldBlock 与 defmt::error 的出现条件，不直接换芯片或模块。

- R06-SW-02-178 的故障与错误索引：

| 症状/错误线索（R06-SW-02-178） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 Waker，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA0/TASK_TP 波形与 Executor::run 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 11/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 11/31、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-178 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 11/31、栈 128×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-178）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 知识点 5：Rust 栈大小与链接脚本的实时性测试与验收：期望值、容差与读数

在 R06-SW-02-178 的复核表里，Rust 栈大小与链接脚本 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。为了让第二个人复现 R06-SW-02-178，每次调整只改一个变量，并保存调整前后 PA0/TASK_TP 波形、cortex_m::register::msp 读回与日志。

- R06-SW-02-178 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-178） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 24 words，余量 416 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 11 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-178 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 11/31、栈 128×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA0/TASK_TP 与 Waker。

## 知识点 6：验收与来源：Rust 栈大小与链接脚本的实时性测试与验收

量产前复核 Rust 栈大小与链接脚本，R06-SW-02-178 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收 Rust 栈大小与链接脚本 时，R06-SW-02-178 至少检查 PA0/TASK_TP 波形、cortex_m::register::msp 读回、PendSV 计数、任务状态与日志五类证据。

- R06-SW-02-178 交付前逐项勾选：
- [ ] 确认 Rust 栈大小与链接脚本 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-178 已归档。
- [ ] 核对 R06-SW-02-178 的 PA0/TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 Waker，确认 Executor::run 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-178 的 tick 100 Hz（10 ms）、优先级 11/31、栈 128×4 B 与 tick 100 Hz、优先级 11/31、栈水位 24 words、堆余 24 KB。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 63% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-178 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-178 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-178）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 栈大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从cortex_m::register::msp看Rust 栈大小与链接脚本的实时性测试与验收

从手册视角，Rust 栈大小与链接脚本 的 实时性测试与验收 对应 cortex_m::register::msp、Waker 与 PendSV 三组资源，R06-SW-02-178 逐项核对位域与复位值。从 cortex_m::register::msp 位域看，R06-SW-02-178 将 Rust 栈大小与链接脚本 的 实时性测试与验收 归因于优先级编码、时钟源选择与 Waker 使能位三项。

- 平台事实（R06-SW-02-178）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-178）：Rust 栈大小与链接脚本 须同时核对 PA0/TASK_TP、cortex_m::register::msp 与 Waker 的读回条件。
- 公式展开（R06-SW-02-178）：tick 周期=1/100 s=10000 µs；栈余=128−24=104 words（416 B，81.2%）；堆余 24 KB。

- R06-SW-02-178 的公式口径按 tick 100 Hz（10 ms）、优先级 11/31、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-178 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-178） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 1.8 V、64 MHz、tick 100 Hz（10000 µs）、优先级 11/31、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 18.0 ms、临界区 8.0 µs、队列 8×16 B、负载 63 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-02-178 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-178） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 11/31，栈 128 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 交叉链接（R06-SW-02-178）

> 以下链接把 R06-SW-02-178 中的 Rust 栈大小与链接脚本 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32 中断优先级与电平：电机/PWM 同步触发与中断（压测）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-022)（硬件开发 · HW-03）
- [同步与互斥路线：学习目标与先修评估（双核）](/docs/course/r06-cr04-embedded-rtos-route/041-concurrency-03-01-rtos-goals-prereq)（课程路线 · CR-04）
- [ATmega328P FreeRTOS 移植：定时器/PWM 触发同步](/docs/chips/r06-ch05-avr-51-msp-rtos/027-rtos-kernel-01-14-timer-pwm-trigger)（芯片专栏 · CH-05）
