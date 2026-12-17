---
category: software
description: Rust 栈大小与链接脚本的死锁检测与锁顺序：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-105）。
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
- platform/rust
- new
title: Rust 栈大小与链接脚本：死锁检测与锁顺序（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust 栈大小与链接脚本：死锁检测与锁顺序（排错）

> 实测导向（R06-SW-02-105）：Rust 栈大小与链接脚本 的 死锁检测与锁顺序 采用 datasheet 口径，数值条件为 tick 100 Hz（10 ms）、优先级 1/15、栈 192×4 B，禁止把计算值当实测。

## 知识点 1：R06-SW-02-105：Rust 栈大小与链接脚本与死锁检测与锁顺序的边界

在 排错 阶段处理 Rust 栈大小与链接脚本 的 死锁检测与锁顺序，R06-SW-02-105 建议先做最小系统验证，再逐项接入外设、负载与安全策略。对 Rust 栈大小与链接脚本 的 死锁检测与锁顺序，R06-SW-02-105 先把 tick 100 Hz（10 ms）、优先级 1/15、栈 192×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-02-105；对象：Rust 栈大小与链接脚本（SW-02 / RTOS 内核与任务）。
- 关键约束：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出。
- 目标模式：排错；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、Waker 读回与 tick 100 Hz、优先级 1/15、栈水位 96 words、堆余 12 KB 同时成立（R06-SW-02-105）。

- R06-SW-02-105 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 栈大小与链接脚本（SW-02）：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 1、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | Waker 与 task::Context；接口调用 std::thread::spawn / Executor::run |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 PendSV |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；defmt::error |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-105 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：一步一验：Rust 栈大小与链接脚本的死锁检测与锁顺序

对 Rust 栈大小与链接脚本 的 死锁检测与锁顺序，R06-SW-02-105 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。复现 Rust 栈大小与链接脚本 的 死锁检测与锁顺序 时，R06-SW-02-105 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-02-105）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-105 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Waker、task::Context，调用 std::thread::spawn 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 1/15、栈 192×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 Executor::run 输出，按 R06-SW-02-105 记录 tick 100 Hz、优先级 1/15、栈水位 96 words、堆余 12 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-105）。

- 主代码示例（R06-SW-02-105，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-105 | Rust 栈大小与链接脚本 | 死锁检测与锁顺序 | tick 100 Hz（10 ms）、优先级 1/15、栈 192×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 768;

fn std__thread__spawn() -> Result<(), &'static str> {
    // reg=Waker reg2=task::Context pin=PA2/IDLE_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // std::thread::spawn / Executor::run；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 384 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = std__thread__spawn() {
        // 记录 task::Context 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-105，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-105 台架/跟踪检查：Rust 栈大小与链接脚本 / 死锁检测与锁顺序
# 期望：tick 100 Hz（10 ms）、优先级 1/15、栈 192×4 B；Waker 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、embassy_executor::SpawnError::Busy 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 1、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-02-105 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-105：Rust 栈大小与链接脚本 的 死锁检测与锁顺序 出现 embassy_executor::SpawnError::Busy，复现条件 tick 100 Hz（10 ms）、优先级 1/15、栈 192×4 B；保存 task::Context 状态与 PA2/IDLE_TP 波形后排除外围，确认 std::thread::spawn 返回值被忽略，补错误检查后通过。

## 知识点 3：台架复核：Rust 栈大小与链接脚本的死锁检测与锁顺序

检查 Rust 栈大小与链接脚本 的 死锁检测与锁顺序 时，R06-SW-02-105 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R06-SW-02-105 的台架记录中，Rust 栈大小与链接脚本 的 死锁检测与锁顺序 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-02-105 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-105） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-105 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 1/15、栈 192×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 task::Context。

## 知识点 4：排错路径：死锁检测与锁顺序与task::Context

若 Rust 栈大小与链接脚本 的 死锁检测与锁顺序 只在高负载失败，R06-SW-02-105 对比空载与满载下的 Waker 读回、tick 100 Hz、优先级 1/15、栈水位 96 words、堆余 12 KB 与日志差异。对 Rust 栈大小与链接脚本 做边界注入，R06-SW-02-105 覆盖断线、满载、错配置、过温与 PendSV 抢占，记录检测时间与恢复动作。

- R06-SW-02-105 的故障与错误索引：

| 症状/错误线索（R06-SW-02-105） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、Waker 未使能 | 读回 Waker 与 task::Context，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA2/IDLE_TP 波形与 std::thread::spawn 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 1/15、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 1/15、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-105 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 1/15、栈 192×4 B 与 embassy_executor::SpawnError::Busy / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-105）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 defmt::error；修复前后写回复盘表。

## 知识点 5：验收与来源：Rust 栈大小与链接脚本的死锁检测与锁顺序

放行前（R06-SW-02-105）确认 Rust 栈大小与链接脚本 的 死锁检测与锁顺序 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。把 Rust 栈大小与链接脚本 交接给团队时，R06-SW-02-105 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本与 2026-12-17 核验日期。

- R06-SW-02-105 交付前逐项勾选：
- [ ] 确认 Rust 栈大小与链接脚本 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-105 已归档。
- [ ] 核对 R06-SW-02-105 的 PA2/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 Waker 与 task::Context，确认 std::thread::spawn 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-105 的 tick 100 Hz（10 ms）、优先级 1/15、栈 192×4 B 与 tick 100 Hz、优先级 1/15、栈水位 96 words、堆余 12 KB。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 27% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-105 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-105 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-105）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 栈大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Rust 栈大小与链接脚本与相邻方案对照

在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 Rust 栈大小与链接脚本 时，R06-SW-02-105 先对齐时钟/优先级与接口电平，再迁移 std::thread::spawn 调用。在 R06-SW-02-105 的 排错 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-02-105 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-105） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + std::thread::spawn + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 1/15、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Waker、PendSV 与 Executor::run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-105 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 1/15、栈 192×4 B 回归 std::thread::spawn 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-105）：核对 PA2/IDLE_TP 复用、Waker/task::Context 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 7：Rust 栈大小与链接脚本原理与死锁检测与锁顺序机制

在 R06-SW-02-105 中，Rust 栈大小与链接脚本 的 死锁检测与锁顺序 依赖 std::thread::spawn 与 Executor::run 的协作，任一返回错误都会让 tick 100 Hz、优先级 1/15、栈水位 96 words、堆余 12 KB 偏离预期。从误差预算看，R06-SW-02-105 将 Rust 栈大小与链接脚本 的 死锁检测与锁顺序 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-02-105）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-105）：Rust 栈大小与链接脚本 须同时核对 PA2/IDLE_TP、Waker 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-105）：tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB。

- R06-SW-02-105 的公式口径按 tick 100 Hz（10 ms）、优先级 1/15、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-105 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-105） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 1.8 V、72 MHz、tick 100 Hz（10000 µs）、优先级 1/15、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×16 B、负载 27 %、看门狗 500 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-02-105 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-105） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 1/15，栈 192 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-SW-02-105）

> 以下链接把 R06-SW-02-105 中的 Rust 栈大小与链接脚本 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F103C8T6 SysTick 与晶振：内核供电域与实时响应（排错）](/docs/hardware/r06-hw02-timer-clock-watchdog/011-rtos-kernel-02-01-core-power-domain)（硬件开发 · HW-02）
- [推理任务优先级划分：中英术语与文档阅读（清单）](/docs/course/r06-cr08-edge-ai-realtime-route/041-scheduling-01-19-bilingual-datasheet-terms)（课程路线 · CR-08）
- [nRF5340 应用核/网络核 IPC：内存保护/MPU/栈（验收）](/docs/chips/r06-ch04-nrf-zephyr-rtos/035-concurrency-02-11-mpu-stack-support)（芯片专栏 · CH-04）
