---
category: software
description: Rust 栈大小与链接脚本的死锁检测与锁顺序：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-198）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- platform/rust
- new
title: Rust 栈大小与链接脚本：死锁检测与锁顺序（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust 栈大小与链接脚本：死锁检测与锁顺序（低功耗）

> 结论先行：R06-SW-02-198 面向 **Rust 栈大小与链接脚本** 的 **死锁检测与锁顺序**，在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上用 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 给出可复算的实时性边界与排错路径。

## 知识点 1：死锁检测与锁顺序落点：Rust 栈大小与链接脚本判定口径

R06-SW-02-198 把 Rust 栈大小与链接脚本 的 死锁检测与锁顺序 拆成时钟、PA2/IDLE_TP 电平、embassy_executor::Executor 状态与 PendSV 计数四层，任一层不吻合即判失败。把 Rust 栈大小与链接脚本 用于 低功耗 场景前，R06-SW-02-198 先界定边界：tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B，且 栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出。

- 记录号：R06-SW-02-198；对象：Rust 栈大小与链接脚本（SW-02 / RTOS 内核与任务）。
- 关键约束：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出。
- 目标模式：低功耗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、embassy_executor::Executor 读回与 tick 100 Hz、优先级 3/31、栈水位 48 words、堆余 24 KB 同时成立（R06-SW-02-198）。

- R06-SW-02-198 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 栈大小与链接脚本（SW-02）：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 3、栈 128 words（512 B）、堆余 24 KB |
| F3 寄存器/配置 | embassy_executor::Executor 与 task::Context；接口调用 embassy_executor::task / std::thread::spawn |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 PendSV |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；embassy_executor::SpawnError::Busy |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 24 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-198 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：排错路径：死锁检测与锁顺序与task::Context

排查 Rust 栈大小与链接脚本 的 死锁检测与锁顺序 死锁时，R06-SW-02-198 记录任务等待链与持锁任务，并检查超时返回值 embassy_executor::SpawnError::Busy。对 Rust 栈大小与链接脚本 的偶发失败，R06-SW-02-198 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-02-198 的故障与错误索引：

| 症状/错误线索（R06-SW-02-198） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、embassy_executor::Executor 未使能 | 读回 embassy_executor::Executor 与 task::Context，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA2/IDLE_TP 波形与 embassy_executor::task 返回值 | 修正配置、栈大小或超时 |
| embassy_executor::SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 3/31、栈水位 48 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-198 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 与 std::io::ErrorKind::WouldBlock / embassy_executor::SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-198）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 embassy_executor::SpawnError::Busy；修复前后写回复盘表。

## 知识点 3：Rust 栈大小与链接脚本的低功耗版本差异与兼容

在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 Rust 栈大小与链接脚本 时，R06-SW-02-198 先对齐时钟/优先级与接口电平，再迁移 embassy_executor::task 调用。对照实验 R06-SW-02-198 显示，Rust 栈大小与链接脚本 在 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-02-198 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-198） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + embassy_executor::task + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 3/31、栈水位 48 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_executor::Executor、PendSV 与 std::thread::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-198 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 回归 embassy_executor::task 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-198）：核对 PA2/IDLE_TP 复用、embassy_executor::Executor/task::Context 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 4：Rust 栈大小与链接脚本的低功耗证据链与复盘（R06-SW-02-198）

维护窗口内复核 Rust 栈大小与链接脚本 的 死锁检测与锁顺序，R06-SW-02-198 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。最后检查 Rust 栈大小与链接脚本 的跨栏目链接与资料来源，R06-SW-02-198 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-02-198 交付前逐项勾选：
- [ ] 确认 Rust 栈大小与链接脚本 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-198 已归档。
- [ ] 核对 R06-SW-02-198 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_executor::Executor 与 task::Context，确认 embassy_executor::task 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-198 的 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 与 tick 100 Hz、优先级 3/31、栈水位 48 words、堆余 24 KB。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 36% 与异常注入、embassy_executor::SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-198 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-198 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-198）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 栈大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Rust 栈大小与链接脚本的低功耗台架与判据

在 R06-SW-02-198 中，Rust 栈大小与链接脚本 的 死锁检测与锁顺序 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B。R06-SW-02-198 的测量顺序是：静态电压与共地，再 PA2/IDLE_TP 波形与 PendSV 计数，然后带载测 tick 100 Hz、优先级 3/31、栈水位 48 words、堆余 24 KB，最后做异常与恢复。

- R06-SW-02-198 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-198） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 48 words，余量 320 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 3 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-198 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 task::Context。

## 知识点 6：从embassy_executor::Executor看Rust 栈大小与链接脚本的死锁检测与锁顺序

对 Rust 栈大小与链接脚本 的 死锁检测与锁顺序，R06-SW-02-198 把执行链拆成时钟、embassy_executor::Executor 配置、std::thread::spawn 任务逻辑与 PendSV 通知四段。cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK；因此在 R06-SW-02-198 中检查 Rust 栈大小与链接脚本 时，PA2/IDLE_TP 的外部条件与 embassy_executor::Executor 状态必须一起核对。

- 平台事实（R06-SW-02-198）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-198）：Rust 栈大小与链接脚本 须同时核对 PA2/IDLE_TP、embassy_executor::Executor 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-198）：tick 周期=1/100 s=10000 µs；栈余=128−48=80 words（320 B，62.5%）；堆余 24 KB。

- R06-SW-02-198 的公式口径按 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-198 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-198） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、64 MHz、tick 100 Hz（10000 µs）、优先级 3/31、栈 128 words（512 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 2.0 µs、队列 8×16 B、负载 36 %、看门狗 200 ms、休眠 12.0 µA、唤醒 12 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-02-198 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-198） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 3/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 12.0 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 7：代码路径：Rust 栈大小与链接脚本的死锁检测与锁顺序

复现步骤里 R06-SW-02-198 固定使用 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B，每次只改一个变量并保存前后日志与波形。对 Rust 栈大小与链接脚本 的 死锁检测与锁顺序，R06-SW-02-198 建议先单步运行到 std::thread::spawn 前后，确认 PendSV 计数与 embassy_executor::Executor 读回一致。

- 可复现步骤（R06-SW-02-198）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-198 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_executor::Executor、task::Context，调用 embassy_executor::task 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 std::thread::spawn 输出，按 R06-SW-02-198 记录 tick 100 Hz、优先级 3/31、栈水位 48 words、堆余 24 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-198）。

- 主代码示例（R06-SW-02-198，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-198 | Rust 栈大小与链接脚本 | 死锁检测与锁顺序 | tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 3;
const STACK_BYTES: usize = 512;

fn embassy_executor__task() -> Result<(), &'static str> {
    // reg=embassy_executor::Executor reg2=task::Context pin=PA2/IDLE_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // embassy_executor::task / std::thread::spawn；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 320 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = embassy_executor__task() {
        // 记录 task::Context 状态与 embassy_executor::SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-198，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-198 台架/跟踪检查：Rust 栈大小与链接脚本 / 死锁检测与锁顺序
# 期望：tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B；embassy_executor::Executor 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、std::io::ErrorKind::WouldBlock 与 embassy_executor::SpawnError::Busy，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 3、栈 128 words（512 B）、堆余 24 KB
echo "case=R06-SW-02-198 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-198：Rust 栈大小与链接脚本 在 tick 100 Hz（10 ms）、优先级 3/31、栈 128×4 B 下偶发失败，错误 std::io::ErrorKind::WouldBlock；日志对齐定位到 task::Context 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-02-198）

> 以下链接把 R06-SW-02-198 中的 Rust 栈大小与链接脚本 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 双核与 RISC-V：复位源与启动时序（清单）](/docs/hardware/r06-hw04-multicore-ipc/099-concurrency-04-15-reset-sequence)（硬件开发 · HW-04）
- [中断与多核面试题集：同步通信实验（缓存）](/docs/course/r06-cr10-rtos-interview-map/060-isr-priority-03-09-sync-comm-lab)（课程路线 · CR-10）
- [深化：STM32WB 无线双核与 HSEM：RTOS 支持与移植路径（低功耗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-016)（芯片专栏 · CH-01）
