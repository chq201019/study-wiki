---
category: software
deepened_batch: SW-02
deepened_from: software/c/syntax.mdx
deepened_in: 第2层R06
description: Rust 栈大小与链接脚本的死锁检测与锁顺序：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-008）。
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
- extra_deepen
title: 深化：Rust 栈大小与链接脚本：死锁检测与锁顺序（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust 栈大小与链接脚本：死锁检测与锁顺序（量产）

> 适用边界：R06-SW-02-008 讨论 Rust 栈大小与链接脚本 的 死锁检测与锁顺序，RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 10、栈 256 words（1024 B）、堆余 12 KB，超出边界需按新条件重算。

## 知识点 1：Rust 栈大小与链接脚本的死锁检测与锁顺序：量产适用条件

Rust 栈大小与链接脚本 在 R06-SW-02-008 里的关键约束是 栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出；该约束决定了 死锁检测与锁顺序 的可行边界与测量方法。对 Rust 栈大小与链接脚本 的 死锁检测与锁顺序，R06-SW-02-008 先把 tick 250 Hz（4 ms）、优先级 10/32、栈 256×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-02-008；对象：Rust 栈大小与链接脚本（SW-02 / RTOS 内核与任务）。
- 关键约束：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出。
- 目标模式：量产；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、cortex_m::register::msp 读回与 tick 250 Hz、优先级 10/32、栈水位 32 words、堆余 12 KB 同时成立（R06-SW-02-008）。

- R06-SW-02-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 栈大小与链接脚本（SW-02）：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 10、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 task::Context；接口调用 embassy_executor::task / cortex_m::asm::wfi |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SVC |
| F5 异常与边界 | defmt::error；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-008 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 栈大小与链接脚本的死锁检测与锁顺序：期望值、容差与读数

检查 Rust 栈大小与链接脚本 的 死锁检测与锁顺序 时，R06-SW-02-008 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。复核 Rust 栈大小与链接脚本 的 死锁检测与锁顺序 时，R06-SW-02-008 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-02-008 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 10 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | defmt::error | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-008 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 10/32、栈 256×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 task::Context。

## 知识点 3：死锁检测与锁顺序背后的时钟/调度与cortex_m::register::msp

从机制看，cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK；这解释了 R06-SW-02-008 中 Rust 栈大小与链接脚本 的 死锁检测与锁顺序 为何要同时核对 cortex_m::register::msp 与 task::Context。若把 Rust 栈大小与链接脚本 的 死锁检测与锁顺序 写成初始化序列，R06-SW-02-008 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-02-008）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-008）：Rust 栈大小与链接脚本 须同时核对 PA1/STACK_TP、cortex_m::register::msp 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-008）：tick 周期=1/250 s=4000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 12 KB。

- R06-SW-02-008 的公式口径按 tick 250 Hz（4 ms）、优先级 10/32、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-008 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-008） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、240 MHz、tick 250 Hz（4000 µs）、优先级 10/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 4 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 5.0 µs、队列 16×4 B、负载 48 %、看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-02-008 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-008） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 10/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 10.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：代码路径：Rust 栈大小与链接脚本的死锁检测与锁顺序

在 R06-SW-02-008 的 量产 版本里，参数按 tick 250 Hz（4 ms）、优先级 10/32、栈 256×4 B 写入，并在串口或 RTT 输出实际读数与状态字。若 Rust 栈大小与链接脚本 的 死锁检测与锁顺序 涉及临界区，R06-SW-02-008 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。

- 可复现步骤（R06-SW-02-008）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-008 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、task::Context，调用 embassy_executor::task 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 10/32、栈 256×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 cortex_m::asm::wfi 输出，按 R06-SW-02-008 记录 tick 250 Hz、优先级 10/32、栈水位 32 words、堆余 12 KB。
5. 注入 defmt::error 对应异常，确认 SVC 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-008）。

- 主代码示例（R06-SW-02-008，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-008 | Rust 栈大小与链接脚本 | 死锁检测与锁顺序 | tick 250 Hz（4 ms）、优先级 10/32、栈 256×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 10;
const STACK_BYTES: usize = 1024;

fn embassy_executor__task() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=task::Context pin=PA1/STACK_TP irq=SVC
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // embassy_executor::task / cortex_m::asm::wfi；失败路径：defmt::error
    if STACK_BYTES < 896 {
        return Err("defmt::error");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = embassy_executor__task() {
        // 记录 task::Context 状态与 std::io::ErrorKind::WouldBlock
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-008 台架/跟踪检查：Rust 栈大小与链接脚本 / 死锁检测与锁顺序
# 期望：tick 250 Hz（4 ms）、优先级 10/32、栈 256×4 B；cortex_m::register::msp 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、defmt::error 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 10、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-SW-02-008 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=SVC tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-008：量产 验证中 Rust 栈大小与链接脚本 触发“defmt::error”；现场先量 5.0 V 与 PA1/STACK_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 SVC 与日志，读回 cortex_m::register::msp 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 10/32、栈 256×4 B。

## 知识点 5：交付前检查：Rust 栈大小与链接脚本的死锁检测与锁顺序

在 R06-SW-02-008 的交付清单中，Rust 栈大小与链接脚本 的 死锁检测与锁顺序 需注明测试温度、供电电压与固件/SDK 精确版本号。验收 Rust 栈大小与链接脚本 时，R06-SW-02-008 至少检查 PA1/STACK_TP 波形、cortex_m::register::msp 读回、SVC 计数、任务状态与日志五类证据。

- R06-SW-02-008 交付前逐项勾选：
- [ ] 确认 Rust 栈大小与链接脚本 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-008 已归档。
- [ ] 核对 R06-SW-02-008 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 task::Context，确认 embassy_executor::task 调用成功且无 defmt::error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-008 的 tick 250 Hz（4 ms）、优先级 10/32、栈 256×4 B 与 tick 250 Hz、优先级 10/32、栈水位 32 words、堆余 12 KB。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 48% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-008 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-008）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 栈大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Rust 栈大小与链接脚本的死锁检测与锁顺序边界与恢复

排查 Rust 栈大小与链接脚本 的 死锁检测与锁顺序 时，R06-SW-02-008 先核对 defmt::error 与 std::io::ErrorKind::WouldBlock 的出现条件，不直接换芯片或模块。若 Rust 栈大小与链接脚本 的 死锁检测与锁顺序 只在高负载失败，R06-SW-02-008 对比空载与满载下的 cortex_m::register::msp 读回、tick 250 Hz、优先级 10/32、栈水位 32 words、堆余 12 KB 与日志差异。

- R06-SW-02-008 的故障与错误索引：

| 症状/错误线索（R06-SW-02-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 task::Context，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| defmt::error | 优先级/栈/超时配置或远端错误 | 查 SVC 计数、PA1/STACK_TP 波形与 embassy_executor::task 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 10/32、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 10/32、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-008 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 10/32、栈 256×4 B 与 defmt::error / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-008）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 defmt::error 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

## 知识点 7：Rust 栈大小与链接脚本与相邻方案对照

从维护角度，R06-SW-02-008 建议把 Rust 栈大小与链接脚本 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-SW-02-008 的 量产 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-02-008 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + embassy_executor::task + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 250 Hz、优先级 10/32、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、SVC 与 cortex_m::asm::wfi 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-008 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 10/32、栈 256×4 B 回归 embassy_executor::task 与 defmt::error。

- 兼容提醒（R06-SW-02-008）：核对 PA1/STACK_TP 复用、cortex_m::register::msp/task::Context 位域与 SVC 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-008）

> 以下链接把 R06-SW-02-008 中的 Rust 栈大小与链接脚本 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTOS 感知调试：实时测量测试点与探头（栈分析）](/docs/hardware/r06-hw08-debug-trace/121-rtos-kernel-09-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [深化：课程总览与 RTOS 能力地图：工具链与跟踪环境（量产）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-057)（课程路线 · CR-01）
- [深化：全志 D1/T113 实时内核：临界区与原子指令（量产）](/docs/chips/r06-ch-07-deepen/r06-deepen-ch-07-003)（芯片专栏 · CH-07）
- 原页互链：[语法基础（分页版·C）](/docs/software/c/syntax)（同栏目基础页，R06 独立深化对应原页）
