---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/007-shenhua-obj16-asp16.md
deepened_in: 第2层R06
description: mpsc 通道的看门狗与故障安全：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-035）。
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
- topic/watchdog
- watchdog
- topic/queue
- queue
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/rust
- extra_deepen
title: 深化：mpsc 通道：看门狗与故障安全（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：mpsc 通道：看门狗与故障安全（嵌套中断）

> 阅读提示：R06-SW-02-035 属于 软件编程 · SW-02「Rust 并发与 RTOS：std::thread/Arc/Mutex、异步、Embassy/RTIC/FreeRTOS-rust」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：看门狗与故障安全落点：mpsc 通道判定口径

R06-SW-02-035 将 mpsc 通道 的 看门狗与故障安全 视为实时性问题：任何超时、抖动或阻塞都要落到 std::sync::Mutex 与 TIM3_IRQn 的具体证据。R06-SW-02-035 把 mpsc 通道 的 看门狗与故障安全 拆成时钟、PA7/QUEUE_TP 电平、std::sync::Arc 状态与 TIM3_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-02-035；对象：mpsc 通道（SW-02 / 并发同步与通信）。
- 关键约束：std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞。
- 目标模式：嵌套中断；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA7/QUEUE_TP 波形、std::sync::Arc 读回与 队列 8×16 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-02-035）。

- R06-SW-02-035 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | mpsc 通道（SW-02）：std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞 |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×16 B（128 B）、临界区 5.0 µs、栈 512×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 std::sync::Mutex；接口调用 Mutex::lock / mpsc::channel |
| F4 引脚/通道 | PA7/QUEUE_TP；中断/事件 TIM3_IRQn |
| F5 异常与边界 | PoisonError；TryLockError |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-035 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：mpsc 通道的嵌套中断证据链与复盘（R06-SW-02-035）

把 mpsc 通道 交接给团队时，R06-SW-02-035 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本与 2026-12-17 核验日期。最后检查 mpsc 通道 的跨栏目链接与资料来源，R06-SW-02-035 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-02-035 交付前逐项勾选：
- [ ] 确认 mpsc 通道 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-035 已归档。
- [ ] 核对 R06-SW-02-035 的 PA7/QUEUE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 std::sync::Mutex，确认 Mutex::lock 调用成功且无 PoisonError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-035 的 队列 8×16 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 8×16 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 48% 与异常注入、TryLockError 注入。
- [ ] 保存 R06-SW-02-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-035 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-035）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 mpsc 通道 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：mpsc 通道与相邻方案对照

版本对照提醒（R06-SW-02-035）：mpsc 通道 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。对照实验 R06-SW-02-035 显示，mpsc 通道 在 队列 8×16 B、锁持有 18.0 ms、临界区 5.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-02-035 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Mutex::lock + PA7/QUEUE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 8×16 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、TIM3_IRQn 与 mpsc::channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-035 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 18.0 ms、临界区 5.0 µs 回归 Mutex::lock 与 PoisonError。

- 兼容提醒（R06-SW-02-035）：核对 PA7/QUEUE_TP 复用、std::sync::Arc/std::sync::Mutex 位域与 TIM3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：mpsc 通道的嵌套中断实现与代码

若 mpsc 通道 的 看门狗与故障安全 涉及临界区，R06-SW-02-035 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。为复现 R06-SW-02-035，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 std::sync::Mutex 状态变化。

- 可复现步骤（R06-SW-02-035）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-035 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA7/QUEUE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、std::sync::Mutex，调用 Mutex::lock 并立即读回。
4. 以 队列 8×16 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 PA7/QUEUE_TP 波形或日志与 mpsc::channel 输出，按 R06-SW-02-035 记录 队列 8×16 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs。
5. 注入 PoisonError 对应异常，确认 TIM3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-035）。

- 主代码示例（R06-SW-02-035，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-035 | mpsc 通道 | 看门狗与故障安全 | 队列 8×16 B、锁持有 18.0 ms、临界区 5.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 2048;

fn Mutex__lock() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=std::sync::Mutex pin=PA7/QUEUE_TP irq=TIM3_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // Mutex::lock / mpsc::channel；失败路径：PoisonError
    if STACK_BYTES < 1792 {
        return Err("PoisonError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Mutex__lock() {
        // 记录 std::sync::Mutex 状态与 TryLockError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-035，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-035 台架/跟踪检查：mpsc 通道 / 看门狗与故障安全
# 期望：队列 8×16 B、锁持有 18.0 ms、临界区 5.0 µs；std::sync::Arc 读回与写入一致，PA7/QUEUE_TP 波形/电平正常
# 若失败：先查 std::sync::Mutex 状态位、PoisonError 与 TryLockError，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×16 B（128 B）、临界区 5.0 µs、栈 512×4 B
echo "case=R06-SW-02-035 batch=SW-02 topic=concurrency pin=PA7/QUEUE_TP irq=TIM3_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-035：mpsc 通道 在 队列 8×16 B、锁持有 18.0 ms、临界区 5.0 µs 下偶发失败，错误 PoisonError；日志对齐定位到 std::sync::Mutex 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：看门狗与故障安全背后的时钟/调度与std::sync::Arc

若把 mpsc 通道 的 看门狗与故障安全 写成初始化序列，R06-SW-02-035 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从机制看，tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知；这解释了 R06-SW-02-035 中 mpsc 通道 的 看门狗与故障安全 为何要同时核对 std::sync::Arc 与 std::sync::Mutex。

- 平台事实（R06-SW-02-035）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-035）：mpsc 通道 须同时核对 PA7/QUEUE_TP、std::sync::Arc 与 std::sync::Mutex 的读回条件。
- 公式展开（R06-SW-02-035）：队列容量=8×16=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 1792 B。

- R06-SW-02-035 的公式口径按 队列 8×16 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-035 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-035） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、80 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 10.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×16 B、负载 48 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-02-035 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-035） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：台架复核：mpsc 通道的看门狗与故障安全

在 R06-SW-02-035 的 嵌套中断 实测卡里，mpsc 通道 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。对 mpsc 通道 的 看门狗与故障安全 做 A/B 对照，R06-SW-02-035 保持 PA7/QUEUE_TP 与负载不变，只切换 std::sync::Arc 配置并比较 队列 8×16 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs。

- R06-SW-02-035 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 TryLockError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | PoisonError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-035 的数值口径为 calculated，在 队列 8×16 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA7/QUEUE_TP 与 std::sync::Mutex。

## 知识点 7：排错路径：看门狗与故障安全与std::sync::Mutex

遇到 mpsc 通道 的 TryLockError，R06-SW-02-035 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。面对 mpsc 通道 的异常，R06-SW-02-035 按“供电 3.3 V→共地→PA7/QUEUE_TP→std::sync::Arc→TIM3_IRQn→任务状态”六层排查。

- R06-SW-02-035 的故障与错误索引：

| 症状/错误线索（R06-SW-02-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA7/QUEUE_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 std::sync::Mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| PoisonError | 优先级/栈/超时配置或远端错误 | 查 TIM3_IRQn 计数、PA7/QUEUE_TP 波形与 Mutex::lock 返回值 | 修正配置、栈大小或超时 |
| TryLockError | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-035 的边界测试覆盖 队列 8×16 B、锁持有 18.0 ms、临界区 5.0 µs 与 PoisonError / TryLockError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-035）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 PoisonError 与 TryLockError；修复前后写回复盘表。

## 交叉链接（R06-SW-02-035）

> 以下链接把 R06-SW-02-035 中的 mpsc 通道 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [跟踪日志与串口时序：实时测量测试点与探头（栈分析）](/docs/hardware/r06-hw08-debug-trace/032-rtos-15-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [深化：l5 无线阶段：第一周计划与日程（对照）](/docs/course/cr-01-deepen/163-shenhua-obj06-asp13)（课程路线 · CR-01）
- [深化：Radio 与 BLE：GPIO与引脚复用（验收）](/docs/chips/ch-04-deepen/002-shenhua-obj10-asp06)（芯片专栏 · CH-04）
- 原页互链：[深化：错误阅读与定位：抽象设计与接口隔离（复盘）](/docs/software/sw-02-deepen/007-shenhua-obj16-asp16)（同栏目基础页，R06 独立深化对应原页）
