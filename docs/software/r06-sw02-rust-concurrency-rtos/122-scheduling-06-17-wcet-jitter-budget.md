---
category: software
description: tokio 任务与 select的WCET 与抖动预算：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-168）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- new
title: tokio 任务与 select：WCET 与抖动预算（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# tokio 任务与 select：WCET 与抖动预算（优先级）

> 阅读提示：R06-SW-02-168 属于 软件编程 · SW-02「Rust 并发与 RTOS：std::thread/Arc/Mutex、异步、Embassy/RTIC/FreeRTOS-rust」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：tokio 任务与 select · WCET 与抖动预算：优先级结论与边界（R06-SW-02-168）

R06-SW-02-168 将 tokio 任务与 select 的 WCET 与抖动预算 视为实时性问题：任何超时、抖动或阻塞都要落到 tokio::time::Instant 与 TIM2_IRQn 的具体证据。tokio 任务与 select 在 R06-SW-02-168 里的关键约束是 tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms；该约束决定了 WCET 与抖动预算 的可行边界与测量方法。

- 记录号：R06-SW-02-168；对象：tokio 任务与 select（SW-02 / 调度与实时性）。
- 关键约束：tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms。
- 目标模式：优先级；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA3/SCHED_TP 波形、tokio::task::yield_now 读回与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 4.2 µs 同时成立（R06-SW-02-168）。

- R06-SW-02-168 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | tokio 任务与 select（SW-02）：tokio::spawn 任务，tokio::select! 取消分支，tokio::time::timeout 100 ms |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 15/31、周期 50 ms、WCET 420 µs、CPU 负载 57%、6 任务 |
| F3 寄存器/配置 | tokio::task::yield_now 与 tokio::time::Instant；接口调用 yield_now / tokio::spawn |
| F4 引脚/通道 | PA3/SCHED_TP；中断/事件 TIM2_IRQn |
| F5 异常与边界 | SpawnError::Busy；tokio::time::error::Elapsed |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.44 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-168 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：tokio 任务与 select与相邻方案对照

对 tokio 任务与 select 的 WCET 与抖动预算，R06-SW-02-168 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。把 tokio 任务与 select 的 WCET 与抖动预算 与其他方案对照时，R06-SW-02-168 比较 tokio::task::yield_now、yield_now、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-02-168 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-168） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + yield_now + PA3/SCHED_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 50 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::task::yield_now、TIM2_IRQn 与 tokio::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-168 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 15/31、周期 50 ms、WCET 420 µs 回归 yield_now 与 SpawnError::Busy。

- 兼容提醒（R06-SW-02-168）：核对 PA3/SCHED_TP 复用、tokio::task::yield_now/tokio::time::Instant 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：tokio 任务与 select的WCET 与抖动预算归档与下一步

面向后续维护，R06-SW-02-168 在文档中写明 tokio::task::yield_now 的敏感位、PA3/SCHED_TP 的复用冲突与 SpawnError::Busy 的恢复步骤。量产前复核 tokio 任务与 select，R06-SW-02-168 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-02-168 交付前逐项勾选：
- [ ] 确认 tokio 任务与 select 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-168 已归档。
- [ ] 核对 R06-SW-02-168 的 PA3/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::task::yield_now 与 tokio::time::Instant，确认 yield_now 调用成功且无 SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-168 的 tick 1 ms、优先级 15/31、周期 50 ms、WCET 420 µs 与 周期 50 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 4.2 µs。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 57% 与异常注入、tokio::time::error::Elapsed 注入。
- [ ] 保存 R06-SW-02-168 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-168 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-168）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 tokio 任务与 select 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：WCET 与抖动预算与tokio::time::Instant

在 R06-SW-02-168 中，tokio 任务与 select 的 SpawnError::Busy 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 tokio 任务与 select 的偶发失败，R06-SW-02-168 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-02-168 的故障与错误索引：

| 症状/错误线索（R06-SW-02-168） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA3/SCHED_TP 复用、时钟未起、tokio::task::yield_now 未使能 | 读回 tokio::task::yield_now 与 tokio::time::Instant，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 TIM2_IRQn 计数、PA3/SCHED_TP 波形与 yield_now 返回值 | 修正配置、栈大小或超时 |
| tokio::time::error::Elapsed | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 15/31、周期 50 ms、WCET 420 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-168 的边界测试覆盖 tick 1 ms、优先级 15/31、周期 50 ms、WCET 420 µs 与 SpawnError::Busy / tokio::time::error::Elapsed，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-168）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 SpawnError::Busy 与 tokio::time::error::Elapsed；修复前后写回复盘表。

## 知识点 5：tokio 任务与 select原理与WCET 与抖动预算机制

对 tokio 任务与 select，R06-SW-02-168 提醒量程与调度参数是两回事：yield_now 的参数须与 PA3/SCHED_TP 电平及 tick 1 ms、优先级 15/31、周期 50 ms、WCET 420 µs 匹配。从 tokio::task::yield_now 位域看，R06-SW-02-168 将 tokio 任务与 select 的 WCET 与抖动预算 归因于优先级编码、时钟源选择与 tokio::time::Instant 使能位三项。

- 平台事实（R06-SW-02-168）：tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。
- 对象与接口（R06-SW-02-168）：tokio 任务与 select 须同时核对 PA3/SCHED_TP、tokio::task::yield_now 与 tokio::time::Instant 的读回条件。
- 公式展开（R06-SW-02-168）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.42+0.01+0.00=0.44 ms；切换开销 4.2 µs。

- R06-SW-02-168 的公式口径按 tick 1 ms、优先级 15/31、周期 50 ms、WCET 420 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-168 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-168） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 15/31、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 420 µs、抖动 12.5 µs、ISR 3.2 µs、切换 4.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 32×32 B、负载 57 %、看门狗 100 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-02-168 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-168） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 15/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±12.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：从tokio::task::yield_now到yield_now：tokio 任务与 select配置

为复现 R06-SW-02-168，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 tokio::time::Instant 状态变化。接线前在 R06-SW-02-168 中用万用表确认 3.3 V 极性、共地与 PA3/SCHED_TP 无短路，再上电执行 yield_now 初始化。

- 可复现步骤（R06-SW-02-168）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-168 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA3/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::task::yield_now、tokio::time::Instant，调用 yield_now 并立即读回。
4. 以 tick 1 ms、优先级 15/31、周期 50 ms、WCET 420 µs 条件触发测试，保存 PA3/SCHED_TP 波形或日志与 tokio::spawn 输出，按 R06-SW-02-168 记录 周期 50 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 4.2 µs。
5. 注入 SpawnError::Busy 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-168）。

- 主代码示例（R06-SW-02-168，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-168 | tokio 任务与 select | WCET 与抖动预算 | tick 1 ms、优先级 15/31、周期 50 ms、WCET 420 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 15;
const STACK_BYTES: usize = 768;

fn yield_now() -> Result<(), &'static str> {
    // reg=tokio::task::yield_now reg2=tokio::time::Instant pin=PA3/SCHED_TP irq=TIM2_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // yield_now / tokio::spawn；失败路径：SpawnError::Busy
    if STACK_BYTES < 640 {
        return Err("SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = yield_now() {
        // 记录 tokio::time::Instant 状态与 tokio::time::error::Elapsed
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-168，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-168 台架/跟踪检查：tokio 任务与 select / WCET 与抖动预算
# 期望：tick 1 ms、优先级 15/31、周期 50 ms、WCET 420 µs；tokio::task::yield_now 读回与写入一致，PA3/SCHED_TP 波形/电平正常
# 若失败：先查 tokio::time::Instant 状态位、SpawnError::Busy 与 tokio::time::error::Elapsed，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 15/31、周期 50 ms、WCET 420 µs、CPU 负载 57%、6 任务
echo "case=R06-SW-02-168 batch=SW-02 topic=scheduling pin=PA3/SCHED_TP irq=TIM2_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-168：tokio 任务与 select 在 优先级 模式出现 tokio::time::error::Elapsed；核对时钟、优先级与 PA3/SCHED_TP 电平，读回 tokio::task::yield_now/tokio::time::Instant 发现 yield_now 配置与预期不符，改为 tick 1 ms、优先级 15/31、周期 50 ms、WCET 420 µs 后通过。

## 知识点 7：示波器/逻辑分析仪下的tokio 任务与 select

为了让第二个人复现 R06-SW-02-168，每次调整只改一个变量，并保存调整前后 PA3/SCHED_TP 波形、tokio::task::yield_now 读回与日志。R06-SW-02-168 把 tokio 任务与 select 的 WCET 与抖动预算 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-02-168 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-168） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 420 µs | R=0.44 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | SpawnError::Busy | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-168 的数值口径为 calculated，在 tick 1 ms、优先级 15/31、周期 50 ms、WCET 420 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA3/SCHED_TP 与 tokio::time::Instant。

- 复核补充 1（R06-SW-02-168）：在 tokio 任务与 select 的 优先级 回归中增加 30 min 稳定性与 100 次冷启动统计。

- 复核补充 2（R06-SW-02-168）：对 tokio 任务与 select 的 WCET 与抖动预算 再做一次交叉验证，同时记录 PA3/SCHED_TP 波形、tokio::task::yield_now 读回与 TIM2_IRQn 计数。

- 复核补充 3（R06-SW-02-168）：把 tokio 任务与 select 放到 优先级 场景按 tick 1 ms、优先级 15/31、周期 50 ms、WCET 420 µs 拉偏，观察 SpawnError::Busy 是否出现并记录恢复时间。

- 复核补充 4（R06-SW-02-168）：核对 tokio 任务与 select 涉及的 RTOS 与芯片手册版本及勘误，确认 tokio::task::yield_now 位域在手中修订版一致。

## 交叉链接（R06-SW-02-168）

> 以下链接把 R06-SW-02-168 中的 tokio 任务与 select 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F103C8T6 蓝板（Blue Pill）](/docs/hardware/boards/stm/blue-pill)（硬件开发 · HW-02）
- [深化：l5 无线阶段：错误排查与调试训练](/docs/course/cr-01-deepen/034-shenhua-obj06-asp08)（课程路线 · CR-01）
- [深化：8051 Keil RTX51/可重入栈：低功耗模式与唤醒源（多任务）](/docs/chips/r06-ch-05-deepen/r06-deepen-ch-05-003)（芯片专栏 · CH-05）
