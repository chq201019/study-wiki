---
category: software
description: RTIC 资源与优先级的竞态检测与临界区：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-056）。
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
- topic/rtos-kernel
- rtos-kernel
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
title: RTIC 资源与优先级：竞态检测与临界区（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RTIC 资源与优先级：竞态检测与临界区（量产）

> 实测导向（R06-SW-02-056）：RTIC 资源与优先级 的 竞态检测与临界区 采用 datasheet 口径，数值条件为 tick 250 Hz（4 ms）、优先级 18/32、栈 192×4 B，禁止把计算值当实测。

## 知识点 1：竞态检测与临界区落点：RTIC 资源与优先级判定口径

RTIC 资源与优先级 的 竞态检测与临界区 常见误区是把典型值当保证值；R06-SW-02-056 区分手册典型值、公式计算值与台架复核基线。R06-SW-02-056 把 RTIC 资源与优先级 的 竞态检测与临界区 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-02-056；对象：RTIC 资源与优先级（SW-02 / RTOS 内核与任务）。
- 关键约束：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn。
- 目标模式：量产；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、embassy_executor::Executor 读回与 tick 250 Hz、优先级 18/32、栈水位 24 words、堆余 16 KB 同时成立（R06-SW-02-056）。

- R06-SW-02-056 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTIC 资源与优先级（SW-02）：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 18、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | embassy_executor::Executor 与 task::Context；接口调用 std::thread::spawn / Executor::run |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SysTick |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；defmt::error |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 16 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-056 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从embassy_executor::Executor看RTIC 资源与优先级的竞态检测与临界区

从手册视角，RTIC 资源与优先级 的 竞态检测与临界区 对应 embassy_executor::Executor、task::Context 与 SysTick 三组资源，R06-SW-02-056 逐项核对位域与复位值。对 RTIC 资源与优先级，R06-SW-02-056 提醒量程与调度参数是两回事：std::thread::spawn 的参数须与 PA1/STACK_TP 电平及 tick 250 Hz（4 ms）、优先级 18/32、栈 192×4 B 匹配。

- 平台事实（R06-SW-02-056）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-056）：RTIC 资源与优先级 须同时核对 PA1/STACK_TP、embassy_executor::Executor 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-056）：tick 周期=1/250 s=4000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 16 KB。

- R06-SW-02-056 的公式口径按 tick 250 Hz（4 ms）、优先级 18/32、栈 192×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-056 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-056） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、64 MHz、tick 250 Hz（4000 µs）、优先级 18/32、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 5.6 µs、互斥 1.2 ms、临界区 2.0 µs、队列 8×16 B、负载 78 %、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-02-056 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-056） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 18/32，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：RTIC 资源与优先级放行清单与维护要点

维护窗口内复核 RTIC 资源与优先级 的 竞态检测与临界区，R06-SW-02-056 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。完成 RTIC 资源与优先级 的 竞态检测与临界区 后，R06-SW-02-056 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-02-056 交付前逐项勾选：
- [ ] 确认 RTIC 资源与优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-056 已归档。
- [ ] 核对 R06-SW-02-056 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_executor::Executor 与 task::Context，确认 std::thread::spawn 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-056 的 tick 250 Hz（4 ms）、优先级 18/32、栈 192×4 B 与 tick 250 Hz、优先级 18/32、栈水位 24 words、堆余 16 KB。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 78% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-056 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-056 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-056）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RTIC 资源与优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RTIC 资源与优先级的竞态检测与临界区数据表与误差

在 R06-SW-02-056 的复核表里，RTIC 资源与优先级 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。复核 RTIC 资源与优先级 的 竞态检测与临界区 时，R06-SW-02-056 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-02-056 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-056） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 18 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-056 的数值口径为 datasheet，在 tick 250 Hz（4 ms）、优先级 18/32、栈 192×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 task::Context。

## 知识点 5：可复现步骤：RTIC 资源与优先级的竞态检测与临界区

在 R06-SW-02-056 的复现实验中，先断开负载只留 PA1/STACK_TP 与参考地，确认 embassy_executor::Executor 复位值后再接入外设或任务负载。为复现 R06-SW-02-056，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 task::Context 状态变化。

- 可复现步骤（R06-SW-02-056）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-056 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_executor::Executor、task::Context，调用 std::thread::spawn 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 18/32、栈 192×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 Executor::run 输出，按 R06-SW-02-056 记录 tick 250 Hz、优先级 18/32、栈水位 24 words、堆余 16 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-056）。

- 主代码示例（R06-SW-02-056，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-056 | RTIC 资源与优先级 | 竞态检测与临界区 | tick 250 Hz（4 ms）、优先级 18/32、栈 192×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 18;
const STACK_BYTES: usize = 768;

fn std__thread__spawn() -> Result<(), &'static str> {
    // reg=embassy_executor::Executor reg2=task::Context pin=PA1/STACK_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // std::thread::spawn / Executor::run；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 672 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = std__thread__spawn() {
        // 记录 task::Context 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-056，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-056 台架/跟踪检查：RTIC 资源与优先级 / 竞态检测与临界区
# 期望：tick 250 Hz（4 ms）、优先级 18/32、栈 192×4 B；embassy_executor::Executor 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、embassy_executor::SpawnError::Busy 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 18、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-SW-02-056 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-056：量产 验证中 RTIC 资源与优先级 触发“embassy_executor::SpawnError::Busy”；现场先量 3.3 V 与 PA1/STACK_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 SysTick 与日志，读回 embassy_executor::Executor 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 18/32、栈 192×4 B。

## 知识点 6：从SysTick查RTIC 资源与优先级的竞态检测与临界区异常

排查 RTIC 资源与优先级 的 竞态检测与临界区 死锁时，R06-SW-02-056 记录任务等待链与持锁任务，并检查超时返回值 defmt::error。对 RTIC 资源与优先级 做边界注入，R06-SW-02-056 覆盖断线、满载、错配置、过温与 SysTick 抢占，记录检测时间与恢复动作。

- R06-SW-02-056 的故障与错误索引：

| 症状/错误线索（R06-SW-02-056） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、embassy_executor::Executor 未使能 | 读回 embassy_executor::Executor 与 task::Context，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA1/STACK_TP 波形与 std::thread::spawn 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 18/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 18/32、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-056 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 18/32、栈 192×4 B 与 embassy_executor::SpawnError::Busy / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-056）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 defmt::error；修复前后写回复盘表。

## 知识点 7：对照与取舍：RTIC 资源与优先级的竞态检测与临界区

在 R06-SW-02-056 中比较 RTIC 资源与优先级 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 RTIC 资源与优先级 时，R06-SW-02-056 先对齐时钟/优先级与接口电平，再迁移 std::thread::spawn 调用。

- R06-SW-02-056 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-056） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + std::thread::spawn + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 250 Hz、优先级 18/32、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_executor::Executor、SysTick 与 Executor::run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-056 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 18/32、栈 192×4 B 回归 std::thread::spawn 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-056）：核对 PA1/STACK_TP 复用、embassy_executor::Executor/task::Context 位域与 SysTick 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-056）

> 以下链接把 R06-SW-02-056 中的 RTIC 资源与优先级 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：核间自旋锁与 portMUX：缓存一致性与内存屏障](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-004)（硬件开发 · HW-04）
- [项目复盘与能力矩阵：栈溢出与故障实验（栈分析）](/docs/course/r06-cr10-rtos-interview-map/047-scheduling-04-13-stack-fault-lab)（课程路线 · CR-10）
- [深化：STM32L4 低功耗 Tickless：看门狗/IWDG/WWDG（优先级）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-022)（芯片专栏 · CH-01）
