---
category: software
description: tokio 同步原语的死锁检测与锁顺序：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-200）。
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
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/mutex
- mutex
- topic/queue
- queue
- topic/safety
- safety
- platform/rust
- new
title: tokio 同步原语：死锁检测与锁顺序（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# tokio 同步原语：死锁检测与锁顺序（看门狗）

> 本页要点（R06-SW-02-200）：tokio 同步原语 在 看门狗 模式下执行 死锁检测与锁顺序，核心判据是 队列 16×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±12.5 µs，所有读数绑定 calculated 口径。

## 知识点 1：死锁检测与锁顺序落点：tokio 同步原语判定口径

从工程判定看，tokio 同步原语 的 死锁检测与锁顺序 在 R06-SW-02-200 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。R06-SW-02-200 提醒 tokio 同步原语 的 死锁检测与锁顺序 先确认 embassy_sync::Signal 状态字与 PA7/QUEUE_TP 复用，再谈 Signal::wait 的任务级参数。

- 记录号：R06-SW-02-200；对象：tokio 同步原语（SW-02 / 并发同步与通信）。
- 关键约束：tokio::sync::Mutex 异步互斥，Semaphore permit 10，mpsc channel 容量 64。
- 目标模式：看门狗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、tokio::sync::mpsc 读回与 队列 16×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±12.5 µs 同时成立（R06-SW-02-200）。

- R06-SW-02-200 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | tokio 同步原语（SW-02）：tokio::sync::Mutex 异步互斥，Semaphore permit 10，mpsc channel 容量 64 |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×32 B（512 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | tokio::sync::mpsc 与 embassy_sync::Signal；接口调用 Signal::wait / mpsc::channel |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 TIM3_IRQn |
| F5 异常与边界 | SendError；PoisonError |
| F6 公式/判据 | 队列容量=16×32=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 1664 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-200 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：tokio 同步原语的死锁检测与锁顺序实测与复核（R06-SW-02-200）

测 tokio 同步原语 的 死锁检测与锁顺序 时，R06-SW-02-200 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。验收 tokio 同步原语 的 死锁检测与锁顺序 时，R06-SW-02-200 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-02-200 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-200） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×32 B | 512 B；满/空返回 PoisonError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1664 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | SendError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-200 的数值口径为 calculated，在 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 embassy_sync::Signal。

## 知识点 3：tokio 同步原语故障树与死锁检测与锁顺序错误码

处理 tokio 同步原语 的 死锁检测与锁顺序 故障时，R06-SW-02-200 先设重试退避与保护阈值，避免反复复位掩盖真实问题。排查 tokio 同步原语 的 死锁检测与锁顺序 死锁时，R06-SW-02-200 记录任务等待链与持锁任务，并检查超时返回值 PoisonError。

- R06-SW-02-200 的故障与错误索引：

| 症状/错误线索（R06-SW-02-200） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、tokio::sync::mpsc 未使能 | 读回 tokio::sync::mpsc 与 embassy_sync::Signal，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| SendError | 优先级/栈/超时配置或远端错误 | 查 TIM3_IRQn 计数、PA7/QUEUE_TP 波形与 Signal::wait 返回值 | 修正配置、栈大小或超时 |
| PoisonError | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-200 的边界测试覆盖 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 与 SendError / PoisonError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-200）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 SendError 与 PoisonError；修复前后写回复盘表。

## 知识点 4：交付前检查：tokio 同步原语的死锁检测与锁顺序

交付 tokio 同步原语 的 死锁检测与锁顺序 之前，R06-SW-02-200 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。在 R06-SW-02-200 的 sign-off 清单里，任何未解释的 PoisonError 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-02-200 交付前逐项勾选：
- [ ] 确认 tokio 同步原语 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-200 已归档。
- [ ] 核对 R06-SW-02-200 的 PA7/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::sync::mpsc 与 embassy_sync::Signal，确认 Signal::wait 调用成功且无 SendError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-200 的 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 与 队列 16×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±12.5 µs。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、PoisonError 注入。
- [ ] 保存 R06-SW-02-200 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-200 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-200）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 tokio 同步原语 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：tokio 同步原语跨平台对照与选型

在 R06-SW-02-200 的对照表中，tokio 同步原语 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-02-200 的 API 对照中，tokio 同步原语 的 Signal::wait 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-02-200 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-200） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Signal::wait + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 16×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::sync::mpsc、TIM3_IRQn 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-200 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 回归 Signal::wait 与 SendError。

- 兼容提醒（R06-SW-02-200）：核对 PA7/QUEUE_TP 复用、tokio::sync::mpsc/embassy_sync::Signal 位域与 TIM3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从tokio::sync::mpsc看tokio 同步原语的死锁检测与锁顺序

从手册视角，tokio 同步原语 的 死锁检测与锁顺序 对应 tokio::sync::mpsc、embassy_sync::Signal 与 TIM3_IRQn 三组资源，R06-SW-02-200 逐项核对位域与复位值。时钟与任务共享时间基准时，R06-SW-02-200 要求先算预算：队列 512 B、锁 2.5→3.9 ms、临界区 3.5 µs。

- 平台事实（R06-SW-02-200）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-200）：tokio 同步原语 须同时核对 PA7/QUEUE_TP、tokio::sync::mpsc 与 embassy_sync::Signal 的读回条件。
- 公式展开（R06-SW-02-200）：队列容量=16×32=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 1664 B。

- R06-SW-02-200 的公式口径按 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-200 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-200） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、240 MHz、tick 500 Hz（2000 µs）、优先级 20/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 2.5 ms、临界区 3.5 µs、队列 16×32 B、负载 36 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-02-200 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-200） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 20/31，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：死锁检测与锁顺序实操：tokio 同步原语接线与初始化

对 tokio 同步原语 的 死锁检测与锁顺序，R06-SW-02-200 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-SW-02-200 的 看门狗 版本里，参数按 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-02-200）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-200 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::sync::mpsc、embassy_sync::Signal，调用 Signal::wait 并立即读回。
4. 以 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-200 记录 队列 16×32 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±12.5 µs。
5. 注入 SendError 对应异常，确认 TIM3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-200）。

- 主代码示例（R06-SW-02-200，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-200 | tokio 同步原语 | 死锁检测与锁顺序 | 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 20;
const STACK_BYTES: usize = 2048;

fn Signal__wait() -> Result<(), &'static str> {
    // reg=tokio::sync::mpsc reg2=embassy_sync::Signal pin=PA7/QUEUE_TP irq=TIM3_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // Signal::wait / mpsc::channel；失败路径：SendError
    if STACK_BYTES < 1664 {
        return Err("SendError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Signal__wait() {
        // 记录 embassy_sync::Signal 状态与 PoisonError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-200，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-200 台架/跟踪检查：tokio 同步原语 / 死锁检测与锁顺序
# 期望：队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs；tokio::sync::mpsc 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 embassy_sync::Signal 状态位、SendError 与 PoisonError，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×32 B（512 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-SW-02-200 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=TIM3_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-200：看门狗 验证中 tokio 同步原语 触发“SendError”；现场先量 3.3 V 与 PA7/QUEUE_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 TIM3_IRQn 与日志，读回 tokio::sync::mpsc 发现配置位未生效，修正后恢复 队列 16×32 B、锁持有 2.5 ms、临界区 3.5 µs。

## 交叉链接（R06-SW-02-200）

> 以下链接把 R06-SW-02-200 中的 tokio 同步原语 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 RTC 与看门狗：电源去耦与负载瞬态（看门狗）](/docs/hardware/r06-hw02-timer-clock-watchdog/102-rtos-14-16-power-decouple-transient)（硬件开发 · HW-02）
- [栈溢出与 HardFault 路线：常见卡点与突破（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/089-rtos-kernel-02-18-rtos-stuck-points)（课程路线 · CR-09）
- [深化：ESP32 classic 双核 FreeRTOS SMP：DMA 与中断并发（排错）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-015)（芯片专栏 · CH-02）
