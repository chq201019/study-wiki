---
category: software
description: Rust 栈大小与链接脚本的堆/内存池与静态分配：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-072）。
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
title: Rust 栈大小与链接脚本：堆/内存池与静态分配（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 栈大小与链接脚本：堆/内存池与静态分配（栈分析）

> 本页要点（R06-SW-02-072）：Rust 栈大小与链接脚本 在 栈分析 模式下执行 堆/内存池与静态分配，核心判据是 tick 500 Hz、优先级 19/31、栈水位 24 words、堆余 16 KB，所有读数绑定 calculated 口径。

## 知识点 1：Rust 栈大小与链接脚本的堆/内存池与静态分配：栈分析适用条件

R06-SW-02-072 对 Rust 栈大小与链接脚本 的验收条件固定为 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。R06-SW-02-072 将 Rust 栈大小与链接脚本 的 堆/内存池与静态分配 视为实时性问题：任何超时、抖动或阻塞都要落到 task::Context 与 PendSV 的具体证据。

- 记录号：R06-SW-02-072；对象：Rust 栈大小与链接脚本（SW-02 / RTOS 内核与任务）。
- 关键约束：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出。
- 目标模式：栈分析；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、cortex_m::register::msp 读回与 tick 500 Hz、优先级 19/31、栈水位 24 words、堆余 16 KB 同时成立（R06-SW-02-072）。

- R06-SW-02-072 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 栈大小与链接脚本（SW-02）：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 19、栈 256 words（1024 B）、堆余 16 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 task::Context；接口调用 embassy_executor::task / Executor::run |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-072 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 栈大小与链接脚本的栈分析版本差异与兼容

在 R06-SW-02-072 的资源预算中，Rust 栈大小与链接脚本 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。若把 Rust 栈大小与链接脚本 迁移到其他平台，R06-SW-02-072 要求复用同一组 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 用例，比较 PA1/STACK_TP 时序与 std::io::ErrorKind::WouldBlock 处理差异。

- R06-SW-02-072 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-072） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + embassy_executor::task + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 500 Hz、优先级 19/31、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、PendSV 与 Executor::run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-072 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 回归 embassy_executor::task 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-072）：核对 PA1/STACK_TP 复用、cortex_m::register::msp/task::Context 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 3：Rust 栈大小与链接脚本的栈分析证据链与复盘（R06-SW-02-072）

归档 Rust 栈大小与链接脚本 的 堆/内存池与静态分配 时，R06-SW-02-072 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。面向后续维护，R06-SW-02-072 在文档中写明 cortex_m::register::msp 的敏感位、PA1/STACK_TP 的复用冲突与 std::io::ErrorKind::WouldBlock 的恢复步骤。

- R06-SW-02-072 交付前逐项勾选：
- [ ] 确认 Rust 栈大小与链接脚本 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-072 已归档。
- [ ] 核对 R06-SW-02-072 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 task::Context，确认 embassy_executor::task 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-072 的 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 与 tick 500 Hz、优先级 19/31、栈水位 24 words、堆余 16 KB。
- [ ] 完成 栈分析 边界测试：5.0 V 拉偏、负载 18% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-072 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-072 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-072）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 栈大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：Rust 栈大小与链接脚本的堆/内存池与静态分配

R06-SW-02-072 强调 Rust 栈大小与链接脚本 的 堆/内存池与静态分配 存在共享资源竞争：PA1/STACK_TP、cortex_m::register::msp 与任务栈都需在初始化阶段一次性规划。状态机视角（R06-SW-02-072）：Rust 栈大小与链接脚本 的 堆/内存池与静态分配 要覆盖创建、就绪、阻塞、恢复四类事件，std::io::ErrorKind::WouldBlock 只是可观测表象之一。

- 平台事实（R06-SW-02-072）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-072）：Rust 栈大小与链接脚本 须同时核对 PA1/STACK_TP、cortex_m::register::msp 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-072）：tick 周期=1/500 s=2000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 16 KB。

- R06-SW-02-072 的公式口径按 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-072 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-072） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、144 MHz、tick 500 Hz（2000 µs）、优先级 19/31、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×16 B、负载 18 %、看门狗 500 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-02-072 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-072） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 19/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：代码路径：Rust 栈大小与链接脚本的堆/内存池与静态分配

下方主代码给出 Rust 栈大小与链接脚本 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-072 的寄存器与 API 均按该平台命名。复现步骤里 R06-SW-02-072 固定使用 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-02-072）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-072 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、task::Context，调用 embassy_executor::task 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 Executor::run 输出，按 R06-SW-02-072 记录 tick 500 Hz、优先级 19/31、栈水位 24 words、堆余 16 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-072）。

- 主代码示例（R06-SW-02-072，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-072 | Rust 栈大小与链接脚本 | 堆/内存池与静态分配 | tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 19;
const STACK_BYTES: usize = 1024;

fn embassy_executor__task() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=task::Context pin=PA1/STACK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // embassy_executor::task / Executor::run；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 928 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = embassy_executor__task() {
        // 记录 task::Context 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-072，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-072 台架/跟踪检查：Rust 栈大小与链接脚本 / 堆/内存池与静态分配
# 期望：tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B；cortex_m::register::msp 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 19、栈 256 words（1024 B）、堆余 16 KB
echo "case=R06-SW-02-072 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-072：Rust 栈大小与链接脚本 在 栈分析 模式出现 defmt::error；核对时钟、优先级与 PA1/STACK_TP 电平，读回 cortex_m::register::msp/task::Context 发现 embassy_executor::task 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 后通过。

## 知识点 6：Rust 栈大小与链接脚本常见失败模式与defmt::error

R06-SW-02-072 提醒：错误码 std::io::ErrorKind::WouldBlock 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-SW-02-072 中，Rust 栈大小与链接脚本 的 std::io::ErrorKind::WouldBlock 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-02-072 的故障与错误索引：

| 症状/错误线索（R06-SW-02-072） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 task::Context，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA1/STACK_TP 波形与 embassy_executor::task 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 19/31、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-072 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-072）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 知识点 7：Rust 栈大小与链接脚本的堆/内存池与静态分配数据表与误差

对 Rust 栈大小与链接脚本 的延迟测试，R06-SW-02-072 以 tick 500 Hz、优先级 19/31、栈水位 24 words、堆余 16 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。对 Rust 栈大小与链接脚本 的 堆/内存池与静态分配 做 A/B 对照，R06-SW-02-072 保持 PA1/STACK_TP 与负载不变，只切换 cortex_m::register::msp 配置并比较 tick 500 Hz、优先级 19/31、栈水位 24 words、堆余 16 KB。

- R06-SW-02-072 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-072） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 19 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-072 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 19/31、栈 256×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 task::Context。

## 交叉链接（R06-SW-02-072）

> 以下链接把 R06-SW-02-072 中的 Rust 栈大小与链接脚本 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 Light-sleep：晶振频偏与时钟抖动（负载）](/docs/hardware/r06-hw06-power-watchdog/178-rtos-02-09-xtal-jitter-budget)（硬件开发 · HW-06）
- [核间通信故障排障路线：内核概念与术语表（清单）](/docs/course/r06-cr09-rtos-troubleshoot-route/049-concurrency-05-02-rtos-concepts-terms)（课程路线 · CR-09）
- [深化：ESP32-C6 双模无线与低功耗：定时器/PWM 触发同步（量产）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-001)（芯片专栏 · CH-02）
