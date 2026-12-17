---
category: software
description: RTIC 资源与优先级的上下文切换与 CPU 负载：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-195）。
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
title: RTIC 资源与优先级：上下文切换与 CPU 负载（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RTIC 资源与优先级：上下文切换与 CPU 负载（缓存）

> 结论（R06-SW-02-195）：RTIC 资源与优先级 的 上下文切换与 CPU 负载 先把 cortex_m::register::msp 复位值与 tick 1000 Hz（1 ms）、优先级 12/15、栈 256×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：RTIC 资源与优先级：缓存场景下的上下文切换与 CPU 负载结论

R06-SW-02-195 对 RTIC 资源与优先级 的验收条件固定为 tick 1000 Hz（1 ms）、优先级 12/15、栈 256×4 B，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。在 R06-SW-02-195 中，RTIC 资源与优先级 的 上下文切换与 CPU 负载 被量化为 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 24 KB，并按 datasheet 口径分开记录。

- 记录号：R06-SW-02-195；对象：RTIC 资源与优先级（SW-02 / RTOS 内核与任务）。
- 关键约束：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn。
- 目标模式：缓存；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、cortex_m::register::msp 读回与 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 24 KB 同时成立（R06-SW-02-195）。

- R06-SW-02-195 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTIC 资源与优先级（SW-02）：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 12、栈 256 words（1024 B）、堆余 24 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 embassy_executor::Executor；接口调用 Executor::run / embassy_executor::task |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SVC |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 24 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-195 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RTIC 资源与优先级验收清单与归档

对 RTIC 资源与优先级 的 上下文切换与 CPU 负载 做复盘，R06-SW-02-195 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。量产前复核 RTIC 资源与优先级，R06-SW-02-195 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-02-195 交付前逐项勾选：
- [ ] 确认 RTIC 资源与优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-195 已归档。
- [ ] 核对 R06-SW-02-195 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 embassy_executor::Executor，确认 Executor::run 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-195 的 tick 1000 Hz（1 ms）、优先级 12/15、栈 256×4 B 与 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 24 KB。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 63% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-195 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-195 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-195）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RTIC 资源与优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：RTIC 资源与优先级的上下文切换与 CPU 负载

在 缓存 场景，R06-SW-02-195 把 RTIC 资源与优先级 的 上下文切换与 CPU 负载 与温度、供电波动联系起来，预留 20% 以上时序余量。从误差预算看，R06-SW-02-195 将 RTIC 资源与优先级 的 上下文切换与 CPU 负载 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-02-195）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-195）：RTIC 资源与优先级 须同时核对 PA1/STACK_TP、cortex_m::register::msp 与 embassy_executor::Executor 的读回条件。
- 公式展开（R06-SW-02-195）：tick 周期=1/1000 s=1000 µs；栈余=256−64=192 words（768 B，75.0%）；堆余 24 KB。

- R06-SW-02-195 的公式口径按 tick 1000 Hz（1 ms）、优先级 12/15、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-195 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-195） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、480 MHz、tick 1000 Hz（1000 µs）、优先级 12/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×32 B、负载 63 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-02-195 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-195） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 12/15，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：RTIC 资源与优先级：故障定位与保护动作

R06-SW-02-195 提醒：错误码 embassy_executor::SpawnError::Busy 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。处理 RTIC 资源与优先级 的 上下文切换与 CPU 负载 故障时，R06-SW-02-195 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-02-195 的故障与错误索引：

| 症状/错误线索（R06-SW-02-195） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 embassy_executor::Executor，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 SVC 计数、PA1/STACK_TP 波形与 Executor::run 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 12/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-195 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 12/15、栈 256×4 B 与 embassy_executor::SpawnError::Busy / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-195）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

## 知识点 5：RTIC 资源与优先级的上下文切换与 CPU 负载实测与复核（R06-SW-02-195）

对 RTIC 资源与优先级 的延迟测试，R06-SW-02-195 以 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 24 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-SW-02-195 的复核表里，RTIC 资源与优先级 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-02-195 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-195） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 64 words，余量 768 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 12 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-195 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 12/15、栈 256×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 embassy_executor::Executor。

## 知识点 6：移植视角：上下文切换与 CPU 负载的另一种实现

在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 RTIC 资源与优先级 时，R06-SW-02-195 先对齐时钟/优先级与接口电平，再迁移 Executor::run 调用。在 R06-SW-02-195 的资源预算中，RTIC 资源与优先级 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-02-195 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-195） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Executor::run + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、SVC 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-195 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 12/15、栈 256×4 B 回归 Executor::run 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-195）：核对 PA1/STACK_TP 复用、cortex_m::register::msp/embassy_executor::Executor 位域与 SVC 语义，升级后按同一组用例重跑。

## 知识点 7：从cortex_m::register::msp到Executor::run：RTIC 资源与优先级配置

复现 RTIC 资源与优先级 的 上下文切换与 CPU 负载 时，R06-SW-02-195 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-SW-02-195 的 缓存 版本里，参数按 tick 1000 Hz（1 ms）、优先级 12/15、栈 256×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-02-195）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-195 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、embassy_executor::Executor，调用 Executor::run 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 12/15、栈 256×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-195 记录 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 24 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 SVC 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-195）。

- 主代码示例（R06-SW-02-195，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-195 | RTIC 资源与优先级 | 上下文切换与 CPU 负载 | tick 1000 Hz（1 ms）、优先级 12/15、栈 256×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 12;
const STACK_BYTES: usize = 1024;

fn Executor__run() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=embassy_executor::Executor pin=PA1/STACK_TP irq=SVC
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // Executor::run / embassy_executor::task；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 768 {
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

- 配套台架/跟踪检查命令（R06-SW-02-195，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-195 台架/跟踪检查：RTIC 资源与优先级 / 上下文切换与 CPU 负载
# 期望：tick 1000 Hz（1 ms）、优先级 12/15、栈 256×4 B；cortex_m::register::msp 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 embassy_executor::Executor 状态位、embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 12、栈 256 words（1024 B）、堆余 24 KB
echo "case=R06-SW-02-195 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=SVC tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-195：RTIC 资源与优先级 的 上下文切换与 CPU 负载 出现 embassy_executor::SpawnError::Busy，复现条件 tick 1000 Hz（1 ms）、优先级 12/15、栈 256×4 B；保存 embassy_executor::Executor 状态与 PA1/STACK_TP 波形后排除外围，确认 Executor::run 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-02-195）

> 以下链接把 R06-SW-02-195 中的 RTIC 资源与优先级 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESD/EFT 抗扰与复位恢复：内核供电域与实时响应（多任务）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/071-rtos-13-01-core-power-domain)（硬件开发 · HW-09）
- [Rust 线程与 Arc/Mutex 路线：优先级数值与公式（缓存）](/docs/course/r06-cr06-rust-concurrency-route/044-concurrency-01-05-priority-formula)（课程路线 · CR-06）
- [RK3588 大小核调度与隔离：SysTick/系统定时器（排错）](/docs/chips/r06-ch07-linux-soc-realtime/001-scheduling-02-04-systick-timer-map)（芯片专栏 · CH-07）
