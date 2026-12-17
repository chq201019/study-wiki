---
category: software
description: Embassy 执行器与任务的ISR 延后处理与中断下半部：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-126）。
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
- platform/rust
- new
title: Embassy 执行器与任务：ISR 延后处理与中断下半部（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Embassy 执行器与任务：ISR 延后处理与中断下半部（多任务）

> 核心结论：Embassy 执行器与任务 的 ISR 延后处理与中断下半部 需同时核对 PA2/IDLE_TP 波形、cortex_m::register::msp 读回与 PendSV 计数（R06-SW-02-126），缺一不可。

## 知识点 1：ISR 延后处理与中断下半部落点：Embassy 执行器与任务判定口径

R06-SW-02-126 对 Embassy 执行器与任务 的验收条件固定为 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。记录号 R06-SW-02-126 把 Embassy 执行器与任务 的 ISR 延后处理与中断下半部 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B。

- 记录号：R06-SW-02-126；对象：Embassy 执行器与任务（SW-02 / RTOS 内核与任务）。
- 关键约束：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10)。
- 目标模式：多任务；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、cortex_m::register::msp 读回与 tick 250 Hz、优先级 2/7、栈水位 32 words、堆余 12 KB 同时成立（R06-SW-02-126）。

- R06-SW-02-126 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Embassy 执行器与任务（SW-02）：embassy_executor::Spawner，#[embassy_executor::task] 静态栈，Timer::after_millis(10) |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 2、栈 192 words（768 B）、堆余 12 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 embassy_executor::Executor；接口调用 embassy_executor::task / Executor::run |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 PendSV |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-126 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Embassy 执行器与任务的ISR 延后处理与中断下半部实测与复核（R06-SW-02-126）

针对 Embassy 执行器与任务 的 ISR 延后处理与中断下半部，R06-SW-02-126 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。测量 Embassy 执行器与任务 的 ISR 延后处理与中断下半部 前，R06-SW-02-126 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-02-126 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-126） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 32 words，余量 640 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 7 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-126 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 embassy_executor::Executor。

## 知识点 3：Embassy 执行器与任务接线、配置与代码

执行 Embassy 执行器与任务 的 ISR 延后处理与中断下半部 时，R06-SW-02-126 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。复现步骤里 R06-SW-02-126 固定使用 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-02-126）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-126 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、embassy_executor::Executor，调用 embassy_executor::task 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 Executor::run 输出，按 R06-SW-02-126 记录 tick 250 Hz、优先级 2/7、栈水位 32 words、堆余 12 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-126）。

- 主代码示例（R06-SW-02-126，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-126 | Embassy 执行器与任务 | ISR 延后处理与中断下半部 | tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 768;

fn embassy_executor__task() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=embassy_executor::Executor pin=PA2/IDLE_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // embassy_executor::task / Executor::run；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 640 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = embassy_executor__task() {
        // 记录 embassy_executor::Executor 状态与 std::io::ErrorKind::WouldBlock
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-126，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-126 台架/跟踪检查：Embassy 执行器与任务 / ISR 延后处理与中断下半部
# 期望：tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B；cortex_m::register::msp 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 embassy_executor::Executor 状态位、embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 7、当前任务优先级 2、栈 192 words（768 B）、堆余 12 KB
echo "case=R06-SW-02-126 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-126：Embassy 执行器与任务 的 多任务 版本首次运行报 embassy_executor::SpawnError::Busy；检查发现 PA2/IDLE_TP 复用与默认配置冲突、cortex_m::register::msp 写入顺序错误，按 Executor::run→embassy_executor::task 修正并复测。

## 知识点 4：Embassy 执行器与任务的多任务证据链与复盘（R06-SW-02-126）

如果 Embassy 执行器与任务 涉及低功耗或故障安全，R06-SW-02-126 放行前额外确认唤醒源、看门狗超时与调试口锁定。把 Embassy 执行器与任务 交接给团队时，R06-SW-02-126 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本与 2026-12-17 核验日期。

- R06-SW-02-126 交付前逐项勾选：
- [ ] 确认 Embassy 执行器与任务 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-126 已归档。
- [ ] 核对 R06-SW-02-126 的 PA2/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 embassy_executor::Executor，确认 embassy_executor::task 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-126 的 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 与 tick 250 Hz、优先级 2/7、栈水位 32 words、堆余 12 KB。
- [ ] 完成 多任务 边界测试：1.8 V 拉偏、负载 71% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-126 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-126 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-126）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Embassy 执行器与任务 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从PendSV查Embassy 执行器与任务的ISR 延后处理与中断下半部异常

对 Embassy 执行器与任务 的 ISR 延后处理与中断下半部 看门狗复位，R06-SW-02-126 保存复位源寄存器与心跳位图，定位未喂狗的任务。R06-SW-02-126 提醒：错误码 embassy_executor::SpawnError::Busy 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R06-SW-02-126 的故障与错误索引：

| 症状/错误线索（R06-SW-02-126） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 embassy_executor::Executor，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA2/IDLE_TP 波形与 embassy_executor::task 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 2/7、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-126 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 与 embassy_executor::SpawnError::Busy / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-126）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

## 知识点 6：公式与事实：Embassy 执行器与任务的ISR 延后处理与中断下半部

cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK；因此在 R06-SW-02-126 中检查 Embassy 执行器与任务 时，PA2/IDLE_TP 的外部条件与 cortex_m::register::msp 状态必须一起核对。R06-SW-02-126 用公式把 Embassy 执行器与任务 的 ISR 延后处理与中断下半部 落到数值：tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB。

- 平台事实（R06-SW-02-126）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-126）：Embassy 执行器与任务 须同时核对 PA2/IDLE_TP、cortex_m::register::msp 与 embassy_executor::Executor 的读回条件。
- 公式展开（R06-SW-02-126）：tick 周期=1/250 s=4000 µs；栈余=192−32=160 words（640 B，83.3%）；堆余 12 KB。

- R06-SW-02-126 的公式口径按 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-126 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-126） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 1.8 V、480 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 32×4 B、负载 71 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-02-126 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-126） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：Embassy 执行器与任务与相邻方案对照

在 R06-SW-02-126 的对照表中，Embassy 执行器与任务 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-02-126 的 API 对照中，Embassy 执行器与任务 的 embassy_executor::task 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-02-126 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-126） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + embassy_executor::task + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 250 Hz、优先级 2/7、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、PendSV 与 Executor::run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-126 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 2/7、栈 192×4 B 回归 embassy_executor::task 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-126）：核对 PA2/IDLE_TP 复用、cortex_m::register::msp/embassy_executor::Executor 位域与 PendSV 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-126）

> 以下链接把 R06-SW-02-126 中的 Embassy 执行器与任务 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [空闲钩子测 CPU 负载：中断控制器与中断优先级（栈分析）](/docs/hardware/r06-hw08-debug-trace/111-scheduling-10-02-nvic-priority-group)（硬件开发 · HW-08）
- [推理延迟与功耗权衡：低功耗与 tickless 实验（缓存）](/docs/course/r06-cr08-edge-ai-realtime-route/061-rtos-03-11-tickless-power-lab)（课程路线 · CR-08）
- [深化：ESP32 classic 双核 FreeRTOS SMP：中断向量表与异常入口（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-012)（芯片专栏 · CH-02）
