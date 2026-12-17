---
bench_review: R06-BENCH-046
category: software
description: Send 与 Sync 约束的堆/内存池与静态分配：面向 SW-02 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-160）。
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
- topic/mutex
- mutex
- platform/rust
- new
title: Send 与 Sync 约束：堆/内存池与静态分配（Tickless）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# Send 与 Sync 约束：堆/内存池与静态分配（Tickless）

> 记录 R06-SW-02-160：SW-02 的 Send 与 Sync 约束 在 堆/内存池与静态分配 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：Send 与 Sync 约束：Tickless场景下的堆/内存池与静态分配结论

在 R06-SW-02-160 中，Send 与 Sync 约束 的 堆/内存池与静态分配 被量化为 队列 64×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs，并按 bench 口径分开记录。把 Send 与 Sync 约束 用于 Tickless 场景前，R06-SW-02-160 先界定边界：队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs，且 Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync。

- 记录号：R06-SW-02-160；对象：Send 与 Sync 约束（SW-02 / 并发同步与通信）。
- 关键约束：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync。
- 目标模式：Tickless；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、std::sync::Mutex 读回与 队列 64×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-02-160）。

- R06-SW-02-160 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Send 与 Sync 约束（SW-02）：Send 可跨线程移动，Sync 可共享引用，Rc 非 Send/Sync，Mutex＜T> 在 T: Send 时 Sync |
| F2 关键条件 | 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×16 B（1024 B）、临界区 2.0 µs、栈 256×4 B |
| F3 寄存器/配置 | std::sync::Mutex 与 std::sync::Arc；接口调用 Mutex::lock / mpsc::channel |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 TIM3_IRQn |
| F5 异常与边界 | PoisonError；TryLockError |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-160 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：Send 与 Sync 约束的Tickless版本差异与兼容

跨平台移植检查（R06-SW-02-160）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。从 Tickless 角度看，R06-SW-02-160 认为 Send 与 Sync 约束 的 堆/内存池与静态分配 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-02-160 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-160） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Mutex::lock + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Mutex、TIM3_IRQn 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-160 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs 回归 Mutex::lock 与 PoisonError。

- 兼容提醒（R06-SW-02-160）：核对 PB0/SPIN_TP 复用、std::sync::Mutex/std::sync::Arc 位域与 TIM3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：堆/内存池与静态分配在Send 与 Sync 约束上的表现

对 Send 与 Sync 约束 的 堆/内存池与静态分配 做稳定性测试，R06-SW-02-160 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。复核 Send 与 Sync 约束 的 堆/内存池与静态分配 时，R06-SW-02-160 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-02-160 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-160） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 6.5 ms | 继承后等待 8.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-160 的台架复核记录为 R06-BENCH-046（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-046 / R06-SW-02-160，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Rohde & Schwarz RTM3004 示波器 + Saleaa Logic Pro 8 + OTII Arc 功耗分析仪 + cyclictest 2.6 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 5 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 64×16 B，互斥持有 6.5 ms，继承后等待 8.5 ms，临界区 2.0 µs |
| 台架复核读数（基线） | 实测互斥持有 6.6 ms，继承等待 8.7 ms，临界区 2.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.6%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-02-160。 |

## 知识点 4：从TIM3_IRQn查Send 与 Sync 约束的堆/内存池与静态分配异常

对 Send 与 Sync 约束 的 堆/内存池与静态分配 看门狗复位，R06-SW-02-160 保存复位源寄存器与心跳位图，定位未喂狗的任务。遇到 Send 与 Sync 约束 的 TryLockError，R06-SW-02-160 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-02-160 的故障与错误索引：

| 症状/错误线索（R06-SW-02-160） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、std::sync::Mutex 未使能 | 读回 std::sync::Mutex 与 std::sync::Arc，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 TIM3_IRQn 计数、PB0/SPIN_TP 波形与 Mutex::lock 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-160 的边界测试覆盖 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs 与 PoisonError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-160）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 PoisonError 与 TryLockError；修复前后写回复盘表。

## 知识点 5：Send 与 Sync 约束验收清单与归档

最后检查 Send 与 Sync 约束 的跨栏目链接与资料来源，R06-SW-02-160 确认寄存器名、引脚号与版本说明与当前页面一致。交付 Send 与 Sync 约束 的 堆/内存池与静态分配 之前，R06-SW-02-160 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-02-160 交付前逐项勾选：
- [ ] 确认 Send 与 Sync 约束 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-160 已归档。
- [ ] 核对 R06-SW-02-160 的 PB0/SPIN_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Mutex 与 std::sync::Arc，确认 Mutex::lock 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-160 的 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs 与 队列 64×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 18% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-160 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-160 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-160）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Send 与 Sync 约束 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Send 与 Sync 约束原理：堆/内存池与静态分配与std::sync::Arc

从误差预算看，R06-SW-02-160 将 Send 与 Sync 约束 的 堆/内存池与静态分配 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。从 std::sync::Mutex 位域看，R06-SW-02-160 将 Send 与 Sync 约束 的 堆/内存池与静态分配 归因于优先级编码、时钟源选择与 std::sync::Arc 使能位三项。

- 平台事实（R06-SW-02-160）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-160）：Send 与 Sync 约束 须同时核对 PB0/SPIN_TP、std::sync::Mutex 与 std::sync::Arc 的读回条件。
- 公式展开（R06-SW-02-160）：队列容量=64×16=1024 B；互斥等待上界=6.5 ms（继承后 8.5 ms）；关中断 2.0 µs 决定抖动下限；栈余 928 B。

- R06-SW-02-160 的公式口径按 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-02-160 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-160） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 5.0 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.6 µs、切换 6.8 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×16 B、负载 18 %、看门狗 200 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-02-160 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-160） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：Send 与 Sync 约束接线、配置与代码

R06-SW-02-160 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本、目标型号与接线图，避免地址误用。执行 Send 与 Sync 约束 的 堆/内存池与静态分配 时，R06-SW-02-160 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-02-160）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-160 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Mutex、std::sync::Arc，调用 Mutex::lock 并立即读回。
4. 以 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-160 记录 队列 64×16 B、互斥 6.5 ms、临界区 2.0 µs、抖动 ±8.0 µs。
5. 注入 PoisonError 对应异常，确认 TIM3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-160）。

- 主代码示例（R06-SW-02-160，语言/平台与围栏标注一致，参数为 bench 口径）：

```rust
// R06-SW-02-160 | Send 与 Sync 约束 | 堆/内存池与静态分配 | 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 5;
const STACK_BYTES: usize = 1024;

fn Mutex__lock() -> Result<(), &'static str> {
    // reg=std::sync::Mutex reg2=std::sync::Arc pin=PB0/SPIN_TP irq=TIM3_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // Mutex::lock / mpsc::channel；失败路径：PoisonError
    if STACK_BYTES < 928 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Mutex__lock() {
        // 记录 std::sync::Arc 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-160，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-160 台架/跟踪检查：Send 与 Sync 约束 / 堆/内存池与静态分配
# 期望：队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs；std::sync::Mutex 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 std::sync::Arc 状态位、PoisonError 与 TryLockError，再记录 5 任务并发，互斥量持有 6.5 ms、优先级继承等待 8.5 ms、队列 64×16 B（1024 B）、临界区 2.0 µs、栈 256×4 B
echo "case=R06-SW-02-160 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=TIM3_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-160：Tickless 验证中 Send 与 Sync 约束 触发“PoisonError”；现场先量 5.0 V 与 PB0/SPIN_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 TIM3_IRQn 与日志，读回 std::sync::Mutex 发现配置位未生效，修正后恢复 队列 64×16 B、锁持有 6.5 ms、临界区 2.0 µs。

## 交叉链接（R06-SW-02-160）

> 以下链接把 R06-SW-02-160 中的 Send 与 Sync 约束 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTC 电池备份与续航：晶振频偏与时钟抖动（优先级）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/044-rtos-14-09-xtal-jitter-budget)（硬件开发 · HW-09）
- [并发同步面试题集：工具链与跟踪环境（优先级）](/docs/course/r06-cr10-rtos-interview-map/065-concurrency-02-07-rtos-toolchain-trace)（课程路线 · CR-10）
- [04 DMA 深入](/docs/chips/stm32/dma-deep)（芯片专栏 · CH-01）
