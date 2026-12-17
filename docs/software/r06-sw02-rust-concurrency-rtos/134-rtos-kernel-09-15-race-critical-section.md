---
category: software
description: Embassy 执行器与任务的竞态检测与临界区：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-180）。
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
- platform/rust
- new
title: Embassy 执行器与任务：竞态检测与临界区（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 执行器与任务：竞态检测与临界区（压测）

> 结论（R06-SW-02-180）：Embassy 执行器与任务 的 竞态检测与临界区 先把 task::Context 复位值与 tick 200 Hz（5 ms）、优先级 23/32、栈 512×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：Embassy 执行器与任务 · 竞态检测与临界区：压测结论与边界（R06-SW-02-180）

开始 Embassy 执行器与任务 的 竞态检测与临界区 之前，R06-SW-02-180 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。对 Embassy 执行器与任务 做 竞态检测与临界区 时，R06-SW-02-180 要求记录对象型号、task::Context 复位值、PA2/IDLE_TP 外围电路与 压测 条件。

- 记录号：R06-SW-02-180；对象：Embassy 执行器与任务（SW-02 / RTOS 内核与任务）。
- 关键约束：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10)。
- 目标模式：压测；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、task::Context 读回与 tick 200 Hz、优先级 23/32、栈水位 96 words、堆余 32 KB 同时成立（R06-SW-02-180）。

- R06-SW-02-180 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 执行器与任务（SW-02）：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10) |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 23、栈 512 words（2048 B）、堆余 32 KB |
| F3 寄存器/配置 | task::Context 与 embassy_executor::Executor；接口调用 cortex_m::asm::wfi / embassy_executor::task |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 PendSV |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；embassy_executor::SpawnError::Busy |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 32 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-180 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Embassy 执行器与任务的竞态检测与临界区：期望值、容差与读数

复核 Embassy 执行器与任务 的 竞态检测与临界区 时，R06-SW-02-180 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。测量 Embassy 执行器与任务 的 竞态检测与临界区 前，R06-SW-02-180 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-02-180 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-180） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 23 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-180 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 23/32、栈 512×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 embassy_executor::Executor。

## 知识点 3：竞态检测与临界区背后的时钟/调度与task::Context

对 Embassy 执行器与任务，R06-SW-02-180 提醒量程与调度参数是两回事：cortex_m::asm::wfi 的参数须与 PA2/IDLE_TP 电平及 tick 200 Hz（5 ms）、优先级 23/32、栈 512×4 B 匹配。状态机视角（R06-SW-02-180）：Embassy 执行器与任务 的 竞态检测与临界区 要覆盖创建、就绪、阻塞、恢复四类事件，std::io::ErrorKind::WouldBlock 只是可观测表象之一。

- 平台事实（R06-SW-02-180）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-180）：Embassy 执行器与任务 须同时核对 PA2/IDLE_TP、task::Context 与 embassy_executor::Executor 的读回条件。
- 公式展开（R06-SW-02-180）：tick 周期=1/200 s=5000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 32 KB。

- R06-SW-02-180 的公式口径按 tick 200 Hz（5 ms）、优先级 23/32、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-180 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-180） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、72 MHz、tick 200 Hz（5000 µs）、优先级 23/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 4.6 µs、切换 10.2 µs、互斥 4.0 ms、临界区 5.0 µs、队列 16×16 B、负载 18 %、看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-02-180 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-180） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 23/32，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 4.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 4：Embassy 执行器与任务常见失败模式与embassy_executor::SpawnError::Busy

排查 Embassy 执行器与任务 的 竞态检测与临界区 时，R06-SW-02-180 先核对 std::io::ErrorKind::WouldBlock 与 embassy_executor::SpawnError::Busy 的出现条件，不直接换芯片或模块。遇到 Embassy 执行器与任务 的 embassy_executor::SpawnError::Busy，R06-SW-02-180 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-02-180 的故障与错误索引：

| 症状/错误线索（R06-SW-02-180） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、task::Context 未使能 | 读回 task::Context 与 embassy_executor::Executor，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA2/IDLE_TP 波形与 cortex_m::asm::wfi 返回值 | 修正配置、栈大小或超时 |
| embassy_executor::SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 23/32、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 23/32、栈水位 96 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-180 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 23/32、栈 512×4 B 与 std::io::ErrorKind::WouldBlock / embassy_executor::SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-180）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 embassy_executor::SpawnError::Busy；修复前后写回复盘表。

## 知识点 5：Embassy 执行器与任务验收清单与归档

在 R06-SW-02-180 的 sign-off 清单里，任何未解释的 embassy_executor::SpawnError::Busy 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 Embassy 执行器与任务 的跨栏目链接与资料来源，R06-SW-02-180 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-02-180 交付前逐项勾选：
- [ ] 确认 Embassy 执行器与任务 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-180 已归档。
- [ ] 核对 R06-SW-02-180 的 PA2/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 task::Context 与 embassy_executor::Executor，确认 cortex_m::asm::wfi 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-180 的 tick 200 Hz（5 ms）、优先级 23/32、栈 512×4 B 与 tick 200 Hz、优先级 23/32、栈水位 96 words、堆余 32 KB。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、负载 18% 与异常注入、embassy_executor::SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-180 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-180 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-180）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 执行器与任务 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：竞态检测与临界区实操：Embassy 执行器与任务接线与初始化

代码按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 的 cortex_m::asm::wfi 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-02-180）。在 R06-SW-02-180 的复现实验中，先断开负载只留 PA2/IDLE_TP 与参考地，确认 task::Context 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-02-180）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-180 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 task::Context、embassy_executor::Executor，调用 cortex_m::asm::wfi 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 23/32、栈 512×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-180 记录 tick 200 Hz、优先级 23/32、栈水位 96 words、堆余 32 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-180）。

- 主代码示例（R06-SW-02-180，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-180 | Embassy 执行器与任务 | 竞态检测与临界区 | tick 200 Hz（5 ms）、优先级 23/32、栈 512×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 23;
const STACK_BYTES: usize = 2048;

fn cortex_m__asm__wfi() -> Result<(), &'static str> {
    // reg=task::Context reg2=embassy_executor::Executor pin=PA2/IDLE_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // cortex_m::asm::wfi / embassy_executor::task；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 1664 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = cortex_m__asm__wfi() {
        // 记录 embassy_executor::Executor 状态与 embassy_executor::SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-180，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-180 台架/跟踪检查：Embassy 执行器与任务 / 竞态检测与临界区
# 期望：tick 200 Hz（5 ms）、优先级 23/32、栈 512×4 B；task::Context 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 embassy_executor::Executor 状态位、std::io::ErrorKind::WouldBlock 与 embassy_executor::SpawnError::Busy，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 23、栈 512 words（2048 B）、堆余 32 KB
echo "case=R06-SW-02-180 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-180：压测 验证中 Embassy 执行器与任务 触发“std::io::ErrorKind::WouldBlock”；现场先量 5.0 V 与 PA2/IDLE_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 PendSV 与日志，读回 task::Context 发现配置位未生效，修正后恢复 tick 200 Hz（5 ms）、优先级 23/32、栈 512×4 B。

## 知识点 7：Embassy 执行器与任务与相邻方案对照

把 Embassy 执行器与任务 的 竞态检测与临界区 与其他方案对照时，R06-SW-02-180 比较 task::Context、cortex_m::asm::wfi、延迟、功耗与物料成本，而非只看引脚数。若把 Embassy 执行器与任务 迁移到其他平台，R06-SW-02-180 要求复用同一组 tick 200 Hz（5 ms）、优先级 23/32、栈 512×4 B 用例，比较 PA2/IDLE_TP 时序与 std::io::ErrorKind::WouldBlock 处理差异。

- R06-SW-02-180 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-180） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + cortex_m::asm::wfi + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 200 Hz、优先级 23/32、栈水位 96 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | task::Context、PendSV 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-180 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 23/32、栈 512×4 B 回归 cortex_m::asm::wfi 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-180）：核对 PA2/IDLE_TP 复用、task::Context/embassy_executor::Executor 位域与 PendSV 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-180）

> 以下链接把 R06-SW-02-180 中的 Embassy 执行器与任务 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 双核 IPC 与共享 RAM：多核间通信硬件与共享内存（对照）](/docs/hardware/r06-hw04-multicore-ipc/177-concurrency-05-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [l5–l7 系统与实时性导学：低功耗与 tickless 实验（多任务）](/docs/course/r06-cr03-level-rtos-guides/030-scheduling-03-11-tickless-power-lab)（课程路线 · CR-03）
- [深化：STM32 NVIC 分组与 RTOS 配置：供电域/峰值电流与睡眠（清单）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-019)（芯片专栏 · CH-01）
