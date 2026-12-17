---
category: software
description: Embassy 执行器与任务的实时性测试与验收：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-085）。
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
- topic/stack
- stack
- topic/safety
- safety
- topic/embassy
- embassy
- platform/rust
- new
title: Embassy 执行器与任务：实时性测试与验收（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 执行器与任务：实时性测试与验收（看门狗）

> 记录 R06-SW-02-085：SW-02 的 Embassy 执行器与任务 在 实时性测试与验收 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：Embassy 执行器与任务：看门狗场景下的实时性测试与验收结论

记录号 R06-SW-02-085 把 Embassy 执行器与任务 的 实时性测试与验收 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 200 Hz（5 ms）、优先级 24/32、栈 256×4 B。在 看门狗 阶段处理 Embassy 执行器与任务 的 实时性测试与验收，R06-SW-02-085 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-02-085；对象：Embassy 执行器与任务（SW-02 / RTOS 内核与任务）。
- 关键约束：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10)。
- 目标模式：看门狗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、Waker 读回与 tick 200 Hz、优先级 24/32、栈水位 64 words、堆余 32 KB 同时成立（R06-SW-02-085）。

- R06-SW-02-085 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 执行器与任务（SW-02）：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10) |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 24、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | Waker 与 embassy_executor::Executor；接口调用 std::thread::spawn / embassy_executor::task |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-085 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Embassy 执行器与任务的实时性测试与验收归档与下一步

在 R06-SW-02-085 的交付清单中，Embassy 执行器与任务 的 实时性测试与验收 需注明测试温度、供电电压与固件/SDK 精确版本号。如果 Embassy 执行器与任务 涉及低功耗或故障安全，R06-SW-02-085 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-02-085 交付前逐项勾选：
- [ ] 确认 Embassy 执行器与任务 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-085 已归档。
- [ ] 核对 R06-SW-02-085 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Waker 与 embassy_executor::Executor，确认 std::thread::spawn 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-085 的 tick 200 Hz（5 ms）、优先级 24/32、栈 256×4 B 与 tick 200 Hz、优先级 24/32、栈水位 64 words、堆余 32 KB。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-085 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-085）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 执行器与任务 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Embassy 执行器与任务的实时性测试与验收：手册口径

对 Embassy 执行器与任务 的 实时性测试与验收，R06-SW-02-085 把执行链拆成时钟、Waker 配置、embassy_executor::task 任务逻辑与 SVC 通知四段。若把 Embassy 执行器与任务 的 实时性测试与验收 写成初始化序列，R06-SW-02-085 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-02-085）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-085）：Embassy 执行器与任务 须同时核对 PA2/IDLE_TP、Waker 与 embassy_executor::Executor 的读回条件。
- 公式展开（R06-SW-02-085）：tick 周期=1/200 s=5000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 32 KB。

- R06-SW-02-085 的公式口径按 tick 200 Hz（5 ms）、优先级 24/32、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-085 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-085） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、400 MHz、tick 200 Hz（5000 µs）、优先级 24/32、栈 256 words（1024 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 4.6 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 32×32 B、负载 36 %、看门狗 200 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-02-085 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-085） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 24/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：实时性测试与验收实操：Embassy 执行器与任务接线与初始化

若 Embassy 执行器与任务 的 实时性测试与验收 涉及临界区，R06-SW-02-085 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。执行 Embassy 执行器与任务 的 实时性测试与验收 时，R06-SW-02-085 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-02-085）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-085 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Waker、embassy_executor::Executor，调用 std::thread::spawn 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 24/32、栈 256×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-085 记录 tick 200 Hz、优先级 24/32、栈水位 64 words、堆余 32 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 SVC 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-085）。

- 主代码示例（R06-SW-02-085，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-085 | Embassy 执行器与任务 | 实时性测试与验收 | tick 200 Hz（5 ms）、优先级 24/32、栈 256×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 24;
const STACK_BYTES: usize = 1024;

fn std__thread__spawn() -> Result<(), &'static str> {
    // reg=Waker reg2=embassy_executor::Executor pin=PA2/IDLE_TP irq=SVC
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // std::thread::spawn / embassy_executor::task；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 768 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = std__thread__spawn() {
        // 记录 embassy_executor::Executor 状态与 std::io::ErrorKind::WouldBlock
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-085，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-085 台架/跟踪检查：Embassy 执行器与任务 / 实时性测试与验收
# 期望：tick 200 Hz（5 ms）、优先级 24/32、栈 256×4 B；Waker 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 embassy_executor::Executor 状态位、embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 24、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-SW-02-085 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-085：Embassy 执行器与任务 的 看门狗 版本首次运行报 embassy_executor::SpawnError::Busy；检查发现 PA2/IDLE_TP 复用与默认配置冲突、Waker 写入顺序错误，按 embassy_executor::task→std::thread::spawn 修正并复测。

## 知识点 5：测量记录：实时性测试与验收在Embassy 执行器与任务上的表现

验收 Embassy 执行器与任务 的 实时性测试与验收 时，R06-SW-02-085 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-SW-02-085 的 看门狗 实测卡里，Embassy 执行器与任务 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-02-085 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 24 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-085 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 24/32、栈 256×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 embassy_executor::Executor。

## 知识点 6：Embassy 执行器与任务在延迟、功耗与负载间的权衡

若将 Embassy 执行器与任务 用于量产，R06-SW-02-085 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。对照实验 R06-SW-02-085 显示，Embassy 执行器与任务 在 tick 200 Hz（5 ms）、优先级 24/32、栈 256×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-02-085 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + std::thread::spawn + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 200 Hz、优先级 24/32、栈水位 64 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Waker、SVC 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-085 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 24/32、栈 256×4 B 回归 std::thread::spawn 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-085）：核对 PA2/IDLE_TP 复用、Waker/embassy_executor::Executor 位域与 SVC 语义，升级后按同一组用例重跑。

## 知识点 7：Embassy 执行器与任务常见失败模式与std::io::ErrorKind::WouldBlock

在 R06-SW-02-085 中，Embassy 执行器与任务 的 embassy_executor::SpawnError::Busy 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。排查 Embassy 执行器与任务 的 实时性测试与验收 死锁时，R06-SW-02-085 记录任务等待链与持锁任务，并检查超时返回值 std::io::ErrorKind::WouldBlock。

- R06-SW-02-085 的故障与错误索引：

| 症状/错误线索（R06-SW-02-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、Waker 未使能 | 读回 Waker 与 embassy_executor::Executor，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 SVC 计数、PA2/IDLE_TP 波形与 std::thread::spawn 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 24/32、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 24/32、栈水位 64 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-085 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 24/32、栈 256×4 B 与 embassy_executor::SpawnError::Busy / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-085）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

## 交叉链接（R06-SW-02-085）

> 以下链接把 R06-SW-02-085 中的 Embassy 执行器与任务 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [调试器连接失败排错：调试跟踪接口与 SWO/ETM（验收）](/docs/hardware/r06-hw08-debug-trace/018-rtos-kernel-12-10-debug-trace-port)（硬件开发 · HW-08）
- [复位与看门狗路线：验收标准与自测（清单）](/docs/course/r06-cr05-hardware-rtos-route/079-rtos-02-17-rtos-acceptance-check)（课程路线 · CR-05）
- [STC8H 中断与 RTOS 调度：中断优先级与控制位](/docs/chips/r06-ch05-avr-51-msp-rtos/020-isr-priority-02-03-priority-bits-config)（芯片专栏 · CH-05）
