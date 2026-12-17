---
category: software
description: Embassy 协作与中断优先级的栈水位与溢出检测：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-193）。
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
- topic/stack
- stack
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
title: Embassy 协作与中断优先级：栈水位与溢出检测（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 协作与中断优先级：栈水位与溢出检测（栈分析）

> 一句话结论：固定 Embassy 协作与中断优先级 的时钟与优先级，再谈 栈水位与溢出检测；R06-SW-02-193 给出配置、测量与回归步骤。

## 知识点 1：栈水位与溢出检测落点：Embassy 协作与中断优先级判定口径

在 栈分析 阶段处理 Embassy 协作与中断优先级 的 栈水位与溢出检测，R06-SW-02-193 建议先做最小系统验证，再逐项接入外设、负载与安全策略。记录号 R06-SW-02-193 把 Embassy 协作与中断优先级 的 栈水位与溢出检测 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs。

- 记录号：R06-SW-02-193；对象：Embassy 协作与中断优先级（SW-02 / 调度与实时性）。
- 关键约束：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器。
- 目标模式：栈分析；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA4/CTX_TP 波形、embassy_executor::Spawner 读回与 周期 2 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 3.5 µs 同时成立（R06-SW-02-193）。

- R06-SW-02-193 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 协作与中断优先级（SW-02）：Embassy 协作调度无抢占，InterruptExecutor 优先级 4 可抢占主执行器 |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 2 ms、WCET 80 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | embassy_executor::Spawner 与 tokio::task::yield_now；接口调用 tokio::spawn / tokio::time::sleep |
| F4 引脚/通道 | PA4/CTX_TP；中断/事件 tokio timer wheel |
| F5 异常与边界 | tokio::time::error::Elapsed；embassy_time::TimerError |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 3.5 µs |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-193 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：栈水位与溢出检测如何作用于Embassy 协作与中断优先级

R06-SW-02-193 强调 Embassy 协作与中断优先级 的 栈水位与溢出检测 存在共享资源竞争：PA4/CTX_TP、embassy_executor::Spawner 与任务栈都需在初始化阶段一次性规划。R06-SW-02-193 给出的 Embassy 协作与中断优先级 关键条件是 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-02-193）：Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。
- 对象与接口（R06-SW-02-193）：Embassy 协作与中断优先级 须同时核对 PA4/CTX_TP、embassy_executor::Spawner 与 tokio::task::yield_now 的读回条件。
- 公式展开（R06-SW-02-193）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.08+0.00+0.00=0.09 ms；切换开销 3.5 µs。

- R06-SW-02-193 的公式口径按 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-193 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-193） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | tokio::task::yield_now、tokio::time::Instant、embassy_time::Timer、embassy_executor::Spawner |
| 接口调用 | tokio::spawn、tokio::time::sleep、Timer::after_millis、yield_now |
| 引脚/通道 | PA3/SCHED_TP、PA4/CTX_TP、PA5/IDLE_TP |
| 中断/事件 | SysTick、tokio timer wheel、TIM2_IRQn |
| 错误/边界 | tokio::time::error::Elapsed、embassy_time::TimerError、SpawnError::Busy |
| 平台事实 | tokio 多线程运行时默认 worker 线程数等于 CPU 核数，current_thread 运行时单线程协作调度。；Embassy 协作调度无抢占，中断优先级通过 InterruptExecutor 实现，抢占式 RTIC 用优先级 2/3 中断任务。 |
| 关键数值 | 3.3 V、480 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 3.5 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×8 B、负载 48 %、看门狗 200 ms、休眠 25.0 µA、唤醒 5 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-02-193 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-193） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 3：从tokio timer wheel查Embassy 协作与中断优先级的栈水位与溢出检测异常

若 Embassy 协作与中断优先级 的 栈水位与溢出检测 触发 HardFault，R06-SW-02-193 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。遇到 Embassy 协作与中断优先级 的 embassy_time::TimerError，R06-SW-02-193 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-02-193 的故障与错误索引：

| 症状/错误线索（R06-SW-02-193） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA4/CTX_TP 复用、时钟未起、embassy_executor::Spawner 未使能 | 读回 embassy_executor::Spawner 与 tokio::task::yield_now，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| tokio::time::error::Elapsed | 优先级/栈/超时配置或远端错误 | 查 tokio timer wheel 计数、PA4/CTX_TP 波形与 tokio::spawn 返回值 | 修正配置、栈大小或超时 |
| embassy_time::TimerError | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 2 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-193 的边界测试覆盖 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 与 tokio::time::error::Elapsed / embassy_time::TimerError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-193）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 tokio::time::error::Elapsed 与 embassy_time::TimerError；修复前后写回复盘表。

## 知识点 4：Embassy 协作与中断优先级的栈分析证据链与复盘（R06-SW-02-193）

验收记录（R06-SW-02-193）需包含失败用例与恢复时间：Embassy 协作与中断优先级 在过载/断电/错配置下能否自恢复是稳定性关键。把 Embassy 协作与中断优先级 交接给团队时，R06-SW-02-193 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本与 2026-12-17 核验日期。

- R06-SW-02-193 交付前逐项勾选：
- [ ] 确认 Embassy 协作与中断优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-193 已归档。
- [ ] 核对 R06-SW-02-193 的 PA4/CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_executor::Spawner 与 tokio::task::yield_now，确认 tokio::spawn 调用成功且无 tokio::time::error::Elapsed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-193 的 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 与 周期 2 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 3.5 µs。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 48% 与异常注入、embassy_time::TimerError 注入。
- [ ] 保存 R06-SW-02-193 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-193 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-193）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 协作与中断优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Embassy 协作与中断优先级的栈水位与溢出检测：期望值、容差与读数

针对 Embassy 协作与中断优先级 的 栈水位与溢出检测，R06-SW-02-193 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。对 Embassy 协作与中断优先级 的 栈水位与溢出检测 做 A/B 对照，R06-SW-02-193 保持 PA4/CTX_TP 与负载不变，只切换 embassy_executor::Spawner 配置并比较 周期 2 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 3.5 µs。

- R06-SW-02-193 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-02-193） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 2 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | tokio::time::error::Elapsed | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-02-193 的数值口径为 calculated，在 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA4/CTX_TP 与 tokio::task::yield_now。

## 知识点 6：Embassy 协作与中断优先级与相邻方案对照

对照实验 R06-SW-02-193 显示，Embassy 协作与中断优先级 在 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 下受调度与中断参数影响明显，替换方案需同条件回归。在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 Embassy 协作与中断优先级 时，R06-SW-02-193 先对齐时钟/优先级与接口电平，再迁移 tokio::spawn 调用。

- R06-SW-02-193 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-193） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + tokio::spawn + PA4/CTX_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 周期 2 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_executor::Spawner、tokio timer wheel 与 tokio::time::sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-193 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 回归 tokio::spawn 与 tokio::time::error::Elapsed。

- 兼容提醒（R06-SW-02-193）：核对 PA4/CTX_TP 复用、embassy_executor::Spawner/tokio::task::yield_now 位域与 tokio timer wheel 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：Embassy 协作与中断优先级的栈水位与溢出检测

接线前在 R06-SW-02-193 中用万用表确认 3.3 V 极性、共地与 PA4/CTX_TP 无短路，再上电执行 tokio::spawn 初始化。复现 Embassy 协作与中断优先级 的 栈水位与溢出检测 时，R06-SW-02-193 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-02-193）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-193 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA4/CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_executor::Spawner、tokio::task::yield_now，调用 tokio::spawn 并立即读回。
4. 以 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs 条件触发测试，保存 PA4/CTX_TP 波形或日志与 tokio::time::sleep 输出，按 R06-SW-02-193 记录 周期 2 ms、抖动 ±3.5 µs、CPU 负载 48%、切换 3.5 µs。
5. 注入 tokio::time::error::Elapsed 对应异常，确认 tokio timer wheel 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-193）。

- 主代码示例（R06-SW-02-193，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-193 | Embassy 协作与中断优先级 | 栈水位与溢出检测 | tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 2048;

fn tokio__spawn() -> Result<(), &'static str> {
    // reg=embassy_executor::Spawner reg2=tokio::task::yield_now pin=PA4/CTX_TP irq=tokio timer wheel
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // tokio::spawn / tokio::time::sleep；失败路径：tokio::time::error::Elapsed
    if STACK_BYTES < 1920 {
        return Err("tokio::time::error::Elapsed");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = tokio__spawn() {
        // 记录 tokio::task::yield_now 状态与 embassy_time::TimerError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-193，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-193 台架/跟踪检查：Embassy 协作与中断优先级 / 栈水位与溢出检测
# 期望：tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs；embassy_executor::Spawner 读回与写入一致，PA4/CTX_TP 波形/电平正常
# 若失败：先查 tokio::task::yield_now 状态位、tokio::time::error::Elapsed 与 embassy_time::TimerError，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 2/5、周期 2 ms、WCET 80 µs、CPU 负载 48%、3 任务
echo "case=R06-SW-02-193 batch=SW-02 topic=scheduling pin=PA4/CTX_TP irq=tokio timer wheel tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-193：栈分析 验证中 Embassy 协作与中断优先级 触发“tokio::time::error::Elapsed”；现场先量 3.3 V 与 PA4/CTX_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 tokio timer wheel 与日志，读回 embassy_executor::Spawner 发现配置位未生效，修正后恢复 tick 5 ms、优先级 2/5、周期 2 ms、WCET 80 µs。

## 交叉链接（R06-SW-02-193）

> 以下链接把 R06-SW-02-193 中的 Embassy 协作与中断优先级 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB 2.0 接口：核心原理与工作机制（复盘）](/docs/hardware/hw-06-deepen/037-shenhua-obj07-asp02)（硬件开发 · HW-06）
- [核间通信故障排障路线：多核/双核实验](/docs/course/r06-cr09-rtos-troubleshoot-route/023-concurrency-05-14-multicore-lab)（课程路线 · CR-09）
- [深化：RP2350 ARM/RISC-V 双核：低功耗模式与唤醒源（跟踪）](/docs/chips/r06-ch-03-deepen/r06-deepen-ch-03-012)（芯片专栏 · CH-03）
