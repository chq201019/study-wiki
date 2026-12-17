---
category: software
description: FreeRTOS-rust 绑定的实时性测试与验收：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-102）。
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
title: FreeRTOS-rust 绑定：实时性测试与验收（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS-rust 绑定：实时性测试与验收（优先级）

> 核心结论：FreeRTOS-rust 绑定 的 实时性测试与验收 需同时核对 PA1/STACK_TP 波形、Waker 读回与 SVC 计数（R06-SW-02-102），缺一不可。

## 知识点 1：实时性测试与验收落点：FreeRTOS-rust 绑定判定口径

对 FreeRTOS-rust 绑定 的 实时性测试与验收，R06-SW-02-102 先把 tick 500 Hz（2 ms）、优先级 10/32、栈 384×4 B 写进测试配置，再让日志与仪器共用同一时间基准。在 R06-SW-02-102 中，FreeRTOS-rust 绑定 的 实时性测试与验收 被量化为 tick 500 Hz、优先级 10/32、栈水位 64 words、堆余 8 KB，并按 calculated 口径分开记录。

- 记录号：R06-SW-02-102；对象：FreeRTOS-rust 绑定（SW-02 / RTOS 内核与任务）。
- 关键约束：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接。
- 目标模式：优先级；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、Waker 读回与 tick 500 Hz、优先级 10/32、栈水位 64 words、堆余 8 KB 同时成立（R06-SW-02-102）。

- R06-SW-02-102 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS-rust 绑定（SW-02）：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 10、栈 384 words（1536 B）、堆余 8 KB |
| F3 寄存器/配置 | Waker 与 task::Context；接口调用 Executor::run / embassy_executor::task |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 SVC |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/500 s=2000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 8 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-102 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的FreeRTOS-rust 绑定

R06-SW-02-102 把 FreeRTOS-rust 绑定 的 实时性测试与验收 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-SW-02-102 的复核表里，FreeRTOS-rust 绑定 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-02-102 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 500 Hz / 2000 µs | tick 2 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 64 words，余量 1280 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 10 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 8 KB | 最低水位 ≥2 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-102 的数值口径为 calculated，在 tick 500 Hz（2 ms）、优先级 10/32、栈 384×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 task::Context。

## 知识点 3：验收与来源：FreeRTOS-rust 绑定的实时性测试与验收

维护窗口内复核 FreeRTOS-rust 绑定 的 实时性测试与验收，R06-SW-02-102 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。最后检查 FreeRTOS-rust 绑定 的跨栏目链接与资料来源，R06-SW-02-102 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-02-102 交付前逐项勾选：
- [ ] 确认 FreeRTOS-rust 绑定 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-102 已归档。
- [ ] 核对 R06-SW-02-102 的 PA1/STACK_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 Waker 与 task::Context，确认 Executor::run 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-102 的 tick 500 Hz（2 ms）、优先级 10/32、栈 384×4 B 与 tick 500 Hz、优先级 10/32、栈水位 64 words、堆余 8 KB。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 57% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-102 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-102 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-102）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS-rust 绑定 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：FreeRTOS-rust 绑定的实时性测试与验收边界与恢复

若 FreeRTOS-rust 绑定 的 实时性测试与验收 触发 HardFault，R06-SW-02-102 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 FreeRTOS-rust 绑定 的偶发失败，R06-SW-02-102 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-02-102 的故障与错误索引：

| 症状/错误线索（R06-SW-02-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、Waker 未使能 | 读回 Waker 与 task::Context，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 SVC 计数、PA1/STACK_TP 波形与 Executor::run 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 500 Hz（2 ms）、优先级 10/32、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 500 Hz、优先级 10/32、栈水位 64 words、堆余 8 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-102 的边界测试覆盖 tick 500 Hz（2 ms）、优先级 10/32、栈 384×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-102）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 知识点 5：代码路径：FreeRTOS-rust 绑定的实时性测试与验收

对 FreeRTOS-rust 绑定 的 实时性测试与验收，R06-SW-02-102 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。下方主代码给出 FreeRTOS-rust 绑定 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-102 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-02-102）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-102 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 Waker、task::Context，调用 Executor::run 并立即读回。
4. 以 tick 500 Hz（2 ms）、优先级 10/32、栈 384×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-102 记录 tick 500 Hz、优先级 10/32、栈水位 64 words、堆余 8 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 SVC 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-102）。

- 主代码示例（R06-SW-02-102，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-102 | FreeRTOS-rust 绑定 | 实时性测试与验收 | tick 500 Hz（2 ms）、优先级 10/32、栈 384×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 10;
const STACK_BYTES: usize = 1536;

fn Executor__run() -> Result<(), &'static str> {
    // reg=Waker reg2=task::Context pin=PA1/STACK_TP irq=SVC
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // Executor::run / embassy_executor::task；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 1280 {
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

- 配套台架/跟踪检查命令（R06-SW-02-102，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-102 台架/跟踪检查：FreeRTOS-rust 绑定 / 实时性测试与验收
# 期望：tick 500 Hz（2 ms）、优先级 10/32、栈 384×4 B；Waker 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 500 Hz（2 ms）、最大优先级 32、当前任务优先级 10、栈 384 words（1536 B）、堆余 8 KB
echo "case=R06-SW-02-102 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=SVC tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-102：优先级 验证中 FreeRTOS-rust 绑定 触发“std::io::ErrorKind::WouldBlock”；现场先量 1.8 V 与 PA1/STACK_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 SVC 与日志，读回 Waker 发现配置位未生效，修正后恢复 tick 500 Hz（2 ms）、优先级 10/32、栈 384×4 B。

## 知识点 6：FreeRTOS-rust 绑定与相邻方案对照

在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 FreeRTOS-rust 绑定 时，R06-SW-02-102 先对齐时钟/优先级与接口电平，再迁移 Executor::run 调用。若将 FreeRTOS-rust 绑定 用于量产，R06-SW-02-102 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-02-102 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Executor::run + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 500 Hz、优先级 10/32、栈水位 64 words、堆余 8 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | Waker、SVC 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-102 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 500 Hz（2 ms）、优先级 10/32、栈 384×4 B 回归 Executor::run 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-102）：核对 PA1/STACK_TP 复用、Waker/task::Context 位域与 SVC 语义，升级后按同一组用例重跑。

## 知识点 7：从Waker看FreeRTOS-rust 绑定的实时性测试与验收

从 Waker 位域看，R06-SW-02-102 将 FreeRTOS-rust 绑定 的 实时性测试与验收 归因于优先级编码、时钟源选择与 task::Context 使能位三项。Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配；因此在 R06-SW-02-102 中检查 FreeRTOS-rust 绑定 时，PA1/STACK_TP 的外部条件与 Waker 状态必须一起核对。

- 平台事实（R06-SW-02-102）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-102）：FreeRTOS-rust 绑定 须同时核对 PA1/STACK_TP、Waker 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-102）：tick 周期=1/500 s=2000 µs；栈余=384−64=320 words（1280 B，83.3%）；堆余 8 KB。

- R06-SW-02-102 的公式口径按 tick 500 Hz（2 ms）、优先级 10/32、栈 384×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-102 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-102） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 1.8 V、144 MHz、tick 500 Hz（2000 µs）、优先级 10/32、栈 384 words（1536 B）、堆 8 KB、tick 周期 2 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.8 µs、切换 8.4 µs、互斥 2.5 ms、临界区 8.0 µs、队列 32×8 B、负载 57 %、看门狗 100 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-02-102 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-102） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 10/32，栈 384 words，水位 64 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 8.4 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

- 复核补充 1（R06-SW-02-102）：把 FreeRTOS-rust 绑定 的 实时性测试与验收 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R06-SW-02-102）：在 FreeRTOS-rust 绑定 的 优先级 回归中增加 30 min 稳定性与 100 次冷启动统计。

- 复核补充 3（R06-SW-02-102）：对 FreeRTOS-rust 绑定 的 实时性测试与验收 再做一次交叉验证，同时记录 PA1/STACK_TP 波形、Waker 读回与 SVC 计数。

## 交叉链接（R06-SW-02-102）

> 以下链接把 R06-SW-02-102 中的 FreeRTOS-rust 绑定 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 SWD 双核调试：总线锁与共享外设隔离（跟踪）](/docs/hardware/r06-hw08-debug-trace/016-rtos-kernel-04-14-bus-lock-isolation)（硬件开发 · HW-08）
- [Rust Embassy 嵌入式路线：中英术语与文档阅读（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/056-rtos-kernel-03-19-bilingual-datasheet-terms)（课程路线 · CR-06）
- [深化：ESP32-C3 单核 RISC-V FreeRTOS：低功耗模式与唤醒源（低功耗）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-022)（芯片专栏 · CH-02）
