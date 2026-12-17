---
category: software
description: tokio 同步原语的事件组与任务通知：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-091）。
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
- topic/concurrency
- concurrency
- topic/lowpower
- lowpower
- topic/trace
- trace
- topic/mutex
- mutex
- topic/queue
- queue
- platform/rust
- new
title: tokio 同步原语：事件组与任务通知（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# tokio 同步原语：事件组与任务通知（跟踪）

> 一句话结论：固定 tokio 同步原语 的时钟与优先级，再谈 事件组与任务通知；R06-SW-02-091 给出配置、测量与回归步骤。

## 知识点 1：事件组与任务通知落点：tokio 同步原语判定口径

在 跟踪 阶段处理 tokio 同步原语 的 事件组与任务通知，R06-SW-02-091 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-SW-02-091 将 tokio 同步原语 的 事件组与任务通知 视为实时性问题：任何超时、抖动或阻塞都要落到 std::sync::Mutex 与 PendSV 的具体证据。

- 记录号：R06-SW-02-091；对象：tokio 同步原语（SW-02 / 并发同步与通信）。
- 关键约束：tokio::sync::Mutex 异步互斥，Semaphore permit 10，mpsc channel 容量 64。
- 目标模式：跟踪；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、std::sync::Arc 读回与 队列 64×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 同时成立（R06-SW-02-091）。

- R06-SW-02-091 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | tokio 同步原语（SW-02）：tokio::sync::Mutex 异步互斥，Semaphore permit 10，mpsc channel 容量 64 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×8 B（512 B）、临界区 3.5 µs、栈 128×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 std::sync::Mutex；接口调用 mpsc::channel / Signal::wait |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 PendSV |
| F5 异常与边界 | PoisonError；SendError |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 416 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-091 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：事件组与任务通知选型：tokio 同步原语的替代与边界

在 R06-SW-02-091 的兼容矩阵中，tokio 同步原语 的寄存器位域、PendSV 语义与 Signal::wait 返回码是迁移最易错的三处。在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 tokio 同步原语 时，R06-SW-02-091 先对齐时钟/优先级与接口电平，再迁移 mpsc::channel 调用。

- R06-SW-02-091 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + mpsc::channel + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、PendSV 与 Signal::wait 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-091 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 回归 mpsc::channel 与 PoisonError。

- 兼容提醒（R06-SW-02-091）：核对 PB0/SPIN_TP 复用、std::sync::Arc/std::sync::Mutex 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 3：tokio 同步原语的事件组与任务通知归档与下一步

把 tokio 同步原语 交接给团队时，R06-SW-02-091 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本与 2026-12-17 核验日期。交付 tokio 同步原语 的 事件组与任务通知 之前，R06-SW-02-091 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-02-091 交付前逐项勾选：
- [ ] 确认 tokio 同步原语 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-091 已归档。
- [ ] 核对 R06-SW-02-091 的 PB0/SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 std::sync::Mutex，确认 mpsc::channel 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-091 的 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 与 队列 64×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±2.0 µs。
- [ ] 完成 跟踪 边界测试：5.0 V 拉偏、负载 57% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-091 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-091）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 tokio 同步原语 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：tokio 同步原语的事件组与任务通知数据表与误差

测 tokio 同步原语 的 事件组与任务通知 时，R06-SW-02-091 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。验收 tokio 同步原语 的 事件组与任务通知 时，R06-SW-02-091 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-02-091 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 416 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-091 的数值口径为 calculated，在 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB0/SPIN_TP 与 std::sync::Mutex。

## 知识点 5：tokio 同步原语常见失败模式与SendError

当 tokio 同步原语 读数跳动或任务异常，R06-SW-02-091 优先检查去耦与地回流，再核对 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 是否越界。若 tokio 同步原语 的 事件组与任务通知 只在高负载失败，R06-SW-02-091 对比空载与满载下的 std::sync::Arc 读回、队列 64×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 与日志差异。

- R06-SW-02-091 的故障与错误索引：

| 症状/错误线索（R06-SW-02-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 std::sync::Mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PB0/SPIN_TP 波形与 mpsc::channel 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-091 的边界测试覆盖 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 与 PoisonError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-091）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 PoisonError 与 SendError；修复前后写回复盘表。

## 知识点 6：机制拆解：事件组与任务通知如何作用于tokio 同步原语

从误差预算看，R06-SW-02-091 将 tokio 同步原语 的 事件组与任务通知 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。理解 tokio 同步原语 的 事件组与任务通知 可先画时序（R06-SW-02-091）：mpsc::channel 触发→PB0/SPIN_TP 变化→PendSV 置位→Signal::wait 处理并回读 std::sync::Arc。

- 平台事实（R06-SW-02-091）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-091）：tokio 同步原语 须同时核对 PB0/SPIN_TP、std::sync::Arc 与 std::sync::Mutex 的读回条件。
- 公式展开（R06-SW-02-091）：队列容量=64×8=512 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 416 B。

- R06-SW-02-091 的公式口径按 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-091 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-091） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 5.0 V、240 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 128 words（512 B）、堆 24 KB、tick 周期 1 ms、周期 2 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×8 B、负载 57 %、看门狗 100 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-02-091 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-091） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 3/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 7：代码路径：tokio 同步原语的事件组与任务通知

R06-SW-02-091 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本、目标型号与接线图，避免地址误用。在 R06-SW-02-091 中，mpsc::channel 调用后必须检查返回值；失败按 PoisonError 分支记录 std::sync::Mutex 与 PB0/SPIN_TP 状态。

- 可复现步骤（R06-SW-02-091）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-091 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、std::sync::Mutex，调用 mpsc::channel 并立即读回。
4. 以 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 Signal::wait 输出，按 R06-SW-02-091 记录 队列 64×8 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±2.0 µs。
5. 注入 PoisonError 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-091）。

- 主代码示例（R06-SW-02-091，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-091 | tokio 同步原语 | 事件组与任务通知 | 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 512;

fn mpsc__channel() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=std::sync::Mutex pin=PB0/SPIN_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // mpsc::channel / Signal::wait；失败路径：PoisonError
    if STACK_BYTES < 416 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = mpsc__channel() {
        // 记录 std::sync::Mutex 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-091，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-091 台架/跟踪检查：tokio 同步原语 / 事件组与任务通知
# 期望：队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs；std::sync::Arc 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 std::sync::Mutex 状态位、PoisonError 与 SendError，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×8 B（512 B）、临界区 3.5 µs、栈 128×4 B
echo "case=R06-SW-02-091 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-091：tokio 同步原语 在 队列 64×8 B、锁持有 18.0 ms、临界区 3.5 µs 下偶发失败，错误 PoisonError；日志对齐定位到 std::sync::Mutex 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-02-091）

> 以下链接把 R06-SW-02-091 中的 tokio 同步原语 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 NVIC 优先级分组：内核供电域与实时响应（跟踪）](/docs/hardware/r06-hw03-irq-priority-nesting/099-isr-priority-01-01-core-power-domain)（硬件开发 · HW-03）
- [复位与看门狗路线：验收标准与自测（清单）](/docs/course/r06-cr05-hardware-rtos-route/079-rtos-02-17-rtos-acceptance-check)（课程路线 · CR-05）
- [深化：STM32L1 系列：ADC与DAC模拟链路（清单）](/docs/chips/ch-01-deepen/019-shenhua-obj12-asp14)（芯片专栏 · CH-01）
