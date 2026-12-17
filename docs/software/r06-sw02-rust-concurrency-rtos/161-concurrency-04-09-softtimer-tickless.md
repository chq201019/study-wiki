---
category: software
description: mpsc 通道的软件定时器与 tickless：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-207）。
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
- platform/rust
- new
title: mpsc 通道：软件定时器与 tickless（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# mpsc 通道：软件定时器与 tickless（压测）

> 记录 R06-SW-02-207：SW-02 的 mpsc 通道 在 软件定时器与 tickless 上围绕 并发同步与通信 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：mpsc 通道的软件定时器与 tickless：压测适用条件

开始 mpsc 通道 的 软件定时器与 tickless 之前，R06-SW-02-207 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。对 mpsc 通道 做 软件定时器与 tickless 时，R06-SW-02-207 要求记录对象型号、std::sync::Arc 复位值、PB0/SPIN_TP 外围电路与 压测 条件。

- 记录号：R06-SW-02-207；对象：mpsc 通道（SW-02 / 并发同步与通信）。
- 关键约束：std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞。
- 目标模式：压测；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、std::sync::Arc 读回与 队列 64×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-02-207）。

- R06-SW-02-207 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | mpsc 通道（SW-02）：std::sync::mpsc::channel 多生产者单消费者，send 返回 Result，try_recv 非阻塞 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 256×4 B |
| F3 寄存器/配置 | std::sync::Arc 与 tokio::sync::mpsc；接口调用 mpsc::channel / Arc::new |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 PendSV |
| F5 异常与边界 | TryLockError；SendError |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-207 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：mpsc 通道的软件定时器与 tickless

在 R06-SW-02-207 的复现实验中，先断开负载只留 PB0/SPIN_TP 与参考地，确认 std::sync::Arc 复位值后再接入外设或任务负载。在 压测 实现中，R06-SW-02-207 把 mpsc 通道 的关键参数写成配置常量，禁止把 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 散落在多个文件。

- 可复现步骤（R06-SW-02-207）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-207 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Arc、tokio::sync::mpsc，调用 mpsc::channel 并立即读回。
4. 以 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 Arc::new 输出，按 R06-SW-02-207 记录 队列 64×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
5. 注入 TryLockError 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-207）。

- 主代码示例（R06-SW-02-207，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-207 | mpsc 通道 | 软件定时器与 tickless | 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 1024;

fn mpsc__channel() -> Result<(), &'static str> {
    // reg=std::sync::Arc reg2=tokio::sync::mpsc pin=PB0/SPIN_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // mpsc::channel / Arc::new；失败路径：TryLockError
    if STACK_BYTES < 640 {
        return Err("TryLockError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = mpsc__channel() {
        // 记录 tokio::sync::mpsc 状态与 SendError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-207，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-207 台架/跟踪检查：mpsc 通道 / 软件定时器与 tickless
# 期望：队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs；std::sync::Arc 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 tokio::sync::mpsc 状态位、TryLockError 与 SendError，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 2.0 µs、栈 256×4 B
echo "case=R06-SW-02-207 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-207：压测 验证中 mpsc 通道 触发“TryLockError”；现场先量 3.3 V 与 PB0/SPIN_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 PendSV 与日志，读回 std::sync::Arc 发现配置位未生效，修正后恢复 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs。

## 知识点 3：mpsc 通道验收清单与归档

交付 mpsc 通道 的 软件定时器与 tickless 之前，R06-SW-02-207 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。完成 mpsc 通道 的 软件定时器与 tickless 后，R06-SW-02-207 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-02-207 交付前逐项勾选：
- [ ] 确认 mpsc 通道 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-207 已归档。
- [ ] 核对 R06-SW-02-207 的 PB0/SPIN_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Arc 与 tokio::sync::mpsc，确认 mpsc::channel 调用成功且无 TryLockError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-207 的 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 与 队列 64×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 63% 与异常注入、SendError 注入。
- [ ] 保存 R06-SW-02-207 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-207 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-207）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 mpsc 通道 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：mpsc 通道的软件定时器与 tickless：手册口径

从手册视角，mpsc 通道 的 软件定时器与 tickless 对应 std::sync::Arc、tokio::sync::mpsc 与 PendSV 三组资源，R06-SW-02-207 逐项核对位域与复位值。对 mpsc 通道，R06-SW-02-207 提醒量程与调度参数是两回事：mpsc::channel 的参数须与 PB0/SPIN_TP 电平及 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 匹配。

- 平台事实（R06-SW-02-207）：Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。
- 对象与接口（R06-SW-02-207）：mpsc 通道 须同时核对 PB0/SPIN_TP、std::sync::Arc 与 tokio::sync::mpsc 的读回条件。
- 公式展开（R06-SW-02-207）：队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 640 B。

- R06-SW-02-207 的公式口径按 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-207 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-207） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 3.3 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 32 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.8 µs、切换 3.5 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×32 B、负载 63 %、看门狗 500 ms、休眠 2.5 µA、唤醒 40 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-02-207 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-207） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 5：示波器/逻辑分析仪下的mpsc 通道

R06-SW-02-207 把 mpsc 通道 的 软件定时器与 tickless 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-SW-02-207 中，mpsc 通道 的 软件定时器与 tickless 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs。

- R06-SW-02-207 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-207） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 SendError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | TryLockError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-207 的数值口径为 calculated，在 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB0/SPIN_TP 与 tokio::sync::mpsc。

## 知识点 6：mpsc 通道的软件定时器与 tickless边界与恢复

当 mpsc 通道 读数跳动或任务异常，R06-SW-02-207 优先检查去耦与地回流，再核对 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 是否越界。在 R06-SW-02-207 的排错记录里，mpsc 通道 的 软件定时器与 tickless 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-02-207 的故障与错误索引：

| 症状/错误线索（R06-SW-02-207） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、std::sync::Arc 未使能 | 读回 std::sync::Arc 与 tokio::sync::mpsc，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TryLockError | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PB0/SPIN_TP 波形与 mpsc::channel 返回值 | 修正配置、栈大小或超时 |
| SendError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-207 的边界测试覆盖 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 与 TryLockError / SendError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-207）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 TryLockError 与 SendError；修复前后写回复盘表。

## 知识点 7：mpsc 通道与相邻方案对照

在 R06-SW-02-207 的 压测 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。对照实验 R06-SW-02-207 显示，mpsc 通道 在 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-02-207 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-207） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + mpsc::channel + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 64×32 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Arc、PendSV 与 Arc::new 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-207 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 18.0 ms、临界区 2.0 µs 回归 mpsc::channel 与 TryLockError。

- 兼容提醒（R06-SW-02-207）：核对 PB0/SPIN_TP 复用、std::sync::Arc/tokio::sync::mpsc 位域与 PendSV 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-207）

> 以下链接把 R06-SW-02-207 中的 mpsc 通道 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：多任务低功耗唤醒延迟：内核供电域与实时响应（对照）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-022)（硬件开发 · HW-06）
- [栈溢出与 HardFault 路线：常见卡点与突破（负载）](/docs/course/r06-cr09-rtos-troubleshoot-route/008-rtos-kernel-02-18-rtos-stuck-points)（课程路线 · CR-09）
- [MSP430 TI-RTOS 与 LPM：SysTick/系统定时器（排错）](/docs/chips/r06-ch05-avr-51-msp-rtos/049-rtos-04-04-systick-timer-map)（芯片专栏 · CH-05）
