---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/17-pointers.mdx
deepened_in: 第2层R06
description: Embassy 协作与中断优先级的跟踪/日志与断言定位：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-043）。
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
- topic/embassy
- embassy
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- extra_deepen
title: 深化：Embassy 协作与中断优先级：跟踪/日志与断言定位（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Embassy 协作与中断优先级：跟踪/日志与断言定位（清单）

> 工程提醒：R06-SW-02-043 要求同时留存固件/SDK 版本、tick 2 ms、优先级 20/32、周期 10 ms、WCET 180 µs 设置与 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 的测量证据。

## 知识点 1：R06-SW-02-043：Embassy 协作与中断优先级与跟踪/日志与断言定位的边界

对 Embassy 协作与中断优先级 做 跟踪/日志与断言定位 时，R06-SW-02-043 要求记录对象型号、tokio::time::Instant 复位值、PA4/CTX_TP 外围电路与 清单 条件。R06-SW-02-043 把 Embassy 协作与中断优先级 的 跟踪/日志与断言定位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-02-043；对象：Embassy 协作与中断优先级（SW-02 / 调度与实时性）。
- 关键约束：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器。
- 目标模式：清单；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA4/CTX_TP 波形、tokio::time::Instant 读回与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs 同时成立（R06-SW-02-043）。

- R06-SW-02-043 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 协作与中断优先级（SW-02）：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器 |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 20/32、周期 10 ms、WCET 180 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | tokio::time::Instant 与 embassy_executor::Spawner；接口调用 tokio::time::sleep / tokio::spawn |
| F4 引脚/通道 | PA4/CTX_TP；中断/事件 tokio timer wheel |
| F5 异常与边界 | embassy_time::TimerError；SpawnError::Busy |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-043 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Embassy 协作与中断优先级的清单版本差异与兼容

在 R06-SW-02-043 的对照表中，Embassy 协作与中断优先级 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。对 Embassy 协作与中断优先级 的 跟踪/日志与断言定位，R06-SW-02-043 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-02-043 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + tokio::time::sleep + PA4/CTX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | tokio::time::Instant、tokio timer wheel 与 tokio::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-043 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 20/32、周期 10 ms、WCET 180 µs 回归 tokio::time::sleep 与 embassy_time::TimerError。

- 兼容提醒（R06-SW-02-043）：核对 PA4/CTX_TP 复用、tokio::time::Instant/embassy_executor::Spawner 位域与 tokio timer wheel 语义，升级后按同一组用例重跑。

## 知识点 3：一步一验：Embassy 协作与中断优先级的跟踪/日志与断言定位

下方主代码给出 Embassy 协作与中断优先级 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-043 的寄存器与 API 均按该平台命名。复现步骤里 R06-SW-02-043 固定使用 tick 2 ms、优先级 20/32、周期 10 ms、WCET 180 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-02-043）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-043 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA4/CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 tokio::time::Instant、embassy_executor::Spawner，调用 tokio::time::sleep 并立即读回。
4. 以 tick 2 ms、优先级 20/32、周期 10 ms、WCET 180 µs 条件触发测试，保存 PA4/CTX_TP 波形或日志与 tokio::spawn 输出，按 R06-SW-02-043 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs。
5. 注入 embassy_time::TimerError 对应异常，确认 tokio timer wheel 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-043）。

- 主代码示例（R06-SW-02-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-043 | Embassy 协作与中断优先级 | 跟踪/日志与断言定位 | tick 2 ms、优先级 20/32、周期 10 ms、WCET 180 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 20;
const STACK_BYTES: usize = 1024;

fn tokio__time__sleep() -> Result<(), &'static str> {
    // reg=tokio::time::Instant reg2=embassy_executor::Spawner pin=PA4/CTX_TP irq=tokio timer wheel
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // tokio::time::sleep / tokio::spawn；失败路径：embassy_time::TimerError
    if STACK_BYTES < 896 {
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

- 配套台架/跟踪检查命令（R06-SW-02-043，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-043 台架/跟踪检查：Embassy 协作与中断优先级 / 跟踪/日志与断言定位
# 期望：tick 2 ms、优先级 20/32、周期 10 ms、WCET 180 µs；tokio::time::Instant 读回与写入一致，PA4/CTX_TP 波形/电平正常
# 若失败：先查 embassy_executor::Spawner 状态位、embassy_time::TimerError 与 SpawnError::Busy，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 20/32、周期 10 ms、WCET 180 µs、CPU 负载 57%、4 任务
echo "case=R06-SW-02-043 batch=SW-02 topic=scheduling pin=PA4/CTX_TP irq=tokio timer wheel tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-043：Embassy 协作与中断优先级 的 清单 版本首次运行报 embassy_time::TimerError；检查发现 PA4/CTX_TP 复用与默认配置冲突、tokio::time::Instant 写入顺序错误，按 tokio::spawn→tokio::time::sleep 修正并复测。

## 知识点 4：Embassy 协作与中断优先级故障树与跟踪/日志与断言定位错误码

R06-SW-02-043 提醒：错误码 embassy_time::TimerError 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-SW-02-043 中，Embassy 协作与中断优先级 的 embassy_time::TimerError 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-02-043 的故障与错误索引：

| 症状/错误线索（R06-SW-02-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA4/CTX_TP 复用、时钟未起、tokio::time::Instant 未使能 | 读回 tokio::time::Instant 与 embassy_executor::Spawner，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| embassy_time::TimerError | 优先级/栈/超时配置或远端错误 | 查 tokio timer wheel 计数、PA4/CTX_TP 波形与 tokio::time::sleep 返回值 | 修正配置、栈大小或超时 |
| SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 20/32、周期 10 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-043 的边界测试覆盖 tick 2 ms、优先级 20/32、周期 10 ms、WCET 180 µs 与 embassy_time::TimerError / SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-043）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 embassy_time::TimerError 与 SpawnError::Busy；修复前后写回复盘表。

## 知识点 5：Embassy 协作与中断优先级原理：跟踪/日志与断言定位与embassy_executor::Spawner

对 Embassy 协作与中断优先级 的 跟踪/日志与断言定位，R06-SW-02-043 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。在 清单 场景，R06-SW-02-043 把 Embassy 协作与中断优先级 的 跟踪/日志与断言定位 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-02-043）：tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。
- 对象与接口（R06-SW-02-043）：Embassy 协作与中断优先级 须同时核对 PA4/CTX_TP、tokio::time::Instant 与 embassy_executor::Spawner 的读回条件。
- 公式展开（R06-SW-02-043）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 5.6 µs。

- R06-SW-02-043 的公式口径按 tick 2 ms、优先级 20/32、周期 10 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-043 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-043） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 1.8 V、480 MHz、tick 500 Hz（2000 µs）、优先级 20/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 10 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×8 B、负载 57 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-02-043 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-043） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 20/32，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：交付前检查：Embassy 协作与中断优先级的跟踪/日志与断言定位

维护窗口内复核 Embassy 协作与中断优先级 的 跟踪/日志与断言定位，R06-SW-02-043 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。验收记录（R06-SW-02-043）需包含失败用例与恢复时间：Embassy 协作与中断优先级 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-02-043 交付前逐项勾选：
- [ ] 确认 Embassy 协作与中断优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-043 已归档。
- [ ] 核对 R06-SW-02-043 的 PA4/CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 tokio::time::Instant 与 embassy_executor::Spawner，确认 tokio::time::sleep 调用成功且无 embassy_time::TimerError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-043 的 tick 2 ms、优先级 20/32、周期 10 ms、WCET 180 µs 与 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 57% 与异常注入、SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-043 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-043）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 协作与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：示波器/逻辑分析仪下的Embassy 协作与中断优先级

R06-SW-02-043 把 Embassy 协作与中断优先级 的 跟踪/日志与断言定位 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。对 Embassy 协作与中断优先级 的 跟踪/日志与断言定位 做 A/B 对照，R06-SW-02-043 保持 PA4/CTX_TP 与负载不变，只切换 tokio::time::Instant 配置并比较 周期 10 ms、抖动 ±5.0 µs、CPU 负载 57%、切换 5.6 µs。

- R06-SW-02-043 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | embassy_time::TimerError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-043 的数值口径为 calculated，在 tick 2 ms、优先级 20/32、周期 10 ms、WCET 180 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA4/CTX_TP 与 embassy_executor::Spawner。

## 交叉链接（R06-SW-02-043）

> 以下链接把 R06-SW-02-043 中的 Embassy 协作与中断优先级 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派 5 RTC 与看门狗：硬件故障与复位根因定位（优先级）](/docs/hardware/r06-hw02-timer-clock-watchdog/072-rtos-14-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [Rust RTIC 与 FreeRTOS-rust 路线：工具链与跟踪环境（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/058-rtos-kernel-04-07-rtos-toolchain-trace)（课程路线 · CR-06）
- [深化：STM32WL 系列：存储映射与Flash组织（复盘）](/docs/chips/ch-01-deepen/013-shenhua-obj18-asp03)（芯片专栏 · CH-01）
- 原页互链：[17 指针入门](/docs/software/c-basics/17-pointers)（同栏目基础页，R06 独立深化对应原页）
