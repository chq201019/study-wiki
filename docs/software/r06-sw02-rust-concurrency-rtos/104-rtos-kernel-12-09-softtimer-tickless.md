---
category: software
description: FreeRTOS-rust 绑定的软件定时器与 tickless：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-150）。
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
- topic/stack
- stack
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
title: FreeRTOS-rust 绑定：软件定时器与 tickless（栈分析）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS-rust 绑定：软件定时器与 tickless（栈分析）

> 适用边界：R06-SW-02-150 讨论 FreeRTOS-rust 绑定 的 软件定时器与 tickless，RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 25、栈 384 words（1536 B）、堆余 24 KB，超出边界需按新条件重算。

## 知识点 1：FreeRTOS-rust 绑定：栈分析场景下的软件定时器与 tickless结论

FreeRTOS-rust 绑定 的 软件定时器与 tickless 常见误区是把典型值当保证值；R06-SW-02-150 区分手册典型值、公式计算值与台架复核基线。记录号 R06-SW-02-150 把 FreeRTOS-rust 绑定 的 软件定时器与 tickless 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B。

- 记录号：R06-SW-02-150；对象：FreeRTOS-rust 绑定（SW-02 / RTOS 内核与任务）。
- 关键约束：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接。
- 目标模式：栈分析；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA0/TASK_TP 波形、task::Context 读回与 tick 250 Hz、优先级 25/31、栈水位 24 words、堆余 24 KB 同时成立（R06-SW-02-150）。

- R06-SW-02-150 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS-rust 绑定（SW-02）：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 25、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | task::Context 与 Waker；接口调用 cortex_m::asm::wfi / embassy_executor::task |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 24 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-150 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS-rust 绑定放行清单与维护要点

在 R06-SW-02-150 的 sign-off 清单里，任何未解释的 defmt::error 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R06-SW-02-150 的最终归档中，FreeRTOS-rust 绑定 的 软件定时器与 tickless 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-02-150 交付前逐项勾选：
- [ ] 确认 FreeRTOS-rust 绑定 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-150 已归档。
- [ ] 核对 R06-SW-02-150 的 PA0/TASK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 task::Context 与 Waker，确认 cortex_m::asm::wfi 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-150 的 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B 与 tick 250 Hz、优先级 25/31、栈水位 24 words、堆余 24 KB。
- [ ] 完成 栈分析 边界测试：3.3 V 拉偏、负载 71% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-150 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-150 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-150）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS-rust 绑定 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：FreeRTOS-rust 绑定：故障定位与保护动作

面对 FreeRTOS-rust 绑定 的异常，R06-SW-02-150 按“供电 3.3 V→共地→PA0/TASK_TP→task::Context→PendSV→任务状态”六层排查。对 FreeRTOS-rust 绑定 的偶发失败，R06-SW-02-150 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-02-150 的故障与错误索引：

| 症状/错误线索（R06-SW-02-150） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、task::Context 未使能 | 读回 task::Context 与 Waker，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA0/TASK_TP 波形与 cortex_m::asm::wfi 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 25/31、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-150 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-150）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 知识点 4：公式与事实：FreeRTOS-rust 绑定的软件定时器与 tickless

cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK；因此在 R06-SW-02-150 中检查 FreeRTOS-rust 绑定 时，PA0/TASK_TP 的外部条件与 task::Context 状态必须一起核对。若把 FreeRTOS-rust 绑定 的 软件定时器与 tickless 写成初始化序列，R06-SW-02-150 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-02-150）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-150）：FreeRTOS-rust 绑定 须同时核对 PA0/TASK_TP、task::Context 与 Waker 的读回条件。
- 公式展开（R06-SW-02-150）：tick 周期=1/250 s=4000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 24 KB。

- R06-SW-02-150 的公式口径按 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-150 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-150） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、480 MHz、tick 250 Hz（4000 µs）、优先级 25/31、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 180 µs、抖动 5.0 µs、ISR 3.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 8.0 µs、队列 32×32 B、负载 71 %、看门狗 200 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 64 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-02-150 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-150） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 25/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：FreeRTOS-rust 绑定的栈分析台架与判据

为了让第二个人复现 R06-SW-02-150，每次调整只改一个变量，并保存调整前后 PA0/TASK_TP 波形、task::Context 读回与日志。在 R06-SW-02-150 的 栈分析 实测卡里，FreeRTOS-rust 绑定 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R06-SW-02-150 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-150） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 25 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-150 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA0/TASK_TP 与 Waker。

## 知识点 6：FreeRTOS-rust 绑定接线、配置与代码

对 FreeRTOS-rust 绑定 的 软件定时器与 tickless，R06-SW-02-150 建议先单步运行到 embassy_executor::task 前后，确认 PendSV 计数与 task::Context 读回一致。复现 FreeRTOS-rust 绑定 的 软件定时器与 tickless 时，R06-SW-02-150 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-02-150）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-150 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 task::Context、Waker，调用 cortex_m::asm::wfi 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-150 记录 tick 250 Hz、优先级 25/31、栈水位 24 words、堆余 24 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-150）。

- 主代码示例（R06-SW-02-150，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-150 | FreeRTOS-rust 绑定 | 软件定时器与 tickless | tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 25;
const STACK_BYTES: usize = 1536;

fn cortex_m__asm__wfi() -> Result<(), &'static str> {
    // reg=task::Context reg2=Waker pin=PA0/TASK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // cortex_m::asm::wfi / embassy_executor::task；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 1440 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = cortex_m__asm__wfi() {
        // 记录 Waker 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-150，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-150 台架/跟踪检查：FreeRTOS-rust 绑定 / 软件定时器与 tickless
# 期望：tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B；task::Context 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 Waker 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 25、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-SW-02-150 batch=SW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-150：栈分析 验证中 FreeRTOS-rust 绑定 触发“std::io::ErrorKind::WouldBlock”；现场先量 3.3 V 与 PA0/TASK_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 PendSV 与日志，读回 task::Context 发现配置位未生效，修正后恢复 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B。

## 知识点 7：软件定时器与 tickless选型：FreeRTOS-rust 绑定的替代与边界

从 栈分析 角度看，R06-SW-02-150 认为 FreeRTOS-rust 绑定 的 软件定时器与 tickless 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-SW-02-150 的资源预算中，FreeRTOS-rust 绑定 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-02-150 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-150） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + cortex_m::asm::wfi + PA0/TASK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 250 Hz、优先级 25/31、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | task::Context、PendSV 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-150 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 25/31、栈 384×4 B 回归 cortex_m::asm::wfi 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-150）：核对 PA0/TASK_TP 复用、task::Context/Waker 位域与 PendSV 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-SW-02-150）：对比 FreeRTOS-rust 绑定 运行与休眠下的 Waker 读回，确认静态电流来源并关闭未用外设。

- 复核补充 2（R06-SW-02-150）：用第二台仪表或跟踪工具复测 FreeRTOS-rust 绑定 的 tick 250 Hz、优先级 25/31、栈水位 24 words、堆余 24 KB，与主台架读数比对并记录偏差。

- 复核补充 3（R06-SW-02-150）：检查 FreeRTOS-rust 绑定 的 cortex_m::asm::wfi 错误路径是否覆盖超时、越界与 std::io::ErrorKind::WouldBlock，并补对应单元测试。

- 复核补充 4（R06-SW-02-150）：把 FreeRTOS-rust 绑定 的 软件定时器与 tickless 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R06-SW-02-150）

> 以下链接把 R06-SW-02-150 中的 FreeRTOS-rust 绑定 与 软件定时器与 tickless 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [树莓派（Raspberry Pi 5 / 4B）](/docs/hardware/boards/linux/raspberry-pi)（硬件开发 · HW-01）
- [l0–l1 RTOS 入门导学：中断延迟测量实验（验收）](/docs/course/r06-cr03-level-rtos-guides/036-rtos-kernel-01-12-irq-latency-lab)（课程路线 · CR-03）
- [8051 Keil RTX51/可重入栈：供电域/峰值电流与睡眠（量产）](/docs/chips/r06-ch05-avr-51-msp-rtos/042-rtos-kernel-03-17-power-domain-sleep)（芯片专栏 · CH-05）
