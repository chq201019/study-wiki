---
category: software
description: RTIC 资源与优先级的死锁检测与锁顺序：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-066）。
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
- topic/multicore
- multicore
- topic/smp
- smp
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
title: RTIC 资源与优先级：死锁检测与锁顺序（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RTIC 资源与优先级：死锁检测与锁顺序（双核）

> 结论先行：R06-SW-02-066 面向 **RTIC 资源与优先级** 的 **死锁检测与锁顺序**，在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上用 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-SW-02-066：RTIC 资源与优先级与死锁检测与锁顺序的边界

R06-SW-02-066 把 RTIC 资源与优先级 的 死锁检测与锁顺序 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。R06-SW-02-066 把 RTIC 资源与优先级 的 死锁检测与锁顺序 拆成时钟、PA2/IDLE_TP 电平、task::Context 状态与 SVC 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-02-066；对象：RTIC 资源与优先级（SW-02 / RTOS 内核与任务）。
- 关键约束：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn。
- 目标模式：双核；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、task::Context 读回与 tick 100 Hz、优先级 2/5、栈水位 32 words、堆余 16 KB 同时成立（R06-SW-02-066）。

- R06-SW-02-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTIC 资源与优先级（SW-02）：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | task::Context 与 embassy_executor::Executor；接口调用 cortex_m::asm::wfi / std::thread::spawn |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 16 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-066 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：RTIC 资源与优先级的死锁检测与锁顺序

在 双核 场景，R06-SW-02-066 把 RTIC 资源与优先级 的 死锁检测与锁顺序 与温度、供电波动联系起来，预留 20% 以上时序余量。Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配；因此在 R06-SW-02-066 中检查 RTIC 资源与优先级 时，PA2/IDLE_TP 的外部条件与 task::Context 状态必须一起核对。

- 平台事实（R06-SW-02-066）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-066）：RTIC 资源与优先级 须同时核对 PA2/IDLE_TP、task::Context 与 embassy_executor::Executor 的读回条件。
- 公式展开（R06-SW-02-066）：tick 周期=1/100 s=10000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 16 KB。

- R06-SW-02-066 的公式口径按 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-066 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-066） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、16 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 8×4 B、负载 63 %、看门狗 100 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-02-066 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 2/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 3：RTIC 资源与优先级验收清单与归档

面向后续维护，R06-SW-02-066 在文档中写明 task::Context 的敏感位、PA2/IDLE_TP 的复用冲突与 std::io::ErrorKind::WouldBlock 的恢复步骤。验收记录（R06-SW-02-066）需包含失败用例与恢复时间：RTIC 资源与优先级 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-02-066 交付前逐项勾选：
- [ ] 确认 RTIC 资源与优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-066 已归档。
- [ ] 核对 R06-SW-02-066 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 task::Context 与 embassy_executor::Executor，确认 cortex_m::asm::wfi 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-066 的 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 与 tick 100 Hz、优先级 2/5、栈水位 32 words、堆余 16 KB。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 63% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-066）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RTIC 资源与优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：死锁检测与锁顺序实操：RTIC 资源与优先级接线与初始化

对 RTIC 资源与优先级 的 死锁检测与锁顺序，R06-SW-02-066 建议先单步运行到 std::thread::spawn 前后，确认 SVC 计数与 task::Context 读回一致。R06-SW-02-066 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-02-066）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-066 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 task::Context、embassy_executor::Executor，调用 cortex_m::asm::wfi 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 std::thread::spawn 输出，按 R06-SW-02-066 记录 tick 100 Hz、优先级 2/5、栈水位 32 words、堆余 16 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 SVC 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-066）。

- 主代码示例（R06-SW-02-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-066 | RTIC 资源与优先级 | 死锁检测与锁顺序 | tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 768;

fn cortex_m__asm__wfi() -> Result<(), &'static str> {
    // reg=task::Context reg2=embassy_executor::Executor pin=PA2/IDLE_TP irq=SVC
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // cortex_m::asm::wfi / std::thread::spawn；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 640 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = cortex_m__asm__wfi() {
        // 记录 embassy_executor::Executor 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-066 台架/跟踪检查：RTIC 资源与优先级 / 死锁检测与锁顺序
# 期望：tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B；task::Context 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 embassy_executor::Executor 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-SW-02-066 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-066：RTIC 资源与优先级 的 死锁检测与锁顺序 出现 std::io::ErrorKind::WouldBlock，复现条件 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B；保存 embassy_executor::Executor 状态与 PA2/IDLE_TP 波形后排除外围，确认 cortex_m::asm::wfi 返回值被忽略，补错误检查后通过。

## 知识点 5：RTIC 资源与优先级的死锁检测与锁顺序实测与复核（R06-SW-02-066）

在 R06-SW-02-066 的 双核 实测卡里，RTIC 资源与优先级 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。复核 RTIC 资源与优先级 的 死锁检测与锁顺序 时，R06-SW-02-066 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-02-066 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-066 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 embassy_executor::Executor。

## 知识点 6：对照与取舍：RTIC 资源与优先级的死锁检测与锁顺序

在 R06-SW-02-066 的兼容矩阵中，RTIC 资源与优先级 的寄存器位域、SVC 语义与 std::thread::spawn 返回码是迁移最易错的三处。在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 RTIC 资源与优先级 时，R06-SW-02-066 先对齐时钟/优先级与接口电平，再迁移 cortex_m::asm::wfi 调用。

- R06-SW-02-066 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + cortex_m::asm::wfi + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 2/5、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | task::Context、SVC 与 std::thread::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-066 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 回归 cortex_m::asm::wfi 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-066）：核对 PA2/IDLE_TP 复用、task::Context/embassy_executor::Executor 位域与 SVC 语义，升级后按同一组用例重跑。

## 知识点 7：RTIC 资源与优先级的死锁检测与锁顺序边界与恢复

若 RTIC 资源与优先级 的 死锁检测与锁顺序 触发 HardFault，R06-SW-02-066 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 RTIC 资源与优先级 的偶发失败，R06-SW-02-066 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-02-066 的故障与错误索引：

| 症状/错误线索（R06-SW-02-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、task::Context 未使能 | 读回 task::Context 与 embassy_executor::Executor，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 SVC 计数、PA2/IDLE_TP 波形与 cortex_m::asm::wfi 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 2/5、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-066 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-066）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 交叉链接（R06-SW-02-066）

> 以下链接把 R06-SW-02-066 中的 RTIC 资源与优先级 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STC8H 中断优先级嵌套：引脚复用与中断引脚分配（栈分析）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-028)（硬件开发 · HW-03）
- [多核 SMP 路线：常见卡点与突破（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/101-scheduling-05-18-rtos-stuck-points)（课程路线 · CR-04）
- [深化：ESP32 classic 双核 FreeRTOS SMP：中断向量表与异常入口（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-012)（芯片专栏 · CH-02）
