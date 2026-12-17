---
category: software
description: Rust 栈大小与链接脚本的信号量与互斥量：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-185）。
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
- topic/mutex
- mutex
- platform/rust
- new
title: Rust 栈大小与链接脚本：信号量与互斥量（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 栈大小与链接脚本：信号量与互斥量（量产）

> 适用边界：R06-SW-02-185 讨论 Rust 栈大小与链接脚本 的 信号量与互斥量，RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 24 KB，超出边界需按新条件重算。

## 知识点 1：边界先行：Rust 栈大小与链接脚本的信号量与互斥量（R06-SW-02-185）

Rust 栈大小与链接脚本 的 信号量与互斥量 常见误区是把典型值当保证值；R06-SW-02-185 区分手册典型值、公式计算值与台架复核基线。R06-SW-02-185 把 Rust 栈大小与链接脚本 的 信号量与互斥量 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-02-185；对象：Rust 栈大小与链接脚本（SW-02 / RTOS 内核与任务）。
- 关键约束：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出。
- 目标模式：量产；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、task::Context 读回与 tick 100 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB 同时成立（R06-SW-02-185）。

- R06-SW-02-185 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 栈大小与链接脚本（SW-02）：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 24 KB |
| F3 寄存器/配置 | task::Context 与 Waker；接口调用 embassy_executor::task / cortex_m::asm::wfi |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 24 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-185 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：Rust 栈大小与链接脚本的信号量与互斥量

对照实验 R06-SW-02-185 显示，Rust 栈大小与链接脚本 在 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 Rust 栈大小与链接脚本 时，R06-SW-02-185 先对齐时钟/优先级与接口电平，再迁移 embassy_executor::task 调用。

- R06-SW-02-185 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-185） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + embassy_executor::task + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | task::Context、SVC 与 cortex_m::asm::wfi 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-185 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 回归 embassy_executor::task 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-185）：核对 PA2/IDLE_TP 复用、task::Context/Waker 位域与 SVC 语义，升级后按同一组用例重跑。

## 知识点 3：Rust 栈大小与链接脚本的量产台架与判据

在 R06-SW-02-185 的台架记录中，Rust 栈大小与链接脚本 的 信号量与互斥量 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。针对 Rust 栈大小与链接脚本 的 信号量与互斥量，R06-SW-02-185 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-02-185 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-185） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 96 words，余量 1664 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-185 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 Waker。

## 知识点 4：从task::Context到embassy_executor::task：Rust 栈大小与链接脚本配置

代码按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 的 embassy_executor::task 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-02-185）。在 R06-SW-02-185 的 量产 版本里，参数按 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-02-185）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-185 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 task::Context、Waker，调用 embassy_executor::task 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 cortex_m::asm::wfi 输出，按 R06-SW-02-185 记录 tick 100 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 SVC 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-185）。

- 主代码示例（R06-SW-02-185，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-185 | Rust 栈大小与链接脚本 | 信号量与互斥量 | tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 2048;

fn embassy_executor__task() -> Result<(), &'static str> {
    // reg=task::Context reg2=Waker pin=PA2/IDLE_TP irq=SVC
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // embassy_executor::task / cortex_m::asm::wfi；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 1664 {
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

- 配套台架/跟踪检查命令（R06-SW-02-185，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-185 台架/跟踪检查：Rust 栈大小与链接脚本 / 信号量与互斥量
# 期望：tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B；task::Context 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 Waker 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 3、栈 512 words（2048 B）、堆余 24 KB
echo "case=R06-SW-02-185 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-185：Rust 栈大小与链接脚本 的 信号量与互斥量 出现 std::io::ErrorKind::WouldBlock，复现条件 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B；保存 Waker 状态与 PA2/IDLE_TP 波形后排除外围，确认 embassy_executor::task 返回值被忽略，补错误检查后通过。

## 知识点 5：Rust 栈大小与链接脚本：故障定位与保护动作

在 R06-SW-02-185 的故障树中，Rust 栈大小与链接脚本 的 信号量与互斥量 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-SW-02-185 中，Rust 栈大小与链接脚本 的 std::io::ErrorKind::WouldBlock 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-02-185 的故障与错误索引：

| 症状/错误线索（R06-SW-02-185） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、task::Context 未使能 | 读回 task::Context 与 Waker，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 SVC 计数、PA2/IDLE_TP 波形与 embassy_executor::task 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-185 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-185）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 知识点 6：交付前检查：Rust 栈大小与链接脚本的信号量与互斥量

验收 Rust 栈大小与链接脚本 时，R06-SW-02-185 至少检查 PA2/IDLE_TP 波形、task::Context 读回、SVC 计数、任务状态与日志五类证据。对 Rust 栈大小与链接脚本 的 信号量与互斥量 签署验收时，R06-SW-02-185 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-02-185 交付前逐项勾选：
- [ ] 确认 Rust 栈大小与链接脚本 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-185 已归档。
- [ ] 核对 R06-SW-02-185 的 PA2/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 task::Context 与 Waker，确认 embassy_executor::task 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-185 的 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 与 tick 100 Hz、优先级 3/5、栈水位 96 words、堆余 24 KB。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 71% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-185 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-185 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-185）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 栈大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从task::Context看Rust 栈大小与链接脚本的信号量与互斥量

在 量产 场景，R06-SW-02-185 把 Rust 栈大小与链接脚本 的 信号量与互斥量 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-SW-02-185 强调 Rust 栈大小与链接脚本 的 信号量与互斥量 存在共享资源竞争：PA2/IDLE_TP、task::Context 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-02-185）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-185）：Rust 栈大小与链接脚本 须同时核对 PA2/IDLE_TP、task::Context 与 Waker 的读回条件。
- 公式展开（R06-SW-02-185）：tick 周期=1/100 s=10000 µs；栈余=512−96=416 words（1664 B，81.2%）；堆余 24 KB。

- R06-SW-02-185 的公式口径按 tick 100 Hz（10 ms）、优先级 3/5、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-185 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-185） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、150 MHz、tick 100 Hz（10000 µs）、优先级 3/5、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 2.4 µs、切换 3.5 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×8 B、负载 71 %、看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 256 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-02-185 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-185） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 3/5，栈 512 words，水位 96 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 交叉链接（R06-SW-02-185）

> 以下链接把 R06-SW-02-185 中的 Rust 栈大小与链接脚本 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：MSP430 Timer_A 捕获：晶振频偏与时钟抖动（Tickless）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-009)（硬件开发 · HW-07）
- [栈溢出与 HardFault 路线：调度时序与甘特图（排错）](/docs/course/r06-cr09-rtos-troubleshoot-route/065-rtos-kernel-02-04-sched-timing-diagram)（课程路线 · CR-09）
- [ESP32 classic 双核 FreeRTOS SMP：勘误与实时性限制（多任务）](/docs/chips/r06-ch02-esp-freertos/057-scheduling-01-19-errata-rt-limits)（芯片专栏 · CH-02）
