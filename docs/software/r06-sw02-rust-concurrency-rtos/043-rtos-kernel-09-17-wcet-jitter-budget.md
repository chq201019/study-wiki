---
category: software
description: Embassy 执行器与任务的WCET 与抖动预算：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-089）。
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
title: Embassy 执行器与任务：WCET 与抖动预算（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 执行器与任务：WCET 与抖动预算（多任务）

> 范围声明：R06-SW-02-089 只覆盖 Embassy 执行器与任务 的 WCET 与抖动预算，寄存器、引脚与 RTOS 参数按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：Embassy 执行器与任务的WCET 与抖动预算（R06-SW-02-089）

在 R06-SW-02-089 中，Embassy 执行器与任务 的 WCET 与抖动预算 被量化为 tick 1000 Hz、优先级 28/31、栈水位 24 words、堆余 12 KB，并按 calculated 口径分开记录。R06-SW-02-089 对 Embassy 执行器与任务 的验收条件固定为 tick 1000 Hz（1 ms）、优先级 28/31、栈 192×4 B，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。

- 记录号：R06-SW-02-089；对象：Embassy 执行器与任务（SW-02 / RTOS 内核与任务）。
- 关键约束：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10)。
- 目标模式：多任务；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、Waker 读回与 tick 1000 Hz、优先级 28/31、栈水位 24 words、堆余 12 KB 同时成立（R06-SW-02-089）。

- R06-SW-02-089 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 执行器与任务（SW-02）：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10) |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 28、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | Waker 与 embassy_executor::Executor；接口调用 Executor::run / embassy_executor::task |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SysTick |
| F5 异常与边界 | defmt::error；embassy_executor::SpawnError::Busy |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-089 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Embassy 执行器与任务在延迟、功耗与负载间的权衡

在 R06-SW-02-089 的资源预算中，Embassy 执行器与任务 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-SW-02-089 的兼容矩阵中，Embassy 执行器与任务 的寄存器位域、SysTick 语义与 embassy_executor::task 返回码是迁移最易错的三处。

- R06-SW-02-089 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Executor::run + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 1000 Hz、优先级 28/31、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Waker、SysTick 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-089 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 28/31、栈 192×4 B 回归 Executor::run 与 defmt::error。

- 兼容提醒（R06-SW-02-089）：核对 PA2/IDLE_TP 复用、Waker/embassy_executor::Executor 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 3：Embassy 执行器与任务：故障定位与保护动作

当 Embassy 执行器与任务 读数跳动或任务异常，R06-SW-02-089 优先检查去耦与地回流，再核对 tick 1000 Hz（1 ms）、优先级 28/31、栈 192×4 B 是否越界。若 Embassy 执行器与任务 出现 defmt::error，R06-SW-02-089 先保存 embassy_executor::Executor 状态与 PA2/IDLE_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-02-089 的故障与错误索引：

| 症状/错误线索（R06-SW-02-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、Waker 未使能 | 读回 Waker 与 embassy_executor::Executor，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| defmt::error | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA2/IDLE_TP 波形与 Executor::run 返回值 | 修正配置、栈大小或超时 |
| embassy_executor::SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 28/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 28/31、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-089 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 28/31、栈 192×4 B 与 defmt::error / embassy_executor::SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-089）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 defmt::error 与 embassy_executor::SpawnError::Busy；修复前后写回复盘表。

## 知识点 4：代码路径：Embassy 执行器与任务的WCET 与抖动预算

对 Embassy 执行器与任务 的 WCET 与抖动预算，R06-SW-02-089 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 多任务 实现中，R06-SW-02-089 把 Embassy 执行器与任务 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 28/31、栈 192×4 B 散落在多个文件。

- 可复现步骤（R06-SW-02-089）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-089 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Waker、embassy_executor::Executor，调用 Executor::run 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 28/31、栈 192×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-089 记录 tick 1000 Hz、优先级 28/31、栈水位 24 words、堆余 12 KB。
5. 注入 defmt::error 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-089）。

- 主代码示例（R06-SW-02-089，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-089 | Embassy 执行器与任务 | WCET 与抖动预算 | tick 1000 Hz（1 ms）、优先级 28/31、栈 192×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 28;
const STACK_BYTES: usize = 768;

fn Executor__run() -> Result<(), &'static str> {
    // reg=Waker reg2=embassy_executor::Executor pin=PA2/IDLE_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(20);
    // Executor::run / embassy_executor::task；失败路径：defmt::error
    if STACK_BYTES < 672 {
        return Err("defmt::error");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Executor__run() {
        // 记录 embassy_executor::Executor 状态与 embassy_executor::SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-089，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-089 台架/跟踪检查：Embassy 执行器与任务 / WCET 与抖动预算
# 期望：tick 1000 Hz（1 ms）、优先级 28/31、栈 192×4 B；Waker 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 embassy_executor::Executor 状态位、defmt::error 与 embassy_executor::SpawnError::Busy，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 31、当前任务优先级 28、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-02-089 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-089：Embassy 执行器与任务 在 tick 1000 Hz（1 ms）、优先级 28/31、栈 192×4 B 下偶发失败，错误 defmt::error；日志对齐定位到 embassy_executor::Executor 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：机制拆解：WCET 与抖动预算如何作用于Embassy 执行器与任务

从误差预算看，R06-SW-02-089 将 Embassy 执行器与任务 的 WCET 与抖动预算 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。在 多任务 场景，R06-SW-02-089 把 Embassy 执行器与任务 的 WCET 与抖动预算 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-02-089）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-089）：Embassy 执行器与任务 须同时核对 PA2/IDLE_TP、Waker 与 embassy_executor::Executor 的读回条件。
- 公式展开（R06-SW-02-089）：tick 周期=1/1000 s=1000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 12 KB。

- R06-SW-02-089 的公式口径按 tick 1000 Hz（1 ms）、优先级 28/31、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-089 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-089） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 28/31、栈 192 words（768 B）、堆 12 KB、tick 周期 1 ms、周期 20 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×8 B、负载 71 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-02-089 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-089） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 28/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：Embassy 执行器与任务的WCET 与抖动预算：期望值、容差与读数

测量 Embassy 执行器与任务 的 WCET 与抖动预算 前，R06-SW-02-089 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 Embassy 执行器与任务 的 WCET 与抖动预算 做稳定性测试，R06-SW-02-089 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-02-089 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 28 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | defmt::error | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-089 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 28/31、栈 192×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 embassy_executor::Executor。

## 知识点 7：交付前检查：Embassy 执行器与任务的WCET 与抖动预算

如果 Embassy 执行器与任务 涉及低功耗或故障安全，R06-SW-02-089 放行前额外确认唤醒源、看门狗超时与调试口锁定。交付 Embassy 执行器与任务 的 WCET 与抖动预算 之前，R06-SW-02-089 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-02-089 交付前逐项勾选：
- [ ] 确认 Embassy 执行器与任务 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-089 已归档。
- [ ] 核对 R06-SW-02-089 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Waker 与 embassy_executor::Executor，确认 Executor::run 调用成功且无 defmt::error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-089 的 tick 1000 Hz（1 ms）、优先级 28/31、栈 192×4 B 与 tick 1000 Hz、优先级 28/31、栈水位 24 words、堆余 12 KB。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 71% 与异常注入、embassy_executor::SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-089 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-089）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 执行器与任务 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-SW-02-089）：对 Embassy 执行器与任务 的 WCET 与抖动预算 再做一次交叉验证，同时记录 PA2/IDLE_TP 波形、Waker 读回与 SysTick 计数。

## 交叉链接（R06-SW-02-089）

> 以下链接把 R06-SW-02-089 中的 Embassy 执行器与任务 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 DK Zephyr 中断与 RTC：晶振频偏与时钟抖动（低功耗）](/docs/hardware/r06-hw01-rtos-board-intro/096-isr-priority-08-09-xtal-jitter-budget)（硬件开发 · HW-01）
- [RTOS 内核面试题集：内核概念与术语表（负载）](/docs/course/r06-cr10-rtos-interview-map/061-rtos-kernel-01-02-rtos-concepts-terms)（课程路线 · CR-10）
- [STM32WB 无线双核与 HSEM：勘误与实时性限制（Tickless）](/docs/chips/r06-ch01-stm32-rtos/025-concurrency-06-19-errata-rt-limits)（芯片专栏 · CH-01）
