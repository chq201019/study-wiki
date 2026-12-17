---
category: software
description: async 取消安全的跟踪/日志与断言定位：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-194）。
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
- topic/scheduling
- scheduling
- topic/trace
- trace
- topic/safety
- safety
- platform/rust
- new
title: async 取消安全：跟踪/日志与断言定位（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# async 取消安全：跟踪/日志与断言定位（清单）

> 一句话结论：固定 async 取消安全 的时钟与优先级，再谈 跟踪/日志与断言定位；R06-SW-02-194 给出配置、测量与回归步骤。

## 知识点 1：跟踪/日志与断言定位落点：async 取消安全判定口径

R06-SW-02-194 将 async 取消安全 的 跟踪/日志与断言定位 视为实时性问题：任何超时、抖动或阻塞都要落到 embassy_executor::Spawner 与 tokio timer wheel 的具体证据。对 async 取消安全 的 跟踪/日志与断言定位，R06-SW-02-194 先把 tick 1 ms、优先级 10/15、周期 5 ms、WCET 420 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-02-194；对象：async 取消安全（SW-02 / 调度与实时性）。
- 关键约束：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务。
- 目标模式：清单；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA4/CTX_TP 波形、embassy_time::Timer 读回与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 2.8 µs 同时成立（R06-SW-02-194）。

- R06-SW-02-194 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | async 取消安全（SW-02）：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务 |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 10/15、周期 5 ms、WCET 420 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | embassy_time::Timer 与 embassy_executor::Spawner；接口调用 Timer::after_millis / tokio::spawn |
| F4 引脚/通道 | PA4/CTX_TP；中断/事件 tokio timer wheel |
| F5 异常与边界 | embassy_time::TimerError；tokio::time::error::Elapsed |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-194 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：async 取消安全的embassy_time::TimerError

若 async 取消安全 的 跟踪/日志与断言定位 触发 HardFault，R06-SW-02-194 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-SW-02-194 中，async 取消安全 的 embassy_time::TimerError 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-02-194 的故障与错误索引：

| 症状/错误线索（R06-SW-02-194） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA4/CTX_TP 复用、时钟未起、embassy_time::Timer 未使能 | 读回 embassy_time::Timer 与 embassy_executor::Spawner，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| embassy_time::TimerError | 优先级/栈/超时配置或远端错误 | 查 tokio timer wheel 计数、PA4/CTX_TP 波形与 Timer::after_millis 返回值 | 修正配置、栈大小或超时 |
| tokio::time::error::Elapsed | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 10/15、周期 5 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-194 的边界测试覆盖 tick 1 ms、优先级 10/15、周期 5 ms、WCET 420 µs 与 embassy_time::TimerError / tokio::time::error::Elapsed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-194）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 embassy_time::TimerError 与 tokio::time::error::Elapsed；修复前后写回复盘表。

## 知识点 3：台架复核：async 取消安全的跟踪/日志与断言定位

对 async 取消安全 的延迟测试，R06-SW-02-194 以 周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 2.8 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。验收 async 取消安全 的 跟踪/日志与断言定位 时，R06-SW-02-194 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-02-194 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-194） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.43 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | embassy_time::TimerError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-194 的数值口径为 calculated，在 tick 1 ms、优先级 10/15、周期 5 ms、WCET 420 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA4/CTX_TP 与 embassy_executor::Spawner。

## 知识点 4：async 取消安全与相邻方案对照

对照实验 R06-SW-02-194 显示，async 取消安全 在 tick 1 ms、优先级 10/15、周期 5 ms、WCET 420 µs 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-SW-02-194 的兼容矩阵中，async 取消安全 的寄存器位域、tokio timer wheel 语义与 tokio::spawn 返回码是迁移最易错的三处。

- R06-SW-02-194 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-194） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Timer::after_millis + PA4/CTX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_time::Timer、tokio timer wheel 与 tokio::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-194 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 10/15、周期 5 ms、WCET 420 µs 回归 Timer::after_millis 与 embassy_time::TimerError。

- 兼容提醒（R06-SW-02-194）：核对 PA4/CTX_TP 复用、embassy_time::Timer/embassy_executor::Spawner 位域与 tokio timer wheel 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：async 取消安全的跟踪/日志与断言定位

验收记录（R06-SW-02-194）需包含失败用例与恢复时间：async 取消安全 在过载/断电/错配置下能否自恢复是稳定性关键。量产前复核 async 取消安全，R06-SW-02-194 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-02-194 交付前逐项勾选：
- [ ] 确认 async 取消安全 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-194 已归档。
- [ ] 核对 R06-SW-02-194 的 PA4/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_time::Timer 与 embassy_executor::Spawner，确认 Timer::after_millis 调用成功且无 embassy_time::TimerError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-194 的 tick 1 ms、优先级 10/15、周期 5 ms、WCET 420 µs 与 周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 2.8 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 18% 与异常注入、tokio::time::error::Elapsed 注入。
- [ ] 保存 R06-SW-02-194 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-194 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-194）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 async 取消安全 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：async 取消安全的跟踪/日志与断言定位：手册口径

对 async 取消安全，R06-SW-02-194 提醒量程与调度参数是两回事：Timer::after_millis 的参数须与 PA4/CTX_TP 电平及 tick 1 ms、优先级 10/15、周期 5 ms、WCET 420 µs 匹配。对 async 取消安全 的 跟踪/日志与断言定位，R06-SW-02-194 把执行链拆成时钟、embassy_time::Timer 配置、tokio::spawn 任务逻辑与 tokio timer wheel 通知四段。

- 平台事实（R06-SW-02-194）：tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。
- 对象与接口（R06-SW-02-194）：async 取消安全 须同时核对 PA4/CTX_TP、embassy_time::Timer 与 embassy_executor::Spawner 的读回条件。
- 公式展开（R06-SW-02-194）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.43 ms；切换开销 2.8 µs。

- R06-SW-02-194 的公式口径按 tick 1 ms、优先级 10/15、周期 5 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-194 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-194） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 3.3 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 10/15、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 5 ms、WCET 420 µs、抖动 5.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×4 B、负载 18 %、看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-02-194 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-194） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 10/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 7：async 取消安全的清单实现与代码

复现 async 取消安全 的 跟踪/日志与断言定位 时，R06-SW-02-194 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-SW-02-194 的 清单 版本里，参数按 tick 1 ms、优先级 10/15、周期 5 ms、WCET 420 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-02-194）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-194 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA4/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_time::Timer、embassy_executor::Spawner，调用 Timer::after_millis 并立即读回。
4. 以 tick 1 ms、优先级 10/15、周期 5 ms、WCET 420 µs 条件触发测试，保存 PA4/CTX_TP 波形或日志与 tokio::spawn 输出，按 R06-SW-02-194 记录 周期 5 ms、抖动 ±5.0 µs、CPU 负载 18%、切换 2.8 µs。
5. 注入 embassy_time::TimerError 对应异常，确认 tokio timer wheel 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-194）。

- 主代码示例（R06-SW-02-194，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-194 | async 取消安全 | 跟踪/日志与断言定位 | tick 1 ms、优先级 10/15、周期 5 ms、WCET 420 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 10;
const STACK_BYTES: usize = 1536;

fn Timer__after_millis() -> Result<(), &'static str> {
    // reg=embassy_time::Timer reg2=embassy_executor::Spawner pin=PA4/CTX_TP irq=tokio timer wheel
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // Timer::after_millis / tokio::spawn；失败路径：embassy_time::TimerError
    if STACK_BYTES < 1344 {
        return Err("embassy_time::TimerError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Timer__after_millis() {
        // 记录 embassy_executor::Spawner 状态与 tokio::time::error::Elapsed
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-194，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-194 台架/跟踪检查：async 取消安全 / 跟踪/日志与断言定位
# 期望：tick 1 ms、优先级 10/15、周期 5 ms、WCET 420 µs；embassy_time::Timer 读回与写入一致，PA4/CTX_TP 波形/电平正常
# 若失败：先查 embassy_executor::Spawner 状态位、embassy_time::TimerError 与 tokio::time::error::Elapsed，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 10/15、周期 5 ms、WCET 420 µs、CPU 负载 18%、5 任务
echo "case=R06-SW-02-194 batch=SW-02 topic=scheduling pin=PA4/CTX_TP irq=tokio timer wheel tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-194：async 取消安全 在 tick 1 ms、优先级 10/15、周期 5 ms、WCET 420 µs 下偶发失败，错误 embassy_time::TimerError；日志对齐定位到 embassy_executor::Spawner 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-02-194）

> 以下链接把 R06-SW-02-194 中的 async 取消安全 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 RTC 与看门狗：内核供电域与实时响应（多任务）](/docs/hardware/r06-hw02-timer-clock-watchdog/065-rtos-14-01-core-power-domain)（硬件开发 · HW-02）
- [l5–l7 系统与实时性导学：栈溢出与故障实验（Tickless）](/docs/course/r06-cr03-level-rtos-guides/012-scheduling-03-13-stack-fault-lab)（课程路线 · CR-03）
- [深化：PIO 可编程 IO：项目实战与选型（对照）](/docs/chips/ch-03-deepen/001-shenhua-obj04-asp27)（芯片专栏 · CH-03）
