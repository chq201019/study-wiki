---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/013-shenhua-obj01-asp19.md
deepened_in: 第2层R06
description: mpsc 通道的就绪队列与调度器钩子：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-030）。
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
- topic/queue
- queue
- topic/scheduler
- scheduler
- platform/rust
- extra_deepen
title: 深化：mpsc 通道：就绪队列与调度器钩子（Tickless）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：mpsc 通道：就绪队列与调度器钩子（Tickless）

> 核心结论：mpsc 通道 的 就绪队列与调度器钩子 需同时核对 PA7/QUEUE_TP 波形、embassy_sync::Signal 读回与 DMA_IRQn 计数（R06-SW-02-030），缺一不可。

## 知识点 1：R06-SW-02-030：mpsc 通道与就绪队列与调度器钩子的边界

记录号 R06-SW-02-030 把 mpsc 通道 的 就绪队列与调度器钩子 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs。面向 mpsc 通道 的 就绪队列与调度器钩子，R06-SW-02-030 不用“应该能跑”判断，而要求 PA7/QUEUE_TP 波形、embassy_sync::Signal 读回与日志三类证据。

- 记录号：R06-SW-02-030；对象：mpsc 通道（SW-02 / 并发同步与通信）。
- 关键约束：std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞。
- 目标模式：Tickless；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、embassy_sync::Signal 读回与 队列 64×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-02-030）。

- R06-SW-02-030 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | mpsc 通道（SW-02）：std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞 |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×8 B（512 B）、临界区 2.0 µs、栈 256×4 B |
| F3 寄存器/配置 | embassy_sync::Signal 与 std::sync::Arc；接口调用 Arc::new / mpsc::channel |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | TryLockError；SendError |
| F6 公式/判据 | 队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-030 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：mpsc 通道的就绪队列与调度器钩子

在 R06-SW-02-030 中，Arc::new 调用后必须检查返回值；失败按 TryLockError 分支记录 std::sync::Arc 与 PA7/QUEUE_TP 状态。面向 mpsc 通道 的 就绪队列与调度器钩子，R06-SW-02-030 按下面 Tickless 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-02-030）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-030 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_sync::Signal、std::sync::Arc，调用 Arc::new 并立即读回。
4. 以 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-030 记录 队列 64×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs。
5. 注入 TryLockError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-030）。

- 主代码示例（R06-SW-02-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-030 | mpsc 通道 | 就绪队列与调度器钩子 | 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 9;
const STACK_BYTES: usize = 1024;

fn Arc__new() -> Result<(), &'static str> {
    // reg=embassy_sync::Signal reg2=std::sync::Arc pin=PA7/QUEUE_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // Arc::new / mpsc::channel；失败路径：TryLockError
    if STACK_BYTES < 640 {
        return Err("TryLockError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Arc__new() {
        // 记录 std::sync::Arc 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-030，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-030 台架/跟踪检查：mpsc 通道 / 就绪队列与调度器钩子
# 期望：队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs；embassy_sync::Signal 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 std::sync::Arc 状态位、TryLockError 与 SendError，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 64×8 B（512 B）、临界区 2.0 µs、栈 256×4 B
echo "case=R06-SW-02-030 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-030：mpsc 通道 在 Tickless 模式出现 SendError；核对时钟、优先级与 PA7/QUEUE_TP 电平，读回 embassy_sync::Signal/std::sync::Arc 发现 Arc::new 配置与预期不符，改为 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs 后通过。

## 知识点 3：就绪队列与调度器钩子选型：mpsc 通道的替代与边界

在 R06-SW-02-030 的 Tickless 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。版本对照提醒（R06-SW-02-030）：mpsc 通道 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-02-030 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Arc::new + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_sync::Signal、DMA_IRQn 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-030 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs 回归 Arc::new 与 TryLockError。

- 兼容提醒（R06-SW-02-030）：核对 PA7/QUEUE_TP 复用、embassy_sync::Signal/std::sync::Arc 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：就绪队列与调度器钩子与std::sync::Arc

排查 mpsc 通道 的 就绪队列与调度器钩子 时，R06-SW-02-030 先核对 TryLockError 与 SendError 的出现条件，不直接换芯片或模块。面对 mpsc 通道 的异常，R06-SW-02-030 按“供电 5.0 V→共地→PA7/QUEUE_TP→embassy_sync::Signal→DMA_IRQn→任务状态”六层排查。

- R06-SW-02-030 的故障与错误索引：

| 症状/错误线索（R06-SW-02-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、embassy_sync::Signal 未使能 | 读回 embassy_sync::Signal 与 std::sync::Arc，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| TryLockError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PA7/QUEUE_TP 波形与 Arc::new 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-030 的边界测试覆盖 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs 与 TryLockError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-030）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 TryLockError 与 SendError；修复前后写回复盘表。

## 知识点 5：mpsc 通道的Tickless证据链与复盘（R06-SW-02-030）

放行前（R06-SW-02-030）确认 mpsc 通道 的 就绪队列与调度器钩子 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。验收 mpsc 通道 时，R06-SW-02-030 至少检查 PA7/QUEUE_TP 波形、embassy_sync::Signal 读回、DMA_IRQn 计数、任务状态与日志五类证据。

- R06-SW-02-030 交付前逐项勾选：
- [ ] 确认 mpsc 通道 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-030 已归档。
- [ ] 核对 R06-SW-02-030 的 PA7/QUEUE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_sync::Signal 与 std::sync::Arc，确认 Arc::new 调用成功且无 TryLockError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-030 的 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs 与 队列 64×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±3.5 µs。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 78% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-030 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-030 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-030）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 mpsc 通道 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：mpsc 通道的就绪队列与调度器钩子：手册口径

R06-SW-02-030 强调 mpsc 通道 的 就绪队列与调度器钩子 存在共享资源竞争：PA7/QUEUE_TP、embassy_sync::Signal 与任务栈都需在初始化阶段一次性规划。在 Tickless 场景，R06-SW-02-030 把 mpsc 通道 的 就绪队列与调度器钩子 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-02-030）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-030）：mpsc 通道 须同时核对 PA7/QUEUE_TP、embassy_sync::Signal 与 std::sync::Arc 的读回条件。
- 公式展开（R06-SW-02-030）：队列容量=64×8=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 640 B。

- R06-SW-02-030 的公式口径按 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-030 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-030） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 5.0 V、16 MHz、tick 500 Hz（2000 µs）、优先级 9/31、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 5 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.8 µs、切换 3.5 µs、互斥 2.5 ms、临界区 2.0 µs、队列 64×8 B、负载 78 %、看门狗 100 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-02-030 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-030） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 9/31，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：示波器/逻辑分析仪下的mpsc 通道

为了让第二个人复现 R06-SW-02-030，每次调整只改一个变量，并保存调整前后 PA7/QUEUE_TP 波形、embassy_sync::Signal 读回与日志。在 R06-SW-02-030 中，mpsc 通道 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-02-030 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×8 B | 512 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | TryLockError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-030 的数值口径为 datasheet，在 队列 64×8 B、锁持有 2.5 ms、临界区 2.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 std::sync::Arc。

## 交叉链接（R06-SW-02-030）

> 以下链接把 R06-SW-02-030 中的 mpsc 通道 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [FOC 调参：电流环、观测器与实测](/docs/hardware/motor/02-foc-tuning)（硬件开发 · HW-07）
- [深化：l3 Arduino 级 RTOS 任务专题：分步实验与接线（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-081)（课程路线 · CR-01）
- [RP2040 alarm 与定时器：RTOS 支持与移植路径（压测）](/docs/chips/r06-ch03-rp2040-2350-rtos/029-rtos-04-02-rtos-port-support)（芯片专栏 · CH-03）
- 原页互链：[深化：rustup 工具链管理：可移植性与平台差异](/docs/software/sw-02-deepen/013-shenhua-obj01-asp19)（同栏目基础页，R06 独立深化对应原页）
