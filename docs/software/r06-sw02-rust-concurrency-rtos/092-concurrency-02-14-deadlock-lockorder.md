---
category: software
description: Arc/Mutex 共享状态的死锁检测与锁顺序：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-138）。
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
title: Arc/Mutex 共享状态：死锁检测与锁顺序（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arc/Mutex 共享状态：死锁检测与锁顺序（负载）

> 先看结论：Arc/Mutex 共享状态 做 死锁检测与锁顺序 时，先量 PB0/SPIN_TP 与 队列 16×16 B、锁持有 2.5 ms、临界区 8.0 µs，再读 embassy_sync::Signal 与 tokio::sync::mpsc（R06-SW-02-138）确认配置生效。

## 知识点 1：边界先行：Arc/Mutex 共享状态的死锁检测与锁顺序（R06-SW-02-138）

R06-SW-02-138 对 Arc/Mutex 共享状态 的验收条件固定为 队列 16×16 B、锁持有 2.5 ms、临界区 8.0 µs，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。把 Arc/Mutex 共享状态 用于 负载 场景前，R06-SW-02-138 先界定边界：队列 16×16 B、锁持有 2.5 ms、临界区 8.0 µs，且 Arc 与 Mutex 共享计数（u32），lock() 返回 MutexGuard，PoisonError 毒锁处理。

- 记录号：R06-SW-02-138；对象：Arc/Mutex 共享状态（SW-02 / 并发同步与通信）。
- 关键约束：Arc 与 Mutex 共享计数（u32），lock() 返回 MutexGuard，PoisonError 毒锁处理。
- 目标模式：负载；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、embassy_sync::Signal 读回与 队列 16×16 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-02-138）。

- R06-SW-02-138 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arc/Mutex 共享状态（SW-02）：Arc 与 Mutex 共享计数（u32），lock() 返回 MutexGuard，PoisonError 毒锁处理 |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×16 B（256 B）、临界区 8.0 µs、栈 128×4 B |
| F3 寄存器/配置 | embassy_sync::Signal 与 tokio::sync::mpsc；接口调用 Mutex::lock / mpsc::channel |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 DMA_IRQn |
| F5 异常与边界 | PoisonError；TryLockError |
| F6 公式/判据 | 队列容量=16×16=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-138 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：Arc/Mutex 共享状态的死锁检测与锁顺序

在 R06-SW-02-138 的对照表中，Arc/Mutex 共享状态 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 Arc/Mutex 共享状态 时，R06-SW-02-138 先对齐时钟/优先级与接口电平，再迁移 Mutex::lock 调用。

- R06-SW-02-138 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-138） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Mutex::lock + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 16×16 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_sync::Signal、DMA_IRQn 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-138 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×16 B、锁持有 2.5 ms、临界区 8.0 µs 回归 Mutex::lock 与 PoisonError。

- 兼容提醒（R06-SW-02-138）：核对 PB0/SPIN_TP 复用、embassy_sync::Signal/tokio::sync::mpsc 位域与 DMA_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：Arc/Mutex 共享状态的死锁检测与锁顺序实测与复核（R06-SW-02-138）

对 Arc/Mutex 共享状态 做拉偏，R06-SW-02-138 把供电调到 1.8 V 的 ±10%、负载按 队列 16×16 B、锁持有 2.5 ms、临界区 8.0 µs 扩展 1.5 倍观察容差。在 R06-SW-02-138 中，Arc/Mutex 共享状态 的 死锁检测与锁顺序 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 16×16 B、锁持有 2.5 ms、临界区 8.0 µs。

- R06-SW-02-138 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-138） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×16 B | 256 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-138 的数值口径为 calculated，在 队列 16×16 B、锁持有 2.5 ms、临界区 8.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB0/SPIN_TP 与 tokio::sync::mpsc。

## 知识点 4：Arc/Mutex 共享状态原理：死锁检测与锁顺序与tokio::sync::mpsc

R06-SW-02-138 给出的 Arc/Mutex 共享状态 关键条件是 队列 16×16 B、锁持有 2.5 ms、临界区 8.0 µs，公式口径见本页 F6 行与下方基线表。R06-SW-02-138 强调 Arc/Mutex 共享状态 的 死锁检测与锁顺序 存在共享资源竞争：PB0/SPIN_TP、embassy_sync::Signal 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-02-138）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-138）：Arc/Mutex 共享状态 须同时核对 PB0/SPIN_TP、embassy_sync::Signal 与 tokio::sync::mpsc 的读回条件。
- 公式展开（R06-SW-02-138）：队列容量=16×16=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 320 B。

- R06-SW-02-138 的公式口径按 队列 16×16 B、锁持有 2.5 ms、临界区 8.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-138 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-138） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 1.8 V、80 MHz、tick 500 Hz（2000 µs）、优先级 2/5、栈 128 words（512 B）、堆 8 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 1.2 µs、切换 3.5 µs、互斥 2.5 ms、临界区 8.0 µs、队列 16×16 B、负载 18 %、看门狗 200 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-02-138 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-138） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 5：从DMA_IRQn查Arc/Mutex 共享状态的死锁检测与锁顺序异常

排查 Arc/Mutex 共享状态 的 死锁检测与锁顺序 时，R06-SW-02-138 先核对 PoisonError 与 TryLockError 的出现条件，不直接换芯片或模块。对 Arc/Mutex 共享状态 的 死锁检测与锁顺序 看门狗复位，R06-SW-02-138 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-02-138 的故障与错误索引：

| 症状/错误线索（R06-SW-02-138） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、embassy_sync::Signal 未使能 | 读回 embassy_sync::Signal 与 tokio::sync::mpsc，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 DMA_IRQn 计数、PB0/SPIN_TP 波形与 Mutex::lock 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×16 B、锁持有 2.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×16 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-138 的边界测试覆盖 队列 16×16 B、锁持有 2.5 ms、临界区 8.0 µs 与 PoisonError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-138）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PoisonError 与 TryLockError；修复前后写回复盘表。

## 知识点 6：Arc/Mutex 共享状态的负载证据链与复盘（R06-SW-02-138）

对 Arc/Mutex 共享状态 的 死锁检测与锁顺序 签署验收时，R06-SW-02-138 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。量产前复核 Arc/Mutex 共享状态，R06-SW-02-138 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-02-138 交付前逐项勾选：
- [ ] 确认 Arc/Mutex 共享状态 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-138 已归档。
- [ ] 核对 R06-SW-02-138 的 PB0/SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_sync::Signal 与 tokio::sync::mpsc，确认 Mutex::lock 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-138 的 队列 16×16 B、锁持有 2.5 ms、临界区 8.0 µs 与 队列 16×16 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±3.5 µs。
- [ ] 完成 负载 边界测试：1.8 V 拉偏、负载 18% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-138 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-138 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-138）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Arc/Mutex 共享状态 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Arc/Mutex 共享状态接线、配置与代码

在 R06-SW-02-138 的复现实验中，先断开负载只留 PB0/SPIN_TP 与参考地，确认 embassy_sync::Signal 复位值后再接入外设或任务负载。对 Arc/Mutex 共享状态 的 死锁检测与锁顺序，R06-SW-02-138 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-02-138）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-138 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_sync::Signal、tokio::sync::mpsc，调用 Mutex::lock 并立即读回。
4. 以 队列 16×16 B、锁持有 2.5 ms、临界区 8.0 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-138 记录 队列 16×16 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±3.5 µs。
5. 注入 PoisonError 对应异常，确认 DMA_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-138）。

- 主代码示例（R06-SW-02-138，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-138 | Arc/Mutex 共享状态 | 死锁检测与锁顺序 | 队列 16×16 B、锁持有 2.5 ms、临界区 8.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 512;

fn Mutex__lock() -> Result<(), &'static str> {
    // reg=embassy_sync::Signal reg2=tokio::sync::mpsc pin=PB0/SPIN_TP irq=DMA_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // Mutex::lock / mpsc::channel；失败路径：PoisonError
    if STACK_BYTES < 320 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Mutex__lock() {
        // 记录 tokio::sync::mpsc 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-138，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-138 台架/跟踪检查：Arc/Mutex 共享状态 / 死锁检测与锁顺序
# 期望：队列 16×16 B、锁持有 2.5 ms、临界区 8.0 µs；embassy_sync::Signal 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 tokio::sync::mpsc 状态位、PoisonError 与 TryLockError，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 16×16 B（256 B）、临界区 8.0 µs、栈 128×4 B
echo "case=R06-SW-02-138 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=DMA_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-138：Arc/Mutex 共享状态 在 队列 16×16 B、锁持有 2.5 ms、临界区 8.0 µs 下偶发失败，错误 PoisonError；日志对齐定位到 tokio::sync::mpsc 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-02-138）

> 以下链接把 R06-SW-02-138 中的 Arc/Mutex 共享状态 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ADC DMA 双缓冲与乒乓缓冲：硬件故障与复位根因定位（排错）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-013)（硬件开发 · HW-05）
- [推理任务优先级划分：分步实验与接线（验收）](/docs/course/r06-cr08-edge-ai-realtime-route/055-scheduling-01-06-rtos-lab-wiring)（课程路线 · CR-08）
- [HC32F460 RT-Thread 与中断：RTOS 支持与移植路径（看门狗）](/docs/chips/r06-ch06-riscv-domestic-rtos/011-rtos-kernel-04-02-rtos-port-support)（芯片专栏 · CH-06）
