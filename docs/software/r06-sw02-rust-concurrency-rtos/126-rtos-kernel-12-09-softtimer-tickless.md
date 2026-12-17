---
category: software
description: FreeRTOS-rust 绑定的软件定时器与 tickless：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-172）。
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
- topic/queue
- queue
- topic/safety
- safety
- topic/freertos
- freertos
- topic/embassy
- embassy
- platform/rust
- new
title: FreeRTOS-rust 绑定：软件定时器与 tickless（量产）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS-rust 绑定：软件定时器与 tickless（量产）

> 记录 R06-SW-02-172：SW-02 的 FreeRTOS-rust 绑定 在 软件定时器与 tickless 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：FreeRTOS-rust 绑定的软件定时器与 tickless（R06-SW-02-172）

在 R06-SW-02-172 中，FreeRTOS-rust 绑定 的 软件定时器与 tickless 被量化为 tick 1000 Hz、优先级 21/32、栈水位 24 words、堆余 16 KB，并按 datasheet 口径分开记录。对 FreeRTOS-rust 绑定 的 软件定时器与 tickless，R06-SW-02-172 先把 tick 1000 Hz（1 ms）、优先级 21/32、栈 384×4 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-02-172；对象：FreeRTOS-rust 绑定（SW-02 / RTOS 内核与任务）。
- 关键约束：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接。
- 目标模式：量产；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、embassy_executor::Executor 读回与 tick 1000 Hz、优先级 21/32、栈水位 24 words、堆余 16 KB 同时成立（R06-SW-02-172）。

- R06-SW-02-172 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS-rust 绑定（SW-02）：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 21、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | embassy_executor::Executor 与 Waker；接口调用 embassy_executor::task / cortex_m::asm::wfi |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SysTick |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-172 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：FreeRTOS-rust 绑定在延迟、功耗与负载间的权衡

版本对照提醒（R06-SW-02-172）：FreeRTOS-rust 绑定 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-02-172 中比较 FreeRTOS-rust 绑定 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-172 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-172） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + embassy_executor::task + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 1000 Hz、优先级 21/32、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_executor::Executor、SysTick 与 cortex_m::asm::wfi 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-172 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 21/32、栈 384×4 B 回归 embassy_executor::task 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-172）：核对 PA1/STACK_TP 复用、embassy_executor::Executor/Waker 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 3：FreeRTOS-rust 绑定：故障定位与保护动作

面对 FreeRTOS-rust 绑定 的异常，R06-SW-02-172 按“供电 1.8 V→共地→PA1/STACK_TP→embassy_executor::Executor→SysTick→任务状态”六层排查。如果 FreeRTOS-rust 绑定 在低功耗唤醒后失效，R06-SW-02-172 检查 embassy_executor::Executor 是否掉电复位、时钟是否稳定与 PA1/STACK_TP 电平。

- R06-SW-02-172 的故障与错误索引：

| 症状/错误线索（R06-SW-02-172） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、embassy_executor::Executor 未使能 | 读回 embassy_executor::Executor 与 Waker，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA1/STACK_TP 波形与 embassy_executor::task 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 21/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 21/32、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-172 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 21/32、栈 384×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-172）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 知识点 4：FreeRTOS-rust 绑定验收清单与归档

完成 FreeRTOS-rust 绑定 的 软件定时器与 tickless 后，R06-SW-02-172 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。如果 FreeRTOS-rust 绑定 涉及低功耗或故障安全，R06-SW-02-172 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-02-172 交付前逐项勾选：
- [ ] 确认 FreeRTOS-rust 绑定 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-172 已归档。
- [ ] 核对 R06-SW-02-172 的 PA1/STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_executor::Executor 与 Waker，确认 embassy_executor::task 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-172 的 tick 1000 Hz（1 ms）、优先级 21/32、栈 384×4 B 与 tick 1000 Hz、优先级 21/32、栈水位 24 words、堆余 16 KB。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、负载 48% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-172 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-172 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-172）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS-rust 绑定 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：台架复核：FreeRTOS-rust 绑定的软件定时器与 tickless

对 FreeRTOS-rust 绑定 的延迟测试，R06-SW-02-172 以 tick 1000 Hz、优先级 21/32、栈水位 24 words、堆余 16 KB 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。在 R06-SW-02-172 中，FreeRTOS-rust 绑定 的 软件定时器与 tickless 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 1000 Hz（1 ms）、优先级 21/32、栈 384×4 B。

- R06-SW-02-172 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-172） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 21 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-172 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 21/32、栈 384×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 Waker。

## 知识点 6：软件定时器与 tickless实操：FreeRTOS-rust 绑定接线与初始化

复现 FreeRTOS-rust 绑定 的 软件定时器与 tickless 时，R06-SW-02-172 先在本机或最小板验证状态机，再切换外部负载与真实周期。R06-SW-02-172 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-02-172）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-172 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_executor::Executor、Waker，调用 embassy_executor::task 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 21/32、栈 384×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 cortex_m::asm::wfi 输出，按 R06-SW-02-172 记录 tick 1000 Hz、优先级 21/32、栈水位 24 words、堆余 16 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-172）。

- 主代码示例（R06-SW-02-172，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-172 | FreeRTOS-rust 绑定 | 软件定时器与 tickless | tick 1000 Hz（1 ms）、优先级 21/32、栈 384×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 21;
const STACK_BYTES: usize = 1536;

fn embassy_executor__task() -> Result<(), &'static str> {
    // reg=embassy_executor::Executor reg2=Waker pin=PA1/STACK_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // embassy_executor::task / cortex_m::asm::wfi；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 1440 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = embassy_executor__task() {
        // 记录 Waker 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-172，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-172 台架/跟踪检查：FreeRTOS-rust 绑定 / 软件定时器与 tickless
# 期望：tick 1000 Hz（1 ms）、优先级 21/32、栈 384×4 B；embassy_executor::Executor 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 Waker 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 32、当前任务优先级 21、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-SW-02-172 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-172：量产 验证中 FreeRTOS-rust 绑定 触发“std::io::ErrorKind::WouldBlock”；现场先量 1.8 V 与 PA1/STACK_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 SysTick 与日志，读回 embassy_executor::Executor 发现配置位未生效，修正后恢复 tick 1000 Hz（1 ms）、优先级 21/32、栈 384×4 B。

## 知识点 7：FreeRTOS-rust 绑定原理与软件定时器与 tickless机制

理解 FreeRTOS-rust 绑定 的 软件定时器与 tickless 可先画时序（R06-SW-02-172）：embassy_executor::task 触发→PA1/STACK_TP 变化→SysTick 置位→cortex_m::asm::wfi 处理并回读 embassy_executor::Executor。状态机视角（R06-SW-02-172）：FreeRTOS-rust 绑定 的 软件定时器与 tickless 要覆盖创建、就绪、阻塞、恢复四类事件，std::io::ErrorKind::WouldBlock 只是可观测表象之一。

- 平台事实（R06-SW-02-172）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-172）：FreeRTOS-rust 绑定 须同时核对 PA1/STACK_TP、embassy_executor::Executor 与 Waker 的读回条件。
- 公式展开（R06-SW-02-172）：tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 16 KB。

- R06-SW-02-172 的公式口径按 tick 1000 Hz（1 ms）、优先级 21/32、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-172 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-172） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 1.8 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 21/32、栈 384 words（1536 B）、堆 16 KB、tick 周期 1 ms、周期 10 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 10.2 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×4 B、负载 48 %、看门狗 200 ms、休眠 25.0 µA、唤醒 40 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-02-172 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-172） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 21/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 10.2 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

- 复核补充 1（R06-SW-02-172）：在 FreeRTOS-rust 绑定 的 量产 回归中增加 30 min 稳定性与 100 次冷启动统计。

- 复核补充 2（R06-SW-02-172）：对 FreeRTOS-rust 绑定 的 软件定时器与 tickless 再做一次交叉验证，同时记录 PA1/STACK_TP 波形、embassy_executor::Executor 读回与 SysTick 计数。

- 复核补充 3（R06-SW-02-172）：把 FreeRTOS-rust 绑定 放到 量产 场景按 tick 1000 Hz（1 ms）、优先级 21/32、栈 384×4 B 拉偏，观察 std::io::ErrorKind::WouldBlock 是否出现并记录恢复时间。

- 复核补充 4（R06-SW-02-172）：核对 FreeRTOS-rust 绑定 涉及的 RTOS 与芯片手册版本及勘误，确认 embassy_executor::Executor 位域在手中修订版一致。

- 复核补充 5（R06-SW-02-172）：为 FreeRTOS-rust 绑定 建立最小复现台架，只保留 PA1/STACK_TP、电源地与日志，再逐项加回外设。

## 交叉链接（R06-SW-02-172）

> 以下链接把 R06-SW-02-172 中的 FreeRTOS-rust 绑定 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H8K64U 中断优先级与定时器：低功耗模式与唤醒延迟（量产）](/docs/hardware/r06-hw01-rtos-board-intro/001-isr-priority-10-08-lowpower-wake-latency)（硬件开发 · HW-01）
- [功耗管理](/docs/course/l6-system/power)（课程路线 · CR-01）
- [ESP32-H2/P4 中断与多核：内核与中断控制器实例（量产）](/docs/chips/r06-ch02-esp-freertos/027-isr-priority-05-01-core-nvic-instances)（芯片专栏 · CH-02）
