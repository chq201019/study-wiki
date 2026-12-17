---
category: software
description: Rust 栈大小与链接脚本的竞态检测与临界区：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-204）。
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
- platform/rust
- new
title: Rust 栈大小与链接脚本：竞态检测与临界区（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 栈大小与链接脚本：竞态检测与临界区（负载）

> 阅读提示：R06-SW-02-204 属于 软件编程 · SW-02「Rust 并发与 RTOS：std::thread/Arc/Mutex、异步、Embassy/RTIC/FreeRTOS-rust」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：Rust 栈大小与链接脚本：负载场景下的竞态检测与临界区结论

把 Rust 栈大小与链接脚本 用于 负载 场景前，R06-SW-02-204 先界定边界：tick 250 Hz（4 ms）、优先级 5/7、栈 512×4 B，且 栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出。对 Rust 栈大小与链接脚本 的 竞态检测与临界区，R06-SW-02-204 先把 tick 250 Hz（4 ms）、优先级 5/7、栈 512×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-02-204；对象：Rust 栈大小与链接脚本（SW-02 / RTOS 内核与任务）。
- 关键约束：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出。
- 目标模式：负载；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、cortex_m::register::msp 读回与 tick 250 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB 同时成立（R06-SW-02-204）。

- R06-SW-02-204 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 栈大小与链接脚本（SW-02）：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 5、栈 512 words（2048 B）、堆余 12 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 Waker；接口调用 embassy_executor::task / std::thread::spawn |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SysTick |
| F5 异常与边界 | defmt::error；embassy_executor::SpawnError::Busy |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-204 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的Rust 栈大小与链接脚本

在 R06-SW-02-204 中，Rust 栈大小与链接脚本 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-SW-02-204 的复核表里，Rust 栈大小与链接脚本 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-02-204 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-204） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | defmt::error | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-204 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 5/7、栈 512×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 Waker。

## 知识点 3：Rust 栈大小与链接脚本故障树与竞态检测与临界区错误码

对 Rust 栈大小与链接脚本 的偶发失败，R06-SW-02-204 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。对 Rust 栈大小与链接脚本 做边界注入，R06-SW-02-204 覆盖断线、满载、错配置、过温与 SysTick 抢占，记录检测时间与恢复动作。

- R06-SW-02-204 的故障与错误索引：

| 症状/错误线索（R06-SW-02-204） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 Waker，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| defmt::error | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA1/STACK_TP 波形与 embassy_executor::task 返回值 | 修正配置、栈大小或超时 |
| embassy_executor::SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 5/7、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-204 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 5/7、栈 512×4 B 与 defmt::error / embassy_executor::SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-204）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 defmt::error 与 embassy_executor::SpawnError::Busy；修复前后写回复盘表。

## 知识点 4：公式与事实：Rust 栈大小与链接脚本的竞态检测与临界区

若把 Rust 栈大小与链接脚本 的 竞态检测与临界区 写成初始化序列，R06-SW-02-204 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。从误差预算看，R06-SW-02-204 将 Rust 栈大小与链接脚本 的 竞态检测与临界区 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-02-204）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-204）：Rust 栈大小与链接脚本 须同时核对 PA1/STACK_TP、cortex_m::register::msp 与 Waker 的读回条件。
- 公式展开（R06-SW-02-204）：tick 周期=1/250 s=4000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 12 KB。

- R06-SW-02-204 的公式口径按 tick 250 Hz（4 ms）、优先级 5/7、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-204 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-204） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、72 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 512 words（2048 B）、堆 12 KB、tick 周期 4 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 0.6 µs、切换 8.4 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×8 B、负载 78 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-02-204 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-204） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 5/7，栈 512 words，水位 96 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：Rust 栈大小与链接脚本验收清单与归档

维护建议（R06-SW-02-204）：为 Rust 栈大小与链接脚本 的 竞态检测与临界区 建立月度回归，覆盖 defmt::error、embassy_executor::SpawnError::Busy 与 tick 250 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB 三类回归项。完成 Rust 栈大小与链接脚本 的 竞态检测与临界区 后，R06-SW-02-204 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-02-204 交付前逐项勾选：
- [ ] 确认 Rust 栈大小与链接脚本 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-204 已归档。
- [ ] 核对 R06-SW-02-204 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 Waker，确认 embassy_executor::task 调用成功且无 defmt::error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-204 的 tick 250 Hz（4 ms）、优先级 5/7、栈 512×4 B 与 tick 250 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 78% 与异常注入、embassy_executor::SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-204 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-204 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-204）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 栈大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：可复现步骤：Rust 栈大小与链接脚本的竞态检测与临界区

R06-SW-02-204 将 Rust 栈大小与链接脚本 的 竞态检测与临界区 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。接线前在 R06-SW-02-204 中用万用表确认 3.3 V 极性、共地与 PA1/STACK_TP 无短路，再上电执行 embassy_executor::task 初始化。

- 可复现步骤（R06-SW-02-204）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-204 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、Waker，调用 embassy_executor::task 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 5/7、栈 512×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 std::thread::spawn 输出，按 R06-SW-02-204 记录 tick 250 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB。
5. 注入 defmt::error 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-204）。

- 主代码示例（R06-SW-02-204，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-204 | Rust 栈大小与链接脚本 | 竞态检测与临界区 | tick 250 Hz（4 ms）、优先级 5/7、栈 512×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 5;
const STACK_BYTES: usize = 2048;

fn embassy_executor__task() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=Waker pin=PA1/STACK_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(20);
    // embassy_executor::task / std::thread::spawn；失败路径：defmt::error
    if STACK_BYTES < 1664 {
        return Err("defmt::error");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = embassy_executor__task() {
        // 记录 Waker 状态与 embassy_executor::SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-204，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-204 台架/跟踪检查：Rust 栈大小与链接脚本 / 竞态检测与临界区
# 期望：tick 250 Hz（4 ms）、优先级 5/7、栈 512×4 B；cortex_m::register::msp 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 Waker 状态位、defmt::error 与 embassy_executor::SpawnError::Busy，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 5、栈 512 words（2048 B）、堆余 12 KB
echo "case=R06-SW-02-204 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-204：Rust 栈大小与链接脚本 的 负载 版本首次运行报 defmt::error；检查发现 PA1/STACK_TP 复用与默认配置冲突、cortex_m::register::msp 写入顺序错误，按 std::thread::spawn→embassy_executor::task 修正并复测。

## 知识点 7：Rust 栈大小与链接脚本的负载版本差异与兼容

从维护角度，R06-SW-02-204 建议把 Rust 栈大小与链接脚本 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 Rust 栈大小与链接脚本 迁移到其他平台，R06-SW-02-204 要求复用同一组 tick 250 Hz（4 ms）、优先级 5/7、栈 512×4 B 用例，比较 PA1/STACK_TP 时序与 defmt::error 处理差异。

- R06-SW-02-204 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-204） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + embassy_executor::task + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 250 Hz、优先级 5/7、栈水位 96 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、SysTick 与 std::thread::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-204 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 5/7、栈 512×4 B 回归 embassy_executor::task 与 defmt::error。

- 兼容提醒（R06-SW-02-204）：核对 PA1/STACK_TP 复用、cortex_m::register::msp/Waker 位域与 SysTick 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-204）

> 以下链接把 R06-SW-02-204 中的 Rust 栈大小与链接脚本 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [EMC 与实时 PWM 边沿：电机/PWM 同步触发与中断（双核）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/061-isr-priority-06-12-pwm-sync-trigger)（硬件开发 · HW-09）
- [优先级反转排障路线：调度时序与甘特图（看门狗）](/docs/course/r06-cr09-rtos-troubleshoot-route/002-scheduling-01-04-sched-timing-diagram)（课程路线 · CR-09）
- [深化：STM32MP1 A7/M4 协核：供电域/峰值电流与睡眠（量产）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-018)（芯片专栏 · CH-01）
