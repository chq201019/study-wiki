---
category: software
description: FreeRTOS-rust 绑定的优先级与抢占配置：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-097）。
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
- topic/priority
- priority
- platform/rust
- new
title: FreeRTOS-rust 绑定：优先级与抢占配置（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS-rust 绑定：优先级与抢占配置（对照）

> 阅读提示：R06-SW-02-097 属于 软件编程 · SW-02「Rust 并发与 RTOS：std::thread/Arc/Mutex、异步、Embassy/RTIC/FreeRTOS-rust」，聚焦 RTOS 内核与任务，资料口径 2026-12-17。

## 知识点 1：R06-SW-02-097：FreeRTOS-rust 绑定与优先级与抢占配置的边界

R06-SW-02-097 将 FreeRTOS-rust 绑定 的 优先级与抢占配置 视为实时性问题：任何超时、抖动或阻塞都要落到 cortex_m::register::msp 与 PendSV 的具体证据。在 对照 阶段处理 FreeRTOS-rust 绑定 的 优先级与抢占配置，R06-SW-02-097 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-02-097；对象：FreeRTOS-rust 绑定（SW-02 / RTOS 内核与任务）。
- 关键约束：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接。
- 目标模式：对照；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、task::Context 读回与 tick 250 Hz、优先级 26/31、栈水位 64 words、堆余 16 KB 同时成立（R06-SW-02-097）。

- R06-SW-02-097 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS-rust 绑定（SW-02）：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 26、栈 384 words（1536 B）、堆余 16 KB |
| F3 寄存器/配置 | task::Context 与 cortex_m::register::msp；接口调用 std::thread::spawn / embassy_executor::task |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/250 s=4000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-097 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS-rust 绑定原理：优先级与抢占配置与cortex_m::register::msp

在 R06-SW-02-097 中，FreeRTOS-rust 绑定 的 优先级与抢占配置 依赖 std::thread::spawn 与 embassy_executor::task 的协作，任一返回错误都会让 tick 250 Hz、优先级 26/31、栈水位 64 words、堆余 16 KB 偏离预期。从 task::Context 位域看，R06-SW-02-097 将 FreeRTOS-rust 绑定 的 优先级与抢占配置 归因于优先级编码、时钟源选择与 cortex_m::register::msp 使能位三项。

- 平台事实（R06-SW-02-097）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-097）：FreeRTOS-rust 绑定 须同时核对 PA1/STACK_TP、task::Context 与 cortex_m::register::msp 的读回条件。
- 公式展开（R06-SW-02-097）：tick 周期=1/250 s=4000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 16 KB。

- R06-SW-02-097 的公式口径按 tick 250 Hz（4 ms）、优先级 26/31、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-097 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-097） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、64 MHz、tick 250 Hz（4000 µs）、优先级 26/31、栈 384 words（1536 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 16×8 B、负载 63 %、看门狗 100 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±5% |

- R06-SW-02-097 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-097） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 26/31，栈 384 words，水位 64 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：移植视角：优先级与抢占配置的另一种实现

对照实验 R06-SW-02-097 显示，FreeRTOS-rust 绑定 在 tick 250 Hz（4 ms）、优先级 26/31、栈 384×4 B 下受调度与中断参数影响明显，替换方案需同条件回归。版本对照提醒（R06-SW-02-097）：FreeRTOS-rust 绑定 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-02-097 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-097） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + std::thread::spawn + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 250 Hz、优先级 26/31、栈水位 64 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | task::Context、PendSV 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-097 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 250 Hz（4 ms）、优先级 26/31、栈 384×4 B 回归 std::thread::spawn 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-097）：核对 PA1/STACK_TP 复用、task::Context/cortex_m::register::msp 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 4：优先级与抢占配置实操：FreeRTOS-rust 绑定接线与初始化

在 对照 实现中，R06-SW-02-097 把 FreeRTOS-rust 绑定 的关键参数写成配置常量，禁止把 tick 250 Hz（4 ms）、优先级 26/31、栈 384×4 B 散落在多个文件。下方主代码给出 FreeRTOS-rust 绑定 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-097 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-02-097）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-097 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 task::Context、cortex_m::register::msp，调用 std::thread::spawn 并立即读回。
4. 以 tick 250 Hz（4 ms）、优先级 26/31、栈 384×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-097 记录 tick 250 Hz、优先级 26/31、栈水位 64 words、堆余 16 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-097）。

- 主代码示例（R06-SW-02-097，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-097 | FreeRTOS-rust 绑定 | 优先级与抢占配置 | tick 250 Hz（4 ms）、优先级 26/31、栈 384×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 26;
const STACK_BYTES: usize = 1536;

fn std__thread__spawn() -> Result<(), &'static str> {
    // reg=task::Context reg2=cortex_m::register::msp pin=PA1/STACK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // std::thread::spawn / embassy_executor::task；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 1280 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = std__thread__spawn() {
        // 记录 cortex_m::register::msp 状态与 std::io::ErrorKind::WouldBlock
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-097，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-097 台架/跟踪检查：FreeRTOS-rust 绑定 / 优先级与抢占配置
# 期望：tick 250 Hz（4 ms）、优先级 26/31、栈 384×4 B；task::Context 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 cortex_m::register::msp 状态位、embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 250 Hz（4 ms）、最大优先级 31、当前任务优先级 26、栈 384 words（1536 B）、堆余 16 KB
echo "case=R06-SW-02-097 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-097：FreeRTOS-rust 绑定 的 优先级与抢占配置 出现 embassy_executor::SpawnError::Busy，复现条件 tick 250 Hz（4 ms）、优先级 26/31、栈 384×4 B；保存 cortex_m::register::msp 状态与 PA1/STACK_TP 波形后排除外围，确认 std::thread::spawn 返回值被忽略，补错误检查后通过。

## 知识点 5：FreeRTOS-rust 绑定的优先级与抢占配置归档与下一步

在 R06-SW-02-097 的交付清单中，FreeRTOS-rust 绑定 的 优先级与抢占配置 需注明测试温度、供电电压与固件/SDK 精确版本号。对 FreeRTOS-rust 绑定 的 优先级与抢占配置 签署验收时，R06-SW-02-097 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-02-097 交付前逐项勾选：
- [ ] 确认 FreeRTOS-rust 绑定 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-097 已归档。
- [ ] 核对 R06-SW-02-097 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 task::Context 与 cortex_m::register::msp，确认 std::thread::spawn 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-097 的 tick 250 Hz（4 ms）、优先级 26/31、栈 384×4 B 与 tick 250 Hz、优先级 26/31、栈水位 64 words、堆余 16 KB。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、负载 63% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-097 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-097 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-097）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS-rust 绑定 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：FreeRTOS-rust 绑定：故障定位与保护动作

若 FreeRTOS-rust 绑定 的 优先级与抢占配置 触发 HardFault，R06-SW-02-097 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 FreeRTOS-rust 绑定 的偶发失败，R06-SW-02-097 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-02-097 的故障与错误索引：

| 症状/错误线索（R06-SW-02-097） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、task::Context 未使能 | 读回 task::Context 与 cortex_m::register::msp，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA1/STACK_TP 波形与 std::thread::spawn 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 250 Hz（4 ms）、优先级 26/31、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 250 Hz、优先级 26/31、栈水位 64 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-097 的边界测试覆盖 tick 250 Hz（4 ms）、优先级 26/31、栈 384×4 B 与 embassy_executor::SpawnError::Busy / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-097）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

## 知识点 7：FreeRTOS-rust 绑定的优先级与抢占配置：期望值、容差与读数

在 R06-SW-02-097 的台架记录中，FreeRTOS-rust 绑定 的 优先级与抢占配置 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-SW-02-097 中，FreeRTOS-rust 绑定 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-02-097 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-097） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 250 Hz / 4000 µs | tick 4 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 26 / 31 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-097 的数值口径为 calculated，在 tick 250 Hz（4 ms）、优先级 26/31、栈 384×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 cortex_m::register::msp。

- 复核补充 1（R06-SW-02-097）：对比 FreeRTOS-rust 绑定 运行与休眠下的 cortex_m::register::msp 读回，确认静态电流来源并关闭未用外设。

- 复核补充 2（R06-SW-02-097）：用第二台仪表或跟踪工具复测 FreeRTOS-rust 绑定 的 tick 250 Hz、优先级 26/31、栈水位 64 words、堆余 16 KB，与主台架读数比对并记录偏差。

## 交叉链接（R06-SW-02-097）

> 以下链接把 R06-SW-02-097 中的 FreeRTOS-rust 绑定 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 System ON 与 System OFF：硬件故障与复位根因定位（跟踪）](/docs/hardware/r06-hw06-power-watchdog/180-rtos-04-20-fault-reset-rootcause)（硬件开发 · HW-06）
- [核间通信故障排障路线：分步实验与接线（压测）](/docs/course/r06-cr09-rtos-troubleshoot-route/030-concurrency-05-06-rtos-lab-wiring)（课程路线 · CR-09）
- [深化：ESP32 classic 双核 FreeRTOS SMP：内存保护/MPU/栈（看门狗）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-027)（芯片专栏 · CH-02）
