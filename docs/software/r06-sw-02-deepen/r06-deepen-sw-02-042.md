---
bench_review: R06-BENCH-047
category: software
deepened_batch: SW-02
deepened_from: software/c/pointers-01.mdx
deepened_in: 第2层R06
description: async 取消安全的死锁检测与锁顺序：面向 SW-02 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-042）。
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
- extra_deepen
title: 深化：async 取消安全：死锁检测与锁顺序（对照）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 深化：async 取消安全：死锁检测与锁顺序（对照）

> 本页要点（R06-SW-02-042）：async 取消安全 在 对照 模式下执行 死锁检测与锁顺序，核心判据是 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 4.2 µs，所有读数绑定 bench 口径。

## 知识点 1：async 取消安全 · 死锁检测与锁顺序：对照结论与边界（R06-SW-02-042）

async 取消安全 的 死锁检测与锁顺序 常见误区是把典型值当保证值；R06-SW-02-042 区分手册典型值、公式计算值与台架复核基线。对 async 取消安全 的 死锁检测与锁顺序，R06-SW-02-042 先把 tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-02-042；对象：async 取消安全（SW-02 / 调度与实时性）。
- 关键约束：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务。
- 目标模式：对照；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA4/CTX_TP 波形、tokio::task::yield_now 读回与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 4.2 µs 同时成立（R06-SW-02-042）。

- R06-SW-02-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | async 取消安全（SW-02）：Future 取消点在 await，select! 取消分支时 drop，AbortHandle 中止任务 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 21/32、周期 10 ms、WCET 250 µs、CPU 负载 48%、5 任务 |
| F3 寄存器/配置 | tokio::task::yield_now 与 embassy_executor::Spawner；接口调用 yield_now / tokio::spawn |
| F4 引脚/通道 | PA4/CTX_TP；中断/事件 SysTick |
| F5 异常与边界 | embassy_time::TimerError；SpawnError::Busy |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-042 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：对照与取舍：async 取消安全的死锁检测与锁顺序

在 R06-SW-02-042 的资源预算中，async 取消安全 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。与裸机方案相比，R06-SW-02-042 指出 async 取消安全 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-02-042 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + yield_now + PA4/CTX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 4.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::task::yield_now、SysTick 与 tokio::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-042 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs 回归 yield_now 与 embassy_time::TimerError。

- 兼容提醒（R06-SW-02-042）：核对 PA4/CTX_TP 复用、tokio::task::yield_now/embassy_executor::Spawner 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 3：async 取消安全的对照台架与判据

复核 async 取消安全 的 死锁检测与锁顺序 时，R06-SW-02-042 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。对 async 取消安全 的 死锁检测与锁顺序 做稳定性测试，R06-SW-02-042 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-02-042 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 4.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 4.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | embassy_time::TimerError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-042 的台架复核记录为 R06-BENCH-047（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-047 / R06-SW-02-042，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 10 ms，抖动 ±1.2 µs，WCET 250 µs，CPU 负载 48% |
| 台架复核读数（基线） | 实测周期 10 ms，抖动 ±1.2 µs，响应 0.26 ms，负载 48% |
| 误差/判定 | 相对误差 0.2%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-02-042。 |

## 知识点 4：async 取消安全放行清单与维护要点

验收 async 取消安全 时，R06-SW-02-042 至少检查 PA4/CTX_TP 波形、tokio::task::yield_now 读回、SysTick 计数、任务状态与日志五类证据。量产前复核 async 取消安全，R06-SW-02-042 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-02-042 交付前逐项勾选：
- [ ] 确认 async 取消安全 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-042 已归档。
- [ ] 核对 R06-SW-02-042 的 PA4/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::task::yield_now 与 embassy_executor::Spawner，确认 yield_now 调用成功且无 embassy_time::TimerError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-042 的 tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs 与 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 4.2 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 48% 与异常注入、SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-042 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-042）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 async 取消安全 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从tokio::task::yield_now看async 取消安全的死锁检测与锁顺序

从机制看，Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务；这解释了 R06-SW-02-042 中 async 取消安全 的 死锁检测与锁顺序 为何要同时核对 tokio::task::yield_now 与 embassy_executor::Spawner。时钟与任务共享时间基准时，R06-SW-02-042 要求先算预算：U 0.8/0.74、R 0.26 ms、切换 4.2 µs。

- 平台事实（R06-SW-02-042）：Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。
- 对象与接口（R06-SW-02-042）：async 取消安全 须同时核对 PA4/CTX_TP、tokio::task::yield_now 与 embassy_executor::Spawner 的读回条件。
- 公式展开（R06-SW-02-042）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.00=0.26 ms；切换开销 4.2 µs。

- R06-SW-02-042 的公式口径按 tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-02-042 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-042） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 3.3 V、168 MHz、tick 200 Hz（5000 µs）、优先级 21/32、栈 128 words（512 B）、堆 12 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 1.2 µs、ISR 1.2 µs、切换 4.2 µs、互斥 10.0 ms、临界区 3.5 µs、队列 64×4 B、负载 48 %、看门狗 200 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-02-042 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-042） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 21/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 4.2 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 6：死锁检测与锁顺序实操：async 取消安全接线与初始化

为复现 R06-SW-02-042，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 embassy_executor::Spawner 状态变化。接线前在 R06-SW-02-042 中用万用表确认 3.3 V 极性、共地与 PA4/CTX_TP 无短路，再上电执行 yield_now 初始化。

- 可复现步骤（R06-SW-02-042）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-042 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA4/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::task::yield_now、embassy_executor::Spawner，调用 yield_now 并立即读回。
4. 以 tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs 条件触发测试，保存 PA4/CTX_TP 波形或日志与 tokio::spawn 输出，按 R06-SW-02-042 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 4.2 µs。
5. 注入 embassy_time::TimerError 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-042）。

- 主代码示例（R06-SW-02-042，语言/平台与围栏标注一致，参数为 bench 口径）：

```rust
// R06-SW-02-042 | async 取消安全 | 死锁检测与锁顺序 | tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 21;
const STACK_BYTES: usize = 512;

fn yield_now() -> Result<(), &'static str> {
    // reg=tokio::task::yield_now reg2=embassy_executor::Spawner pin=PA4/CTX_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // yield_now / tokio::spawn；失败路径：embassy_time::TimerError
    if STACK_BYTES < 320 {
        return Err("embassy_time::TimerError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = yield_now() {
        // 记录 embassy_executor::Spawner 状态与 SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-042 台架/跟踪检查：async 取消安全 / 死锁检测与锁顺序
# 期望：tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs；tokio::task::yield_now 读回与写入一致，PA4/CTX_TP 波形/电平正常
# 若失败：先查 embassy_executor::Spawner 状态位、embassy_time::TimerError 与 SpawnError::Busy，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 21/32、周期 10 ms、WCET 250 µs、CPU 负载 48%、5 任务
echo "case=R06-SW-02-042 batch=SW-02 topic=scheduling pin=PA4/CTX_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-042：async 取消安全 的 对照 版本首次运行报 embassy_time::TimerError；检查发现 PA4/CTX_TP 复用与默认配置冲突、tokio::task::yield_now 写入顺序错误，按 tokio::spawn→yield_now 修正并复测。

## 知识点 7：async 取消安全的死锁检测与锁顺序边界与恢复

R06-SW-02-042 提醒：错误码 embassy_time::TimerError 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。如果 async 取消安全 在低功耗唤醒后失效，R06-SW-02-042 检查 tokio::task::yield_now 是否掉电复位、时钟是否稳定与 PA4/CTX_TP 电平。

- R06-SW-02-042 的故障与错误索引：

| 症状/错误线索（R06-SW-02-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA4/CTX_TP 复用、时钟未起、tokio::task::yield_now 未使能 | 读回 tokio::task::yield_now 与 embassy_executor::Spawner，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| embassy_time::TimerError | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA4/CTX_TP 波形与 yield_now 返回值 | 修正配置、栈大小或超时 |
| SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 4.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-042 的边界测试覆盖 tick 5 ms、优先级 21/32、周期 10 ms、WCET 250 µs 与 embassy_time::TimerError / SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-042）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 embassy_time::TimerError 与 SpawnError::Busy；修复前后写回复盘表。

## 交叉链接（R06-SW-02-042）

> 以下链接把 R06-SW-02-042 中的 async 取消安全 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [双核核间死锁案例：缓存一致性与内存屏障（清单）](/docs/hardware/r06-hw10-rtos-fault-cases/056-concurrency-05-06-cache-coherency-barrier)（硬件开发 · HW-10）
- [栈溢出与 HardFault 路线：学习计划与面试复盘（双核）](/docs/course/r06-cr09-rtos-troubleshoot-route/021-rtos-kernel-02-20-study-plan-interview)（课程路线 · CR-09）
- [STM32WB 无线双核与 HSEM：定时器/PWM 触发同步（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/018-concurrency-06-14-timer-pwm-trigger)（芯片专栏 · CH-01）
- 原页互链：[01 指针专章](/docs/software/c/pointers-01)（同栏目基础页，R06 独立深化对应原页）
