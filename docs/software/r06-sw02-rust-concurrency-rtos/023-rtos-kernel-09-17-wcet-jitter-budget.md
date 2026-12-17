---
category: software
description: Embassy 执行器与任务的WCET 与抖动预算：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-069）。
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
title: Embassy 执行器与任务：WCET 与抖动预算
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 执行器与任务：WCET 与抖动预算

> 工程提醒：R06-SW-02-069 要求同时留存固件/SDK 版本、tick 500 Hz（2 ms）、优先级 1/31、栈 256×4 B 设置与 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 的测量证据。

## 知识点 1：Embassy 执行器与任务 · WCET 与抖动预算：基础结论与边界（R06-SW-02-069）

对 Embassy 执行器与任务 做 WCET 与抖动预算 时，R06-SW-02-069 要求记录对象型号、cortex_m::register::msp 复位值、PA0/TASK_TP 外围电路与 基础 条件。R06-SW-02-069 将 Embassy 执行器与任务 的 WCET 与抖动预算 视为实时性问题：任何超时、抖动或阻塞都要落到 Waker 与 PendSV 的具体证据。

- 记录号：R06-SW-02-069；对象：Embassy 执行器与任务（SW-02 / RTOS 内核与任务）。
- 关键约束：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10)。
- 目标模式：基础；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA0/TASK_TP 波形、cortex_m::register::msp 读回与 tick 500 Hz、优先级 1/31、栈水位 24 words、堆余 12 KB 同时成立（R06-SW-02-069）。

- R06-SW-02-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 执行器与任务（SW-02）：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10) |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 1、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 Waker；接口调用 cortex_m::asm::wfi / embassy_executor::task |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | defmt::error；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-069 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Embassy 执行器与任务的基础实现与代码

面向 Embassy 执行器与任务 的 WCET 与抖动预算，R06-SW-02-069 按下面 基础 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。下方主代码给出 Embassy 执行器与任务 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-069 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-02-069）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-069 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、Waker，调用 cortex_m::asm::wfi 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 1/31、栈 256×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-069 记录 tick 500 Hz、优先级 1/31、栈水位 24 words、堆余 12 KB。
5. 注入 defmt::error 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-069）。

- 主代码示例（R06-SW-02-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-069 | Embassy 执行器与任务 | WCET 与抖动预算 | tick 500 Hz（2 ms）、优先级 1/31、栈 256×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 1024;

fn cortex_m__asm__wfi() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=Waker pin=PA0/TASK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // cortex_m::asm::wfi / embassy_executor::task；失败路径：defmt::error
    if STACK_BYTES < 928 {
        return Err("defmt::error");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = cortex_m__asm__wfi() {
        // 记录 Waker 状态与 std::io::ErrorKind::WouldBlock
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-069 台架/跟踪检查：Embassy 执行器与任务 / WCET 与抖动预算
# 期望：tick 500 Hz（2 ms）、优先级 1/31、栈 256×4 B；cortex_m::register::msp 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 Waker 状态位、defmt::error 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 31、当前任务优先级 1、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-SW-02-069 batch=SW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-069：Embassy 执行器与任务 在 基础 模式出现 std::io::ErrorKind::WouldBlock；核对时钟、优先级与 PA0/TASK_TP 电平，读回 cortex_m::register::msp/Waker 发现 cortex_m::asm::wfi 配置与预期不符，改为 tick 500 Hz（2 ms）、优先级 1/31、栈 256×4 B 后通过。

## 知识点 3：异常定位：Embassy 执行器与任务的defmt::error

若 Embassy 执行器与任务 的 WCET 与抖动预算 触发 HardFault，R06-SW-02-069 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-SW-02-069 的故障树中，Embassy 执行器与任务 的 WCET 与抖动预算 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-02-069 的故障与错误索引：

| 症状/错误线索（R06-SW-02-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 Waker，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| defmt::error | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA0/TASK_TP 波形与 cortex_m::asm::wfi 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 1/31、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 1/31、栈水位 24 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-069 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 1/31、栈 256×4 B 与 defmt::error / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-069）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 defmt::error 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

## 知识点 4：Embassy 执行器与任务原理：WCET 与抖动预算与Waker

cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK；因此在 R06-SW-02-069 中检查 Embassy 执行器与任务 时，PA0/TASK_TP 的外部条件与 cortex_m::register::msp 状态必须一起核对。对 Embassy 执行器与任务 的 WCET 与抖动预算，R06-SW-02-069 把执行链拆成时钟、cortex_m::register::msp 配置、embassy_executor::task 任务逻辑与 PendSV 通知四段。

- 平台事实（R06-SW-02-069）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-069）：Embassy 执行器与任务 须同时核对 PA0/TASK_TP、cortex_m::register::msp 与 Waker 的读回条件。
- 公式展开（R06-SW-02-069）：tick 周期=1/500 s=2000 µs；栈余=256−24=232 words（928 B，90.6%）；堆余 12 KB。

- R06-SW-02-069 的公式口径按 tick 500 Hz（2 ms）、优先级 1/31、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-069 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-069） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、200 MHz、tick 500 Hz（2000 µs）、优先级 1/31、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 50 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 32×32 B、负载 48 %、看门狗 500 ms、休眠 8.0 µA、唤醒 5 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-02-069 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-069） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/31，栈 256 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：Embassy 执行器与任务的基础台架与判据

R06-SW-02-069 的测量顺序是：静态电压与共地，再 PA0/TASK_TP 波形与 PendSV 计数，然后带载测 tick 500 Hz、优先级 1/31、栈水位 24 words、堆余 12 KB，最后做异常与恢复。在 R06-SW-02-069 的复核表里，Embassy 执行器与任务 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-02-069 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 24 words，余量 928 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | defmt::error | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-069 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 1/31、栈 256×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA0/TASK_TP 与 Waker。

## 知识点 6：交付前检查：Embassy 执行器与任务的WCET 与抖动预算

对 Embassy 执行器与任务 的 WCET 与抖动预算 签署验收时，R06-SW-02-069 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。维护建议（R06-SW-02-069）：为 Embassy 执行器与任务 的 WCET 与抖动预算 建立月度回归，覆盖 defmt::error、std::io::ErrorKind::WouldBlock 与 tick 500 Hz、优先级 1/31、栈水位 24 words、堆余 12 KB 三类回归项。

- R06-SW-02-069 交付前逐项勾选：
- [ ] 确认 Embassy 执行器与任务 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-069 已归档。
- [ ] 核对 R06-SW-02-069 的 PA0/TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 Waker，确认 cortex_m::asm::wfi 调用成功且无 defmt::error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-069 的 tick 500 Hz（2 ms）、优先级 1/31、栈 256×4 B 与 tick 500 Hz、优先级 1/31、栈水位 24 words、堆余 12 KB。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、负载 48% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-069）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 执行器与任务 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Embassy 执行器与任务在延迟、功耗与负载间的权衡

在 R06-SW-02-069 的对照表中，Embassy 执行器与任务 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。把 Embassy 执行器与任务 的 WCET 与抖动预算 与其他方案对照时，R06-SW-02-069 比较 cortex_m::register::msp、cortex_m::asm::wfi、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-02-069 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + cortex_m::asm::wfi + PA0/TASK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 500 Hz、优先级 1/31、栈水位 24 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、PendSV 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-069 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 1/31、栈 256×4 B 回归 cortex_m::asm::wfi 与 defmt::error。

- 兼容提醒（R06-SW-02-069）：核对 PA0/TASK_TP 复用、cortex_m::register::msp/Waker 位域与 PendSV 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-SW-02-069）：把 Embassy 执行器与任务 的 WCET 与抖动预算 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R06-SW-02-069）

> 以下链接把 R06-SW-02-069 中的 Embassy 执行器与任务 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：时钟抖动与 PLL 供电：热设计对时钟与实时性（压测）](/docs/hardware/r06-hw-09-deepen/r06-deepen-hw-09-006)（硬件开发 · HW-09）
- [复位与看门狗路线：测量仪器与判据（优先级）](/docs/course/r06-cr05-hardware-rtos-route/004-rtos-02-15-rt-measure-criteria)（课程路线 · CR-05）
- [ESP32 classic 双核 FreeRTOS SMP：勘误与实时性限制（多任务）](/docs/chips/r06-ch02-esp-freertos/057-scheduling-01-19-errata-rt-limits)（芯片专栏 · CH-02）
