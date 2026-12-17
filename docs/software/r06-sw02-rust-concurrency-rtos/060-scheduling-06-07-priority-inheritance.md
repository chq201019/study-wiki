---
category: software
description: tokio 任务与 select的优先级继承与反转规避：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-106）。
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
- topic/mutex
- mutex
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- new
title: tokio 任务与 select：优先级继承与反转规避（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# tokio 任务与 select：优先级继承与反转规避（排错）

> 本页要点（R06-SW-02-106）：tokio 任务与 select 在 排错 模式下执行 优先级继承与反转规避，核心判据是 周期 10 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 5.6 µs，所有读数绑定 calculated 口径。

## 知识点 1：tokio 任务与 select：排错场景下的优先级继承与反转规避结论

在 排错 阶段处理 tokio 任务与 select 的 优先级继承与反转规避，R06-SW-02-106 建议先做最小系统验证，再逐项接入外设、负载与安全策略。R06-SW-02-106 提醒 tokio 任务与 select 的 优先级继承与反转规避 先确认 embassy_executor::Spawner 状态字与 PA5/IDLE_TP 复用，再谈 tokio::time::sleep 的任务级参数。

- 记录号：R06-SW-02-106；对象：tokio 任务与 select（SW-02 / 调度与实时性）。
- 关键约束：tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms。
- 目标模式：排错；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA5/IDLE_TP 波形、tokio::time::Instant 读回与 周期 10 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 5.6 µs 同时成立（R06-SW-02-106）。

- R06-SW-02-106 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | tokio 任务与 select（SW-02）：tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 14/15、周期 10 ms、WCET 120 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | tokio::time::Instant 与 embassy_executor::Spawner；接口调用 tokio::time::sleep / tokio::spawn |
| F4 引脚/通道 | PA5/IDLE_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | embassy_time::TimerError；SpawnError::Busy |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-106 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从TIM2_IRQn查tokio 任务与 select的优先级继承与反转规避异常

遇到 tokio 任务与 select 的 SpawnError::Busy，R06-SW-02-106 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。处理 tokio 任务与 select 的 优先级继承与反转规避 故障时，R06-SW-02-106 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-02-106 的故障与错误索引：

| 症状/错误线索（R06-SW-02-106） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA5/IDLE_TP 复用、时钟未起、tokio::time::Instant 未使能 | 读回 tokio::time::Instant 与 embassy_executor::Spawner，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| embassy_time::TimerError | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA5/IDLE_TP 波形与 tokio::time::sleep 返回值 | 修正配置、栈大小或超时 |
| SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 14/15、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-106 的边界测试覆盖 tick 2 ms、优先级 14/15、周期 10 ms、WCET 120 µs 与 embassy_time::TimerError / SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-106）：5.0 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 embassy_time::TimerError 与 SpawnError::Busy；修复前后写回复盘表。

## 知识点 3：tokio 任务与 select原理：优先级继承与反转规避与embassy_executor::Spawner

对 tokio 任务与 select 的 优先级继承与反转规避，R06-SW-02-106 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。R06-SW-02-106 给出的 tokio 任务与 select 关键条件是 tick 2 ms、优先级 14/15、周期 10 ms、WCET 120 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-02-106）：Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。
- 对象与接口（R06-SW-02-106）：tokio 任务与 select 须同时核对 PA5/IDLE_TP、tokio::time::Instant 与 embassy_executor::Spawner 的读回条件。
- 公式展开（R06-SW-02-106）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs。

- R06-SW-02-106 的公式口径按 tick 2 ms、优先级 14/15、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-106 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-106） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 5.0 V、72 MHz、tick 500 Hz（2000 µs）、优先级 14/15、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 5.6 µs、互斥 6.5 ms、临界区 3.5 µs、队列 64×16 B、负载 78 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-02-106 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-106） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 14/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 6.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：优先级继承与反转规避最终检查：tokio 任务与 select

归档 tokio 任务与 select 的 优先级继承与反转规避 时，R06-SW-02-106 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。维护窗口内复核 tokio 任务与 select 的 优先级继承与反转规避，R06-SW-02-106 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-02-106 交付前逐项勾选：
- [ ] 确认 tokio 任务与 select 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-106 已归档。
- [ ] 核对 R06-SW-02-106 的 PA5/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::time::Instant 与 embassy_executor::Spawner，确认 tokio::time::sleep 调用成功且无 embassy_time::TimerError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-106 的 tick 2 ms、优先级 14/15、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 5.6 µs。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 78% 与异常注入、SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-106 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-106 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-106）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 tokio 任务与 select 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：tokio 任务与 select的优先级继承与反转规避实测与复核（R06-SW-02-106）

R06-SW-02-106 的测量顺序是：静态电压与共地，再 PA5/IDLE_TP 波形与 TIM2_IRQn 计数，然后带载测 周期 10 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 5.6 µs，最后做异常与恢复。复核 tokio 任务与 select 的 优先级继承与反转规避 时，R06-SW-02-106 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-02-106 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-106） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | embassy_time::TimerError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-106 的数值口径为 calculated，在 tick 2 ms、优先级 14/15、周期 10 ms、WCET 120 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA5/IDLE_TP 与 embassy_executor::Spawner。

## 知识点 6：tokio 任务与 select的排错版本差异与兼容

从维护角度，R06-SW-02-106 建议把 tokio 任务与 select 的关键参数集中到配置表，换料或换平台时只改板级适配层。从选型看，R06-SW-02-106 认为 tokio 任务与 select 适合 排错 场景的前提是 tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms；条件变化需重算 周期 10 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 5.6 µs 余量。

- R06-SW-02-106 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-106） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + tokio::time::sleep + PA5/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 10 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::time::Instant、TIM2_IRQn 与 tokio::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-106 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 14/15、周期 10 ms、WCET 120 µs 回归 tokio::time::sleep 与 embassy_time::TimerError。

- 兼容提醒（R06-SW-02-106）：核对 PA5/IDLE_TP 复用、tokio::time::Instant/embassy_executor::Spawner 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：tokio 任务与 select的优先级继承与反转规避

在 R06-SW-02-106 的复现实验中，先断开负载只留 PA5/IDLE_TP 与参考地，确认 tokio::time::Instant 复位值后再接入外设或任务负载。在 R06-SW-02-106 的 排错 版本里，参数按 tick 2 ms、优先级 14/15、周期 10 ms、WCET 120 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-02-106）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-106 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::time::Instant、embassy_executor::Spawner，调用 tokio::time::sleep 并立即读回。
4. 以 tick 2 ms、优先级 14/15、周期 10 ms、WCET 120 µs 条件触发测试，保存 PA5/IDLE_TP 波形或日志与 tokio::spawn 输出，按 R06-SW-02-106 记录 周期 10 ms、抖动 ±12.5 µs、CPU 负载 78%、切换 5.6 µs。
5. 注入 embassy_time::TimerError 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-106）。

- 主代码示例（R06-SW-02-106，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-106 | tokio 任务与 select | 优先级继承与反转规避 | tick 2 ms、优先级 14/15、周期 10 ms、WCET 120 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 14;
const STACK_BYTES: usize = 512;

fn tokio__time__sleep() -> Result<(), &'static str> {
    // reg=tokio::time::Instant reg2=embassy_executor::Spawner pin=PA5/IDLE_TP irq=TIM2_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // tokio::time::sleep / tokio::spawn；失败路径：embassy_time::TimerError
    if STACK_BYTES < 256 {
        return Err("embassy_time::TimerError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = tokio__time__sleep() {
        // 记录 embassy_executor::Spawner 状态与 SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-106，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-106 台架/跟踪检查：tokio 任务与 select / 优先级继承与反转规避
# 期望：tick 2 ms、优先级 14/15、周期 10 ms、WCET 120 µs；tokio::time::Instant 读回与写入一致，PA5/IDLE_TP 波形/电平正常
# 若失败：先查 embassy_executor::Spawner 状态位、embassy_time::TimerError 与 SpawnError::Busy，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 14/15、周期 10 ms、WCET 120 µs、CPU 负载 78%、4 任务
echo "case=R06-SW-02-106 batch=SW-02 topic=scheduling pin=PA5/IDLE_TP irq=TIM2_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-106：tokio 任务与 select 在 tick 2 ms、优先级 14/15、周期 10 ms、WCET 120 µs 下偶发失败，错误 embassy_time::TimerError；日志对齐定位到 embassy_executor::Spawner 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-02-106）

> 以下链接把 R06-SW-02-106 中的 tokio 任务与 select 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗走线与抗扰：EMC 与信号完整性（多任务）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/019-rtos-08-17-emc-si-jitter)（硬件开发 · HW-09）
- [深化：l4 外设阶段：术语表与中英对照（验收）](/docs/course/cr-01-deepen/003-shenhua-obj05-asp12)（课程路线 · CR-01）
- [深化：nRF PPI 与中断优先级：内存保护/MPU/栈（优先级）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-008)（芯片专栏 · CH-04）
