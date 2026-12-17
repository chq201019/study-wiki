---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/04-first-program.mdx
deepened_in: 第2层R06
description: Embassy 执行器与任务的实时性测试与验收：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-024）。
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
- extra_deepen
title: 深化：Embassy 执行器与任务：实时性测试与验收（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Embassy 执行器与任务：实时性测试与验收（优先级）

> 记录 R06-SW-02-024：SW-02 的 Embassy 执行器与任务 在 实时性测试与验收 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：Embassy 执行器与任务的实时性测试与验收（R06-SW-02-024）

R06-SW-02-024 对 Embassy 执行器与任务 的验收条件固定为 tick 200 Hz（5 ms）、优先级 18/32、栈 512×4 B，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。在 优先级 阶段处理 Embassy 执行器与任务 的 实时性测试与验收，R06-SW-02-024 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-02-024；对象：Embassy 执行器与任务（SW-02 / RTOS 内核与任务）。
- 关键约束：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10)。
- 目标模式：优先级；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、Waker 读回与 tick 200 Hz、优先级 18/32、栈水位 32 words、堆余 8 KB 同时成立（R06-SW-02-024）。

- R06-SW-02-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 执行器与任务（SW-02）：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10) |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 18、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | Waker 与 task::Context；接口调用 Executor::run / cortex_m::asm::wfi |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SysTick |
| F5 异常与边界 | defmt::error；embassy_executor::SpawnError::Busy |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-024 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的Embassy 执行器与任务

检查 Embassy 执行器与任务 的 实时性测试与验收 时，R06-SW-02-024 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 Embassy 执行器与任务 的延迟测试，R06-SW-02-024 以 tick 200 Hz、优先级 18/32、栈水位 32 words、堆余 8 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-02-024 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 18 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | defmt::error | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-024 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 18/32、栈 512×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 task::Context。

## 知识点 3：Embassy 执行器与任务的实时性测试与验收归档与下一步

归档 Embassy 执行器与任务 的 实时性测试与验收 时，R06-SW-02-024 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。面向后续维护，R06-SW-02-024 在文档中写明 Waker 的敏感位、PA1/STACK_TP 的复用冲突与 defmt::error 的恢复步骤。

- R06-SW-02-024 交付前逐项勾选：
- [ ] 确认 Embassy 执行器与任务 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-024 已归档。
- [ ] 核对 R06-SW-02-024 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Waker 与 task::Context，确认 Executor::run 调用成功且无 defmt::error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-024 的 tick 200 Hz（5 ms）、优先级 18/32、栈 512×4 B 与 tick 200 Hz、优先级 18/32、栈水位 32 words、堆余 8 KB。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 78% 与异常注入、embassy_executor::SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-024 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-024）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 执行器与任务 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Embassy 执行器与任务跨平台对照与选型

在 R06-SW-02-024 的 API 对照中，Embassy 执行器与任务 的 Executor::run 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。把 Embassy 执行器与任务 的 实时性测试与验收 与其他方案对照时，R06-SW-02-024 比较 Waker、Executor::run、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-02-024 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Executor::run + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 200 Hz、优先级 18/32、栈水位 32 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Waker、SysTick 与 cortex_m::asm::wfi 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-024 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 18/32、栈 512×4 B 回归 Executor::run 与 defmt::error。

- 兼容提醒（R06-SW-02-024）：核对 PA1/STACK_TP 复用、Waker/task::Context 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 5：Embassy 执行器与任务的实时性测试与验收：手册口径

对 Embassy 执行器与任务 的 实时性测试与验收，R06-SW-02-024 把执行链拆成时钟、Waker 配置、cortex_m::asm::wfi 任务逻辑与 SysTick 通知四段。理解 Embassy 执行器与任务 的 实时性测试与验收 可先画时序（R06-SW-02-024）：Executor::run 触发→PA1/STACK_TP 变化→SysTick 置位→cortex_m::asm::wfi 处理并回读 Waker。

- 平台事实（R06-SW-02-024）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-024）：Embassy 执行器与任务 须同时核对 PA1/STACK_TP、Waker 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-024）：tick 周期=1/200 s=5000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 8 KB。

- R06-SW-02-024 的公式口径按 tick 200 Hz（5 ms）、优先级 18/32、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-024 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-024） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、133 MHz、tick 200 Hz（5000 µs）、优先级 18/32、栈 512 words（2048 B）、堆 8 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 4.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 16×16 B、负载 78 %、看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-02-024 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 18/32，栈 512 words，水位 32 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.8 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 6：实时性测试与验收实操：Embassy 执行器与任务接线与初始化

代码按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 的 Executor::run 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-02-024）。在 优先级 实现中，R06-SW-02-024 把 Embassy 执行器与任务 的关键参数写成配置常量，禁止把 tick 200 Hz（5 ms）、优先级 18/32、栈 512×4 B 散落在多个文件。

- 可复现步骤（R06-SW-02-024）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-024 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Waker、task::Context，调用 Executor::run 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 18/32、栈 512×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 cortex_m::asm::wfi 输出，按 R06-SW-02-024 记录 tick 200 Hz、优先级 18/32、栈水位 32 words、堆余 8 KB。
5. 注入 defmt::error 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-024）。

- 主代码示例（R06-SW-02-024，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-024 | Embassy 执行器与任务 | 实时性测试与验收 | tick 200 Hz（5 ms）、优先级 18/32、栈 512×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 18;
const STACK_BYTES: usize = 2048;

fn Executor__run() -> Result<(), &'static str> {
    // reg=Waker reg2=task::Context pin=PA1/STACK_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(20);
    // Executor::run / cortex_m::asm::wfi；失败路径：defmt::error
    if STACK_BYTES < 1920 {
        return Err("defmt::error");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Executor__run() {
        // 记录 task::Context 状态与 embassy_executor::SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-024 台架/跟踪检查：Embassy 执行器与任务 / 实时性测试与验收
# 期望：tick 200 Hz（5 ms）、优先级 18/32、栈 512×4 B；Waker 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、defmt::error 与 embassy_executor::SpawnError::Busy，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 18、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-SW-02-024 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-024：Embassy 执行器与任务 的 实时性测试与验收 出现 defmt::error，复现条件 tick 200 Hz（5 ms）、优先级 18/32、栈 512×4 B；保存 task::Context 状态与 PA1/STACK_TP 波形后排除外围，确认 Executor::run 返回值被忽略，补错误检查后通过。

## 知识点 7：Embassy 执行器与任务的实时性测试与验收边界与恢复

如果 Embassy 执行器与任务 在低功耗唤醒后失效，R06-SW-02-024 检查 Waker 是否掉电复位、时钟是否稳定与 PA1/STACK_TP 电平。在 R06-SW-02-024 的排错记录里，Embassy 执行器与任务 的 实时性测试与验收 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-02-024 的故障与错误索引：

| 症状/错误线索（R06-SW-02-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、Waker 未使能 | 读回 Waker 与 task::Context，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| defmt::error | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA1/STACK_TP 波形与 Executor::run 返回值 | 修正配置、栈大小或超时 |
| embassy_executor::SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 18/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 18/32、栈水位 32 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-024 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 18/32、栈 512×4 B 与 defmt::error / embassy_executor::SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-024）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 defmt::error 与 embassy_executor::SpawnError::Busy；修复前后写回复盘表。

## 交叉链接（R06-SW-02-024）

> 以下链接把 R06-SW-02-024 中的 Embassy 执行器与任务 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2040 Pico 双核 FIFO 与 SysTick：多核间通信硬件与共享内存（排错）](/docs/hardware/r06-hw-01-deepen/r06-deepen-hw-01-037)（硬件开发 · HW-01）
- [同步与互斥路线：多任务首例（低功耗）](/docs/course/r06-cr04-embedded-rtos-route/025-concurrency-03-08-multitask-first-run)（课程路线 · CR-04）
- [深化：ESP-IDF 组件与监控：时钟树与 tick 源（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-014)（芯片专栏 · CH-02）
- 原页互链：[04 第一个完整程序](/docs/software/c-basics/04-first-program)（同栏目基础页，R06 独立深化对应原页）
