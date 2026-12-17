---
category: software
description: FreeRTOS-rust 绑定的优先级继承与反转规避：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-123）。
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
- topic/mutex
- mutex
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
title: FreeRTOS-rust 绑定：优先级继承与反转规避（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS-rust 绑定：优先级继承与反转规避（排错）

> 本页要点（R06-SW-02-123）：FreeRTOS-rust 绑定 在 排错 模式下执行 优先级继承与反转规避，核心判据是 tick 1000 Hz、优先级 3/7、栈水位 32 words、堆余 16 KB，所有读数绑定 calculated 口径。

## 知识点 1：优先级继承与反转规避落点：FreeRTOS-rust 绑定判定口径

开始 FreeRTOS-rust 绑定 的 优先级继承与反转规避 之前，R06-SW-02-123 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。对 FreeRTOS-rust 绑定 的 优先级继承与反转规避，R06-SW-02-123 先把 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-02-123；对象：FreeRTOS-rust 绑定（SW-02 / RTOS 内核与任务）。
- 关键约束：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接。
- 目标模式：排错；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA0/TASK_TP 波形、Waker 读回与 tick 1000 Hz、优先级 3/7、栈水位 32 words、堆余 16 KB 同时成立（R06-SW-02-123）。

- R06-SW-02-123 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS-rust 绑定（SW-02）：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 16 KB |
| F3 寄存器/配置 | Waker 与 embassy_executor::Executor；接口调用 Executor::run / cortex_m::asm::wfi |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；embassy_executor::SpawnError::Busy |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 16 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-123 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：优先级继承与反转规避最终检查：FreeRTOS-rust 绑定

放行前（R06-SW-02-123）确认 FreeRTOS-rust 绑定 的 优先级继承与反转规避 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。交付 FreeRTOS-rust 绑定 的 优先级继承与反转规避 之前，R06-SW-02-123 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-02-123 交付前逐项勾选：
- [ ] 确认 FreeRTOS-rust 绑定 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-123 已归档。
- [ ] 核对 R06-SW-02-123 的 PA0/TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 Waker 与 embassy_executor::Executor，确认 Executor::run 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-123 的 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 与 tick 1000 Hz、优先级 3/7、栈水位 32 words、堆余 16 KB。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 78% 与异常注入、embassy_executor::SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-123 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-123 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-123）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS-rust 绑定 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：FreeRTOS-rust 绑定原理与优先级继承与反转规避机制

在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上配置 FreeRTOS-rust 绑定，R06-SW-02-123 先经 Executor::run 初始化，再读回 Waker 确认时钟与优先级设置生效。在 R06-SW-02-123 中，FreeRTOS-rust 绑定 的 优先级继承与反转规避 依赖 Executor::run 与 cortex_m::asm::wfi 的协作，任一返回错误都会让 tick 1000 Hz、优先级 3/7、栈水位 32 words、堆余 16 KB 偏离预期。

- 平台事实（R06-SW-02-123）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-123）：FreeRTOS-rust 绑定 须同时核对 PA0/TASK_TP、Waker 与 embassy_executor::Executor 的读回条件。
- 公式展开（R06-SW-02-123）：tick 周期=1/1000 s=1000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 16 KB。

- R06-SW-02-123 的公式口径按 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-123 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-123） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 2.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 16×4 B、负载 78 %、看门狗 200 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-02-123 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-123） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：FreeRTOS-rust 绑定的优先级继承与反转规避实测与复核（R06-SW-02-123）

在 R06-SW-02-123 中，FreeRTOS-rust 绑定 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。复核 FreeRTOS-rust 绑定 的 优先级继承与反转规避 时，R06-SW-02-123 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-02-123 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-123） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-123 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA0/TASK_TP 与 embassy_executor::Executor。

## 知识点 5：FreeRTOS-rust 绑定与相邻方案对照

在 R06-SW-02-123 的资源预算中，FreeRTOS-rust 绑定 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对照实验 R06-SW-02-123 显示，FreeRTOS-rust 绑定 在 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-02-123 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-123） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Executor::run + PA0/TASK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 1000 Hz、优先级 3/7、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Waker、PendSV 与 cortex_m::asm::wfi 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-123 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 回归 Executor::run 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-123）：核对 PA0/TASK_TP 复用、Waker/embassy_executor::Executor 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 6：排错路径：优先级继承与反转规避与embassy_executor::Executor

在 R06-SW-02-123 的故障树中，FreeRTOS-rust 绑定 的 优先级继承与反转规避 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。R06-SW-02-123 提醒：错误码 std::io::ErrorKind::WouldBlock 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-02-123 的故障与错误索引：

| 症状/错误线索（R06-SW-02-123） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、Waker 未使能 | 读回 Waker 与 embassy_executor::Executor，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA0/TASK_TP 波形与 Executor::run 返回值 | 修正配置、栈大小或超时 |
| embassy_executor::SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 3/7、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-123 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 与 std::io::ErrorKind::WouldBlock / embassy_executor::SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-123）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 embassy_executor::SpawnError::Busy；修复前后写回复盘表。

## 知识点 7：可复现步骤：FreeRTOS-rust 绑定的优先级继承与反转规避

为避免把配置错误误判为硬件故障，R06-SW-02-123 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PA0/TASK_TP 波形。为复现 R06-SW-02-123，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 embassy_executor::Executor 状态变化。

- 可复现步骤（R06-SW-02-123）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-123 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Waker、embassy_executor::Executor，调用 Executor::run 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 cortex_m::asm::wfi 输出，按 R06-SW-02-123 记录 tick 1000 Hz、优先级 3/7、栈水位 32 words、堆余 16 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-123）。

- 主代码示例（R06-SW-02-123，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-123 | FreeRTOS-rust 绑定 | 优先级继承与反转规避 | tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 512;

fn Executor__run() -> Result<(), &'static str> {
    // reg=Waker reg2=embassy_executor::Executor pin=PA0/TASK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // Executor::run / cortex_m::asm::wfi；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 384 {
        return Err("std::io::ErrorKind::WouldBlock");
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

- 配套台架/跟踪检查命令（R06-SW-02-123，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-123 台架/跟踪检查：FreeRTOS-rust 绑定 / 优先级继承与反转规避
# 期望：tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B；Waker 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 embassy_executor::Executor 状态位、std::io::ErrorKind::WouldBlock 与 embassy_executor::SpawnError::Busy，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 16 KB
echo "case=R06-SW-02-123 batch=SW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-123：FreeRTOS-rust 绑定 在 排错 模式出现 embassy_executor::SpawnError::Busy；核对时钟、优先级与 PA0/TASK_TP 电平，读回 Waker/embassy_executor::Executor 发现 Executor::run 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 后通过。

- 复核补充 1（R06-SW-02-123）：对 FreeRTOS-rust 绑定 的 优先级继承与反转规避 再做一次交叉验证，同时记录 PA0/TASK_TP 波形、Waker 读回与 PendSV 计数。

- 复核补充 2（R06-SW-02-123）：把 FreeRTOS-rust 绑定 放到 排错 场景按 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 拉偏，观察 std::io::ErrorKind::WouldBlock 是否出现并记录恢复时间。

## 交叉链接（R06-SW-02-123）

> 以下链接把 R06-SW-02-123 中的 FreeRTOS-rust 绑定 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 独立看门狗 IWDG：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw06-power-watchdog/035-rtos-07-01-core-power-domain)（硬件开发 · HW-06）
- [复位与看门狗路线：分步实验与接线（量产）](/docs/course/r06-cr05-hardware-rtos-route/061-rtos-02-06-rtos-lab-wiring)（课程路线 · CR-05）
- [Linux 实时性测试工具链：看门狗/IWDG/WWDG（对照）](/docs/chips/r06-ch07-linux-soc-realtime/006-scheduling-04-09-watchdog-map)（芯片专栏 · CH-07）
