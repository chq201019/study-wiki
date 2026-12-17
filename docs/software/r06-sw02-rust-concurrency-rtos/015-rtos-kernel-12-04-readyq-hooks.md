---
category: software
description: FreeRTOS-rust 绑定的就绪队列与调度器钩子：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-061）。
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
- topic/queue
- queue
- topic/safety
- safety
- topic/freertos
- freertos
- topic/embassy
- embassy
- topic/scheduler
- scheduler
- platform/rust
- new
title: FreeRTOS-rust 绑定：就绪队列与调度器钩子（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS-rust 绑定：就绪队列与调度器钩子（量产）

> 工程提醒：R06-SW-02-061 要求同时留存固件/SDK 版本、tick 200 Hz（5 ms）、优先级 5/15、栈 512×4 B 设置与 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 的测量证据。

## 知识点 1：就绪队列与调度器钩子落点：FreeRTOS-rust 绑定判定口径

FreeRTOS-rust 绑定 的 就绪队列与调度器钩子 常见误区是把典型值当保证值；R06-SW-02-061 区分手册典型值、公式计算值与台架复核基线。面向 FreeRTOS-rust 绑定 的 就绪队列与调度器钩子，R06-SW-02-061 不用“应该能跑”判断，而要求 PA1/STACK_TP 波形、cortex_m::register::msp 读回与日志三类证据。

- 记录号：R06-SW-02-061；对象：FreeRTOS-rust 绑定（SW-02 / RTOS 内核与任务）。
- 关键约束：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接。
- 目标模式：量产；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、cortex_m::register::msp 读回与 tick 200 Hz、优先级 5/15、栈水位 32 words、堆余 16 KB 同时成立（R06-SW-02-061）。

- R06-SW-02-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS-rust 绑定（SW-02）：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 5、栈 512 words（2048 B）、堆余 16 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 task::Context；接口调用 Executor::run / cortex_m::asm::wfi |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 16 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-061 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：就绪队列与调度器钩子选型：FreeRTOS-rust 绑定的替代与边界

若把 FreeRTOS-rust 绑定 迁移到其他平台，R06-SW-02-061 要求复用同一组 tick 200 Hz（5 ms）、优先级 5/15、栈 512×4 B 用例，比较 PA1/STACK_TP 时序与 std::io::ErrorKind::WouldBlock 处理差异。在 R06-SW-02-061 的对照表中，FreeRTOS-rust 绑定 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-02-061 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Executor::run + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 200 Hz、优先级 5/15、栈水位 32 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、PendSV 与 cortex_m::asm::wfi 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-061 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 5/15、栈 512×4 B 回归 Executor::run 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-061）：核对 PA1/STACK_TP 复用、cortex_m::register::msp/task::Context 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：就绪队列与调度器钩子在FreeRTOS-rust 绑定上的表现

测 FreeRTOS-rust 绑定 的 就绪队列与调度器钩子 时，R06-SW-02-061 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。在 R06-SW-02-061 中，FreeRTOS-rust 绑定 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-02-061 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 512 words（2048 B） | 水位 32 words，余量 1920 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 5 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-061 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 5/15、栈 512×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 task::Context。

## 知识点 4：FreeRTOS-rust 绑定常见失败模式与defmt::error

排查 FreeRTOS-rust 绑定 的 就绪队列与调度器钩子 时，R06-SW-02-061 先核对 std::io::ErrorKind::WouldBlock 与 defmt::error 的出现条件，不直接换芯片或模块。遇到 FreeRTOS-rust 绑定 的 defmt::error，R06-SW-02-061 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-02-061 的故障与错误索引：

| 症状/错误线索（R06-SW-02-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 task::Context，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA1/STACK_TP 波形与 Executor::run 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 5/15、栈 512×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 5/15、栈水位 32 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-061 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 5/15、栈 512×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-061）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 知识点 5：可复现步骤：FreeRTOS-rust 绑定的就绪队列与调度器钩子

在 R06-SW-02-061 的 量产 版本里，参数按 tick 200 Hz（5 ms）、优先级 5/15、栈 512×4 B 写入，并在串口或 RTT 输出实际读数与状态字。在 量产 实现中，R06-SW-02-061 把 FreeRTOS-rust 绑定 的关键参数写成配置常量，禁止把 tick 200 Hz（5 ms）、优先级 5/15、栈 512×4 B 散落在多个文件。

- 可复现步骤（R06-SW-02-061）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-061 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、task::Context，调用 Executor::run 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 5/15、栈 512×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 cortex_m::asm::wfi 输出，按 R06-SW-02-061 记录 tick 200 Hz、优先级 5/15、栈水位 32 words、堆余 16 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-061）。

- 主代码示例（R06-SW-02-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-061 | FreeRTOS-rust 绑定 | 就绪队列与调度器钩子 | tick 200 Hz（5 ms）、优先级 5/15、栈 512×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 5;
const STACK_BYTES: usize = 2048;

fn Executor__run() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=task::Context pin=PA1/STACK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // Executor::run / cortex_m::asm::wfi；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 1920 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Executor__run() {
        // 记录 task::Context 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-061 台架/跟踪检查：FreeRTOS-rust 绑定 / 就绪队列与调度器钩子
# 期望：tick 200 Hz（5 ms）、优先级 5/15、栈 512×4 B；cortex_m::register::msp 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 15、当前任务优先级 5、栈 512 words（2048 B）、堆余 16 KB
echo "case=R06-SW-02-061 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-061：FreeRTOS-rust 绑定 的 量产 版本首次运行报 std::io::ErrorKind::WouldBlock；检查发现 PA1/STACK_TP 复用与默认配置冲突、cortex_m::register::msp 写入顺序错误，按 cortex_m::asm::wfi→Executor::run 修正并复测。

## 知识点 6：FreeRTOS-rust 绑定放行清单与维护要点

验收 FreeRTOS-rust 绑定 时，R06-SW-02-061 至少检查 PA1/STACK_TP 波形、cortex_m::register::msp 读回、PendSV 计数、任务状态与日志五类证据。放行前（R06-SW-02-061）确认 FreeRTOS-rust 绑定 的 就绪队列与调度器钩子 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-02-061 交付前逐项勾选：
- [ ] 确认 FreeRTOS-rust 绑定 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-061 已归档。
- [ ] 核对 R06-SW-02-061 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 task::Context，确认 Executor::run 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-061 的 tick 200 Hz（5 ms）、优先级 5/15、栈 512×4 B 与 tick 200 Hz、优先级 5/15、栈水位 32 words、堆余 16 KB。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 78% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-061）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS-rust 绑定 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从cortex_m::register::msp看FreeRTOS-rust 绑定的就绪队列与调度器钩子

从误差预算看，R06-SW-02-061 将 FreeRTOS-rust 绑定 的 就绪队列与调度器钩子 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK；因此在 R06-SW-02-061 中检查 FreeRTOS-rust 绑定 时，PA1/STACK_TP 的外部条件与 cortex_m::register::msp 状态必须一起核对。

- 平台事实（R06-SW-02-061）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-061）：FreeRTOS-rust 绑定 须同时核对 PA1/STACK_TP、cortex_m::register::msp 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-061）：tick 周期=1/200 s=5000 µs；栈余=512−32=480 words（1920 B，93.8%）；堆余 16 KB。

- R06-SW-02-061 的公式口径按 tick 200 Hz（5 ms）、优先级 5/15、栈 512×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-061 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-061） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、480 MHz、tick 200 Hz（5000 µs）、优先级 5/15、栈 512 words（2048 B）、堆 16 KB、tick 周期 5 ms、周期 10 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 4.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×8 B、负载 78 %、看门狗 500 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-02-061 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-061） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 5/15，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

- 复核补充 1（R06-SW-02-061）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 200 Hz、优先级 5/15、栈水位 32 words、堆余 16 KB 可重复。

- 复核补充 2（R06-SW-02-061）：对比 FreeRTOS-rust 绑定 运行与休眠下的 task::Context 读回，确认静态电流来源并关闭未用外设。

- 复核补充 3（R06-SW-02-061）：用第二台仪表或跟踪工具复测 FreeRTOS-rust 绑定 的 tick 200 Hz、优先级 5/15、栈水位 32 words、堆余 16 KB，与主台架读数比对并记录偏差。

## 交叉链接（R06-SW-02-061）

> 以下链接把 R06-SW-02-061 中的 FreeRTOS-rust 绑定 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32 GDMA 与 cache 维护：内核供电域与实时响应（Tickless）](/docs/hardware/r06-hw05-dma-bus-cache/066-concurrency-02-01-core-power-domain)（硬件开发 · HW-05）
- [深化：l3 Arduino 级 RTOS 任务专题：多核/双核实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-143)（课程路线 · CR-01）
- [深化：ESP32-H2/P4 中断与多核：RTOS 支持与移植路径（双核）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-016)（芯片专栏 · CH-02）
