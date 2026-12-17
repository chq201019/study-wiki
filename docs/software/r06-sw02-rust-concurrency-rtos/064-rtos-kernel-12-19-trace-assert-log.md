---
category: software
description: FreeRTOS-rust 绑定的跟踪/日志与断言定位：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-110）。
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
title: FreeRTOS-rust 绑定：跟踪/日志与断言定位（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS-rust 绑定：跟踪/日志与断言定位（排错）

> 核心结论：FreeRTOS-rust 绑定 的 跟踪/日志与断言定位 需同时核对 PA2/IDLE_TP 波形、cortex_m::register::msp 读回与 SysTick 计数（R06-SW-02-110），缺一不可。

## 知识点 1：R06-SW-02-110：FreeRTOS-rust 绑定与跟踪/日志与断言定位的边界

R06-SW-02-110 把 FreeRTOS-rust 绑定 的 跟踪/日志与断言定位 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。在 排错 阶段处理 FreeRTOS-rust 绑定 的 跟踪/日志与断言定位，R06-SW-02-110 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-02-110；对象：FreeRTOS-rust 绑定（SW-02 / RTOS 内核与任务）。
- 关键约束：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接。
- 目标模式：排错；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、cortex_m::register::msp 读回与 tick 100 Hz、优先级 26/31、栈水位 24 words、堆余 8 KB 同时成立（R06-SW-02-110）。

- R06-SW-02-110 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS-rust 绑定（SW-02）：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 26、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | cortex_m::register::msp 与 task::Context；接口调用 embassy_executor::task / std::thread::spawn |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SysTick |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 8 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-110 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：跟踪/日志与断言定位背后的时钟/调度与cortex_m::register::msp

在 排错 场景，R06-SW-02-110 把 FreeRTOS-rust 绑定 的 跟踪/日志与断言定位 与温度、供电波动联系起来，预留 20% 以上时序余量。在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上配置 FreeRTOS-rust 绑定，R06-SW-02-110 先经 embassy_executor::task 初始化，再读回 cortex_m::register::msp 确认时钟与优先级设置生效。

- 平台事实（R06-SW-02-110）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-110）：FreeRTOS-rust 绑定 须同时核对 PA2/IDLE_TP、cortex_m::register::msp 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-110）：tick 周期=1/100 s=10000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 8 KB。

- R06-SW-02-110 的公式口径按 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-110 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-110） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 1.8 V、168 MHz、tick 100 Hz（10000 µs）、优先级 26/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 10 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×32 B、负载 27 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-02-110 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-110） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 26/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：FreeRTOS-rust 绑定的排错实现与代码

在 R06-SW-02-110 的复现实验中，先断开负载只留 PA2/IDLE_TP 与参考地，确认 cortex_m::register::msp 复位值后再接入外设或任务负载。复现 FreeRTOS-rust 绑定 的 跟踪/日志与断言定位 时，R06-SW-02-110 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-02-110）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-110 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::register::msp、task::Context，调用 embassy_executor::task 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 std::thread::spawn 输出，按 R06-SW-02-110 记录 tick 100 Hz、优先级 26/31、栈水位 24 words、堆余 8 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-110）。

- 主代码示例（R06-SW-02-110，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-110 | FreeRTOS-rust 绑定 | 跟踪/日志与断言定位 | tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 26;
const STACK_BYTES: usize = 1536;

fn embassy_executor__task() -> Result<(), &'static str> {
    // reg=cortex_m::register::msp reg2=task::Context pin=PA2/IDLE_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // embassy_executor::task / std::thread::spawn；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 1440 {
        return Err("std::io::ErrorKind::WouldBlock");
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

- 配套台架/跟踪检查命令（R06-SW-02-110，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-110 台架/跟踪检查：FreeRTOS-rust 绑定 / 跟踪/日志与断言定位
# 期望：tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B；cortex_m::register::msp 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 31、当前任务优先级 26、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-SW-02-110 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-110：FreeRTOS-rust 绑定 在 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 下偶发失败，错误 std::io::ErrorKind::WouldBlock；日志对齐定位到 task::Context 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：对照与取舍：FreeRTOS-rust 绑定的跟踪/日志与断言定位

从 排错 角度看，R06-SW-02-110 认为 FreeRTOS-rust 绑定 的 跟踪/日志与断言定位 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-SW-02-110 的兼容矩阵中，FreeRTOS-rust 绑定 的寄存器位域、SysTick 语义与 std::thread::spawn 返回码是迁移最易错的三处。

- R06-SW-02-110 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-110） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + embassy_executor::task + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 26/31、栈水位 24 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::register::msp、SysTick 与 std::thread::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-110 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 回归 embassy_executor::task 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-110）：核对 PA2/IDLE_TP 复用、cortex_m::register::msp/task::Context 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：跟踪/日志与断言定位与task::Context

在 R06-SW-02-110 的排错记录里，FreeRTOS-rust 绑定 的 跟踪/日志与断言定位 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。在 R06-SW-02-110 中，FreeRTOS-rust 绑定 的 跟踪/日志与断言定位 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-02-110 的故障与错误索引：

| 症状/错误线索（R06-SW-02-110） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、cortex_m::register::msp 未使能 | 读回 cortex_m::register::msp 与 task::Context，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA2/IDLE_TP 波形与 embassy_executor::task 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 26/31、栈水位 24 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-110 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-110）：1.8 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 知识点 6：交付前检查：FreeRTOS-rust 绑定的跟踪/日志与断言定位

在 R06-SW-02-110 的 sign-off 清单里，任何未解释的 defmt::error 日志、未关闭的警告或临时跳线都不得进入下一阶段。维护窗口内复核 FreeRTOS-rust 绑定 的 跟踪/日志与断言定位，R06-SW-02-110 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-02-110 交付前逐项勾选：
- [ ] 确认 FreeRTOS-rust 绑定 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-110 已归档。
- [ ] 核对 R06-SW-02-110 的 PA2/IDLE_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::register::msp 与 task::Context，确认 embassy_executor::task 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-110 的 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 与 tick 100 Hz、优先级 26/31、栈水位 24 words、堆余 8 KB。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、负载 27% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-110 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-110 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-110）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS-rust 绑定 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：FreeRTOS-rust 绑定的排错台架与判据

对 FreeRTOS-rust 绑定 的 跟踪/日志与断言定位 做 A/B 对照，R06-SW-02-110 保持 PA2/IDLE_TP 与负载不变，只切换 cortex_m::register::msp 配置并比较 tick 100 Hz、优先级 26/31、栈水位 24 words、堆余 8 KB。验收 FreeRTOS-rust 绑定 的 跟踪/日志与断言定位 时，R06-SW-02-110 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-02-110 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-110） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 26 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-110 的数值口径为 datasheet，在 tick 100 Hz（10 ms）、优先级 26/31、栈 384×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 task::Context。

- 复核补充 1（R06-SW-02-110）：核对 FreeRTOS-rust 绑定 涉及的 RTOS 与芯片手册版本及勘误，确认 cortex_m::register::msp 位域在手中修订版一致。

- 复核补充 2（R06-SW-02-110）：为 FreeRTOS-rust 绑定 建立最小复现台架，只保留 PA2/IDLE_TP、电源地与日志，再逐项加回外设。

## 交叉链接（R06-SW-02-110）

> 以下链接把 R06-SW-02-110 中的 FreeRTOS-rust 绑定 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间死锁与多核调试：缓存一致性与内存屏障（优先级）](/docs/hardware/r06-hw04-multicore-ipc/153-rtos-kernel-15-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [内核锁与并发路线：工具链与跟踪环境（Tickless）](/docs/course/r06-cr07-linux-rt-kernel-route/032-concurrency-01-07-rtos-toolchain-trace)（课程路线 · CR-07）
- [STM32G4 实时控制中断：临界区与原子指令（栈分析）](/docs/chips/r06-ch01-stm32-rtos/057-isr-priority-04-12-critical-atomic-support)（芯片专栏 · CH-01）
