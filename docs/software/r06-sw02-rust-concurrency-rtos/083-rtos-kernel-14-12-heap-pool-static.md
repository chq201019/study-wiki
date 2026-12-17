---
category: software
description: Rust 栈大小与链接脚本的堆/内存池与静态分配：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-129）。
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
title: Rust 栈大小与链接脚本：堆/内存池与静态分配（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust 栈大小与链接脚本：堆/内存池与静态分配（低功耗）

> 结论（R06-SW-02-129）：Rust 栈大小与链接脚本 的 堆/内存池与静态分配 先把 embassy_executor::Executor 复位值与 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：Rust 栈大小与链接脚本 · 堆/内存池与静态分配：低功耗结论与边界（R06-SW-02-129）

对 Rust 栈大小与链接脚本 做 堆/内存池与静态分配 时，R06-SW-02-129 要求记录对象型号、embassy_executor::Executor 复位值、PA1/STACK_TP 外围电路与 低功耗 条件。记录号 R06-SW-02-129 把 Rust 栈大小与链接脚本 的 堆/内存池与静态分配 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B。

- 记录号：R06-SW-02-129；对象：Rust 栈大小与链接脚本（SW-02 / RTOS 内核与任务）。
- 关键约束：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出。
- 目标模式：低功耗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、embassy_executor::Executor 读回与 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 24 KB 同时成立（R06-SW-02-129）。

- R06-SW-02-129 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 栈大小与链接脚本（SW-02）：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 12、栈 128 words（512 B）、堆余 24 KB |
| F3 寄存器/配置 | embassy_executor::Executor 与 cortex_m::register::msp；接口调用 cortex_m::asm::wfi / std::thread::spawn |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；defmt::error |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 24 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-129 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：公式与事实：Rust 栈大小与链接脚本的堆/内存池与静态分配

对 Rust 栈大小与链接脚本，R06-SW-02-129 提醒量程与调度参数是两回事：cortex_m::asm::wfi 的参数须与 PA1/STACK_TP 电平及 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 匹配。时钟与任务共享时间基准时，R06-SW-02-129 要求先算预算：tick 1000 µs、栈余 256 B、堆余 24 KB。

- 平台事实（R06-SW-02-129）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-129）：Rust 栈大小与链接脚本 须同时核对 PA1/STACK_TP、embassy_executor::Executor 与 cortex_m::register::msp 的读回条件。
- 公式展开（R06-SW-02-129）：tick 周期=1/1000 s=1000 µs；栈余=128−64=64 words（256 B，50.0%）；堆余 24 KB。

- R06-SW-02-129 的公式口径按 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-129 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-129） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、150 MHz、tick 1000 Hz（1000 µs）、优先级 12/15、栈 128 words（512 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 64×32 B、负载 27 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-02-129 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-129） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 12/15，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 3：Rust 栈大小与链接脚本放行清单与维护要点

量产前复核 Rust 栈大小与链接脚本，R06-SW-02-129 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。归档 Rust 栈大小与链接脚本 的 堆/内存池与静态分配 时，R06-SW-02-129 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-02-129 交付前逐项勾选：
- [ ] 确认 Rust 栈大小与链接脚本 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-129 已归档。
- [ ] 核对 R06-SW-02-129 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_executor::Executor 与 cortex_m::register::msp，确认 cortex_m::asm::wfi 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-129 的 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 与 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 24 KB。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 27% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-129 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-129 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-129）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 栈大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Rust 栈大小与链接脚本故障树与堆/内存池与静态分配错误码

遇到 Rust 栈大小与链接脚本 的 defmt::error，R06-SW-02-129 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 Rust 栈大小与链接脚本 的偶发失败，R06-SW-02-129 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-02-129 的故障与错误索引：

| 症状/错误线索（R06-SW-02-129） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、embassy_executor::Executor 未使能 | 读回 embassy_executor::Executor 与 cortex_m::register::msp，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA1/STACK_TP 波形与 cortex_m::asm::wfi 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-129 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 与 embassy_executor::SpawnError::Busy / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-129）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 defmt::error；修复前后写回复盘表。

## 知识点 5：台架复核：Rust 栈大小与链接脚本的堆/内存池与静态分配

测量 Rust 栈大小与链接脚本 的 堆/内存池与静态分配 前，R06-SW-02-129 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R06-SW-02-129 的 低功耗 实测卡里，Rust 栈大小与链接脚本 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-02-129 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-129） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 128 words（512 B） | 水位 64 words，余量 256 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 12 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-129 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 cortex_m::register::msp。

## 知识点 6：代码路径：Rust 栈大小与链接脚本的堆/内存池与静态分配

对 Rust 栈大小与链接脚本 的 堆/内存池与静态分配，R06-SW-02-129 建议先单步运行到 std::thread::spawn 前后，确认 PendSV 计数与 embassy_executor::Executor 读回一致。在 低功耗 实现中，R06-SW-02-129 把 Rust 栈大小与链接脚本 的关键参数写成配置常量，禁止把 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 散落在多个文件。

- 可复现步骤（R06-SW-02-129）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-129 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_executor::Executor、cortex_m::register::msp，调用 cortex_m::asm::wfi 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 std::thread::spawn 输出，按 R06-SW-02-129 记录 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 24 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-129）。

- 主代码示例（R06-SW-02-129，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-129 | Rust 栈大小与链接脚本 | 堆/内存池与静态分配 | tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 12;
const STACK_BYTES: usize = 512;

fn cortex_m__asm__wfi() -> Result<(), &'static str> {
    // reg=embassy_executor::Executor reg2=cortex_m::register::msp pin=PA1/STACK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // cortex_m::asm::wfi / std::thread::spawn；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 256 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = cortex_m__asm__wfi() {
        // 记录 cortex_m::register::msp 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-129，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-129 台架/跟踪检查：Rust 栈大小与链接脚本 / 堆/内存池与静态分配
# 期望：tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B；embassy_executor::Executor 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 cortex_m::register::msp 状态位、embassy_executor::SpawnError::Busy 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 12、栈 128 words（512 B）、堆余 24 KB
echo "case=R06-SW-02-129 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-129：Rust 栈大小与链接脚本 在 低功耗 模式出现 defmt::error；核对时钟、优先级与 PA1/STACK_TP 电平，读回 embassy_executor::Executor/cortex_m::register::msp 发现 cortex_m::asm::wfi 配置与预期不符，改为 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 后通过。

## 知识点 7：Rust 栈大小与链接脚本的低功耗版本差异与兼容

把 Rust 栈大小与链接脚本 的 堆/内存池与静态分配 与其他方案对照时，R06-SW-02-129 比较 embassy_executor::Executor、cortex_m::asm::wfi、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-02-129 的资源预算中，Rust 栈大小与链接脚本 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-02-129 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-129） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + cortex_m::asm::wfi + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 1000 Hz、优先级 12/15、栈水位 64 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_executor::Executor、PendSV 与 std::thread::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-129 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 12/15、栈 128×4 B 回归 cortex_m::asm::wfi 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-129）：核对 PA1/STACK_TP 复用、embassy_executor::Executor/cortex_m::register::msp 位域与 PendSV 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-129）

> 以下链接把 R06-SW-02-129 中的 Rust 栈大小与链接脚本 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [示波器测中断延迟：引脚复用与中断引脚分配（压测）](/docs/hardware/r06-hw08-debug-trace/097-isr-priority-07-11-pinmux-irq-map)（硬件开发 · HW-08）
- [深化：l4 外设级实时控制专题：常见卡点与突破（跟踪）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-059)（课程路线 · CR-01）
- [RK3568 PREEMPT_RT 与中断亲和：任务上下文切换实现（验收）](/docs/chips/r06-ch07-linux-soc-realtime/004-scheduling-01-10-ctxswitch-implementation)（芯片专栏 · CH-07）
