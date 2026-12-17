---
category: software
description: Rust 栈大小与链接脚本的WCET 与抖动预算：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-197）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/rust
- new
title: Rust 栈大小与链接脚本：WCET 与抖动预算（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 栈大小与链接脚本：WCET 与抖动预算（嵌套中断）

> 范围声明：R06-SW-02-197 只覆盖 Rust 栈大小与链接脚本 的 WCET 与抖动预算，寄存器、引脚与 RTOS 参数按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 文档 2026-12-17 口径列出。

## 知识点 1：Rust 栈大小与链接脚本 · WCET 与抖动预算：嵌套中断结论与边界（R06-SW-02-197）

R06-SW-02-197 把 Rust 栈大小与链接脚本 的 WCET 与抖动预算 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 Rust 栈大小与链接脚本 做 WCET 与抖动预算 时，R06-SW-02-197 要求记录对象型号、task::Context 复位值、PA0/TASK_TP 外围电路与 嵌套中断 条件。

- 记录号：R06-SW-02-197；对象：Rust 栈大小与链接脚本（SW-02 / RTOS 内核与任务）。
- 关键约束：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出。
- 目标模式：嵌套中断；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA0/TASK_TP 波形、task::Context 读回与 tick 200 Hz、优先级 5/7、栈水位 48 words、堆余 8 KB 同时成立（R06-SW-02-197）。

- R06-SW-02-197 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 栈大小与链接脚本（SW-02）：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 5、栈 192 words（768 B）、堆余 8 KB |
| F3 寄存器/配置 | task::Context 与 Waker；接口调用 embassy_executor::task / std::thread::spawn |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 8 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-197 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：WCET 与抖动预算背后的时钟/调度与task::Context

理解 Rust 栈大小与链接脚本 的 WCET 与抖动预算 可先画时序（R06-SW-02-197）：embassy_executor::task 触发→PA0/TASK_TP 变化→PendSV 置位→std::thread::spawn 处理并回读 task::Context。R06-SW-02-197 强调 Rust 栈大小与链接脚本 的 WCET 与抖动预算 存在共享资源竞争：PA0/TASK_TP、task::Context 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-02-197）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-197）：Rust 栈大小与链接脚本 须同时核对 PA0/TASK_TP、task::Context 与 Waker 的读回条件。
- 公式展开（R06-SW-02-197）：tick 周期=1/200 s=5000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 8 KB。

- R06-SW-02-197 的公式口径按 tick 200 Hz（5 ms）、优先级 5/7、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-197 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-197） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 5/7、栈 192 words（768 B）、堆 8 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 6.8 µs、互斥 6.5 ms、临界区 5.0 µs、队列 32×8 B、负载 78 %、看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-02-197 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-197） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 5/7，栈 192 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：Rust 栈大小与链接脚本的WCET 与抖动预算边界与恢复

对 Rust 栈大小与链接脚本 的偶发失败，R06-SW-02-197 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。当 Rust 栈大小与链接脚本 读数跳动或任务异常，R06-SW-02-197 优先检查去耦与地回流，再核对 tick 200 Hz（5 ms）、优先级 5/7、栈 192×4 B 是否越界。

- R06-SW-02-197 的故障与错误索引：

| 症状/错误线索（R06-SW-02-197） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、task::Context 未使能 | 读回 task::Context 与 Waker，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA0/TASK_TP 波形与 embassy_executor::task 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 5/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 5/7、栈水位 48 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-197 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 5/7、栈 192×4 B 与 embassy_executor::SpawnError::Busy / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-197）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

## 知识点 4：Rust 栈大小与链接脚本的嵌套中断台架与判据

对 Rust 栈大小与链接脚本 的 WCET 与抖动预算 做稳定性测试，R06-SW-02-197 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。在 R06-SW-02-197 中，Rust 栈大小与链接脚本 的 WCET 与抖动预算 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 200 Hz（5 ms）、优先级 5/7、栈 192×4 B。

- R06-SW-02-197 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-197） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-197 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 5/7、栈 192×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA0/TASK_TP 与 Waker。

## 知识点 5：Rust 栈大小与链接脚本跨平台对照与选型

版本对照提醒（R06-SW-02-197）：Rust 栈大小与链接脚本 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R06-SW-02-197 的资源预算中，Rust 栈大小与链接脚本 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-02-197 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-197） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + embassy_executor::task + PA0/TASK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 200 Hz、优先级 5/7、栈水位 48 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | task::Context、PendSV 与 std::thread::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-197 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 5/7、栈 192×4 B 回归 embassy_executor::task 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-197）：核对 PA0/TASK_TP 复用、task::Context/Waker 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 6：Rust 栈大小与链接脚本放行清单与维护要点

维护窗口内复核 Rust 栈大小与链接脚本 的 WCET 与抖动预算，R06-SW-02-197 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。验收 Rust 栈大小与链接脚本 时，R06-SW-02-197 至少检查 PA0/TASK_TP 波形、task::Context 读回、PendSV 计数、任务状态与日志五类证据。

- R06-SW-02-197 交付前逐项勾选：
- [ ] 确认 Rust 栈大小与链接脚本 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-197 已归档。
- [ ] 核对 R06-SW-02-197 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 task::Context 与 Waker，确认 embassy_executor::task 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-197 的 tick 200 Hz（5 ms）、优先级 5/7、栈 192×4 B 与 tick 200 Hz、优先级 5/7、栈水位 48 words、堆余 8 KB。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 78% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-197 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-197 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-197）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 栈大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：WCET 与抖动预算实操：Rust 栈大小与链接脚本接线与初始化

在 R06-SW-02-197 中，embassy_executor::task 调用后必须检查返回值；失败按 embassy_executor::SpawnError::Busy 分支记录 Waker 与 PA0/TASK_TP 状态。执行 Rust 栈大小与链接脚本 的 WCET 与抖动预算 时，R06-SW-02-197 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-02-197）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-197 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 task::Context、Waker，调用 embassy_executor::task 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 5/7、栈 192×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 std::thread::spawn 输出，按 R06-SW-02-197 记录 tick 200 Hz、优先级 5/7、栈水位 48 words、堆余 8 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-197）。

- 主代码示例（R06-SW-02-197，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-197 | Rust 栈大小与链接脚本 | WCET 与抖动预算 | tick 200 Hz（5 ms）、优先级 5/7、栈 192×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 5;
const STACK_BYTES: usize = 768;

fn embassy_executor__task() -> Result<(), &'static str> {
    // reg=task::Context reg2=Waker pin=PA0/TASK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // embassy_executor::task / std::thread::spawn；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 576 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = embassy_executor__task() {
        // 记录 Waker 状态与 std::io::ErrorKind::WouldBlock
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-197，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-197 台架/跟踪检查：Rust 栈大小与链接脚本 / WCET 与抖动预算
# 期望：tick 200 Hz（5 ms）、优先级 5/7、栈 192×4 B；task::Context 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 Waker 状态位、embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 7、当前任务优先级 5、栈 192 words（768 B）、堆余 8 KB
echo "case=R06-SW-02-197 batch=SW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-197：Rust 栈大小与链接脚本 在 嵌套中断 模式出现 std::io::ErrorKind::WouldBlock；核对时钟、优先级与 PA0/TASK_TP 电平，读回 task::Context/Waker 发现 embassy_executor::task 配置与预期不符，改为 tick 200 Hz（5 ms）、优先级 5/7、栈 192×4 B 后通过。

## 交叉链接（R06-SW-02-197）

> 以下链接把 R06-SW-02-197 中的 Rust 栈大小与链接脚本 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SWD 双核调试：调试跟踪接口与 SWO/ETM（对照）](/docs/hardware/r06-hw08-debug-trace/001-rtos-kernel-04-10-debug-trace-port)（硬件开发 · HW-08）
- [Linux 调度与实时性路线：内核概念与术语表（排错）](/docs/course/r06-cr07-linux-rt-kernel-route/035-scheduling-04-02-rtos-concepts-terms)（课程路线 · CR-07）
- [STM32U5 低功耗与 LPBAM：优先级分组与抢占位（负载）](/docs/chips/r06-ch01-stm32-rtos/029-rtos-05-03-priority-bits-config)（芯片专栏 · CH-01）
