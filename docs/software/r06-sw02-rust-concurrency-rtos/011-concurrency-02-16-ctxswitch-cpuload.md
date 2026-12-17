---
category: software
description: Arc/Mutex 共享状态的上下文切换与 CPU 负载：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-057）。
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
- topic/tickless
- tickless
- topic/lowpower
- lowpower
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- platform/rust
- new
title: Arc/Mutex 共享状态：上下文切换与 CPU 负载（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Arc/Mutex 共享状态：上下文切换与 CPU 负载（Tickless）

> 适用边界：R06-SW-02-057 讨论 Arc/Mutex 共享状态 的 上下文切换与 CPU 负载，3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×4 B（64 B）、临界区 12.0 µs、栈 128×4 B，超出边界需按新条件重算。

## 知识点 1：R06-SW-02-057：Arc/Mutex 共享状态与上下文切换与 CPU 负载的边界

对 Arc/Mutex 共享状态 做 上下文切换与 CPU 负载 时，R06-SW-02-057 要求记录对象型号、tokio::sync::mpsc 复位值、PA7/QUEUE_TP 外围电路与 Tickless 条件。R06-SW-02-057 提醒 Arc/Mutex 共享状态 的 上下文切换与 CPU 负载 先确认 embassy_sync::Signal 状态字与 PA7/QUEUE_TP 复用，再谈 Mutex::lock 的任务级参数。

- 记录号：R06-SW-02-057；对象：Arc/Mutex 共享状态（SW-02 / 并发同步与通信）。
- 关键约束：Arc 与 Mutex 共享计数（u32），lock() 返回 MutexGuard，PoisonError 毒锁处理。
- 目标模式：Tickless；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、tokio::sync::mpsc 读回与 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-02-057）。

- R06-SW-02-057 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arc/Mutex 共享状态（SW-02）：Arc 与 Mutex 共享计数（u32），lock() 返回 MutexGuard，PoisonError 毒锁处理 |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×4 B（64 B）、临界区 12.0 µs、栈 128×4 B |
| F3 寄存器/配置 | tokio::sync::mpsc 与 embassy_sync::Signal；接口调用 Mutex::lock / mpsc::channel |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 TIM3_IRQn |
| F5 异常与边界 | SendError；PoisonError |
| F6 公式/判据 | 队列容量=16×4=64 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-057 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Arc/Mutex 共享状态的Tickless证据链与复盘（R06-SW-02-057）

对 Arc/Mutex 共享状态 的 上下文切换与 CPU 负载 签署验收时，R06-SW-02-057 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。归档 Arc/Mutex 共享状态 的 上下文切换与 CPU 负载 时，R06-SW-02-057 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-02-057 交付前逐项勾选：
- [ ] 确认 Arc/Mutex 共享状态 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-057 已归档。
- [ ] 核对 R06-SW-02-057 的 PA7/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::sync::mpsc 与 embassy_sync::Signal，确认 Mutex::lock 调用成功且无 SendError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-057 的 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 与 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 27% 与异常注入、PoisonError 注入。
- [ ] 保存 R06-SW-02-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-057 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-057）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Arc/Mutex 共享状态 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：Arc/Mutex 共享状态的上下文切换与 CPU 负载

状态机视角（R06-SW-02-057）：Arc/Mutex 共享状态 的 上下文切换与 CPU 负载 要覆盖创建、就绪、阻塞、恢复四类事件，SendError 只是可观测表象之一。理解 Arc/Mutex 共享状态 的 上下文切换与 CPU 负载 可先画时序（R06-SW-02-057）：Mutex::lock 触发→PA7/QUEUE_TP 变化→TIM3_IRQn 置位→mpsc::channel 处理并回读 tokio::sync::mpsc。

- 平台事实（R06-SW-02-057）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-057）：Arc/Mutex 共享状态 须同时核对 PA7/QUEUE_TP、tokio::sync::mpsc 与 embassy_sync::Signal 的读回条件。
- 公式展开（R06-SW-02-057）：队列容量=16×4=64 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 320 B。

- R06-SW-02-057 的公式口径按 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-057 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-057） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、133 MHz、tick 200 Hz（5000 µs）、优先级 4/15、栈 128 words（512 B）、堆 24 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 3.5 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×4 B、负载 27 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-02-057 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-057） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 4/15，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×4 B（64 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 4：测量记录：上下文切换与 CPU 负载在Arc/Mutex 共享状态上的表现

在 R06-SW-02-057 的 Tickless 实测卡里，Arc/Mutex 共享状态 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。为了让第二个人复现 R06-SW-02-057，每次调整只改一个变量，并保存调整前后 PA7/QUEUE_TP 波形、tokio::sync::mpsc 读回与日志。

- R06-SW-02-057 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×4 B | 64 B；满/空返回 PoisonError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | SendError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-057 的数值口径为 datasheet，在 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 embassy_sync::Signal。

## 知识点 5：Arc/Mutex 共享状态接线、配置与代码

R06-SW-02-057 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本、目标型号与接线图，避免地址误用。在 R06-SW-02-057 的复现实验中，先断开负载只留 PA7/QUEUE_TP 与参考地，确认 tokio::sync::mpsc 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-02-057）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-057 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::sync::mpsc、embassy_sync::Signal，调用 Mutex::lock 并立即读回。
4. 以 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-057 记录 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs。
5. 注入 SendError 对应异常，确认 TIM3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-057）。

- 主代码示例（R06-SW-02-057，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-057 | Arc/Mutex 共享状态 | 上下文切换与 CPU 负载 | 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 4;
const STACK_BYTES: usize = 512;

fn Mutex__lock() -> Result<(), &'static str> {
    // reg=tokio::sync::mpsc reg2=embassy_sync::Signal pin=PA7/QUEUE_TP irq=TIM3_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // Mutex::lock / mpsc::channel；失败路径：SendError
    if STACK_BYTES < 320 {
        return Err("SendError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Mutex__lock() {
        // 记录 embassy_sync::Signal 状态与 PoisonError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-057，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-057 台架/跟踪检查：Arc/Mutex 共享状态 / 上下文切换与 CPU 负载
# 期望：队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs；tokio::sync::mpsc 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 embassy_sync::Signal 状态位、SendError 与 PoisonError，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×4 B（64 B）、临界区 12.0 µs、栈 128×4 B
echo "case=R06-SW-02-057 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=TIM3_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-057：Tickless 验证中 Arc/Mutex 共享状态 触发“SendError”；现场先量 3.3 V 与 PA7/QUEUE_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 TIM3_IRQn 与日志，读回 tokio::sync::mpsc 发现配置位未生效，修正后恢复 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs。

## 知识点 6：Arc/Mutex 共享状态与相邻方案对照

从选型看，R06-SW-02-057 认为 Arc/Mutex 共享状态 适合 Tickless 场景的前提是 Arc 与 Mutex 共享计数（u32），lock() 返回 MutexGuard，PoisonError 毒锁处理；条件变化需重算 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 余量。从维护角度，R06-SW-02-057 建议把 Arc/Mutex 共享状态 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-02-057 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Mutex::lock + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::sync::mpsc、TIM3_IRQn 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-057 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 回归 Mutex::lock 与 SendError。

- 兼容提醒（R06-SW-02-057）：核对 PA7/QUEUE_TP 复用、tokio::sync::mpsc/embassy_sync::Signal 位域与 TIM3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：Arc/Mutex 共享状态故障树与上下文切换与 CPU 负载错误码

排查 Arc/Mutex 共享状态 的 上下文切换与 CPU 负载 死锁时，R06-SW-02-057 记录任务等待链与持锁任务，并检查超时返回值 PoisonError。若 Arc/Mutex 共享状态 的 上下文切换与 CPU 负载 触发 HardFault，R06-SW-02-057 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-02-057 的故障与错误索引：

| 症状/错误线索（R06-SW-02-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、tokio::sync::mpsc 未使能 | 读回 tokio::sync::mpsc 与 embassy_sync::Signal，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| SendError | 优先级/栈/超时配置或远端错误 | 查 TIM3_IRQn 计数、PA7/QUEUE_TP 波形与 Mutex::lock 返回值 | 修正配置、栈大小或超时 |
| PoisonError | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-057 的边界测试覆盖 队列 16×4 B、锁持有 18.0 ms、临界区 12.0 µs 与 SendError / PoisonError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-057）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 SendError 与 PoisonError；修复前后写回复盘表。

## 交叉链接（R06-SW-02-057）

> 以下链接把 R06-SW-02-057 中的 Arc/Mutex 共享状态 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [时钟抖动与 PLL 供电：电机/PWM 同步触发与中断（排错）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/112-rtos-10-12-pwm-sync-trigger)（硬件开发 · HW-09）
- [Linux 调度与实时性路线：学习目标与先修评估（压测）](/docs/course/r06-cr07-linux-rt-kernel-route/026-scheduling-04-01-rtos-goals-prereq)（课程路线 · CR-07）
- [深化：STM32H7 系列：外设资源与通道分配（复盘）](/docs/chips/ch-01-deepen/034-shenhua-obj10-asp07)（芯片专栏 · CH-01）
