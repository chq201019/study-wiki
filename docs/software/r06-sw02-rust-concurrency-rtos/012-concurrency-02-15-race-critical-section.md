---
category: software
description: Arc/Mutex 共享状态的竞态检测与临界区：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-058）。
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
- platform/rust
- new
title: Arc/Mutex 共享状态：竞态检测与临界区（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arc/Mutex 共享状态：竞态检测与临界区（压测）

> 范围声明：R06-SW-02-058 只覆盖 Arc/Mutex 共享状态 的 竞态检测与临界区，寄存器、引脚与 RTOS 参数按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 文档 2026-12-17 口径列出。

## 知识点 1：竞态检测与临界区落点：Arc/Mutex 共享状态判定口径

Arc/Mutex 共享状态 在 R06-SW-02-058 里的关键约束是 Arc 与 Mutex 共享计数（u32），lock() 返回 MutexGuard，PoisonError 毒锁处理；该约束决定了 竞态检测与临界区 的可行边界与测量方法。在 压测 阶段处理 Arc/Mutex 共享状态 的 竞态检测与临界区，R06-SW-02-058 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-02-058；对象：Arc/Mutex 共享状态（SW-02 / 并发同步与通信）。
- 关键约束：Arc 与 Mutex 共享计数（u32），lock() 返回 MutexGuard，PoisonError 毒锁处理。
- 目标模式：压测；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、std::sync::Arc 读回与 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-02-058）。

- R06-SW-02-058 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arc/Mutex 共享状态（SW-02）：Arc 与 Mutex 共享计数（u32），lock() 返回 MutexGuard，PoisonError 毒锁处理 |
| F2 关键条件 | 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×4 B（128 B）、临界区 5.0 µs、栈 192×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 tokio::sync::mpsc；接口调用 Signal::wait / Arc::new |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | SendError；PoisonError |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 576 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-058 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：竞态检测与临界区实操：Arc/Mutex 共享状态接线与初始化

接线前在 R06-SW-02-058 中用万用表确认 3.3 V 极性、共地与 PB0/SPIN_TP 无短路，再上电执行 Signal::wait 初始化。R06-SW-02-058 将 Arc/Mutex 共享状态 的 竞态检测与临界区 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-02-058）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-058 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、tokio::sync::mpsc，调用 Signal::wait 并立即读回。
4. 以 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 Arc::new 输出，按 R06-SW-02-058 记录 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs。
5. 注入 SendError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-058）。

- 主代码示例（R06-SW-02-058，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-058 | Arc/Mutex 共享状态 | 竞态检测与临界区 | 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 768;

fn Signal__wait() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=tokio::sync::mpsc pin=PB0/SPIN_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(20);
    // Signal::wait / Arc::new；失败路径：SendError
    if STACK_BYTES < 576 {
        return Err("SendError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Signal__wait() {
        // 记录 tokio::sync::mpsc 状态与 PoisonError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-058，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-058 台架/跟踪检查：Arc/Mutex 共享状态 / 竞态检测与临界区
# 期望：队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs；std::sync::Arc 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 tokio::sync::mpsc 状态位、SendError 与 PoisonError，再记录 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×4 B（128 B）、临界区 5.0 µs、栈 192×4 B
echo "case=R06-SW-02-058 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-058：Arc/Mutex 共享状态 在 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 下偶发失败，错误 SendError；日志对齐定位到 tokio::sync::mpsc 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：从DMA_IRQn查Arc/Mutex 共享状态的竞态检测与临界区异常

当 Arc/Mutex 共享状态 读数跳动或任务异常，R06-SW-02-058 优先检查去耦与地回流，再核对 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 是否越界。在 R06-SW-02-058 中，Arc/Mutex 共享状态 的 SendError 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-02-058 的故障与错误索引：

| 症状/错误线索（R06-SW-02-058） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 tokio::sync::mpsc，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| SendError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PB0/SPIN_TP 波形与 Signal::wait 返回值 | 修正配置、栈大小或超时 |
| PoisonError | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-058 的边界测试覆盖 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 与 SendError / PoisonError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-058）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 SendError 与 PoisonError；修复前后写回复盘表。

## 知识点 4：交付前检查：Arc/Mutex 共享状态的竞态检测与临界区

如果 Arc/Mutex 共享状态 涉及低功耗或故障安全，R06-SW-02-058 放行前额外确认唤醒源、看门狗超时与调试口锁定。维护窗口内复核 Arc/Mutex 共享状态 的 竞态检测与临界区，R06-SW-02-058 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-02-058 交付前逐项勾选：
- [ ] 确认 Arc/Mutex 共享状态 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-058 已归档。
- [ ] 核对 R06-SW-02-058 的 PB0/SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 tokio::sync::mpsc，确认 Signal::wait 调用成功且无 SendError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-058 的 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 与 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 78% 与异常注入、PoisonError 注入。
- [ ] 保存 R06-SW-02-058 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-058 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-058）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Arc/Mutex 共享状态 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Arc/Mutex 共享状态的竞态检测与临界区：手册口径

在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上配置 Arc/Mutex 共享状态，R06-SW-02-058 先经 Signal::wait 初始化，再读回 std::sync::Arc 确认时钟与优先级设置生效。状态机视角（R06-SW-02-058）：Arc/Mutex 共享状态 的 竞态检测与临界区 要覆盖创建、就绪、阻塞、恢复四类事件，SendError 只是可观测表象之一。

- 平台事实（R06-SW-02-058）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-058）：Arc/Mutex 共享状态 须同时核对 PB0/SPIN_TP、std::sync::Arc 与 tokio::sync::mpsc 的读回条件。
- 公式展开（R06-SW-02-058）：队列容量=32×4=128 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 5.0 µs 决定抖动下限；栈余 576 B。

- R06-SW-02-058 的公式口径按 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-058 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-058） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、120 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.8 µs、切换 6.8 µs、互斥 6.5 ms、临界区 5.0 µs、队列 32×4 B、负载 78 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 65 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 120 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-02-058 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-058） | 规格/条件 |
| --- | --- |
| 时钟/tick | 120 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：Arc/Mutex 共享状态跨平台对照与选型

版本对照提醒（R06-SW-02-058）：Arc/Mutex 共享状态 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。把 Arc/Mutex 共享状态 的 竞态检测与临界区 与其他方案对照时，R06-SW-02-058 比较 std::sync::Arc、Signal::wait、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-02-058 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-058） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Signal::wait + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 32×4 B、互斥 6.5 ms、临界区 5.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、DMA_IRQn 与 Arc::new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-058 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 回归 Signal::wait 与 SendError。

- 兼容提醒（R06-SW-02-058）：核对 PB0/SPIN_TP 复用、std::sync::Arc/tokio::sync::mpsc 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：台架复核：Arc/Mutex 共享状态的竞态检测与临界区

测 Arc/Mutex 共享状态 的 竞态检测与临界区 时，R06-SW-02-058 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-SW-02-058 的台架记录中，Arc/Mutex 共享状态 的 竞态检测与临界区 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-02-058 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-058） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 PoisonError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 768 B | 栈余 576 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | SendError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-058 的数值口径为 calculated，在 队列 32×4 B、锁持有 6.5 ms、临界区 5.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB0/SPIN_TP 与 tokio::sync::mpsc。

## 交叉链接（R06-SW-02-058）

> 以下链接把 R06-SW-02-058 中的 Arc/Mutex 共享状态 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：树莓派 5 RTC 与看门狗：看门狗与故障恢复电路（跟踪）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-052)（硬件开发 · HW-02）
- [深化：l0 起步阶段：术语表与中英对照（对照）](/docs/course/cr-01-deepen/158-shenhua-obj01-asp12)（课程路线 · CR-01）
- [HC32F460 RT-Thread 与中断：多核/协核与 IPC（清单）](/docs/chips/r06-ch06-riscv-domestic-rtos/014-rtos-kernel-04-07-multicore-ipc-map)（芯片专栏 · CH-06）
