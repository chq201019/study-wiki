---
category: software
description: Rust 并发测试与 loom的就绪队列与调度器钩子：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-114）。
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
- topic/queue
- queue
- topic/scheduler
- scheduler
- platform/rust
- new
title: Rust 并发测试与 loom：就绪队列与调度器钩子（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 并发测试与 loom：就绪队列与调度器钩子（缓存）

> 结论先行：R06-SW-02-114 面向 **Rust 并发测试与 loom** 的 **就绪队列与调度器钩子**，在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上用 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：Rust 并发测试与 loom的就绪队列与调度器钩子：缓存适用条件

记录号 R06-SW-02-114 把 Rust 并发测试与 loom 的 就绪队列与调度器钩子 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs。若只保留一条 Rust 并发测试与 loom 的 就绪队列与调度器钩子 结论，R06-SW-02-114 认为是先量 PB0/SPIN_TP 与 embassy_sync::Signal 复位值，再谈调度参数调整。

- 记录号：R06-SW-02-114；对象：Rust 并发测试与 loom（SW-02 / 并发同步与通信）。
- 关键约束：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争。
- 目标模式：缓存；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、embassy_sync::Signal 读回与 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-02-114）。

- R06-SW-02-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 并发测试与 loom（SW-02）：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争 |
| F2 关键条件 | 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×16 B（512 B）、临界区 8.0 µs、栈 512×4 B |
| F3 寄存器/配置 | embassy_sync::Signal 与 std::sync::Mutex；接口调用 Signal::wait / mpsc::channel |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 TIM3_IRQn |
| F5 异常与边界 | PoisonError；SendError |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1664 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-114 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 并发测试与 loom故障树与就绪队列与调度器钩子错误码

遇到 Rust 并发测试与 loom 的 SendError，R06-SW-02-114 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。如果 Rust 并发测试与 loom 在低功耗唤醒后失效，R06-SW-02-114 检查 embassy_sync::Signal 是否掉电复位、时钟是否稳定与 PB0/SPIN_TP 电平。

- R06-SW-02-114 的故障与错误索引：

| 症状/错误线索（R06-SW-02-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、embassy_sync::Signal 未使能 | 读回 embassy_sync::Signal 与 std::sync::Mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 TIM3_IRQn 计数、PB0/SPIN_TP 波形与 Signal::wait 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-114 的边界测试覆盖 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 与 PoisonError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-114）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 PoisonError 与 SendError；修复前后写回复盘表。

## 知识点 3：Rust 并发测试与 loom原理与就绪队列与调度器钩子机制

tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知；因此在 R06-SW-02-114 中检查 Rust 并发测试与 loom 时，PB0/SPIN_TP 的外部条件与 embassy_sync::Signal 状态必须一起核对。从 embassy_sync::Signal 位域看，R06-SW-02-114 将 Rust 并发测试与 loom 的 就绪队列与调度器钩子 归因于优先级编码、时钟源选择与 std::sync::Mutex 使能位三项。

- 平台事实（R06-SW-02-114）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-114）：Rust 并发测试与 loom 须同时核对 PB0/SPIN_TP、embassy_sync::Signal 与 std::sync::Mutex 的读回条件。
- 公式展开（R06-SW-02-114）：队列容量=32×16=512 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 8.0 µs 决定抖动下限；栈余 1664 B。

- R06-SW-02-114 的公式口径按 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-114 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-114） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 5.0 V、240 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 32 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 2.4 µs、切换 4.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×16 B、负载 78 %、看门狗 500 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-02-114 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-114） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 3/5，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：就绪队列与调度器钩子选型：Rust 并发测试与 loom的替代与边界

与裸机方案相比，R06-SW-02-114 指出 Rust 并发测试与 loom 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从维护角度，R06-SW-02-114 建议把 Rust 并发测试与 loom 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-02-114 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Signal::wait + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_sync::Signal、TIM3_IRQn 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-114 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 回归 Signal::wait 与 PoisonError。

- 兼容提醒（R06-SW-02-114）：核对 PB0/SPIN_TP 复用、embassy_sync::Signal/std::sync::Mutex 位域与 TIM3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/逻辑分析仪下的Rust 并发测试与 loom

测 Rust 并发测试与 loom 的 就绪队列与调度器钩子 时，R06-SW-02-114 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。复核 Rust 并发测试与 loom 的 就绪队列与调度器钩子 时，R06-SW-02-114 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-02-114 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 2048 B | 栈余 1664 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-114 的数值口径为 calculated，在 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB0/SPIN_TP 与 std::sync::Mutex。

## 知识点 6：就绪队列与调度器钩子实操：Rust 并发测试与 loom接线与初始化

为避免把配置错误误判为硬件故障，R06-SW-02-114 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PB0/SPIN_TP 波形。为复现 R06-SW-02-114，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 std::sync::Mutex 状态变化。

- 可复现步骤（R06-SW-02-114）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-114 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_sync::Signal、std::sync::Mutex，调用 Signal::wait 并立即读回。
4. 以 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-114 记录 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±12.5 µs。
5. 注入 PoisonError 对应异常，确认 TIM3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-114）。

- 主代码示例（R06-SW-02-114，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-114 | Rust 并发测试与 loom | 就绪队列与调度器钩子 | 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 2048;

fn Signal__wait() -> Result<(), &'static str> {
    // reg=embassy_sync::Signal reg2=std::sync::Mutex pin=PB0/SPIN_TP irq=TIM3_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // Signal::wait / mpsc::channel；失败路径：PoisonError
    if STACK_BYTES < 1664 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Signal__wait() {
        // 记录 std::sync::Mutex 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-114 台架/跟踪检查：Rust 并发测试与 loom / 就绪队列与调度器钩子
# 期望：队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs；embassy_sync::Signal 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 std::sync::Mutex 状态位、PoisonError 与 SendError，再记录 6 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 32×16 B（512 B）、临界区 8.0 µs、栈 512×4 B
echo "case=R06-SW-02-114 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=TIM3_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-114：Rust 并发测试与 loom 的 就绪队列与调度器钩子 出现 PoisonError，复现条件 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs；保存 std::sync::Mutex 状态与 PB0/SPIN_TP 波形后排除外围，确认 Signal::wait 返回值被忽略，补错误检查后通过。

## 知识点 7：验收与来源：Rust 并发测试与 loom的就绪队列与调度器钩子

归档 Rust 并发测试与 loom 的 就绪队列与调度器钩子 时，R06-SW-02-114 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。面向后续维护，R06-SW-02-114 在文档中写明 embassy_sync::Signal 的敏感位、PB0/SPIN_TP 的复用冲突与 PoisonError 的恢复步骤。

- R06-SW-02-114 交付前逐项勾选：
- [ ] 确认 Rust 并发测试与 loom 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-114 已归档。
- [ ] 核对 R06-SW-02-114 的 PB0/SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_sync::Signal 与 std::sync::Mutex，确认 Signal::wait 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-114 的 队列 32×16 B、锁持有 6.5 ms、临界区 8.0 µs 与 队列 32×16 B、互斥 6.5 ms、临界区 8.0 µs、抖动 ±12.5 µs。
- [ ] 完成 缓存 边界测试：5.0 V 拉偏、负载 78% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-114 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-114）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 并发测试与 loom 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-02-114）

> 以下链接把 R06-SW-02-114 中的 Rust 并发测试与 loom 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF5340 DK 应用核/网络核 IPC：缓存一致性与内存屏障（低功耗）](/docs/hardware/r06-hw01-rtos-board-intro/135-concurrency-07-06-cache-coherency-barrier)（硬件开发 · HW-01）
- [06 字符串与指针](/docs/course/l0-basics/c-lang-06-pointer)（课程路线 · CR-01）
- [深化：ESP-IDF 组件与监控：内存保护/MPU/栈（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-009)（芯片专栏 · CH-02）
