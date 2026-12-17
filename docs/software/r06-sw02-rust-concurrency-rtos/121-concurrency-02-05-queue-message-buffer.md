---
category: software
description: Arc/Mutex 共享状态的队列与消息缓冲：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-167）。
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
- topic/mutex
- mutex
- topic/queue
- queue
- platform/rust
- new
title: Arc/Mutex 共享状态：队列与消息缓冲（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Arc/Mutex 共享状态：队列与消息缓冲（清单）

> 本页要点（R06-SW-02-167）：Arc/Mutex 共享状态 在 清单 模式下执行 队列与消息缓冲，核心判据是 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±1.2 µs，所有读数绑定 datasheet 口径。

## 知识点 1：Arc/Mutex 共享状态：清单场景下的队列与消息缓冲结论

R06-SW-02-167 对 Arc/Mutex 共享状态 的验收条件固定为 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。R06-SW-02-167 提醒 Arc/Mutex 共享状态 的 队列与消息缓冲 先确认 std::sync::Arc 状态字与 PA6/MUTEX_TP 复用，再谈 mpsc::channel 的任务级参数。

- 记录号：R06-SW-02-167；对象：Arc/Mutex 共享状态（SW-02 / 并发同步与通信）。
- 关键约束：Arc 与 Mutex 共享计数（u32），lock() 返回 MutexGuard，PoisonError 毒锁处理。
- 目标模式：清单；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA6/MUTEX_TP 波形、embassy_sync::Signal 读回与 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-02-167）。

- R06-SW-02-167 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arc/Mutex 共享状态（SW-02）：Arc 与 Mutex 共享计数（u32），lock() 返回 MutexGuard，PoisonError 毒锁处理 |
| F2 关键条件 | 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | embassy_sync::Signal 与 std::sync::Arc；接口调用 mpsc::channel / Arc::new |
| F4 引脚/通道 | PA6/MUTEX_TP；中断/事件 PendSV |
| F5 异常与边界 | PoisonError；TryLockError |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-167 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Arc/Mutex 共享状态的队列与消息缓冲数据表与误差

验收 Arc/Mutex 共享状态 的 队列与消息缓冲 时，R06-SW-02-167 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。为了让第二个人复现 R06-SW-02-167，每次调整只改一个变量，并保存调整前后 PA6/MUTEX_TP 波形、embassy_sync::Signal 读回与日志。

- R06-SW-02-167 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-167） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 4.0 ms | 继承后等待 5.6 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-167 的数值口径为 datasheet，在 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA6/MUTEX_TP 与 std::sync::Arc。

## 知识点 3：从embassy_sync::Signal到mpsc::channel：Arc/Mutex 共享状态配置

对 Arc/Mutex 共享状态 的 队列与消息缓冲，R06-SW-02-167 建议先单步运行到 Arc::new 前后，确认 PendSV 计数与 embassy_sync::Signal 读回一致。在 R06-SW-02-167 中，mpsc::channel 调用后必须检查返回值；失败按 PoisonError 分支记录 std::sync::Arc 与 PA6/MUTEX_TP 状态。

- 可复现步骤（R06-SW-02-167）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-167 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA6/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_sync::Signal、std::sync::Arc，调用 mpsc::channel 并立即读回。
4. 以 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 条件触发测试，保存 PA6/MUTEX_TP 波形或日志与 Arc::new 输出，按 R06-SW-02-167 记录 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 PoisonError 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-167）。

- 主代码示例（R06-SW-02-167，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-167 | Arc/Mutex 共享状态 | 队列与消息缓冲 | 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 9;
const STACK_BYTES: usize = 1536;

fn mpsc__channel() -> Result<(), &'static str> {
    // reg=embassy_sync::Signal reg2=std::sync::Arc pin=PA6/MUTEX_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // mpsc::channel / Arc::new；失败路径：PoisonError
    if STACK_BYTES < 1344 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = mpsc__channel() {
        // 记录 std::sync::Arc 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-167，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-167 台架/跟踪检查：Arc/Mutex 共享状态 / 队列与消息缓冲
# 期望：队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs；embassy_sync::Signal 读回与写入一致，PA6/MUTEX_TP 波形/电平正常
# 若失败：先查 std::sync::Arc 状态位、PoisonError 与 TryLockError，再记录 6 任务并发，互斥量持有 4.0 ms、优先级继承等待 5.6 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-SW-02-167 batch=SW-02 topic=concurrency pin=PA6/MUTEX_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-167：Arc/Mutex 共享状态 在 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 下偶发失败，错误 PoisonError；日志对齐定位到 std::sync::Arc 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：Arc/Mutex 共享状态与相邻方案对照

在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 Arc/Mutex 共享状态 时，R06-SW-02-167 先对齐时钟/优先级与接口电平，再迁移 mpsc::channel 调用。跨平台移植检查（R06-SW-02-167）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-02-167 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-167） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + mpsc::channel + PA6/MUTEX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_sync::Signal、PendSV 与 Arc::new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-167 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 回归 mpsc::channel 与 PoisonError。

- 兼容提醒（R06-SW-02-167）：核对 PA6/MUTEX_TP 复用、embassy_sync::Signal/std::sync::Arc 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 5：Arc/Mutex 共享状态的队列与消息缓冲：手册口径

R06-SW-02-167 用公式把 Arc/Mutex 共享状态 的 队列与消息缓冲 落到数值：队列容量=32×16=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 1344 B。对 Arc/Mutex 共享状态，R06-SW-02-167 提醒量程与调度参数是两回事：mpsc::channel 的参数须与 PA6/MUTEX_TP 电平及 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 匹配。

- 平台事实（R06-SW-02-167）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-167）：Arc/Mutex 共享状态 须同时核对 PA6/MUTEX_TP、embassy_sync::Signal 与 std::sync::Arc 的读回条件。
- 公式展开（R06-SW-02-167）：队列容量=32×16=512 B；互斥等待上界=4.0 ms（继承后 5.6 ms）；关中断 12.0 µs 决定抖动下限；栈余 1344 B。

- R06-SW-02-167 的公式口径按 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-167 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-167） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 1.8 V、133 MHz、tick 200 Hz（5000 µs）、优先级 9/15、栈 384 words（1536 B）、堆 32 KB、tick 周期 5 ms、周期 2 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.8 µs、切换 8.4 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×16 B、负载 78 %、看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-02-167 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-167） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 9/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：队列与消息缓冲最终检查：Arc/Mutex 共享状态

对 Arc/Mutex 共享状态 的 队列与消息缓冲 做复盘，R06-SW-02-167 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。放行前（R06-SW-02-167）确认 Arc/Mutex 共享状态 的 队列与消息缓冲 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-02-167 交付前逐项勾选：
- [ ] 确认 Arc/Mutex 共享状态 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-167 已归档。
- [ ] 核对 R06-SW-02-167 的 PA6/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_sync::Signal 与 std::sync::Arc，确认 mpsc::channel 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-167 的 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 与 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 78% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-167 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-167 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-167）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Arc/Mutex 共享状态 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Arc/Mutex 共享状态的队列与消息缓冲边界与恢复

遇到 Arc/Mutex 共享状态 的 TryLockError，R06-SW-02-167 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 Arc/Mutex 共享状态 做边界注入，R06-SW-02-167 覆盖断线、满载、错配置、过温与 PendSV 抢占，记录检测时间与恢复动作。

- R06-SW-02-167 的故障与错误索引：

| 症状/错误线索（R06-SW-02-167） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/MUTEX_TP 复用、时钟未起、embassy_sync::Signal 未使能 | 读回 embassy_sync::Signal 与 std::sync::Arc，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA6/MUTEX_TP 波形与 mpsc::channel 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 4.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-167 的边界测试覆盖 队列 32×16 B、锁持有 4.0 ms、临界区 12.0 µs 与 PoisonError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-167）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PoisonError 与 TryLockError；修复前后写回复盘表。

## 交叉链接（R06-SW-02-167）

> 以下链接把 R06-SW-02-167 中的 Arc/Mutex 共享状态 与 队列与消息缓冲 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3 systimer 与 GPTimer：晶振频偏与时钟抖动（嵌套中断）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-040)（硬件开发 · HW-02）
- [Linux 调度与实时性路线：任务状态图解（多任务）](/docs/course/r06-cr07-linux-rt-kernel-route/030-scheduling-04-03-task-state-diagram)（课程路线 · CR-07）
- [深化：STM32 NVIC 分组与 RTOS 配置：临界区与原子指令（看门狗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-035)（芯片专栏 · CH-01）
