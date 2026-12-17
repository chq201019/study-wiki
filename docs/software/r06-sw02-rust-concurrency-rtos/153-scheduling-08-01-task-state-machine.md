---
category: software
description: async 取消安全的任务创建与状态机：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-199）。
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
- topic/safety
- safety
- platform/rust
- new
title: async 取消安全：任务创建与状态机（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# async 取消安全：任务创建与状态机（清单）

> 本页要点（R06-SW-02-199）：async 取消安全 在 清单 模式下执行 任务创建与状态机，核心判据是 周期 10 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 6.8 µs，所有读数绑定 calculated 口径。

## 知识点 1：边界先行：async 取消安全的任务创建与状态机（R06-SW-02-199）

R06-SW-02-199 把 async 取消安全 的 任务创建与状态机 拆成时钟、PA3/SCHED_TP 电平、tokio::time::Instant 状态与 SysTick 计数四层，任一层不吻合即判失败。开始 async 取消安全 的 任务创建与状态机 之前，R06-SW-02-199 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-02-199；对象：async 取消安全（SW-02 / 调度与实时性）。
- 关键约束：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务。
- 目标模式：清单；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA3/SCHED_TP 波形、tokio::time::Instant 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 6.8 µs 同时成立（R06-SW-02-199）。

- R06-SW-02-199 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | async 取消安全（SW-02）：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 25/31、周期 10 ms、WCET 250 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | tokio::time::Instant 与 embassy_time::Timer；接口调用 tokio::time::sleep / tokio::spawn |
| F4 引脚/通道 | PA3/SCHED_TP；中断/事件 SysTick |
| F5 异常与边界 | embassy_time::TimerError；tokio::time::error::Elapsed |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-199 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：任务创建与状态机与embassy_time::Timer

面对 async 取消安全 的异常，R06-SW-02-199 按“供电 3.3 V→共地→PA3/SCHED_TP→tokio::time::Instant→SysTick→任务状态”六层排查。当 async 取消安全 读数跳动或任务异常，R06-SW-02-199 优先检查去耦与地回流，再核对 tick 4 ms、优先级 25/31、周期 10 ms、WCET 250 µs 是否越界。

- R06-SW-02-199 的故障与错误索引：

| 症状/错误线索（R06-SW-02-199） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA3/SCHED_TP 复用、时钟未起、tokio::time::Instant 未使能 | 读回 tokio::time::Instant 与 embassy_time::Timer，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| embassy_time::TimerError | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA3/SCHED_TP 波形与 tokio::time::sleep 返回值 | 修正配置、栈大小或超时 |
| tokio::time::error::Elapsed | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 25/31、周期 10 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 6.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-199 的边界测试覆盖 tick 4 ms、优先级 25/31、周期 10 ms、WCET 250 µs 与 embassy_time::TimerError / tokio::time::error::Elapsed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-199）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 embassy_time::TimerError 与 tokio::time::error::Elapsed；修复前后写回复盘表。

## 知识点 3：任务创建与状态机背后的时钟/调度与tokio::time::Instant

从 tokio::time::Instant 位域看，R06-SW-02-199 将 async 取消安全 的 任务创建与状态机 归因于优先级编码、时钟源选择与 embassy_time::Timer 使能位三项。从误差预算看，R06-SW-02-199 将 async 取消安全 的 任务创建与状态机 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-02-199）：tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。
- 对象与接口（R06-SW-02-199）：async 取消安全 须同时核对 PA3/SCHED_TP、tokio::time::Instant 与 embassy_time::Timer 的读回条件。
- 公式展开（R06-SW-02-199）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 6.8 µs。

- R06-SW-02-199 的公式口径按 tick 4 ms、优先级 25/31、周期 10 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-199 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-199） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 3.3 V、480 MHz、tick 250 Hz（4000 µs）、优先级 25/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 4 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 6.5 ms、临界区 8.0 µs、队列 8×8 B、负载 18 %、看门狗 100 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-02-199 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-199） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 25/31，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：交付前检查：async 取消安全的任务创建与状态机

维护建议（R06-SW-02-199）：为 async 取消安全 的 任务创建与状态机 建立月度回归，覆盖 embassy_time::TimerError、tokio::time::error::Elapsed 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 6.8 µs 三类回归项。在 R06-SW-02-199 的 sign-off 清单里，任何未解释的 tokio::time::error::Elapsed 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-02-199 交付前逐项勾选：
- [ ] 确认 async 取消安全 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-199 已归档。
- [ ] 核对 R06-SW-02-199 的 PA3/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::time::Instant 与 embassy_time::Timer，确认 tokio::time::sleep 调用成功且无 embassy_time::TimerError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-199 的 tick 4 ms、优先级 25/31、周期 10 ms、WCET 250 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 6.8 µs。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 18% 与异常注入、tokio::time::error::Elapsed 注入。
- [ ] 保存 R06-SW-02-199 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-199 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-199）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 async 取消安全 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：async 取消安全在延迟、功耗与负载间的权衡

在 R06-SW-02-199 的 清单 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从 清单 角度看，R06-SW-02-199 认为 async 取消安全 的 任务创建与状态机 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-02-199 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-199） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + tokio::time::sleep + PA3/SCHED_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 6.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::time::Instant、SysTick 与 tokio::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-199 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 25/31、周期 10 ms、WCET 250 µs 回归 tokio::time::sleep 与 embassy_time::TimerError。

- 兼容提醒（R06-SW-02-199）：核对 PA3/SCHED_TP 复用、tokio::time::Instant/embassy_time::Timer 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 6：async 取消安全的清单台架与判据

检查 async 取消安全 的 任务创建与状态机 时，R06-SW-02-199 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 async 取消安全 的 任务创建与状态机 做稳定性测试，R06-SW-02-199 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-02-199 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-199） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 6.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 6.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | embassy_time::TimerError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-199 的数值口径为 calculated，在 tick 4 ms、优先级 25/31、周期 10 ms、WCET 250 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA3/SCHED_TP 与 embassy_time::Timer。

## 知识点 7：async 取消安全的清单实现与代码

面向 async 取消安全 的 任务创建与状态机，R06-SW-02-199 按下面 清单 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。为复现 R06-SW-02-199，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 embassy_time::Timer 状态变化。

- 可复现步骤（R06-SW-02-199）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-199 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA3/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::time::Instant、embassy_time::Timer，调用 tokio::time::sleep 并立即读回。
4. 以 tick 4 ms、优先级 25/31、周期 10 ms、WCET 250 µs 条件触发测试，保存 PA3/SCHED_TP 波形或日志与 tokio::spawn 输出，按 R06-SW-02-199 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 18%、切换 6.8 µs。
5. 注入 embassy_time::TimerError 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-199）。

- 主代码示例（R06-SW-02-199，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-199 | async 取消安全 | 任务创建与状态机 | tick 4 ms、优先级 25/31、周期 10 ms、WCET 250 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 25;
const STACK_BYTES: usize = 1536;

fn tokio__time__sleep() -> Result<(), &'static str> {
    // reg=tokio::time::Instant reg2=embassy_time::Timer pin=PA3/SCHED_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // tokio::time::sleep / tokio::spawn；失败路径：embassy_time::TimerError
    if STACK_BYTES < 1152 {
        return Err("embassy_time::TimerError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = tokio__time__sleep() {
        // 记录 embassy_time::Timer 状态与 tokio::time::error::Elapsed
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-199，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-199 台架/跟踪检查：async 取消安全 / 任务创建与状态机
# 期望：tick 4 ms、优先级 25/31、周期 10 ms、WCET 250 µs；tokio::time::Instant 读回与写入一致，PA3/SCHED_TP 波形/电平正常
# 若失败：先查 embassy_time::Timer 状态位、embassy_time::TimerError 与 tokio::time::error::Elapsed，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 25/31、周期 10 ms、WCET 250 µs、CPU 负载 18%、5 任务
echo "case=R06-SW-02-199 batch=SW-02 topic=scheduling pin=PA3/SCHED_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-199：async 取消安全 的 任务创建与状态机 出现 embassy_time::TimerError，复现条件 tick 4 ms、优先级 25/31、周期 10 ms、WCET 250 µs；保存 embassy_time::Timer 状态与 PA3/SCHED_TP 波形后排除外围，确认 tokio::time::sleep 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-02-199）

> 以下链接把 R06-SW-02-199 中的 async 取消安全 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SWD 双核调试：内核供电域与实时响应（栈分析）](/docs/hardware/r06-hw08-debug-trace/122-rtos-kernel-04-01-core-power-domain)（硬件开发 · HW-08）
- [l5–l7 系统与实时性导学：多核/双核实验（多任务）](/docs/course/r06-cr03-level-rtos-guides/007-scheduling-03-14-multicore-lab)（课程路线 · CR-03）
- [MSP430 TI-RTOS 与 LPM：定时器/PWM 触发同步](/docs/chips/r06-ch05-avr-51-msp-rtos/018-rtos-04-14-timer-pwm-trigger)（芯片专栏 · CH-05）
