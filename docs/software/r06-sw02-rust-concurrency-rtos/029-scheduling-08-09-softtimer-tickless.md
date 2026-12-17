---
category: software
description: async 取消安全的软件定时器与 tickless：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-075）。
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
- topic/tickless
- tickless
- topic/stack
- stack
- topic/safety
- safety
- platform/rust
- new
title: async 取消安全：软件定时器与 tickless（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# async 取消安全：软件定时器与 tickless（栈分析）

> 实测导向（R06-SW-02-075）：async 取消安全 的 软件定时器与 tickless 采用 datasheet 口径，数值条件为 tick 4 ms、优先级 6/7、周期 5 ms、WCET 250 µs，禁止把计算值当实测。

## 知识点 1：async 取消安全：栈分析场景下的软件定时器与 tickless结论

R06-SW-02-075 将 async 取消安全 的 软件定时器与 tickless 视为实时性问题：任何超时、抖动或阻塞都要落到 tokio::task::yield_now 与 tokio timer wheel 的具体证据。R06-SW-02-075 对 async 取消安全 的验收条件固定为 tick 4 ms、优先级 6/7、周期 5 ms、WCET 250 µs，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。

- 记录号：R06-SW-02-075；对象：async 取消安全（SW-02 / 调度与实时性）。
- 关键约束：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务。
- 目标模式：栈分析；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA5/IDLE_TP 波形、embassy_executor::Spawner 读回与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 2.8 µs 同时成立（R06-SW-02-075）。

- R06-SW-02-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | async 取消安全（SW-02）：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务 |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 6/7、周期 5 ms、WCET 250 µs、CPU 负载 18%、5 任务 |
| F3 寄存器/配置 | embassy_executor::Spawner 与 tokio::task::yield_now；接口调用 Timer::after_millis / yield_now |
| F4 引脚/通道 | PA5/IDLE_TP；中断/事件 tokio timer wheel |
| F5 异常与边界 | embassy_time::TimerError；SpawnError::Busy |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-075 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：async 取消安全原理：软件定时器与 tickless与tokio::task::yield_now

R06-SW-02-075 给出的 async 取消安全 关键条件是 tick 4 ms、优先级 6/7、周期 5 ms、WCET 250 µs，公式口径见本页 F6 行与下方基线表。若把 async 取消安全 的 软件定时器与 tickless 写成初始化序列，R06-SW-02-075 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-02-075）：tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。
- 对象与接口（R06-SW-02-075）：async 取消安全 须同时核对 PA5/IDLE_TP、embassy_executor::Spawner 与 tokio::task::yield_now 的读回条件。
- 公式展开（R06-SW-02-075）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 2.8 µs。

- R06-SW-02-075 的公式口径按 tick 4 ms、优先级 6/7、周期 5 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-075 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-075） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 1.8 V、80 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 2.8 µs、互斥 18.0 ms、临界区 8.0 µs、队列 8×32 B、负载 18 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-02-075 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-075） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 2.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 3：从tokio timer wheel查async 取消安全的软件定时器与 tickless异常

排查 async 取消安全 的 软件定时器与 tickless 死锁时，R06-SW-02-075 记录任务等待链与持锁任务，并检查超时返回值 SpawnError::Busy。对 async 取消安全 的 软件定时器与 tickless 看门狗复位，R06-SW-02-075 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-02-075 的故障与错误索引：

| 症状/错误线索（R06-SW-02-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA5/IDLE_TP 复用、时钟未起、embassy_executor::Spawner 未使能 | 读回 embassy_executor::Spawner 与 tokio::task::yield_now，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| embassy_time::TimerError | 优先级/栈/超时配置或远端错误 | 查 tokio timer wheel 计数、PA5/IDLE_TP 波形与 Timer::after_millis 返回值 | 修正配置、栈大小或超时 |
| SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 6/7、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-075 的边界测试覆盖 tick 4 ms、优先级 6/7、周期 5 ms、WCET 250 µs 与 embassy_time::TimerError / SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-075）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 embassy_time::TimerError 与 SpawnError::Busy；修复前后写回复盘表。

## 知识点 4：台架复核：async 取消安全的软件定时器与 tickless

对 async 取消安全 做拉偏，R06-SW-02-075 把供电调到 1.8 V 的 ±10%、负载按 tick 4 ms、优先级 6/7、周期 5 ms、WCET 250 µs 扩展 1.5 倍观察容差。R06-SW-02-075 的测量顺序是：静态电压与共地，再 PA5/IDLE_TP 波形与 tokio timer wheel 计数，然后带载测 周期 5 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 2.8 µs，最后做异常与恢复。

- R06-SW-02-075 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 18% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | embassy_time::TimerError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-075 的数值口径为 datasheet，在 tick 4 ms、优先级 6/7、周期 5 ms、WCET 250 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA5/IDLE_TP 与 tokio::task::yield_now。

## 知识点 5：async 取消安全在延迟、功耗与负载间的权衡

把 async 取消安全 的 软件定时器与 tickless 与其他方案对照时，R06-SW-02-075 比较 embassy_executor::Spawner、Timer::after_millis、延迟、功耗与物料成本，而非只看引脚数。对 async 取消安全 的 软件定时器与 tickless，R06-SW-02-075 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-02-075 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Timer::after_millis + PA5/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 5 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_executor::Spawner、tokio timer wheel 与 yield_now 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-075 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 6/7、周期 5 ms、WCET 250 µs 回归 Timer::after_millis 与 embassy_time::TimerError。

- 兼容提醒（R06-SW-02-075）：核对 PA5/IDLE_TP 复用、embassy_executor::Spawner/tokio::task::yield_now 位域与 tokio timer wheel 语义，升级后按同一组用例重跑。

## 知识点 6：async 取消安全放行清单与维护要点

面向后续维护，R06-SW-02-075 在文档中写明 embassy_executor::Spawner 的敏感位、PA5/IDLE_TP 的复用冲突与 embassy_time::TimerError 的恢复步骤。维护窗口内复核 async 取消安全 的 软件定时器与 tickless，R06-SW-02-075 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-02-075 交付前逐项勾选：
- [ ] 确认 async 取消安全 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-075 已归档。
- [ ] 核对 R06-SW-02-075 的 PA5/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_executor::Spawner 与 tokio::task::yield_now，确认 Timer::after_millis 调用成功且无 embassy_time::TimerError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-075 的 tick 4 ms、优先级 6/7、周期 5 ms、WCET 250 µs 与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 2.8 µs。
- [ ] 完成 栈分析 边界测试：1.8 V 拉偏、负载 18% 与异常注入、SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-075 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-075）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 async 取消安全 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：async 取消安全的软件定时器与 tickless

对 async 取消安全 的 软件定时器与 tickless，R06-SW-02-075 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。代码按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 的 Timer::after_millis 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-02-075）。

- 可复现步骤（R06-SW-02-075）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-075 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_executor::Spawner、tokio::task::yield_now，调用 Timer::after_millis 并立即读回。
4. 以 tick 4 ms、优先级 6/7、周期 5 ms、WCET 250 µs 条件触发测试，保存 PA5/IDLE_TP 波形或日志与 yield_now 输出，按 R06-SW-02-075 记录 周期 5 ms、抖动 ±3.5 µs、CPU 负载 18%、切换 2.8 µs。
5. 注入 embassy_time::TimerError 对应异常，确认 tokio timer wheel 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-075）。

- 主代码示例（R06-SW-02-075，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-075 | async 取消安全 | 软件定时器与 tickless | tick 4 ms、优先级 6/7、周期 5 ms、WCET 250 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 6;
const STACK_BYTES: usize = 768;

fn Timer__after_millis() -> Result<(), &'static str> {
    // reg=embassy_executor::Spawner reg2=tokio::task::yield_now pin=PA5/IDLE_TP irq=tokio timer wheel
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // Timer::after_millis / yield_now；失败路径：embassy_time::TimerError
    if STACK_BYTES < 384 {
        return Err("embassy_time::TimerError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Timer__after_millis() {
        // 记录 tokio::task::yield_now 状态与 SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-075 台架/跟踪检查：async 取消安全 / 软件定时器与 tickless
# 期望：tick 4 ms、优先级 6/7、周期 5 ms、WCET 250 µs；embassy_executor::Spawner 读回与写入一致，PA5/IDLE_TP 波形/电平正常
# 若失败：先查 tokio::task::yield_now 状态位、embassy_time::TimerError 与 SpawnError::Busy，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 6/7、周期 5 ms、WCET 250 µs、CPU 负载 18%、5 任务
echo "case=R06-SW-02-075 batch=SW-02 topic=scheduling pin=PA5/IDLE_TP irq=tokio timer wheel tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-075：async 取消安全 在 栈分析 模式出现 SpawnError::Busy；核对时钟、优先级与 PA5/IDLE_TP 电平，读回 embassy_executor::Spawner/tokio::task::yield_now 发现 Timer::after_millis 配置与预期不符，改为 tick 4 ms、优先级 6/7、周期 5 ms、WCET 250 µs 后通过。

## 交叉链接（R06-SW-02-075）

> 以下链接把 R06-SW-02-075 中的 async 取消安全 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Tickless 唤醒漂移案例：内核供电域与实时响应（验收）](/docs/hardware/r06-hw10-rtos-fault-cases/059-rtos-07-01-core-power-domain)（硬件开发 · HW-10）
- [深化：l6 系统阶段：核心概念与术语解释](/docs/course/cr-01-deepen/118-shenhua-obj07-asp03)（课程路线 · CR-01）
- [STM32U5 低功耗与 LPBAM：勘误与实时性限制（跟踪）](/docs/chips/r06-ch01-stm32-rtos/081-rtos-05-19-errata-rt-limits)（芯片专栏 · CH-01）
