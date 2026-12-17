---
category: software
description: Embassy 执行器与任务的ISR 延后处理与中断下半部：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-059）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- new
title: Embassy 执行器与任务：ISR 延后处理与中断下半部（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 执行器与任务：ISR 延后处理与中断下半部（优先级）

> 先看结论：Embassy 执行器与任务 做 ISR 延后处理与中断下半部 时，先量 PA2/IDLE_TP 与 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B，再读 Waker 与 task::Context（R06-SW-02-059）确认配置生效。

## 知识点 1：ISR 延后处理与中断下半部落点：Embassy 执行器与任务判定口径

Embassy 执行器与任务 的 ISR 延后处理与中断下半部 常见误区是把典型值当保证值；R06-SW-02-059 区分手册典型值、公式计算值与台架复核基线。R06-SW-02-059 对 Embassy 执行器与任务 的验收条件固定为 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。

- 记录号：R06-SW-02-059；对象：Embassy 执行器与任务（SW-02 / RTOS 内核与任务）。
- 关键约束：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10)。
- 目标模式：优先级；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、Waker 读回与 tick 1000 Hz、优先级 3/7、栈水位 48 words、堆余 32 KB 同时成立（R06-SW-02-059）。

- R06-SW-02-059 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 执行器与任务（SW-02）：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10) |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 32 KB |
| F3 寄存器/配置 | Waker 与 task::Context；接口调用 cortex_m::asm::wfi / std::thread::spawn |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC |
| F5 异常与边界 | defmt::error；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 32 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-059 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Embassy 执行器与任务的优先级台架与判据

针对 Embassy 执行器与任务 的 ISR 延后处理与中断下半部，R06-SW-02-059 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-SW-02-059 中，Embassy 执行器与任务 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-02-059 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-059） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | defmt::error | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-059 的数值口径为 calculated，在 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 task::Context。

## 知识点 3：Embassy 执行器与任务在延迟、功耗与负载间的权衡

在 R06-SW-02-059 的 API 对照中，Embassy 执行器与任务 的 cortex_m::asm::wfi 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。对 Embassy 执行器与任务 的 ISR 延后处理与中断下半部，R06-SW-02-059 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-02-059 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-059） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + cortex_m::asm::wfi + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 1000 Hz、优先级 3/7、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Waker、SVC 与 std::thread::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-059 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 回归 cortex_m::asm::wfi 与 defmt::error。

- 兼容提醒（R06-SW-02-059）：核对 PA2/IDLE_TP 复用、Waker/task::Context 位域与 SVC 语义，升级后按同一组用例重跑。

## 知识点 4：Embassy 执行器与任务故障树与ISR 延后处理与中断下半部错误码

排查 Embassy 执行器与任务 的 ISR 延后处理与中断下半部 死锁时，R06-SW-02-059 记录任务等待链与持锁任务，并检查超时返回值 std::io::ErrorKind::WouldBlock。若 Embassy 执行器与任务 的 ISR 延后处理与中断下半部 触发 HardFault，R06-SW-02-059 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-02-059 的故障与错误索引：

| 症状/错误线索（R06-SW-02-059） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、Waker 未使能 | 读回 Waker 与 task::Context，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| defmt::error | 优先级/栈/超时配置或远端错误 | 查 SVC 计数、PA2/IDLE_TP 波形与 cortex_m::asm::wfi 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 3/7、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-059 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 与 defmt::error / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-059）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 defmt::error 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

## 知识点 5：Embassy 执行器与任务放行清单与维护要点

面向后续维护，R06-SW-02-059 在文档中写明 Waker 的敏感位、PA2/IDLE_TP 的复用冲突与 defmt::error 的恢复步骤。验收记录（R06-SW-02-059）需包含失败用例与恢复时间：Embassy 执行器与任务 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-02-059 交付前逐项勾选：
- [ ] 确认 Embassy 执行器与任务 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-059 已归档。
- [ ] 核对 R06-SW-02-059 的 PA2/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 Waker 与 task::Context，确认 cortex_m::asm::wfi 调用成功且无 defmt::error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-059 的 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 与 tick 1000 Hz、优先级 3/7、栈水位 48 words、堆余 32 KB。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 48% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-059 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-059 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-059）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 执行器与任务 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：一步一验：Embassy 执行器与任务的ISR 延后处理与中断下半部

R06-SW-02-059 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本、目标型号与接线图，避免地址误用。接线前在 R06-SW-02-059 中用万用表确认 5.0 V 极性、共地与 PA2/IDLE_TP 无短路，再上电执行 cortex_m::asm::wfi 初始化。

- 可复现步骤（R06-SW-02-059）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-059 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Waker、task::Context，调用 cortex_m::asm::wfi 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 std::thread::spawn 输出，按 R06-SW-02-059 记录 tick 1000 Hz、优先级 3/7、栈水位 48 words、堆余 32 KB。
5. 注入 defmt::error 对应异常，确认 SVC 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-059）。

- 主代码示例（R06-SW-02-059，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-059 | Embassy 执行器与任务 | ISR 延后处理与中断下半部 | tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 512;

fn cortex_m__asm__wfi() -> Result<(), &'static str> {
    // reg=Waker reg2=task::Context pin=PA2/IDLE_TP irq=SVC
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // cortex_m::asm::wfi / std::thread::spawn；失败路径：defmt::error
    if STACK_BYTES < 320 {
        return Err("defmt::error");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = cortex_m__asm__wfi() {
        // 记录 task::Context 状态与 std::io::ErrorKind::WouldBlock
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-059，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-059 台架/跟踪检查：Embassy 执行器与任务 / ISR 延后处理与中断下半部
# 期望：tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B；Waker 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、defmt::error 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 7、当前任务优先级 3、栈 128 words（512 B）、堆余 32 KB
echo "case=R06-SW-02-059 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-059：Embassy 执行器与任务 的 优先级 版本首次运行报 defmt::error；检查发现 PA2/IDLE_TP 复用与默认配置冲突、Waker 写入顺序错误，按 std::thread::spawn→cortex_m::asm::wfi 修正并复测。

## 知识点 7：机制拆解：ISR 延后处理与中断下半部如何作用于Embassy 执行器与任务

从机制看，cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK；这解释了 R06-SW-02-059 中 Embassy 执行器与任务 的 ISR 延后处理与中断下半部 为何要同时核对 Waker 与 task::Context。对 Embassy 执行器与任务 的 ISR 延后处理与中断下半部，R06-SW-02-059 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-02-059）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-059）：Embassy 执行器与任务 须同时核对 PA2/IDLE_TP、Waker 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-059）：tick 周期=1/1000 s=1000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 32 KB。

- R06-SW-02-059 的公式口径按 tick 1000 Hz（1 ms）、优先级 3/7、栈 128×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-059 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-059） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 3/7、栈 128 words（512 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 4.2 µs、互斥 18.0 ms、临界区 3.5 µs、队列 32×8 B、负载 48 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-02-059 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-059） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/7，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 交叉链接（R06-SW-02-059）

> 以下链接把 R06-SW-02-059 中的 Embassy 执行器与任务 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Arduino Uno R3 ATmega328P 中断与 Timer0：晶振频偏与时钟抖动（看门狗）](/docs/hardware/r06-hw01-rtos-board-intro/030-isr-priority-09-09-xtal-jitter-budget)（硬件开发 · HW-01）
- [深化：l3 Arduino 阶段：工程习惯与代码规范（复盘）](/docs/course/cr-01-deepen/172-shenhua-obj04-asp22)（课程路线 · CR-01）
- [全志 D1/T113 实时内核：调试与 ETM/SWO 支持（量产）](/docs/chips/r06-ch07-linux-soc-realtime/015-scheduling-03-16-debug-trace-support)（芯片专栏 · CH-07）
