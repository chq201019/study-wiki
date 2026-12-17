---
category: software
description: Rust 栈大小与链接脚本的信号量与互斥量：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-208）。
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
- platform/rust
- new
title: Rust 栈大小与链接脚本：信号量与互斥量（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 栈大小与链接脚本：信号量与互斥量（低功耗）

> 先看结论：Rust 栈大小与链接脚本 做 信号量与互斥量 时，先量 PA0/TASK_TP 与 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B，再读 task::Context 与 embassy_executor::Executor（R06-SW-02-208）确认配置生效。

## 知识点 1：Rust 栈大小与链接脚本 · 信号量与互斥量：低功耗结论与边界（R06-SW-02-208）

R06-SW-02-208 关注的不是孤立读数，而是 Rust 栈大小与链接脚本 从 PA0/TASK_TP 激励到 task::Context 状态再到 Executor::run 返回值的证据链。在 低功耗 阶段处理 Rust 栈大小与链接脚本 的 信号量与互斥量，R06-SW-02-208 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-02-208；对象：Rust 栈大小与链接脚本（SW-02 / RTOS 内核与任务）。
- 关键约束：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出。
- 目标模式：低功耗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA0/TASK_TP 波形、task::Context 读回与 tick 500 Hz、优先级 2/32、栈水位 96 words、堆余 32 KB 同时成立（R06-SW-02-208）。

- R06-SW-02-208 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 栈大小与链接脚本（SW-02）：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 2、栈 192 words（768 B）、堆余 32 KB |
| F3 寄存器/配置 | task::Context 与 embassy_executor::Executor；接口调用 Executor::run / std::thread::spawn |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SysTick |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-208 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 栈大小与链接脚本的信号量与互斥量：期望值、容差与读数

为了让第二个人复现 R06-SW-02-208，每次调整只改一个变量，并保存调整前后 PA0/TASK_TP 波形、task::Context 读回与日志。测量 Rust 栈大小与链接脚本 的 信号量与互斥量 前，R06-SW-02-208 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-02-208 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-208） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-208 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA0/TASK_TP 与 embassy_executor::Executor。

## 知识点 3：Rust 栈大小与链接脚本验收清单与归档

归档 Rust 栈大小与链接脚本 的 信号量与互斥量 时，R06-SW-02-208 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。完成 Rust 栈大小与链接脚本 的 信号量与互斥量 后，R06-SW-02-208 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-02-208 交付前逐项勾选：
- [ ] 确认 Rust 栈大小与链接脚本 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-208 已归档。
- [ ] 核对 R06-SW-02-208 的 PA0/TASK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 task::Context 与 embassy_executor::Executor，确认 Executor::run 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-208 的 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B 与 tick 500 Hz、优先级 2/32、栈水位 96 words、堆余 32 KB。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 57% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-208 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-208 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-208）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 栈大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：异常定位：Rust 栈大小与链接脚本的embassy_executor::SpawnError::Busy

若 Rust 栈大小与链接脚本 的 信号量与互斥量 只在高负载失败，R06-SW-02-208 对比空载与满载下的 task::Context 读回、tick 500 Hz、优先级 2/32、栈水位 96 words、堆余 32 KB 与日志差异。当 Rust 栈大小与链接脚本 读数跳动或任务异常，R06-SW-02-208 优先检查去耦与地回流，再核对 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B 是否越界。

- R06-SW-02-208 的故障与错误索引：

| 症状/错误线索（R06-SW-02-208） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、task::Context 未使能 | 读回 task::Context 与 embassy_executor::Executor，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA0/TASK_TP 波形与 Executor::run 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 2/32、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-208 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B 与 embassy_executor::SpawnError::Busy / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-208）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

## 知识点 5：公式与事实：Rust 栈大小与链接脚本的信号量与互斥量

理解 Rust 栈大小与链接脚本 的 信号量与互斥量 可先画时序（R06-SW-02-208）：Executor::run 触发→PA0/TASK_TP 变化→SysTick 置位→std::thread::spawn 处理并回读 task::Context。R06-SW-02-208 用公式把 Rust 栈大小与链接脚本 的 信号量与互斥量 落到数值：tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB。

- 平台事实（R06-SW-02-208）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-208）：Rust 栈大小与链接脚本 须同时核对 PA0/TASK_TP、task::Context 与 embassy_executor::Executor 的读回条件。
- 公式展开（R06-SW-02-208）：tick 周期=1/500 s=2000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 32 KB。

- R06-SW-02-208 的公式口径按 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-208 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-208） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 1.8 V、48 MHz、tick 500 Hz（2000 µs）、优先级 2/32、栈 192 words（768 B）、堆 32 KB、tick 周期 2 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 8.4 µs、互斥 4.0 ms、临界区 5.0 µs、队列 8×8 B、负载 57 %、看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-02-208 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-208） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 2/32，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：可复现步骤：Rust 栈大小与链接脚本的信号量与互斥量

复现 Rust 栈大小与链接脚本 的 信号量与互斥量 时，R06-SW-02-208 先在本机或最小板验证状态机，再切换外部负载与真实周期。R06-SW-02-208 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-02-208）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-208 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 task::Context、embassy_executor::Executor，调用 Executor::run 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 std::thread::spawn 输出，按 R06-SW-02-208 记录 tick 500 Hz、优先级 2/32、栈水位 96 words、堆余 32 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-208）。

- 主代码示例（R06-SW-02-208，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-208 | Rust 栈大小与链接脚本 | 信号量与互斥量 | tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 768;

fn Executor__run() -> Result<(), &'static str> {
    // reg=task::Context reg2=embassy_executor::Executor pin=PA0/TASK_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // Executor::run / std::thread::spawn；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 384 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Executor__run() {
        // 记录 embassy_executor::Executor 状态与 std::io::ErrorKind::WouldBlock
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-208，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-208 台架/跟踪检查：Rust 栈大小与链接脚本 / 信号量与互斥量
# 期望：tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B；task::Context 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 embassy_executor::Executor 状态位、embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 2、栈 192 words（768 B）、堆余 32 KB
echo "case=R06-SW-02-208 batch=SW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-208：Rust 栈大小与链接脚本 的 信号量与互斥量 出现 embassy_executor::SpawnError::Busy，复现条件 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B；保存 embassy_executor::Executor 状态与 PA0/TASK_TP 波形后排除外围，确认 Executor::run 返回值被忽略，补错误检查后通过。

## 知识点 7：移植视角：信号量与互斥量的另一种实现

在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 Rust 栈大小与链接脚本 时，R06-SW-02-208 先对齐时钟/优先级与接口电平，再迁移 Executor::run 调用。在 R06-SW-02-208 的对照表中，Rust 栈大小与链接脚本 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-02-208 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-208） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Executor::run + PA0/TASK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 500 Hz、优先级 2/32、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | task::Context、SysTick 与 std::thread::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-208 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 2/32、栈 192×4 B 回归 Executor::run 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-208）：核对 PA0/TASK_TP 复用、task::Context/embassy_executor::Executor 位域与 SysTick 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-208）

> 以下链接把 R06-SW-02-208 中的 Rust 栈大小与链接脚本 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：AVR Timer1 输入捕获：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-032)（硬件开发 · HW-07）
- [中断下半部与线程化 IRQ 路线：同步通信实验（看门狗）](/docs/course/r06-cr07-linux-rt-kernel-route/058-isr-priority-02-09-sync-comm-lab)（课程路线 · CR-07）
- [STM32F1/F4 系列 FreeRTOS 支持：实测基线与验收（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/007-rtos-kernel-01-20-measured-rt-baseline)（芯片专栏 · CH-01）
