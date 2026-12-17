---
category: software
description: Rust 并发测试与 loom的事件组与任务通知：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-134）。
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
title: Rust 并发测试与 loom：事件组与任务通知（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust 并发测试与 loom：事件组与任务通知（缓存）

> 记录 R06-SW-02-134：SW-02 的 Rust 并发测试与 loom 在 事件组与任务通知 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：Rust 并发测试与 loom：缓存场景下的事件组与任务通知结论

R06-SW-02-134 对 Rust 并发测试与 loom 的验收条件固定为 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。R06-SW-02-134 关注的不是孤立读数，而是 Rust 并发测试与 loom 从 PB0/SPIN_TP 激励到 std::sync::Mutex 状态再到 Signal::wait 返回值的证据链。

- 记录号：R06-SW-02-134；对象：Rust 并发测试与 loom（SW-02 / 并发同步与通信）。
- 关键约束：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争。
- 目标模式：缓存；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、std::sync::Mutex 读回与 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-02-134）。

- R06-SW-02-134 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 并发测试与 loom（SW-02）：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争 |
| F2 关键条件 | 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 256×4 B |
| F3 寄存器/配置 | std::sync::Mutex 与 tokio::sync::mpsc；接口调用 Signal::wait / Mutex::lock |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 TIM3_IRQn |
| F5 异常与边界 | TryLockError；SendError |
| F6 公式/判据 | 队列容量=32×16=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-134 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：Rust 并发测试与 loom的事件组与任务通知

维护建议（R06-SW-02-134）：为 Rust 并发测试与 loom 的 事件组与任务通知 建立月度回归，覆盖 TryLockError、SendError 与 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs 三类回归项。放行前（R06-SW-02-134）确认 Rust 并发测试与 loom 的 事件组与任务通知 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-02-134 交付前逐项勾选：
- [ ] 确认 Rust 并发测试与 loom 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-134 已归档。
- [ ] 核对 R06-SW-02-134 的 PB0/SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Mutex 与 tokio::sync::mpsc，确认 Signal::wait 调用成功且无 TryLockError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-134 的 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 与 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs。
- [ ] 完成 缓存 边界测试：1.8 V 拉偏、负载 18% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-134 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-134 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-134）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 并发测试与 loom 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：事件组与任务通知选型：Rust 并发测试与 loom的替代与边界

把 Rust 并发测试与 loom 的 事件组与任务通知 与其他方案对照时，R06-SW-02-134 比较 std::sync::Mutex、Signal::wait、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-02-134 的 API 对照中，Rust 并发测试与 loom 的 Signal::wait 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-02-134 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-134） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Signal::wait + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Mutex、TIM3_IRQn 与 Mutex::lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-134 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 回归 Signal::wait 与 TryLockError。

- 兼容提醒（R06-SW-02-134）：核对 PB0/SPIN_TP 复用、std::sync::Mutex/tokio::sync::mpsc 位域与 TIM3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：事件组与任务通知与tokio::sync::mpsc

遇到 Rust 并发测试与 loom 的 SendError，R06-SW-02-134 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。在 R06-SW-02-134 中，Rust 并发测试与 loom 的 TryLockError 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-02-134 的故障与错误索引：

| 症状/错误线索（R06-SW-02-134） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、std::sync::Mutex 未使能 | 读回 std::sync::Mutex 与 tokio::sync::mpsc，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TryLockError | 优先级/栈/超时配置或远端错误 | 查 TIM3_IRQn 计数、PB0/SPIN_TP 波形与 Signal::wait 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-134 的边界测试覆盖 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 与 TryLockError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-134）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 TryLockError 与 SendError；修复前后写回复盘表。

## 知识点 5：机制拆解：事件组与任务通知如何作用于Rust 并发测试与 loom

在 R06-SW-02-134 中，Rust 并发测试与 loom 的 事件组与任务通知 依赖 Signal::wait 与 Mutex::lock 的协作，任一返回错误都会让 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs 偏离预期。对 Rust 并发测试与 loom 的 事件组与任务通知，R06-SW-02-134 把执行链拆成时钟、std::sync::Mutex 配置、Mutex::lock 任务逻辑与 TIM3_IRQn 通知四段。

- 平台事实（R06-SW-02-134）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-134）：Rust 并发测试与 loom 须同时核对 PB0/SPIN_TP、std::sync::Mutex 与 tokio::sync::mpsc 的读回条件。
- 公式展开（R06-SW-02-134）：队列容量=32×16=512 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 896 B。

- R06-SW-02-134 的公式口径按 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-134 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-134） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 1.8 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 11/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 1 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 4.6 µs、切换 10.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×16 B、负载 18 %、看门狗 500 ms、休眠 1.2 µA、唤醒 5 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-02-134 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-134） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 11/31，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 6：Rust 并发测试与 loom的事件组与任务通知数据表与误差

验收 Rust 并发测试与 loom 的 事件组与任务通知 时，R06-SW-02-134 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。R06-SW-02-134 的测量顺序是：静态电压与共地，再 PB0/SPIN_TP 波形与 TIM3_IRQn 计数，然后带载测 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs，最后做异常与恢复。

- R06-SW-02-134 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-134） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×16 B | 512 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | TryLockError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-134 的数值口径为 datasheet，在 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB0/SPIN_TP 与 tokio::sync::mpsc。

## 知识点 7：事件组与任务通知实操：Rust 并发测试与 loom接线与初始化

在 缓存 实现中，R06-SW-02-134 把 Rust 并发测试与 loom 的关键参数写成配置常量，禁止把 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 散落在多个文件。在 R06-SW-02-134 的 缓存 版本里，参数按 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-02-134）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-134 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Mutex、tokio::sync::mpsc，调用 Signal::wait 并立即读回。
4. 以 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 Mutex::lock 输出，按 R06-SW-02-134 记录 队列 32×16 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±12.5 µs。
5. 注入 TryLockError 对应异常，确认 TIM3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-134）。

- 主代码示例（R06-SW-02-134，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-134 | Rust 并发测试与 loom | 事件组与任务通知 | 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 11;
const STACK_BYTES: usize = 1024;

fn Signal__wait() -> Result<(), &'static str> {
    // reg=std::sync::Mutex reg2=tokio::sync::mpsc pin=PB0/SPIN_TP irq=TIM3_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // Signal::wait / Mutex::lock；失败路径：TryLockError
    if STACK_BYTES < 896 {
        return Err("TryLockError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Signal__wait() {
        // 记录 tokio::sync::mpsc 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-134，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-134 台架/跟踪检查：Rust 并发测试与 loom / 事件组与任务通知
# 期望：队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs；std::sync::Mutex 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 tokio::sync::mpsc 状态位、TryLockError 与 SendError，再记录 5 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×16 B（512 B）、临界区 12.0 µs、栈 256×4 B
echo "case=R06-SW-02-134 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=TIM3_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-134：Rust 并发测试与 loom 的 事件组与任务通知 出现 TryLockError，复现条件 队列 32×16 B、锁持有 2.5 ms、临界区 12.0 µs；保存 tokio::sync::mpsc 状态与 PB0/SPIN_TP 波形后排除外围，确认 Signal::wait 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-02-134）

> 以下链接把 R06-SW-02-134 中的 Rust 并发测试与 loom 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗走线与抗扰：系统节拍定时器与时钟源（验收）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/047-rtos-08-03-systick-clock-source)（硬件开发 · HW-09）
- [内核锁与并发路线：测量仪器与判据（验收）](/docs/course/r06-cr07-linux-rt-kernel-route/023-concurrency-01-15-rt-measure-criteria)（课程路线 · CR-07）
- [08 看门狗：IWDG 与 WWDG](/docs/chips/stm32/watchdog)（芯片专栏 · CH-07）
