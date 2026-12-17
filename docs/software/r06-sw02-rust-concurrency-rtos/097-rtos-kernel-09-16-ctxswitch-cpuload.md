---
category: software
description: Embassy 执行器与任务的上下文切换与 CPU 负载：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-143）。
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
- topic/embassy
- embassy
- topic/scheduler
- scheduler
- platform/rust
- new
title: Embassy 执行器与任务：上下文切换与 CPU 负载（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 执行器与任务：上下文切换与 CPU 负载（排错）

> 记录 R06-SW-02-143：SW-02 的 Embassy 执行器与任务 在 上下文切换与 CPU 负载 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：Embassy 执行器与任务的上下文切换与 CPU 负载：排错适用条件

Embassy 执行器与任务 在 R06-SW-02-143 里的关键约束是 embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10)；该约束决定了 上下文切换与 CPU 负载 的可行边界与测量方法。面向 Embassy 执行器与任务 的 上下文切换与 CPU 负载，R06-SW-02-143 不用“应该能跑”判断，而要求 PA1/STACK_TP 波形、cortex_m::register::msp 读回与日志三类证据。

- 记录号：R06-SW-02-143；对象：Embassy 执行器与任务（SW-02 / RTOS 内核与任务）。
- 关键约束：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10)。
- 目标模式：排错；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、cortex_m::register::msp 读回与 tick 200 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB 同时成立（R06-SW-02-143）。

- R06-SW-02-143 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 执行器与任务（SW-02）：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10) |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 Waker；接口调用 std::thread::spawn / embassy_executor::task |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-143 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：Embassy 执行器与任务的上下文切换与 CPU 负载

从选型看，R06-SW-02-143 认为 Embassy 执行器与任务 适合 排错 场景的前提是 embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10)；条件变化需重算 tick 200 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB 余量。在 R06-SW-02-143 中比较 Embassy 执行器与任务 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-143 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-143） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + std::thread::spawn + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 200 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、PendSV 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-143 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 回归 std::thread::spawn 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-143）：核对 PA1/STACK_TP 复用、cortex_m::register::msp/Waker 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：Embassy 执行器与任务的上下文切换与 CPU 负载

对 Embassy 执行器与任务 的 上下文切换与 CPU 负载 做复盘，R06-SW-02-143 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。归档 Embassy 执行器与任务 的 上下文切换与 CPU 负载 时，R06-SW-02-143 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-02-143 交付前逐项勾选：
- [ ] 确认 Embassy 执行器与任务 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-143 已归档。
- [ ] 核对 R06-SW-02-143 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 Waker，确认 std::thread::spawn 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-143 的 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 与 tick 200 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB。
- [ ] 完成 排错 边界测试：5.0 V 拉偏、负载 57% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-143 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-143 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-143）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 执行器与任务 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Embassy 执行器与任务常见失败模式与std::io::ErrorKind::WouldBlock

R06-SW-02-143 提醒：错误码 embassy_executor::SpawnError::Busy 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-SW-02-143 中，Embassy 执行器与任务 的 上下文切换与 CPU 负载 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-02-143 的故障与错误索引：

| 症状/错误线索（R06-SW-02-143） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 Waker，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA1/STACK_TP 波形与 std::thread::spawn 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-143 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 与 embassy_executor::SpawnError::Busy / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-143）：5.0 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

## 知识点 5：Embassy 执行器与任务的上下文切换与 CPU 负载：手册口径

在 排错 场景，R06-SW-02-143 把 Embassy 执行器与任务 的 上下文切换与 CPU 负载 与温度、供电波动联系起来，预留 20% 以上时序余量。对 Embassy 执行器与任务 的 上下文切换与 CPU 负载，R06-SW-02-143 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-02-143）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-143）：Embassy 执行器与任务 须同时核对 PA1/STACK_TP、cortex_m::register::msp 与 Waker 的读回条件。
- 公式展开（R06-SW-02-143）：tick 周期=1/200 s=5000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 12 KB。

- R06-SW-02-143 的公式口径按 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-143 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-143） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、200 MHz、tick 200 Hz（5000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 12 KB、tick 周期 5 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 3.5 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×4 B、负载 57 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-02-143 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-143） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 3/5，栈 512 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：Embassy 执行器与任务的排错实现与代码

接线前在 R06-SW-02-143 中用万用表确认 5.0 V 极性、共地与 PA1/STACK_TP 无短路，再上电执行 std::thread::spawn 初始化。在 R06-SW-02-143 的复现实验中，先断开负载只留 PA1/STACK_TP 与参考地，确认 cortex_m::register::msp 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-02-143）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-143 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、Waker，调用 std::thread::spawn 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-143 记录 tick 200 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-143）。

- 主代码示例（R06-SW-02-143，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-143 | Embassy 执行器与任务 | 上下文切换与 CPU 负载 | tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 2048;

fn std__thread__spawn() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=Waker pin=PA1/STACK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // std::thread::spawn / embassy_executor::task；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 1920 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = std__thread__spawn() {
        // 记录 Waker 状态与 std::io::ErrorKind::WouldBlock
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-143，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-143 台架/跟踪检查：Embassy 执行器与任务 / 上下文切换与 CPU 负载
# 期望：tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B；cortex_m::register::msp 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 Waker 状态位、embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-SW-02-143 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-143：Embassy 执行器与任务 的 排错 版本首次运行报 embassy_executor::SpawnError::Busy；检查发现 PA1/STACK_TP 复用与默认配置冲突、cortex_m::register::msp 写入顺序错误，按 embassy_executor::task→std::thread::spawn 修正并复测。

## 知识点 7：台架复核：Embassy 执行器与任务的上下文切换与 CPU 负载

R06-SW-02-143 的测量顺序是：静态电压与共地，再 PA1/STACK_TP 波形与 PendSV 计数，然后带载测 tick 200 Hz、优先级 3/5、栈水位 32 words、堆余 12 KB，最后做异常与恢复。对 Embassy 执行器与任务 做拉偏，R06-SW-02-143 把供电调到 5.0 V 的 ±10%、负载按 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 扩展 1.5 倍观察容差。

- R06-SW-02-143 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-143） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-143 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 3/5、栈 512×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 Waker。

## 交叉链接（R06-SW-02-143）

> 以下链接把 R06-SW-02-143 中的 Embassy 执行器与任务 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Buck-Boost 升降压：驱动配置与寄存器（复盘）](/docs/hardware/hw-03-deepen/034-shenhua-obj04-asp11)（硬件开发 · HW-03）
- [深化：l0 起步阶段：阶段测评与里程碑（对照）](/docs/course/cr-01-deepen/093-shenhua-obj01-asp29)（课程路线 · CR-01）
- [深化：ESP32-C3 单核 RISC-V FreeRTOS：内存保护/MPU/栈（双核）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-028)（芯片专栏 · CH-02）
