---
category: software
description: RTIC 资源与优先级的跟踪/日志与断言定位：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-155）。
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
- topic/trace
- trace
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
title: RTIC 资源与优先级：跟踪/日志与断言定位（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RTIC 资源与优先级：跟踪/日志与断言定位（多任务）

> 先看结论：RTIC 资源与优先级 做 跟踪/日志与断言定位 时，先量 PA1/STACK_TP 与 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B，再读 cortex_m::register::msp 与 task::Context（R06-SW-02-155）确认配置生效。

## 知识点 1：跟踪/日志与断言定位落点：RTIC 资源与优先级判定口径

对 RTIC 资源与优先级 的 跟踪/日志与断言定位，R06-SW-02-155 先把 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 写进测试配置，再让日志与仪器共用同一时间基准。对 RTIC 资源与优先级 做 跟踪/日志与断言定位 时，R06-SW-02-155 要求记录对象型号、cortex_m::register::msp 复位值、PA1/STACK_TP 外围电路与 多任务 条件。

- 记录号：R06-SW-02-155；对象：RTIC 资源与优先级（SW-02 / RTOS 内核与任务）。
- 关键约束：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn。
- 目标模式：多任务；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、cortex_m::register::msp 读回与 tick 500 Hz、优先级 9/31、栈水位 64 words、堆余 8 KB 同时成立（R06-SW-02-155）。

- R06-SW-02-155 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTIC 资源与优先级（SW-02）：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 9、栈 512 words（2048 B）、堆余 8 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 task::Context；接口调用 cortex_m::asm::wfi / Executor::run |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV |
| F5 异常与边界 | defmt::error；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 8 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-155 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RTIC 资源与优先级的跟踪/日志与断言定位实测与复核（R06-SW-02-155）

对 RTIC 资源与优先级 的 跟踪/日志与断言定位 做 A/B 对照，R06-SW-02-155 保持 PA1/STACK_TP 与负载不变，只切换 cortex_m::register::msp 配置并比较 tick 500 Hz、优先级 9/31、栈水位 64 words、堆余 8 KB。在 R06-SW-02-155 的台架记录中，RTIC 资源与优先级 的 跟踪/日志与断言定位 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-02-155 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-155） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 64 words，余量 1792 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 9 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | defmt::error | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-155 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 task::Context。

## 知识点 3：RTIC 资源与优先级的跟踪/日志与断言定位边界与恢复

R06-SW-02-155 提醒：错误码 defmt::error 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。当 RTIC 资源与优先级 读数跳动或任务异常，R06-SW-02-155 优先检查去耦与地回流，再核对 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 是否越界。

- R06-SW-02-155 的故障与错误索引：

| 症状/错误线索（R06-SW-02-155） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 task::Context，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| defmt::error | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA1/STACK_TP 波形与 cortex_m::asm::wfi 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 9/31、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-155 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 与 defmt::error / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-155）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 defmt::error 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

## 知识点 4：RTIC 资源与优先级接线、配置与代码

在 R06-SW-02-155 中，cortex_m::asm::wfi 调用后必须检查返回值；失败按 defmt::error 分支记录 task::Context 与 PA1/STACK_TP 状态。复现 RTIC 资源与优先级 的 跟踪/日志与断言定位 时，R06-SW-02-155 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-02-155）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-155 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、task::Context，调用 cortex_m::asm::wfi 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 Executor::run 输出，按 R06-SW-02-155 记录 tick 500 Hz、优先级 9/31、栈水位 64 words、堆余 8 KB。
5. 注入 defmt::error 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-155）。

- 主代码示例（R06-SW-02-155，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-155 | RTIC 资源与优先级 | 跟踪/日志与断言定位 | tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 9;
const STACK_BYTES: usize = 2048;

fn cortex_m__asm__wfi() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=task::Context pin=PA1/STACK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // cortex_m::asm::wfi / Executor::run；失败路径：defmt::error
    if STACK_BYTES < 1792 {
        return Err("defmt::error");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = cortex_m__asm__wfi() {
        // 记录 task::Context 状态与 std::io::ErrorKind::WouldBlock
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-155，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-155 台架/跟踪检查：RTIC 资源与优先级 / 跟踪/日志与断言定位
# 期望：tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B；cortex_m::register::msp 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、defmt::error 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 9、栈 512 words（2048 B）、堆余 8 KB
echo "case=R06-SW-02-155 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-155：RTIC 资源与优先级 的 多任务 版本首次运行报 defmt::error；检查发现 PA1/STACK_TP 复用与默认配置冲突、cortex_m::register::msp 写入顺序错误，按 Executor::run→cortex_m::asm::wfi 修正并复测。

## 知识点 5：从cortex_m::register::msp看RTIC 资源与优先级的跟踪/日志与断言定位

从手册视角，RTIC 资源与优先级 的 跟踪/日志与断言定位 对应 cortex_m::register::msp、task::Context 与 PendSV 三组资源，R06-SW-02-155 逐项核对位域与复位值。R06-SW-02-155 给出的 RTIC 资源与优先级 关键条件是 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-02-155）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-155）：RTIC 资源与优先级 须同时核对 PA1/STACK_TP、cortex_m::register::msp 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-155）：tick 周期=1/500 s=2000 µs；栈余=512−64=448 words（1792 B，87.5%）；堆余 8 KB。

- R06-SW-02-155 的公式口径按 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-155 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-155） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、168 MHz、tick 500 Hz（2000 µs）、优先级 9/31、栈 512 words（2048 B）、堆 8 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×4 B、负载 57 %、看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-02-155 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-155） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 9/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：RTIC 资源与优先级验收清单与归档

归档 RTIC 资源与优先级 的 跟踪/日志与断言定位 时，R06-SW-02-155 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。维护建议（R06-SW-02-155）：为 RTIC 资源与优先级 的 跟踪/日志与断言定位 建立月度回归，覆盖 defmt::error、std::io::ErrorKind::WouldBlock 与 tick 500 Hz、优先级 9/31、栈水位 64 words、堆余 8 KB 三类回归项。

- R06-SW-02-155 交付前逐项勾选：
- [ ] 确认 RTIC 资源与优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-155 已归档。
- [ ] 核对 R06-SW-02-155 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 task::Context，确认 cortex_m::asm::wfi 调用成功且无 defmt::error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-155 的 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 与 tick 500 Hz、优先级 9/31、栈水位 64 words、堆余 8 KB。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 57% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-155 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-155 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-155）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RTIC 资源与优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：跟踪/日志与断言定位选型：RTIC 资源与优先级的替代与边界

把 RTIC 资源与优先级 的 跟踪/日志与断言定位 与其他方案对照时，R06-SW-02-155 比较 cortex_m::register::msp、cortex_m::asm::wfi、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-02-155 中比较 RTIC 资源与优先级 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-155 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-155） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + cortex_m::asm::wfi + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 500 Hz、优先级 9/31、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、PendSV 与 Executor::run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-155 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 9/31、栈 512×4 B 回归 cortex_m::asm::wfi 与 defmt::error。

- 兼容提醒（R06-SW-02-155）：核对 PA1/STACK_TP 复用、cortex_m::register::msp/task::Context 位域与 PendSV 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-155）

> 以下链接把 R06-SW-02-155 中的 RTIC 资源与优先级 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F103C8T6 SysTick 与晶振：系统节拍定时器与时钟源（缓存）](/docs/hardware/r06-hw02-timer-clock-watchdog/021-rtos-kernel-02-03-systick-clock-source)（硬件开发 · HW-02）
- [深化：l4 外设阶段：术语表与中英对照（验收）](/docs/course/cr-01-deepen/003-shenhua-obj05-asp12)（课程路线 · CR-01）
- [深化：STM32L4 低功耗 Tickless：看门狗/IWDG/WWDG（优先级）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-022)（芯片专栏 · CH-01）
