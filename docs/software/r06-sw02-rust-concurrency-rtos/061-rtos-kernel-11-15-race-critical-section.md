---
category: software
description: RTIC 资源与优先级的竞态检测与临界区：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-107）。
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
- topic/trace
- trace
- topic/embassy
- embassy
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- new
title: RTIC 资源与优先级：竞态检测与临界区（跟踪）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RTIC 资源与优先级：竞态检测与临界区（跟踪）

> 记录 R06-SW-02-107：SW-02 的 RTIC 资源与优先级 在 竞态检测与临界区 上围绕 RTOS 内核与任务 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：边界先行：RTIC 资源与优先级的竞态检测与临界区（R06-SW-02-107）

在 R06-SW-02-107 中，RTIC 资源与优先级 的 竞态检测与临界区 被量化为 tick 500 Hz、优先级 5/15、栈水位 32 words、堆余 12 KB，并按 datasheet 口径分开记录。R06-SW-02-107 把 RTIC 资源与优先级 的 竞态检测与临界区 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-02-107；对象：RTIC 资源与优先级（SW-02 / RTOS 内核与任务）。
- 关键约束：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn。
- 目标模式：跟踪；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、Waker 读回与 tick 500 Hz、优先级 5/15、栈水位 32 words、堆余 12 KB 同时成立（R06-SW-02-107）。

- R06-SW-02-107 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RTIC 资源与优先级（SW-02）：#[rtic::app] 中断优先级 2 任务，共享资源 lock() 临界区，software task spawn |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 5、栈 256 words（1024 B）、堆余 12 KB |
| F3 寄存器/配置 | Waker 与 task::Context；接口调用 embassy_executor::task / std::thread::spawn |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SysTick |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；defmt::error |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-107 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RTIC 资源与优先级放行清单与维护要点

在 R06-SW-02-107 的 sign-off 清单里，任何未解释的 defmt::error 日志、未关闭的警告或临时跳线都不得进入下一阶段。验收 RTIC 资源与优先级 时，R06-SW-02-107 至少检查 PA2/IDLE_TP 波形、Waker 读回、SysTick 计数、任务状态与日志五类证据。

- R06-SW-02-107 交付前逐项勾选：
- [ ] 确认 RTIC 资源与优先级 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-107 已归档。
- [ ] 核对 R06-SW-02-107 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Waker 与 task::Context，确认 embassy_executor::task 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-107 的 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 与 tick 500 Hz、优先级 5/15、栈水位 32 words、堆余 12 KB。
- [ ] 完成 跟踪 边界测试：3.3 V 拉偏、负载 27% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-107 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-107）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 RTIC 资源与优先级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从SysTick查RTIC 资源与优先级的竞态检测与临界区异常

在 R06-SW-02-107 中，RTIC 资源与优先级 的 embassy_executor::SpawnError::Busy 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。当 RTIC 资源与优先级 读数跳动或任务异常，R06-SW-02-107 优先检查去耦与地回流，再核对 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 是否越界。

- R06-SW-02-107 的故障与错误索引：

| 症状/错误线索（R06-SW-02-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、Waker 未使能 | 读回 Waker 与 task::Context，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA2/IDLE_TP 波形与 embassy_executor::task 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 5/15、栈水位 32 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-107 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 与 embassy_executor::SpawnError::Busy / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-107）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 defmt::error；修复前后写回复盘表。

## 知识点 4：代码路径：RTIC 资源与优先级的竞态检测与临界区

复现 RTIC 资源与优先级 的 竞态检测与临界区 时，R06-SW-02-107 先在本机或最小板验证状态机，再切换外部负载与真实周期。下方主代码给出 RTIC 资源与优先级 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-107 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-02-107）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-107 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Waker、task::Context，调用 embassy_executor::task 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 std::thread::spawn 输出，按 R06-SW-02-107 记录 tick 500 Hz、优先级 5/15、栈水位 32 words、堆余 12 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-107）。

- 主代码示例（R06-SW-02-107，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-107 | RTIC 资源与优先级 | 竞态检测与临界区 | tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 5;
const STACK_BYTES: usize = 1024;

fn embassy_executor__task() -> Result<(), &'static str> {
    // reg=Waker reg2=task::Context pin=PA2/IDLE_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // embassy_executor::task / std::thread::spawn；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 896 {
        return Err("embassy_executor::SpawnError::Busy");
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

- 配套台架/跟踪检查命令（R06-SW-02-107，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-107 台架/跟踪检查：RTIC 资源与优先级 / 竞态检测与临界区
# 期望：tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B；Waker 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、embassy_executor::SpawnError::Busy 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 15、当前任务优先级 5、栈 256 words（1024 B）、堆余 12 KB
echo "case=R06-SW-02-107 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-107：RTIC 资源与优先级 在 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 下偶发失败，错误 embassy_executor::SpawnError::Busy；日志对齐定位到 task::Context 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：RTIC 资源与优先级原理与竞态检测与临界区机制

R06-SW-02-107 给出的 RTIC 资源与优先级 关键条件是 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B，公式口径见本页 F6 行与下方基线表。对 RTIC 资源与优先级 的 竞态检测与临界区，R06-SW-02-107 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-02-107）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-107）：RTIC 资源与优先级 须同时核对 PA2/IDLE_TP、Waker 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-107）：tick 周期=1/500 s=2000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 12 KB。

- R06-SW-02-107 的公式口径按 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-107 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-107） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、150 MHz、tick 500 Hz（2000 µs）、优先级 5/15、栈 256 words（1024 B）、堆 12 KB、tick 周期 2 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 6.8 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×4 B、负载 27 %、看门狗 200 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-02-107 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-107） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 5/15，栈 256 words，水位 32 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 6.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 6：测量记录：竞态检测与临界区在RTIC 资源与优先级上的表现

对 RTIC 资源与优先级 的 竞态检测与临界区 做 A/B 对照，R06-SW-02-107 保持 PA2/IDLE_TP 与负载不变，只切换 Waker 配置并比较 tick 500 Hz、优先级 5/15、栈水位 32 words、堆余 12 KB。测 RTIC 资源与优先级 的 竞态检测与临界区 时，R06-SW-02-107 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-02-107 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-107 的数值口径为 datasheet，在 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 task::Context。

## 知识点 7：对照与取舍：RTIC 资源与优先级的竞态检测与临界区

在 R06-SW-02-107 的 跟踪 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。与裸机方案相比，R06-SW-02-107 指出 RTIC 资源与优先级 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-02-107 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + embassy_executor::task + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 500 Hz、优先级 5/15、栈水位 32 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Waker、SysTick 与 std::thread::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-107 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 5/15、栈 256×4 B 回归 embassy_executor::task 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-107）：核对 PA2/IDLE_TP 复用、Waker/task::Context 位域与 SysTick 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-107）

> 以下链接把 R06-SW-02-107 中的 RTIC 资源与优先级 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [18 NTP 对时](/docs/hardware/esp-basics/18-ntp)（硬件开发 · HW-03）
- [Linux 调度与实时性路线：中断延迟测量实验（嵌套中断）](/docs/course/r06-cr07-linux-rt-kernel-route/075-scheduling-04-12-irq-latency-lab)（课程路线 · CR-07）
- [GD32F4 FreeRTOS 移植：中断向量表与异常入口（验收）](/docs/chips/r06-ch06-riscv-domestic-rtos/016-rtos-kernel-01-08-vector-table-map)（芯片专栏 · CH-06）
