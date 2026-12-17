---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/027-shenhua-obj02-asp16.md
deepened_in: 第2层R06
description: Rust 栈大小与链接脚本的看门狗与故障安全：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-034）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- platform/rust
- extra_deepen
title: 深化：Rust 栈大小与链接脚本：看门狗与故障安全（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust 栈大小与链接脚本：看门狗与故障安全（对照）

> 本页要点（R06-SW-02-034）：Rust 栈大小与链接脚本 在 对照 模式下执行 看门狗与故障安全，核心判据是 tick 100 Hz、优先级 1/7、栈水位 96 words、堆余 12 KB，所有读数绑定 calculated 口径。

## 知识点 1：Rust 栈大小与链接脚本：对照场景下的看门狗与故障安全结论

开始 Rust 栈大小与链接脚本 的 看门狗与故障安全 之前，R06-SW-02-034 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。R06-SW-02-034 将 Rust 栈大小与链接脚本 的 看门狗与故障安全 视为实时性问题：任何超时、抖动或阻塞都要落到 task::Context 与 SVC 的具体证据。

- 记录号：R06-SW-02-034；对象：Rust 栈大小与链接脚本（SW-02 / RTOS 内核与任务）。
- 关键约束：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出。
- 目标模式：对照；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、cortex_m::register::msp 读回与 tick 100 Hz、优先级 1/7、栈水位 96 words、堆余 12 KB 同时成立（R06-SW-02-034）。

- R06-SW-02-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 栈大小与链接脚本（SW-02）：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 1、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 task::Context；接口调用 std::thread::spawn / embassy_executor::task |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC |
| F5 异常与边界 | defmt::error；embassy_executor::SpawnError::Busy |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-034 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 栈大小与链接脚本接线、配置与代码

在 R06-SW-02-034 的复现实验中，先断开负载只留 PA2/IDLE_TP 与参考地，确认 cortex_m::register::msp 复位值后再接入外设或任务负载。若 Rust 栈大小与链接脚本 的 看门狗与故障安全 涉及临界区，R06-SW-02-034 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-SW-02-034）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-034 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、task::Context，调用 std::thread::spawn 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 1/7、栈 192×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-034 记录 tick 100 Hz、优先级 1/7、栈水位 96 words、堆余 12 KB。
5. 注入 defmt::error 对应异常，确认 SVC 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-034）。

- 主代码示例（R06-SW-02-034，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-034 | Rust 栈大小与链接脚本 | 看门狗与故障安全 | tick 100 Hz（10 ms）、优先级 1/7、栈 192×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 768;

fn std__thread__spawn() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=task::Context pin=PA2/IDLE_TP irq=SVC
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // std::thread::spawn / embassy_executor::task；失败路径：defmt::error
    if STACK_BYTES < 384 {
        return Err("defmt::error");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = std__thread__spawn() {
        // 记录 task::Context 状态与 embassy_executor::SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-034 台架/跟踪检查：Rust 栈大小与链接脚本 / 看门狗与故障安全
# 期望：tick 100 Hz（10 ms）、优先级 1/7、栈 192×4 B；cortex_m::register::msp 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、defmt::error 与 embassy_executor::SpawnError::Busy，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 7、当前任务优先级 1、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-02-034 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-034：Rust 栈大小与链接脚本 的 看门狗与故障安全 出现 defmt::error，复现条件 tick 100 Hz（10 ms）、优先级 1/7、栈 192×4 B；保存 task::Context 状态与 PA2/IDLE_TP 波形后排除外围，确认 std::thread::spawn 返回值被忽略，补错误检查后通过。

## 知识点 3：排错路径：看门狗与故障安全与task::Context

面对 Rust 栈大小与链接脚本 的异常，R06-SW-02-034 按“供电 3.3 V→共地→PA2/IDLE_TP→cortex_m::register::msp→SVC→任务状态”六层排查。排查 Rust 栈大小与链接脚本 的 看门狗与故障安全 死锁时，R06-SW-02-034 记录任务等待链与持锁任务，并检查超时返回值 embassy_executor::SpawnError::Busy。

- R06-SW-02-034 的故障与错误索引：

| 症状/错误线索（R06-SW-02-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 task::Context，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| defmt::error | 优先级/栈/超时配置或远端错误 | 查 SVC 计数、PA2/IDLE_TP 波形与 std::thread::spawn 返回值 | 修正配置、栈大小或超时 |
| embassy_executor::SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 1/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 1/7、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-034 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 1/7、栈 192×4 B 与 defmt::error / embassy_executor::SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-034）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 defmt::error 与 embassy_executor::SpawnError::Busy；修复前后写回复盘表。

## 知识点 4：Rust 栈大小与链接脚本与相邻方案对照

在 R06-SW-02-034 的资源预算中，Rust 栈大小与链接脚本 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-SW-02-034 的对照表中，Rust 栈大小与链接脚本 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-02-034 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + std::thread::spawn + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 1/7、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、SVC 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-034 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 1/7、栈 192×4 B 回归 std::thread::spawn 与 defmt::error。

- 兼容提醒（R06-SW-02-034）：核对 PA2/IDLE_TP 复用、cortex_m::register::msp/task::Context 位域与 SVC 语义，升级后按同一组用例重跑。

## 知识点 5：Rust 栈大小与链接脚本原理：看门狗与故障安全与task::Context

R06-SW-02-034 给出的 Rust 栈大小与链接脚本 关键条件是 tick 100 Hz（10 ms）、优先级 1/7、栈 192×4 B，公式口径见本页 F6 行与下方基线表。对 Rust 栈大小与链接脚本 的 看门狗与故障安全，R06-SW-02-034 把执行链拆成时钟、cortex_m::register::msp 配置、embassy_executor::task 任务逻辑与 SVC 通知四段。

- 平台事实（R06-SW-02-034）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-034）：Rust 栈大小与链接脚本 须同时核对 PA2/IDLE_TP、cortex_m::register::msp 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-034）：tick 周期=1/100 s=10000 µs；栈余=192−96=96 words（384 B，50.0%）；堆余 12 KB。

- R06-SW-02-034 的公式口径按 tick 100 Hz（10 ms）、优先级 1/7、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-034 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-034） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、240 MHz、tick 100 Hz（10000 µs）、优先级 1/7、栈 192 words（768 B）、堆 12 KB、tick 周期 10 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 10.2 µs、互斥 10.0 ms、临界区 2.0 µs、队列 8×16 B、负载 57 %、看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-02-034 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-034） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 6：验收与来源：Rust 栈大小与链接脚本的看门狗与故障安全

归档 Rust 栈大小与链接脚本 的 看门狗与故障安全 时，R06-SW-02-034 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。如果 Rust 栈大小与链接脚本 涉及低功耗或故障安全，R06-SW-02-034 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-02-034 交付前逐项勾选：
- [ ] 确认 Rust 栈大小与链接脚本 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-034 已归档。
- [ ] 核对 R06-SW-02-034 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 task::Context，确认 std::thread::spawn 调用成功且无 defmt::error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-034 的 tick 100 Hz（10 ms）、优先级 1/7、栈 192×4 B 与 tick 100 Hz、优先级 1/7、栈水位 96 words、堆余 12 KB。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 57% 与异常注入、embassy_executor::SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-034 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-034）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 栈大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Rust 栈大小与链接脚本的看门狗与故障安全数据表与误差

在 R06-SW-02-034 中，Rust 栈大小与链接脚本 的 看门狗与故障安全 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 100 Hz（10 ms）、优先级 1/7、栈 192×4 B。在 R06-SW-02-034 中，Rust 栈大小与链接脚本 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-02-034 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 96 words，余量 384 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | defmt::error | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-034 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 1/7、栈 192×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 task::Context。

## 交叉链接（R06-SW-02-034）

> 以下链接把 R06-SW-02-034 中的 Rust 栈大小与链接脚本 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 NVIC 优先级：硬件故障与复位根因定位（看门狗）](/docs/hardware/r06-hw03-irq-priority-nesting/093-isr-priority-05-20-fault-reset-rootcause)（硬件开发 · HW-03）
- [内核锁与并发路线：测量仪器与判据（验收）](/docs/course/r06-cr07-linux-rt-kernel-route/023-concurrency-01-15-rt-measure-criteria)（课程路线 · CR-07）
- [STM32F1/F4 系列 FreeRTOS 支持：HAL/LL/SDK RTOS 接口（验收）](/docs/chips/r06-ch01-stm32-rtos/026-rtos-kernel-01-13-hal-sdk-rtos-map)（芯片专栏 · CH-01）
- 原页互链：[深化：cargo check 快速检查：抽象设计与接口隔离（进阶）](/docs/software/sw-02-deepen/027-shenhua-obj02-asp16)（同栏目基础页，R06 独立深化对应原页）
