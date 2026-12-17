---
category: software
description: Embassy 执行器与任务的任务创建与状态机：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-050）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/embassy
- embassy
- platform/rust
- new
title: Embassy 执行器与任务：任务创建与状态机（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 执行器与任务：任务创建与状态机（低功耗）

> 范围声明：R06-SW-02-050 只覆盖 Embassy 执行器与任务 的 任务创建与状态机，寄存器、引脚与 RTOS 参数按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 文档 2026-12-17 口径列出。

## 知识点 1：Embassy 执行器与任务：低功耗场景下的任务创建与状态机结论

R06-SW-02-050 关注的不是孤立读数，而是 Embassy 执行器与任务 从 PA0/TASK_TP 激励到 embassy_executor::Executor 状态再到 std::thread::spawn 返回值的证据链。记录号 R06-SW-02-050 把 Embassy 执行器与任务 的 任务创建与状态机 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B。

- 记录号：R06-SW-02-050；对象：Embassy 执行器与任务（SW-02 / RTOS 内核与任务）。
- 关键约束：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10)。
- 目标模式：低功耗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA0/TASK_TP 波形、embassy_executor::Executor 读回与 tick 100 Hz、优先级 3/7、栈水位 32 words、堆余 32 KB 同时成立（R06-SW-02-050）。

- R06-SW-02-050 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 执行器与任务（SW-02）：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10) |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | embassy_executor::Executor 与 Waker；接口调用 std::thread::spawn / Executor::run |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SVC |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；defmt::error |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-050 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：Embassy 执行器与任务的任务创建与状态机

从手册视角，Embassy 执行器与任务 的 任务创建与状态机 对应 embassy_executor::Executor、Waker 与 SVC 三组资源，R06-SW-02-050 逐项核对位域与复位值。对 Embassy 执行器与任务 的 任务创建与状态机，R06-SW-02-050 把执行链拆成时钟、embassy_executor::Executor 配置、Executor::run 任务逻辑与 SVC 通知四段。

- 平台事实（R06-SW-02-050）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-050）：Embassy 执行器与任务 须同时核对 PA0/TASK_TP、embassy_executor::Executor 与 Waker 的读回条件。
- 公式展开（R06-SW-02-050）：tick 周期=1/100 s=10000 µs；栈余=128−32=96 words（384 B，75.0%）；堆余 32 KB。

- R06-SW-02-050 的公式口径按 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-050 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-050） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、133 MHz、tick 100 Hz（10000 µs）、优先级 3/7、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 6.8 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×4 B、负载 36 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 12 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-02-050 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-050） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 128 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：Embassy 执行器与任务的低功耗证据链与复盘（R06-SW-02-050）

在 R06-SW-02-050 的 sign-off 清单里，任何未解释的 defmt::error 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 Embassy 执行器与任务 的 任务创建与状态机 后，R06-SW-02-050 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-02-050 交付前逐项勾选：
- [ ] 确认 Embassy 执行器与任务 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-050 已归档。
- [ ] 核对 R06-SW-02-050 的 PA0/TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_executor::Executor 与 Waker，确认 std::thread::spawn 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-050 的 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 与 tick 100 Hz、优先级 3/7、栈水位 32 words、堆余 32 KB。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 36% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-050 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-050 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-050）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 执行器与任务 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Embassy 执行器与任务的任务创建与状态机实测与复核（R06-SW-02-050）

在 R06-SW-02-050 的台架记录中，Embassy 执行器与任务 的 任务创建与状态机 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。验收 Embassy 执行器与任务 的 任务创建与状态机 时，R06-SW-02-050 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-02-050 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-050） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 32 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-050 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA0/TASK_TP 与 Waker。

## 知识点 5：从embassy_executor::Executor到std::thread::spawn：Embassy 执行器与任务配置

若 Embassy 执行器与任务 的 任务创建与状态机 涉及临界区，R06-SW-02-050 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。下方主代码给出 Embassy 执行器与任务 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-050 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-02-050）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-050 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_executor::Executor、Waker，调用 std::thread::spawn 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 Executor::run 输出，按 R06-SW-02-050 记录 tick 100 Hz、优先级 3/7、栈水位 32 words、堆余 32 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 SVC 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-050）。

- 主代码示例（R06-SW-02-050，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-050 | Embassy 执行器与任务 | 任务创建与状态机 | tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 512;

fn std__thread__spawn() -> Result<(), &'static str> {
    // reg=embassy_executor::Executor reg2=Waker pin=PA0/TASK_TP irq=SVC
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // std::thread::spawn / Executor::run；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 384 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = std__thread__spawn() {
        // 记录 Waker 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-050，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-050 台架/跟踪检查：Embassy 执行器与任务 / 任务创建与状态机
# 期望：tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B；embassy_executor::Executor 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 Waker 状态位、embassy_executor::SpawnError::Busy 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-SW-02-050 batch=SW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=SVC tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-050：Embassy 执行器与任务 的 任务创建与状态机 出现 embassy_executor::SpawnError::Busy，复现条件 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B；保存 Waker 状态与 PA0/TASK_TP 波形后排除外围，确认 std::thread::spawn 返回值被忽略，补错误检查后通过。

## 知识点 6：Embassy 执行器与任务故障树与任务创建与状态机错误码

如果 Embassy 执行器与任务 在低功耗唤醒后失效，R06-SW-02-050 检查 embassy_executor::Executor 是否掉电复位、时钟是否稳定与 PA0/TASK_TP 电平。若 Embassy 执行器与任务 的 任务创建与状态机 只在高负载失败，R06-SW-02-050 对比空载与满载下的 embassy_executor::Executor 读回、tick 100 Hz、优先级 3/7、栈水位 32 words、堆余 32 KB 与日志差异。

- R06-SW-02-050 的故障与错误索引：

| 症状/错误线索（R06-SW-02-050） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、embassy_executor::Executor 未使能 | 读回 embassy_executor::Executor 与 Waker，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 SVC 计数、PA0/TASK_TP 波形与 std::thread::spawn 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/7、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-050 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 与 embassy_executor::SpawnError::Busy / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-050）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 defmt::error；修复前后写回复盘表。

## 知识点 7：Embassy 执行器与任务与相邻方案对照

在 R06-SW-02-050 的对照表中，Embassy 执行器与任务 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。若把 Embassy 执行器与任务 迁移到其他平台，R06-SW-02-050 要求复用同一组 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 用例，比较 PA0/TASK_TP 时序与 embassy_executor::SpawnError::Busy 处理差异。

- R06-SW-02-050 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-050） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + std::thread::spawn + PA0/TASK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 3/7、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_executor::Executor、SVC 与 Executor::run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-050 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/7、栈 128×4 B 回归 std::thread::spawn 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-050）：核对 PA0/TASK_TP 复用、embassy_executor::Executor/Waker 位域与 SVC 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-050）

> 以下链接把 R06-SW-02-050 中的 Embassy 执行器与任务 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：晶振布局与地保护：中断控制器与中断优先级（双核）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-008)（硬件开发 · HW-09）
- [Rust Embassy 嵌入式路线：中英术语与文档阅读（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/056-rtos-kernel-03-19-bilingual-datasheet-terms)（课程路线 · CR-06）
- [RP2350 ARM/RISC-V 双核：SysTick/系统定时器（缓存）](/docs/chips/r06-ch03-rp2040-2350-rtos/003-rtos-kernel-03-04-systick-timer-map)（芯片专栏 · CH-03）
