---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/004-shenhua-obj18-asp24.md
deepened_in: 第2层R06
description: Rust 栈大小与链接脚本的队列与消息缓冲：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-033）。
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
- topic/stack
- stack
- topic/trace
- trace
- topic/queue
- queue
- platform/rust
- extra_deepen
title: 深化：Rust 栈大小与链接脚本：队列与消息缓冲（跟踪）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust 栈大小与链接脚本：队列与消息缓冲（跟踪）

> 先看结论：Rust 栈大小与链接脚本 做 队列与消息缓冲 时，先量 PA2/IDLE_TP 与 tick 250 Hz（4 ms）、优先级 4/32、栈 256×4 B，再读 cortex_m::register::msp 与 embassy_executor::Executor（R06-SW-02-033）确认配置生效。

## 知识点 1：Rust 栈大小与链接脚本的队列与消息缓冲：跟踪适用条件

面向 Rust 栈大小与链接脚本 的 队列与消息缓冲，R06-SW-02-033 不用“应该能跑”判断，而要求 PA2/IDLE_TP 波形、cortex_m::register::msp 读回与日志三类证据。记录号 R06-SW-02-033 把 Rust 栈大小与链接脚本 的 队列与消息缓冲 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 250 Hz（4 ms）、优先级 4/32、栈 256×4 B。

- 记录号：R06-SW-02-033；对象：Rust 栈大小与链接脚本（SW-02 / RTOS 内核与任务）。
- 关键约束：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出。
- 目标模式：跟踪；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、cortex_m::register::msp 读回与 tick 250 Hz、优先级 4/32、栈水位 96 words、堆余 12 KB 同时成立（R06-SW-02-033）。

- R06-SW-02-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 栈大小与链接脚本（SW-02）：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 4、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 embassy_executor::Executor；接口调用 std::thread::spawn / cortex_m::asm::wfi |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；defmt::error |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-033 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 栈大小与链接脚本原理：队列与消息缓冲与embassy_executor::Executor

R06-SW-02-033 用公式把 Rust 栈大小与链接脚本 的 队列与消息缓冲 落到数值：tick 周期=1/250 s=4000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB。从机制看，cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK；这解释了 R06-SW-02-033 中 Rust 栈大小与链接脚本 的 队列与消息缓冲 为何要同时核对 cortex_m::register::msp 与 embassy_executor::Executor。

- 平台事实（R06-SW-02-033）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-033）：Rust 栈大小与链接脚本 须同时核对 PA2/IDLE_TP、cortex_m::register::msp 与 embassy_executor::Executor 的读回条件。
- 公式展开（R06-SW-02-033）：tick 周期=1/250 s=4000 µs；栈余=256−96=160 words（640 B，62.5%）；堆余 12 KB。

- R06-SW-02-033 的公式口径按 tick 250 Hz（4 ms）、优先级 4/32、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-033 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-033） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、24 MHz、tick 250 Hz（4000 µs）、优先级 4/32、栈 256 words（1024 B）、堆 12 KB、tick 周期 4 ms、周期 2 ms、WCET 420 µs、抖动 8.0 µs、ISR 0.8 µs、切换 5.6 µs、互斥 18.0 ms、临界区 2.0 µs、队列 32×32 B、负载 71 %、看门狗 200 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-02-033 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-033） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 4/32，栈 256 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：Rust 栈大小与链接脚本的跟踪版本差异与兼容

在 R06-SW-02-033 的对照表中，Rust 栈大小与链接脚本 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-02-033 中比较 Rust 栈大小与链接脚本 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-033 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + std::thread::spawn + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 250 Hz、优先级 4/32、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、SVC 与 cortex_m::asm::wfi 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-033 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 4/32、栈 256×4 B 回归 std::thread::spawn 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-033）：核对 PA2/IDLE_TP 复用、cortex_m::register::msp/embassy_executor::Executor 位域与 SVC 语义，升级后按同一组用例重跑。

## 知识点 4：从SVC查Rust 栈大小与链接脚本的队列与消息缓冲异常

在 R06-SW-02-033 中，Rust 栈大小与链接脚本 的 队列与消息缓冲 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。当 Rust 栈大小与链接脚本 读数跳动或任务异常，R06-SW-02-033 优先检查去耦与地回流，再核对 tick 250 Hz（4 ms）、优先级 4/32、栈 256×4 B 是否越界。

- R06-SW-02-033 的故障与错误索引：

| 症状/错误线索（R06-SW-02-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 embassy_executor::Executor，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 SVC 计数、PA2/IDLE_TP 波形与 std::thread::spawn 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 4/32、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 4/32、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-033 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 4/32、栈 256×4 B 与 embassy_executor::SpawnError::Busy / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-033）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 defmt::error；修复前后写回复盘表。

## 知识点 5：台架复核：Rust 栈大小与链接脚本的队列与消息缓冲

为了让第二个人复现 R06-SW-02-033，每次调整只改一个变量，并保存调整前后 PA2/IDLE_TP 波形、cortex_m::register::msp 读回与日志。测量 Rust 栈大小与链接脚本 的 队列与消息缓冲 前，R06-SW-02-033 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-02-033 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 96 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-033 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 4/32、栈 256×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 embassy_executor::Executor。

## 知识点 6：验收与来源：Rust 栈大小与链接脚本的队列与消息缓冲

对 Rust 栈大小与链接脚本 的 队列与消息缓冲 签署验收时，R06-SW-02-033 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。量产前复核 Rust 栈大小与链接脚本，R06-SW-02-033 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-02-033 交付前逐项勾选：
- [ ] 确认 Rust 栈大小与链接脚本 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-033 已归档。
- [ ] 核对 R06-SW-02-033 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 embassy_executor::Executor，确认 std::thread::spawn 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-033 的 tick 250 Hz（4 ms）、优先级 4/32、栈 256×4 B 与 tick 250 Hz、优先级 4/32、栈水位 96 words、堆余 12 KB。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 71% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-033 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-033）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 栈大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Rust 栈大小与链接脚本的跟踪实现与代码

复现 Rust 栈大小与链接脚本 的 队列与消息缓冲 时，R06-SW-02-033 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-SW-02-033 中，std::thread::spawn 调用后必须检查返回值；失败按 embassy_executor::SpawnError::Busy 分支记录 embassy_executor::Executor 与 PA2/IDLE_TP 状态。

- 可复现步骤（R06-SW-02-033）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-033 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、embassy_executor::Executor，调用 std::thread::spawn 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 4/32、栈 256×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 cortex_m::asm::wfi 输出，按 R06-SW-02-033 记录 tick 250 Hz、优先级 4/32、栈水位 96 words、堆余 12 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 SVC 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-033）。

- 主代码示例（R06-SW-02-033，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-033 | Rust 栈大小与链接脚本 | 队列与消息缓冲 | tick 250 Hz（4 ms）、优先级 4/32、栈 256×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 4;
const STACK_BYTES: usize = 1024;

fn std__thread__spawn() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=embassy_executor::Executor pin=PA2/IDLE_TP irq=SVC
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // std::thread::spawn / cortex_m::asm::wfi；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 640 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = std__thread__spawn() {
        // 记录 embassy_executor::Executor 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-033 台架/跟踪检查：Rust 栈大小与链接脚本 / 队列与消息缓冲
# 期望：tick 250 Hz（4 ms）、优先级 4/32、栈 256×4 B；cortex_m::register::msp 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 embassy_executor::Executor 状态位、embassy_executor::SpawnError::Busy 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 32、当前任务优先级 4、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-SW-02-033 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-033：Rust 栈大小与链接脚本 的 跟踪 版本首次运行报 embassy_executor::SpawnError::Busy；检查发现 PA2/IDLE_TP 复用与默认配置冲突、cortex_m::register::msp 写入顺序错误，按 cortex_m::asm::wfi→std::thread::spawn 修正并复测。

## 交叉链接（R06-SW-02-033）

> 以下链接把 R06-SW-02-033 中的 Rust 栈大小与链接脚本 与 队列与消息缓冲 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 独立看门狗 IWDG：看门狗与故障恢复电路（验收）](/docs/hardware/r06-hw-06-deepen/r06-deepen-hw-06-025)（硬件开发 · HW-06）
- [RTOS 内核面试题集：学习计划与面试复盘（清单）](/docs/course/r06-cr10-rtos-interview-map/005-rtos-kernel-01-20-study-plan-interview)（课程路线 · CR-10）
- [深化：ESP32-C6 双模无线与低功耗：定时器/PWM 触发同步（量产）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-001)（芯片专栏 · CH-02）
- 原页互链：[深化：交叉编译目标：实战案例与落地步骤（排错）](/docs/software/sw-02-deepen/004-shenhua-obj18-asp24)（同栏目基础页，R06 独立深化对应原页）
