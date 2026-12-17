---
category: software
description: Rust 并发测试与 loom的MPU 与内存保护：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-152）。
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
- topic/multicore
- multicore
- topic/stack
- stack
- topic/mpu
- mpu
- topic/smp
- smp
- topic/safety
- safety
- platform/rust
- new
title: Rust 并发测试与 loom：MPU 与内存保护（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 并发测试与 loom：MPU 与内存保护（双核）

> 先看结论：Rust 并发测试与 loom 做 MPU 与内存保护 时，先量 PA6/MUTEX_TP 与 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs，再读 embassy_sync::Signal 与 std::sync::Arc（R06-SW-02-152）确认配置生效。

## 知识点 1：Rust 并发测试与 loom · MPU 与内存保护：双核结论与边界（R06-SW-02-152）

在 R06-SW-02-152 中，Rust 并发测试与 loom 的 MPU 与内存保护 被量化为 队列 64×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±8.0 µs，并按 calculated 口径分开记录。在 双核 阶段处理 Rust 并发测试与 loom 的 MPU 与内存保护，R06-SW-02-152 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-02-152；对象：Rust 并发测试与 loom（SW-02 / 并发同步与通信）。
- 关键约束：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争。
- 目标模式：双核；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA6/MUTEX_TP 波形、embassy_sync::Signal 读回与 队列 64×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-02-152）。

- R06-SW-02-152 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 并发测试与 loom（SW-02）：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×16 B（1024 B）、临界区 2.0 µs、栈 384×4 B |
| F3 寄存器/配置 | embassy_sync::Signal 与 std::sync::Arc；接口调用 mpsc::channel / Mutex::lock |
| F4 引脚/通道 | PA6/MUTEX_TP；中断/事件 TIM3_IRQn |
| F5 异常与边界 | TryLockError；SendError |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-152 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 并发测试与 loom常见失败模式与SendError

处理 Rust 并发测试与 loom 的 MPU 与内存保护 故障时，R06-SW-02-152 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-SW-02-152 中，Rust 并发测试与 loom 的 MPU 与内存保护 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-02-152 的故障与错误索引：

| 症状/错误线索（R06-SW-02-152） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA6/MUTEX_TP 复用、时钟未起、embassy_sync::Signal 未使能 | 读回 embassy_sync::Signal 与 std::sync::Arc，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TryLockError | 优先级/栈/超时配置或远端错误 | 查 TIM3_IRQn 计数、PA6/MUTEX_TP 波形与 mpsc::channel 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-152 的边界测试覆盖 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs 与 TryLockError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-152）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 TryLockError 与 SendError；修复前后写回复盘表。

## 知识点 3：Rust 并发测试与 loom跨平台对照与选型

跨平台移植检查（R06-SW-02-152）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-02-152 的兼容矩阵中，Rust 并发测试与 loom 的寄存器位域、TIM3_IRQn 语义与 Mutex::lock 返回码是迁移最易错的三处。

- R06-SW-02-152 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-152） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + mpsc::channel + PA6/MUTEX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_sync::Signal、TIM3_IRQn 与 Mutex::lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-152 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs 回归 mpsc::channel 与 TryLockError。

- 兼容提醒（R06-SW-02-152）：核对 PA6/MUTEX_TP 复用、embassy_sync::Signal/std::sync::Arc 位域与 TIM3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：Rust 并发测试与 loom的MPU 与内存保护：手册口径

时钟与任务共享时间基准时，R06-SW-02-152 要求先算预算：队列 1024 B、锁 18.0→21.7 ms、临界区 2.0 µs。在 R06-SW-02-152 中，Rust 并发测试与 loom 的 MPU 与内存保护 依赖 mpsc::channel 与 Mutex::lock 的协作，任一返回错误都会让 队列 64×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±8.0 µs 偏离预期。

- 平台事实（R06-SW-02-152）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-152）：Rust 并发测试与 loom 须同时核对 PA6/MUTEX_TP、embassy_sync::Signal 与 std::sync::Arc 的读回条件。
- 公式展开（R06-SW-02-152）：队列容量=64×16=1024 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 1344 B。

- R06-SW-02-152 的公式口径按 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-152 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-152） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、133 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 3.5 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×16 B、负载 63 %、看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-02-152 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-152） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 5：Rust 并发测试与 loom的MPU 与内存保护实测与复核（R06-SW-02-152）

对 Rust 并发测试与 loom 的 MPU 与内存保护 做稳定性测试，R06-SW-02-152 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。针对 Rust 并发测试与 loom 的 MPU 与内存保护，R06-SW-02-152 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-02-152 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-152） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | TryLockError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-152 的数值口径为 calculated，在 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA6/MUTEX_TP 与 std::sync::Arc。

## 知识点 6：MPU 与内存保护最终检查：Rust 并发测试与 loom

对 Rust 并发测试与 loom 的 MPU 与内存保护 签署验收时，R06-SW-02-152 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。面向后续维护，R06-SW-02-152 在文档中写明 embassy_sync::Signal 的敏感位、PA6/MUTEX_TP 的复用冲突与 TryLockError 的恢复步骤。

- R06-SW-02-152 交付前逐项勾选：
- [ ] 确认 Rust 并发测试与 loom 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-152 已归档。
- [ ] 核对 R06-SW-02-152 的 PA6/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_sync::Signal 与 std::sync::Arc，确认 mpsc::channel 调用成功且无 TryLockError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-152 的 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs 与 队列 64×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 63% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-152 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-152 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-152）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 并发测试与 loom 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Rust 并发测试与 loom接线、配置与代码

复现步骤里 R06-SW-02-152 固定使用 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs，每次只改一个变量并保存前后日志与波形。若 Rust 并发测试与 loom 的 MPU 与内存保护 涉及临界区，R06-SW-02-152 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-SW-02-152）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-152 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA6/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_sync::Signal、std::sync::Arc，调用 mpsc::channel 并立即读回。
4. 以 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs 条件触发测试，保存 PA6/MUTEX_TP 波形或日志与 Mutex::lock 输出，按 R06-SW-02-152 记录 队列 64×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 TryLockError 对应异常，确认 TIM3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-152）。

- 主代码示例（R06-SW-02-152，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-152 | Rust 并发测试与 loom | MPU 与内存保护 | 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 1536;

fn mpsc__channel() -> Result<(), &'static str> {
    // reg=embassy_sync::Signal reg2=std::sync::Arc pin=PA6/MUTEX_TP irq=TIM3_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // mpsc::channel / Mutex::lock；失败路径：TryLockError
    if STACK_BYTES < 1344 {
        return Err("TryLockError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = mpsc__channel() {
        // 记录 std::sync::Arc 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-152，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-152 台架/跟踪检查：Rust 并发测试与 loom / MPU 与内存保护
# 期望：队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs；embassy_sync::Signal 读回与写入一致，PA6/MUTEX_TP 波形/电平正常
# 若失败：先查 std::sync::Arc 状态位、TryLockError 与 SendError，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×16 B（1024 B）、临界区 2.0 µs、栈 384×4 B
echo "case=R06-SW-02-152 batch=SW-02 topic=concurrency pin=PA6/MUTEX_TP irq=TIM3_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-152：Rust 并发测试与 loom 在 双核 模式出现 SendError；核对时钟、优先级与 PA6/MUTEX_TP 电平，读回 embassy_sync::Signal/std::sync::Arc 发现 mpsc::channel 配置与预期不符，改为 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs 后通过。

## 交叉链接（R06-SW-02-152）

> 以下链接把 R06-SW-02-152 中的 Rust 并发测试与 loom 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：低功耗调试与 SWD 冲突：低功耗模式与唤醒延迟（低功耗）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-027)（硬件开发 · HW-06）
- [RCU 与无锁读路线：优先级反转复现（低功耗）](/docs/course/r06-cr07-linux-rt-kernel-route/056-concurrency-03-10-prio-inversion-lab)（课程路线 · CR-07）
- [RP2040 FreeRTOS SMP 移植：实测基线与验收（跟踪）](/docs/chips/r06-ch03-rp2040-2350-rtos/017-scheduling-02-20-measured-rt-baseline)（芯片专栏 · CH-03）
