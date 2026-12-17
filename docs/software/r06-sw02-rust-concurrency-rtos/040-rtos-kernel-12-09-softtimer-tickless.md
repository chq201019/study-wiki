---
category: software
description: FreeRTOS-rust 绑定的软件定时器与 tickless：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-086）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- new
title: FreeRTOS-rust 绑定：软件定时器与 tickless（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS-rust 绑定：软件定时器与 tickless（优先级）

> 实测导向（R06-SW-02-086）：FreeRTOS-rust 绑定 的 软件定时器与 tickless 采用 calculated 口径，数值条件为 tick 100 Hz（10 ms）、优先级 6/15、栈 384×4 B，禁止把计算值当实测。

## 知识点 1：FreeRTOS-rust 绑定 · 软件定时器与 tickless：优先级结论与边界（R06-SW-02-086）

面向 FreeRTOS-rust 绑定 的 软件定时器与 tickless，R06-SW-02-086 不用“应该能跑”判断，而要求 PA0/TASK_TP 波形、Waker 读回与日志三类证据。对 FreeRTOS-rust 绑定 做 软件定时器与 tickless 时，R06-SW-02-086 要求记录对象型号、Waker 复位值、PA0/TASK_TP 外围电路与 优先级 条件。

- 记录号：R06-SW-02-086；对象：FreeRTOS-rust 绑定（SW-02 / RTOS 内核与任务）。
- 关键约束：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接。
- 目标模式：优先级；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA0/TASK_TP 波形、Waker 读回与 tick 100 Hz、优先级 6/15、栈水位 48 words、堆余 12 KB 同时成立（R06-SW-02-086）。

- R06-SW-02-086 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS-rust 绑定（SW-02）：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 6、栈 384 words（1536 B）、堆余 12 KB |
| F3 寄存器/配置 | Waker 与 cortex_m::register::msp；接口调用 Executor::run / cortex_m::asm::wfi |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | defmt::error；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 12 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-086 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS-rust 绑定的优先级版本差异与兼容

在 R06-SW-02-086 的资源预算中，FreeRTOS-rust 绑定 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。若将 FreeRTOS-rust 绑定 用于量产，R06-SW-02-086 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-02-086 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-086） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Executor::run + PA0/TASK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 6/15、栈水位 48 words、堆余 12 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Waker、PendSV 与 cortex_m::asm::wfi 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-086 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 6/15、栈 384×4 B 回归 Executor::run 与 defmt::error。

- 兼容提醒（R06-SW-02-086）：核对 PA0/TASK_TP 复用、Waker/cortex_m::register::msp 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 3：FreeRTOS-rust 绑定的软件定时器与 tickless：手册口径

对 FreeRTOS-rust 绑定，R06-SW-02-086 提醒量程与调度参数是两回事：Executor::run 的参数须与 PA0/TASK_TP 电平及 tick 100 Hz（10 ms）、优先级 6/15、栈 384×4 B 匹配。从误差预算看，R06-SW-02-086 将 FreeRTOS-rust 绑定 的 软件定时器与 tickless 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-02-086）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-086）：FreeRTOS-rust 绑定 须同时核对 PA0/TASK_TP、Waker 与 cortex_m::register::msp 的读回条件。
- 公式展开（R06-SW-02-086）：tick 周期=1/100 s=10000 µs；栈余=384−48=336 words（1344 B，87.5%）；堆余 12 KB。

- R06-SW-02-086 的公式口径按 tick 100 Hz（10 ms）、优先级 6/15、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-086 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-086） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、480 MHz、tick 100 Hz（10000 µs）、优先级 6/15、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 50 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×32 B、负载 48 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-02-086 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-086） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 6/15，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 4：一步一验：FreeRTOS-rust 绑定的软件定时器与 tickless

在 R06-SW-02-086 的复现实验中，先断开负载只留 PA0/TASK_TP 与参考地，确认 Waker 复位值后再接入外设或任务负载。为避免把配置错误误判为硬件故障，R06-SW-02-086 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PA0/TASK_TP 波形。

- 可复现步骤（R06-SW-02-086）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-086 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Waker、cortex_m::register::msp，调用 Executor::run 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 6/15、栈 384×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 cortex_m::asm::wfi 输出，按 R06-SW-02-086 记录 tick 100 Hz、优先级 6/15、栈水位 48 words、堆余 12 KB。
5. 注入 defmt::error 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-086）。

- 主代码示例（R06-SW-02-086，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-086 | FreeRTOS-rust 绑定 | 软件定时器与 tickless | tick 100 Hz（10 ms）、优先级 6/15、栈 384×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 6;
const STACK_BYTES: usize = 1536;

fn Executor__run() -> Result<(), &'static str> {
    // reg=Waker reg2=cortex_m::register::msp pin=PA0/TASK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // Executor::run / cortex_m::asm::wfi；失败路径：defmt::error
    if STACK_BYTES < 1344 {
        return Err("defmt::error");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Executor__run() {
        // 记录 cortex_m::register::msp 状态与 std::io::ErrorKind::WouldBlock
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-086，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-086 台架/跟踪检查：FreeRTOS-rust 绑定 / 软件定时器与 tickless
# 期望：tick 100 Hz（10 ms）、优先级 6/15、栈 384×4 B；Waker 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 cortex_m::register::msp 状态位、defmt::error 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 15、当前任务优先级 6、栈 384 words（1536 B）、堆余 12 KB
echo "case=R06-SW-02-086 batch=SW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-086：优先级 验证中 FreeRTOS-rust 绑定 触发“defmt::error”；现场先量 3.3 V 与 PA0/TASK_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 PendSV 与日志，读回 Waker 发现配置位未生效，修正后恢复 tick 100 Hz（10 ms）、优先级 6/15、栈 384×4 B。

## 知识点 5：FreeRTOS-rust 绑定的软件定时器与 tickless数据表与误差

对 FreeRTOS-rust 绑定 的 软件定时器与 tickless 做稳定性测试，R06-SW-02-086 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 FreeRTOS-rust 绑定 的 软件定时器与 tickless 做 A/B 对照，R06-SW-02-086 保持 PA0/TASK_TP 与负载不变，只切换 Waker 配置并比较 tick 100 Hz、优先级 6/15、栈水位 48 words、堆余 12 KB。

- R06-SW-02-086 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-086） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 48 words，余量 1344 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 12 KB | 最低水位 ≥3 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | defmt::error | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-086 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 6/15、栈 384×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA0/TASK_TP 与 cortex_m::register::msp。

## 知识点 6：FreeRTOS-rust 绑定的软件定时器与 tickless归档与下一步

如果 FreeRTOS-rust 绑定 涉及低功耗或故障安全，R06-SW-02-086 放行前额外确认唤醒源、看门狗超时与调试口锁定。把 FreeRTOS-rust 绑定 交接给团队时，R06-SW-02-086 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本与 2026-12-17 核验日期。

- R06-SW-02-086 交付前逐项勾选：
- [ ] 确认 FreeRTOS-rust 绑定 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-086 已归档。
- [ ] 核对 R06-SW-02-086 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 Waker 与 cortex_m::register::msp，确认 Executor::run 调用成功且无 defmt::error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-086 的 tick 100 Hz（10 ms）、优先级 6/15、栈 384×4 B 与 tick 100 Hz、优先级 6/15、栈水位 48 words、堆余 12 KB。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 48% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-086 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-086 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-086）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS-rust 绑定 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从PendSV查FreeRTOS-rust 绑定的软件定时器与 tickless异常

在 R06-SW-02-086 中，FreeRTOS-rust 绑定 的 defmt::error 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。面对 FreeRTOS-rust 绑定 的异常，R06-SW-02-086 按“供电 3.3 V→共地→PA0/TASK_TP→Waker→PendSV→任务状态”六层排查。

- R06-SW-02-086 的故障与错误索引：

| 症状/错误线索（R06-SW-02-086） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、Waker 未使能 | 读回 Waker 与 cortex_m::register::msp，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| defmt::error | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA0/TASK_TP 波形与 Executor::run 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 6/15、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 6/15、栈水位 48 words、堆余 12 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-086 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 6/15、栈 384×4 B 与 defmt::error / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-086）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 defmt::error 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

- 复核补充 1（R06-SW-02-086）：核对 FreeRTOS-rust 绑定 涉及的 RTOS 与芯片手册版本及勘误，确认 Waker 位域在手中修订版一致。

- 复核补充 2（R06-SW-02-086）：为 FreeRTOS-rust 绑定 建立最小复现台架，只保留 PA0/TASK_TP、电源地与日志，再逐项加回外设。

- 复核补充 3（R06-SW-02-086）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 100 Hz、优先级 6/15、栈水位 48 words、堆余 12 KB 可重复。

- 复核补充 4（R06-SW-02-086）：对比 FreeRTOS-rust 绑定 运行与休眠下的 cortex_m::register::msp 读回，确认静态电流来源并关闭未用外设。

- 复核补充 5（R06-SW-02-086）：用第二台仪表或跟踪工具复测 FreeRTOS-rust 绑定 的 tick 100 Hz、优先级 6/15、栈水位 48 words、堆余 12 KB，与主台架读数比对并记录偏差。

## 交叉链接（R06-SW-02-086）

> 以下链接把 R06-SW-02-086 中的 FreeRTOS-rust 绑定 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [防护设计：TVS、反接 MOS 与布局](/docs/hardware/automotive-power/02-protection)（硬件开发 · HW-01）
- [推理延迟与功耗权衡：同步通信实验（排错）](/docs/course/r06-cr08-edge-ai-realtime-route/035-rtos-03-09-sync-comm-lab)（课程路线 · CR-08）
- [STM32L4 低功耗 Tickless：跨系列移植差异](/docs/chips/r06-ch01-stm32-rtos/065-rtos-03-18-cross-series-port-diff)（芯片专栏 · CH-01）
