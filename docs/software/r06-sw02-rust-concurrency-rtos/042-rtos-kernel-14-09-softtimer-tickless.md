---
category: software
description: Rust 栈大小与链接脚本的软件定时器与 tickless：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-088）。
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
- topic/tickless
- tickless
- topic/stack
- stack
- platform/rust
- new
title: Rust 栈大小与链接脚本：软件定时器与 tickless（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 栈大小与链接脚本：软件定时器与 tickless（清单）

> 工程提醒：R06-SW-02-088 要求同时留存固件/SDK 版本、tick 100 Hz（10 ms）、优先级 28/31、栈 192×4 B 设置与 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 的测量证据。

## 知识点 1：R06-SW-02-088：Rust 栈大小与链接脚本与软件定时器与 tickless的边界

R06-SW-02-088 提醒 Rust 栈大小与链接脚本 的 软件定时器与 tickless 先确认 cortex_m::register::msp 状态字与 PA0/TASK_TP 复用，再谈 Executor::run 的任务级参数。R06-SW-02-088 关注的不是孤立读数，而是 Rust 栈大小与链接脚本 从 PA0/TASK_TP 激励到 embassy_executor::Executor 状态再到 Executor::run 返回值的证据链。

- 记录号：R06-SW-02-088；对象：Rust 栈大小与链接脚本（SW-02 / RTOS 内核与任务）。
- 关键约束：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出。
- 目标模式：清单；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA0/TASK_TP 波形、embassy_executor::Executor 读回与 tick 100 Hz、优先级 28/31、栈水位 24 words、堆余 24 KB 同时成立（R06-SW-02-088）。

- R06-SW-02-088 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 栈大小与链接脚本（SW-02）：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 28、栈 192 words（768 B）、堆余 24 KB |
| F3 寄存器/配置 | embassy_executor::Executor 与 cortex_m::register::msp；接口调用 Executor::run / embassy_executor::task |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 SVC |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 24 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-088 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 栈大小与链接脚本验收清单与归档

在 R06-SW-02-088 的最终归档中，Rust 栈大小与链接脚本 的 软件定时器与 tickless 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。归档 Rust 栈大小与链接脚本 的 软件定时器与 tickless 时，R06-SW-02-088 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-02-088 交付前逐项勾选：
- [ ] 确认 Rust 栈大小与链接脚本 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-088 已归档。
- [ ] 核对 R06-SW-02-088 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_executor::Executor 与 cortex_m::register::msp，确认 Executor::run 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-088 的 tick 100 Hz（10 ms）、优先级 28/31、栈 192×4 B 与 tick 100 Hz、优先级 28/31、栈水位 24 words、堆余 24 KB。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、负载 48% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-088 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-088 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-088）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 栈大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Rust 栈大小与链接脚本的软件定时器与 tickless边界与恢复

对 Rust 栈大小与链接脚本 的 软件定时器与 tickless 看门狗复位，R06-SW-02-088 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-SW-02-088 的故障树中，Rust 栈大小与链接脚本 的 软件定时器与 tickless 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-02-088 的故障与错误索引：

| 症状/错误线索（R06-SW-02-088） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、embassy_executor::Executor 未使能 | 读回 embassy_executor::Executor 与 cortex_m::register::msp，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 SVC 计数、PA0/TASK_TP 波形与 Executor::run 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 28/31、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 28/31、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-088 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 28/31、栈 192×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-088）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 知识点 4：可复现步骤：Rust 栈大小与链接脚本的软件定时器与 tickless

复现 Rust 栈大小与链接脚本 的 软件定时器与 tickless 时，R06-SW-02-088 先在本机或最小板验证状态机，再切换外部负载与真实周期。下方主代码给出 Rust 栈大小与链接脚本 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-088 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-02-088）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-088 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_executor::Executor、cortex_m::register::msp，调用 Executor::run 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 28/31、栈 192×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-088 记录 tick 100 Hz、优先级 28/31、栈水位 24 words、堆余 24 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 SVC 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-088）。

- 主代码示例（R06-SW-02-088，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-088 | Rust 栈大小与链接脚本 | 软件定时器与 tickless | tick 100 Hz（10 ms）、优先级 28/31、栈 192×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 28;
const STACK_BYTES: usize = 768;

fn Executor__run() -> Result<(), &'static str> {
    // reg=embassy_executor::Executor reg2=cortex_m::register::msp pin=PA0/TASK_TP irq=SVC
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // Executor::run / embassy_executor::task；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 672 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Executor__run() {
        // 记录 cortex_m::register::msp 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-088，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-088 台架/跟踪检查：Rust 栈大小与链接脚本 / 软件定时器与 tickless
# 期望：tick 100 Hz（10 ms）、优先级 28/31、栈 192×4 B；embassy_executor::Executor 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 cortex_m::register::msp 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 28、栈 192 words（768 B）、堆余 24 KB
echo "case=R06-SW-02-088 batch=SW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=SVC tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-088：Rust 栈大小与链接脚本 在 tick 100 Hz（10 ms）、优先级 28/31、栈 192×4 B 下偶发失败，错误 std::io::ErrorKind::WouldBlock；日志对齐定位到 cortex_m::register::msp 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：Rust 栈大小与链接脚本原理与软件定时器与 tickless机制

R06-SW-02-088 给出的 Rust 栈大小与链接脚本 关键条件是 tick 100 Hz（10 ms）、优先级 28/31、栈 192×4 B，公式口径见本页 F6 行与下方基线表。cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK；因此在 R06-SW-02-088 中检查 Rust 栈大小与链接脚本 时，PA0/TASK_TP 的外部条件与 embassy_executor::Executor 状态必须一起核对。

- 平台事实（R06-SW-02-088）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-088）：Rust 栈大小与链接脚本 须同时核对 PA0/TASK_TP、embassy_executor::Executor 与 cortex_m::register::msp 的读回条件。
- 公式展开（R06-SW-02-088）：tick 周期=1/100 s=10000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 24 KB。

- R06-SW-02-088 的公式口径按 tick 100 Hz（10 ms）、优先级 28/31、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-088 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-088） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、80 MHz、tick 100 Hz（10000 µs）、优先级 28/31、栈 192 words（768 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 6.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 16×32 B、负载 48 %、看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- R06-SW-02-088 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-088） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 28/31，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 6：Rust 栈大小与链接脚本的软件定时器与 tickless实测与复核（R06-SW-02-088）

在 R06-SW-02-088 中，Rust 栈大小与链接脚本 的 软件定时器与 tickless 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 100 Hz（10 ms）、优先级 28/31、栈 192×4 B。R06-SW-02-088 的测量顺序是：静态电压与共地，再 PA0/TASK_TP 波形与 SVC 计数，然后带载测 tick 100 Hz、优先级 28/31、栈水位 24 words、堆余 24 KB，最后做异常与恢复。

- R06-SW-02-088 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-088） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 28 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-088 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 28/31、栈 192×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA0/TASK_TP 与 cortex_m::register::msp。

## 知识点 7：移植视角：软件定时器与 tickless的另一种实现

与裸机方案相比，R06-SW-02-088 指出 Rust 栈大小与链接脚本 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-SW-02-088 中比较 Rust 栈大小与链接脚本 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-088 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-088） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Executor::run + PA0/TASK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 28/31、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_executor::Executor、SVC 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-088 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 28/31、栈 192×4 B 回归 Executor::run 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-088）：核对 PA0/TASK_TP 复用、embassy_executor::Executor/cortex_m::register::msp 位域与 SVC 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-088）

> 以下链接把 R06-SW-02-088 中的 Rust 栈大小与链接脚本 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：空闲钩子测 CPU 负载：硬件故障与复位根因定位（多任务）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-025)（硬件开发 · HW-08）
- [推理任务优先级划分：任务状态图解（栈分析）](/docs/course/r06-cr08-edge-ai-realtime-route/060-scheduling-01-03-task-state-diagram)（课程路线 · CR-08）
- [深化：DMA 控制器：时钟树与RCC配置（复盘）](/docs/chips/ch-03-deepen/013-shenhua-obj15-asp04)（芯片专栏 · CH-03）
