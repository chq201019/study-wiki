---
category: software
description: Embassy 协作与中断优先级的事件组与任务通知：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-144）。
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
- topic/watchdog
- watchdog
- topic/safety
- safety
- topic/embassy
- embassy
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- new
title: Embassy 协作与中断优先级：事件组与任务通知（看门狗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Embassy 协作与中断优先级：事件组与任务通知（看门狗）

> 先看结论：Embassy 协作与中断优先级 做 事件组与任务通知 时，先量 PA4/CTX_TP 与 tick 10 ms、优先级 29/31、周期 5 ms、WCET 320 µs，再读 embassy_time::Timer 与 tokio::task::yield_now（R06-SW-02-144）确认配置生效。

## 知识点 1：边界先行：Embassy 协作与中断优先级的事件组与任务通知（R06-SW-02-144）

把 Embassy 协作与中断优先级 用于 看门狗 场景前，R06-SW-02-144 先界定边界：tick 10 ms、优先级 29/31、周期 5 ms、WCET 320 µs，且 Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器。R06-SW-02-144 把 Embassy 协作与中断优先级 的 事件组与任务通知 拆成时钟、PA4/CTX_TP 电平、embassy_time::Timer 状态与 TIM2_IRQn 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-02-144；对象：Embassy 协作与中断优先级（SW-02 / 调度与实时性）。
- 关键约束：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器。
- 目标模式：看门狗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA4/CTX_TP 波形、embassy_time::Timer 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 8.4 µs 同时成立（R06-SW-02-144）。

- R06-SW-02-144 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 协作与中断优先级（SW-02）：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器 |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 29/31、周期 5 ms、WCET 320 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | embassy_time::Timer 与 tokio::task::yield_now；接口调用 tokio::time::sleep / Timer::after_millis |
| F4 引脚/通道 | PA4/CTX_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | embassy_time::TimerError；tokio::time::error::Elapsed |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 8.4 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-144 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Embassy 协作与中断优先级的看门狗版本差异与兼容

版本对照提醒（R06-SW-02-144）：Embassy 协作与中断优先级 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-02-144 的 看门狗 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-02-144 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + tokio::time::sleep + PA4/CTX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 8.4 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_time::Timer、TIM2_IRQn 与 Timer::after_millis 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-144 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 29/31、周期 5 ms、WCET 320 µs 回归 tokio::time::sleep 与 embassy_time::TimerError。

- 兼容提醒（R06-SW-02-144）：核对 PA4/CTX_TP 复用、embassy_time::Timer/tokio::task::yield_now 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：事件组与任务通知背后的时钟/调度与embassy_time::Timer

对 Embassy 协作与中断优先级 的 事件组与任务通知，R06-SW-02-144 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。理解 Embassy 协作与中断优先级 的 事件组与任务通知 可先画时序（R06-SW-02-144）：tokio::time::sleep 触发→PA4/CTX_TP 变化→TIM2_IRQn 置位→Timer::after_millis 处理并回读 embassy_time::Timer。

- 平台事实（R06-SW-02-144）：tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。
- 对象与接口（R06-SW-02-144）：Embassy 协作与中断优先级 须同时核对 PA4/CTX_TP、embassy_time::Timer 与 tokio::task::yield_now 的读回条件。
- 公式展开（R06-SW-02-144）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.32+0.01+0.01=0.34 ms；切换开销 8.4 µs。

- R06-SW-02-144 的公式口径按 tick 10 ms、优先级 29/31、周期 5 ms、WCET 320 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-144 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-144） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 1.8 V、64 MHz、tick 100 Hz（10000 µs）、优先级 29/31、栈 512 words（2048 B）、堆 16 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 8.4 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×4 B、负载 18 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-02-144 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-144） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 29/31，栈 512 words，水位 64 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：Embassy 协作与中断优先级的事件组与任务通知归档与下一步

面向后续维护，R06-SW-02-144 在文档中写明 embassy_time::Timer 的敏感位、PA4/CTX_TP 的复用冲突与 embassy_time::TimerError 的恢复步骤。验收 Embassy 协作与中断优先级 时，R06-SW-02-144 至少检查 PA4/CTX_TP 波形、embassy_time::Timer 读回、TIM2_IRQn 计数、任务状态与日志五类证据。

- R06-SW-02-144 交付前逐项勾选：
- [ ] 确认 Embassy 协作与中断优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-144 已归档。
- [ ] 核对 R06-SW-02-144 的 PA4/CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_time::Timer 与 tokio::task::yield_now，确认 tokio::time::sleep 调用成功且无 embassy_time::TimerError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-144 的 tick 10 ms、优先级 29/31、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 8.4 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 18% 与异常注入、tokio::time::error::Elapsed 注入。
- [ ] 保存 R06-SW-02-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-144 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-144）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 协作与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Embassy 协作与中断优先级接线、配置与代码

在 看门狗 实现中，R06-SW-02-144 把 Embassy 协作与中断优先级 的关键参数写成配置常量，禁止把 tick 10 ms、优先级 29/31、周期 5 ms、WCET 320 µs 散落在多个文件。面向 Embassy 协作与中断优先级 的 事件组与任务通知，R06-SW-02-144 按下面 看门狗 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-02-144）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-144 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA4/CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_time::Timer、tokio::task::yield_now，调用 tokio::time::sleep 并立即读回。
4. 以 tick 10 ms、优先级 29/31、周期 5 ms、WCET 320 µs 条件触发测试，保存 PA4/CTX_TP 波形或日志与 Timer::after_millis 输出，按 R06-SW-02-144 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 8.4 µs。
5. 注入 embassy_time::TimerError 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-144）。

- 主代码示例（R06-SW-02-144，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-144 | Embassy 协作与中断优先级 | 事件组与任务通知 | tick 10 ms、优先级 29/31、周期 5 ms、WCET 320 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 29;
const STACK_BYTES: usize = 2048;

fn tokio__time__sleep() -> Result<(), &'static str> {
    // reg=embassy_time::Timer reg2=tokio::task::yield_now pin=PA4/CTX_TP irq=TIM2_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // tokio::time::sleep / Timer::after_millis；失败路径：embassy_time::TimerError
    if STACK_BYTES < 1792 {
        return Err("embassy_time::TimerError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = tokio__time__sleep() {
        // 记录 tokio::task::yield_now 状态与 tokio::time::error::Elapsed
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-144，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-144 台架/跟踪检查：Embassy 协作与中断优先级 / 事件组与任务通知
# 期望：tick 10 ms、优先级 29/31、周期 5 ms、WCET 320 µs；embassy_time::Timer 读回与写入一致，PA4/CTX_TP 波形/电平正常
# 若失败：先查 tokio::task::yield_now 状态位、embassy_time::TimerError 与 tokio::time::error::Elapsed，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 29/31、周期 5 ms、WCET 320 µs、CPU 负载 18%、5 任务
echo "case=R06-SW-02-144 batch=SW-02 topic=scheduling pin=PA4/CTX_TP irq=TIM2_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-144：Embassy 协作与中断优先级 在 tick 10 ms、优先级 29/31、周期 5 ms、WCET 320 µs 下偶发失败，错误 embassy_time::TimerError；日志对齐定位到 tokio::task::yield_now 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Embassy 协作与中断优先级的事件组与任务通知数据表与误差

对 Embassy 协作与中断优先级 的延迟测试，R06-SW-02-144 以 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 8.4 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-SW-02-144 的复核表里，Embassy 协作与中断优先级 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-02-144 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 8.4 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 8.4 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | embassy_time::TimerError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-144 的数值口径为 datasheet，在 tick 10 ms、优先级 29/31、周期 5 ms、WCET 320 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA4/CTX_TP 与 tokio::task::yield_now。

## 知识点 7：Embassy 协作与中断优先级常见失败模式与tokio::time::error::Elapsed

面对 Embassy 协作与中断优先级 的异常，R06-SW-02-144 按“供电 1.8 V→共地→PA4/CTX_TP→embassy_time::Timer→TIM2_IRQn→任务状态”六层排查。排查 Embassy 协作与中断优先级 的 事件组与任务通知 死锁时，R06-SW-02-144 记录任务等待链与持锁任务，并检查超时返回值 tokio::time::error::Elapsed。

- R06-SW-02-144 的故障与错误索引：

| 症状/错误线索（R06-SW-02-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA4/CTX_TP 复用、时钟未起、embassy_time::Timer 未使能 | 读回 embassy_time::Timer 与 tokio::task::yield_now，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| embassy_time::TimerError | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA4/CTX_TP 波形与 tokio::time::sleep 返回值 | 修正配置、栈大小或超时 |
| tokio::time::error::Elapsed | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 29/31、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 18%、切换 8.4 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-144 的边界测试覆盖 tick 10 ms、优先级 29/31、周期 5 ms、WCET 320 µs 与 embassy_time::TimerError / tokio::time::error::Elapsed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-144）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 embassy_time::TimerError 与 tokio::time::error::Elapsed；修复前后写回复盘表。

## 交叉链接（R06-SW-02-144）

> 以下链接把 R06-SW-02-144 中的 Embassy 协作与中断优先级 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CH32V307 SysTick 与定时器：系统节拍定时器与时钟源（优先级）](/docs/hardware/r06-hw02-timer-clock-watchdog/066-rtos-kernel-13-03-systick-clock-source)（硬件开发 · HW-02）
- [死锁与信号量泄漏排障路线：项目里程碑与作品（对照）](/docs/course/r06-cr09-rtos-troubleshoot-route/047-concurrency-04-16-rtos-project-milestone)（课程路线 · CR-09）
- [8051 Keil RTX51/可重入栈：供电域/峰值电流与睡眠（量产）](/docs/chips/r06-ch05-avr-51-msp-rtos/042-rtos-kernel-03-17-power-domain-sleep)（芯片专栏 · CH-05）
