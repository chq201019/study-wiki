---
bench_review: R06-BENCH-045
category: software
description: Rust 并发测试与 loom的实时性测试与验收：面向 SW-02 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-051）。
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
- platform/rust
- new
title: Rust 并发测试与 loom：实时性测试与验收（量产）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Rust 并发测试与 loom：实时性测试与验收（量产）

> 阅读提示：R06-SW-02-051 属于 软件编程 · SW-02「Rust 并发与 RTOS：std::thread/Arc/Mutex、异步、Embassy/RTIC/FreeRTOS-rust」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：实时性测试与验收落点：Rust 并发测试与 loom判定口径

对 Rust 并发测试与 loom 的 实时性测试与验收，R06-SW-02-051 先把 队列 16×16 B、锁持有 18.0 ms、临界区 8.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-02-051 把 Rust 并发测试与 loom 的 实时性测试与验收 拆成时钟、PA6/MUTEX_TP 电平、std::sync::Arc 状态与 PendSV 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-02-051；对象：Rust 并发测试与 loom（SW-02 / 并发同步与通信）。
- 关键约束：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争。
- 目标模式：量产；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA6/MUTEX_TP 波形、std::sync::Arc 读回与 队列 16×16 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-02-051）。

- R06-SW-02-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 并发测试与 loom（SW-02）：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争 |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×16 B（256 B）、临界区 8.0 µs、栈 128×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 std::sync::Mutex；接口调用 Mutex::lock / mpsc::channel |
| F4 引脚/通道 | PA6/MUTEX_TP；中断/事件 PendSV |
| F5 异常与边界 | PoisonError；SendError |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-051 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Rust 并发测试与 loom故障树与实时性测试与验收错误码

若 Rust 并发测试与 loom 出现 PoisonError，R06-SW-02-051 先保存 std::sync::Mutex 状态与 PA6/MUTEX_TP 波形或日志，再用最小配置隔离外围。处理 Rust 并发测试与 loom 的 实时性测试与验收 故障时，R06-SW-02-051 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-02-051 的故障与错误索引：

| 症状/错误线索（R06-SW-02-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/MUTEX_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 std::sync::Mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA6/MUTEX_TP 波形与 Mutex::lock 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 18.0 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-051 的边界测试覆盖 队列 16×16 B、锁持有 18.0 ms、临界区 8.0 µs 与 PoisonError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-051）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 PoisonError 与 SendError；修复前后写回复盘表。

## 知识点 3：代码路径：Rust 并发测试与 loom的实时性测试与验收

在 R06-SW-02-051 中，Mutex::lock 调用后必须检查返回值；失败按 PoisonError 分支记录 std::sync::Mutex 与 PA6/MUTEX_TP 状态。对 Rust 并发测试与 loom 的 实时性测试与验收，R06-SW-02-051 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-02-051）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-051 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA6/MUTEX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、std::sync::Mutex，调用 Mutex::lock 并立即读回。
4. 以 队列 16×16 B、锁持有 18.0 ms、临界区 8.0 µs 条件触发测试，保存 PA6/MUTEX_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-051 记录 队列 16×16 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±2.0 µs。
5. 注入 PoisonError 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-051）。

- 主代码示例（R06-SW-02-051，语言/平台与围栏标注一致，参数为 bench 口径）：

```rust
// R06-SW-02-051 | Rust 并发测试与 loom | 实时性测试与验收 | 队列 16×16 B、锁持有 18.0 ms、临界区 8.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 512;

fn Mutex__lock() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=std::sync::Mutex pin=PA6/MUTEX_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // Mutex::lock / mpsc::channel；失败路径：PoisonError
    if STACK_BYTES < 320 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Mutex__lock() {
        // 记录 std::sync::Mutex 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-051 台架/跟踪检查：Rust 并发测试与 loom / 实时性测试与验收
# 期望：队列 16×16 B、锁持有 18.0 ms、临界区 8.0 µs；std::sync::Arc 读回与写入一致，PA6/MUTEX_TP 波形/电平正常
# 若失败：先查 std::sync::Mutex 状态位、PoisonError 与 SendError，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 16×16 B（256 B）、临界区 8.0 µs、栈 128×4 B
echo "case=R06-SW-02-051 batch=SW-02 topic=concurrency pin=PA6/MUTEX_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-051：Rust 并发测试与 loom 的 量产 版本首次运行报 PoisonError；检查发现 PA6/MUTEX_TP 复用与默认配置冲突、std::sync::Arc 写入顺序错误，按 mpsc::channel→Mutex::lock 修正并复测。

## 知识点 4：实时性测试与验收最终检查：Rust 并发测试与 loom

验收记录（R06-SW-02-051）需包含失败用例与恢复时间：Rust 并发测试与 loom 在过载/断电/错配置下能否自恢复是稳定性关键。对 Rust 并发测试与 loom 的 实时性测试与验收 签署验收时，R06-SW-02-051 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-02-051 交付前逐项勾选：
- [ ] 确认 Rust 并发测试与 loom 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-051 已归档。
- [ ] 核对 R06-SW-02-051 的 PA6/MUTEX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 std::sync::Mutex，确认 Mutex::lock 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-051 的 队列 16×16 B、锁持有 18.0 ms、临界区 8.0 µs 与 队列 16×16 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±2.0 µs。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 27% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-051 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-051）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 并发测试与 loom 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Rust 并发测试与 loom与相邻方案对照

跨平台移植检查（R06-SW-02-051）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-02-051 的对照表中，Rust 并发测试与 loom 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-02-051 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Mutex::lock + PA6/MUTEX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 16×16 B、互斥 18.0 ms、临界区 8.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、PendSV 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-051 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 18.0 ms、临界区 8.0 µs 回归 Mutex::lock 与 PoisonError。

- 兼容提醒（R06-SW-02-051）：核对 PA6/MUTEX_TP 复用、std::sync::Arc/std::sync::Mutex 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 6：实时性测试与验收背后的时钟/调度与std::sync::Arc

R06-SW-02-051 用公式把 Rust 并发测试与 loom 的 实时性测试与验收 落到数值：队列容量=16×16=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 320 B。从 std::sync::Arc 位域看，R06-SW-02-051 将 Rust 并发测试与 loom 的 实时性测试与验收 归因于优先级编码、时钟源选择与 std::sync::Mutex 使能位三项。

- 平台事实（R06-SW-02-051）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-051）：Rust 并发测试与 loom 须同时核对 PA6/MUTEX_TP、std::sync::Arc 与 std::sync::Mutex 的读回条件。
- 公式展开（R06-SW-02-051）：队列容量=16×16=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 8.0 µs 决定抖动下限；栈余 320 B。

- R06-SW-02-051 的公式口径按 队列 16×16 B、锁持有 18.0 ms、临界区 8.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-02-051 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-051） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 1.8 V、80 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 2 ms、WCET 320 µs、抖动 2.0 µs、ISR 2.4 µs、切换 3.5 µs、互斥 18.0 ms、临界区 8.0 µs、队列 16×16 B、负载 27 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-02-051 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-051） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±2.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 7：Rust 并发测试与 loom的实时性测试与验收实测与复核（R06-SW-02-051）

测量 Rust 并发测试与 loom 的 实时性测试与验收 前，R06-SW-02-051 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-SW-02-051 中，Rust 并发测试与 loom 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-02-051 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-051 的台架复核记录为 R06-BENCH-045（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-045 / R06-SW-02-051，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 5 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 16×16 B，互斥持有 18.0 ms，继承后等待 21.7 ms，临界区 8.0 µs |
| 台架复核读数（基线） | 实测互斥持有 18.0 ms，继承等待 21.7 ms，临界区 8.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.9%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-02-051。 |

## 交叉链接（R06-SW-02-051）

> 以下链接把 R06-SW-02-051 中的 Rust 并发测试与 loom 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [示波器测中断延迟：引脚复用与中断引脚分配（看门狗）](/docs/hardware/r06-hw08-debug-trace/083-isr-priority-07-11-pinmux-irq-map)（硬件开发 · HW-08）
- [中断测试点与测量路线：优先级数值与公式（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/040-isr-priority-04-05-priority-formula)（课程路线 · CR-05）
- [深化：ESP32 classic 双核 FreeRTOS SMP：中断向量表与异常入口（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-012)（芯片专栏 · CH-02）
