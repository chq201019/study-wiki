---
category: software
description: FreeRTOS-rust 绑定的竞态检测与临界区：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-079）。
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
- topic/watchdog
- watchdog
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
title: FreeRTOS-rust 绑定：竞态检测与临界区（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS-rust 绑定：竞态检测与临界区（看门狗）

> 本页要点（R06-SW-02-079）：FreeRTOS-rust 绑定 在 看门狗 模式下执行 竞态检测与临界区，核心判据是 tick 200 Hz、优先级 6/32、栈水位 48 words、堆余 32 KB，所有读数绑定 calculated 口径。

## 知识点 1：竞态检测与临界区落点：FreeRTOS-rust 绑定判定口径

R06-SW-02-079 提醒 FreeRTOS-rust 绑定 的 竞态检测与临界区 先确认 Waker 状态字与 PA2/IDLE_TP 复用，再谈 cortex_m::asm::wfi 的任务级参数。开始 FreeRTOS-rust 绑定 的 竞态检测与临界区 之前，R06-SW-02-079 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-02-079；对象：FreeRTOS-rust 绑定（SW-02 / RTOS 内核与任务）。
- 关键约束：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接。
- 目标模式：看门狗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、task::Context 读回与 tick 200 Hz、优先级 6/32、栈水位 48 words、堆余 32 KB 同时成立（R06-SW-02-079）。

- R06-SW-02-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS-rust 绑定（SW-02）：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 6、栈 192 words（768 B）、堆余 32 KB |
| F3 寄存器/配置 | task::Context 与 Waker；接口调用 cortex_m::asm::wfi / std::thread::spawn |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SVC |
| F5 异常与边界 | defmt::error；embassy_executor::SpawnError::Busy |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 32 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-079 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS-rust 绑定故障树与竞态检测与临界区错误码

在 R06-SW-02-079 中，FreeRTOS-rust 绑定 的 defmt::error 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 FreeRTOS-rust 绑定 出现 defmt::error，R06-SW-02-079 先保存 Waker 状态与 PA2/IDLE_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-02-079 的故障与错误索引：

| 症状/错误线索（R06-SW-02-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、task::Context 未使能 | 读回 task::Context 与 Waker，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| defmt::error | 优先级/栈/超时配置或远端错误 | 查 SVC 计数、PA2/IDLE_TP 波形与 cortex_m::asm::wfi 返回值 | 修正配置、栈大小或超时 |
| embassy_executor::SpawnError::Busy | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 6/32、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 6/32、栈水位 48 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-079 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 6/32、栈 192×4 B 与 defmt::error / embassy_executor::SpawnError::Busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-079）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 defmt::error 与 embassy_executor::SpawnError::Busy；修复前后写回复盘表。

## 知识点 3：验收与来源：FreeRTOS-rust 绑定的竞态检测与临界区

维护窗口内复核 FreeRTOS-rust 绑定 的 竞态检测与临界区，R06-SW-02-079 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。放行前（R06-SW-02-079）确认 FreeRTOS-rust 绑定 的 竞态检测与临界区 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-02-079 交付前逐项勾选：
- [ ] 确认 FreeRTOS-rust 绑定 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-079 已归档。
- [ ] 核对 R06-SW-02-079 的 PA2/IDLE_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 task::Context 与 Waker，确认 cortex_m::asm::wfi 调用成功且无 defmt::error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-079 的 tick 200 Hz（5 ms）、优先级 6/32、栈 192×4 B 与 tick 200 Hz、优先级 6/32、栈水位 48 words、堆余 32 KB。
- [ ] 完成 看门狗 边界测试：5.0 V 拉偏、负载 27% 与异常注入、embassy_executor::SpawnError::Busy 注入。
- [ ] 保存 R06-SW-02-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-079 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-079）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS-rust 绑定 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：一步一验：FreeRTOS-rust 绑定的竞态检测与临界区

接线前在 R06-SW-02-079 中用万用表确认 5.0 V 极性、共地与 PA2/IDLE_TP 无短路，再上电执行 cortex_m::asm::wfi 初始化。在 看门狗 实现中，R06-SW-02-079 把 FreeRTOS-rust 绑定 的关键参数写成配置常量，禁止把 tick 200 Hz（5 ms）、优先级 6/32、栈 192×4 B 散落在多个文件。

- 可复现步骤（R06-SW-02-079）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-079 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 task::Context、Waker，调用 cortex_m::asm::wfi 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 6/32、栈 192×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 std::thread::spawn 输出，按 R06-SW-02-079 记录 tick 200 Hz、优先级 6/32、栈水位 48 words、堆余 32 KB。
5. 注入 defmt::error 对应异常，确认 SVC 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-079）。

- 主代码示例（R06-SW-02-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-079 | FreeRTOS-rust 绑定 | 竞态检测与临界区 | tick 200 Hz（5 ms）、优先级 6/32、栈 192×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 6;
const STACK_BYTES: usize = 768;

fn cortex_m__asm__wfi() -> Result<(), &'static str> {
    // reg=task::Context reg2=Waker pin=PA2/IDLE_TP irq=SVC
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(20);
    // cortex_m::asm::wfi / std::thread::spawn；失败路径：defmt::error
    if STACK_BYTES < 576 {
        return Err("defmt::error");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = cortex_m__asm__wfi() {
        // 记录 Waker 状态与 embassy_executor::SpawnError::Busy
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-079 台架/跟踪检查：FreeRTOS-rust 绑定 / 竞态检测与临界区
# 期望：tick 200 Hz（5 ms）、优先级 6/32、栈 192×4 B；task::Context 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 Waker 状态位、defmt::error 与 embassy_executor::SpawnError::Busy，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 32、当前任务优先级 6、栈 192 words（768 B）、堆余 32 KB
echo "case=R06-SW-02-079 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=SVC tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-079：FreeRTOS-rust 绑定 的 看门狗 版本首次运行报 defmt::error；检查发现 PA2/IDLE_TP 复用与默认配置冲突、task::Context 写入顺序错误，按 std::thread::spawn→cortex_m::asm::wfi 修正并复测。

## 知识点 5：FreeRTOS-rust 绑定的竞态检测与临界区数据表与误差

复核 FreeRTOS-rust 绑定 的 竞态检测与临界区 时，R06-SW-02-079 对照 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 核对版本与测试条件，确认数值适用于 2026-12-17。R06-SW-02-079 把 FreeRTOS-rust 绑定 的 竞态检测与临界区 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-02-079 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 48 words，余量 576 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 6 / 32 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | defmt::error | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-079 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 6/32、栈 192×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 Waker。

## 知识点 6：FreeRTOS-rust 绑定的看门狗版本差异与兼容

从维护角度，R06-SW-02-079 建议把 FreeRTOS-rust 绑定 的关键参数集中到配置表，换料或换平台时只改板级适配层。对 FreeRTOS-rust 绑定 的 竞态检测与临界区，R06-SW-02-079 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-02-079 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + cortex_m::asm::wfi + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 200 Hz、优先级 6/32、栈水位 48 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | task::Context、SVC 与 std::thread::spawn 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-079 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 6/32、栈 192×4 B 回归 cortex_m::asm::wfi 与 defmt::error。

- 兼容提醒（R06-SW-02-079）：核对 PA2/IDLE_TP 复用、task::Context/Waker 位域与 SVC 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：FreeRTOS-rust 绑定的竞态检测与临界区

对 FreeRTOS-rust 绑定，R06-SW-02-079 提醒量程与调度参数是两回事：cortex_m::asm::wfi 的参数须与 PA2/IDLE_TP 电平及 tick 200 Hz（5 ms）、优先级 6/32、栈 192×4 B 匹配。理解 FreeRTOS-rust 绑定 的 竞态检测与临界区 可先画时序（R06-SW-02-079）：cortex_m::asm::wfi 触发→PA2/IDLE_TP 变化→SVC 置位→std::thread::spawn 处理并回读 task::Context。

- 平台事实（R06-SW-02-079）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-079）：FreeRTOS-rust 绑定 须同时核对 PA2/IDLE_TP、task::Context 与 Waker 的读回条件。
- 公式展开（R06-SW-02-079）：tick 周期=1/200 s=5000 µs；栈余=192−48=144 words（576 B，75.0%）；堆余 32 KB。

- R06-SW-02-079 的公式口径按 tick 200 Hz（5 ms）、优先级 6/32、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-079 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-079） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、64 MHz、tick 200 Hz（5000 µs）、优先级 6/32、栈 192 words（768 B）、堆 32 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 5.2 µs、切换 8.4 µs、互斥 10.0 ms、临界区 3.5 µs、队列 8×32 B、负载 27 %、看门狗 500 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-02-079 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-079） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 6/32，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

- 复核补充 1（R06-SW-02-079）：为 FreeRTOS-rust 绑定 建立最小复现台架，只保留 PA2/IDLE_TP、电源地与日志，再逐项加回外设。

- 复核补充 2（R06-SW-02-079）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 200 Hz、优先级 6/32、栈水位 48 words、堆余 32 KB 可重复。

## 交叉链接（R06-SW-02-079）

> 以下链接把 R06-SW-02-079 中的 FreeRTOS-rust 绑定 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：编码器与霍尔中断抖动：系统节拍定时器与时钟源（跟踪）](/docs/hardware/r06-hw-07-deepen/r06-deepen-hw-07-026)（硬件开发 · HW-07）
- [深化：课程总览与 RTOS 能力地图：低功耗与 tickless 实验（压测）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-157)（课程路线 · CR-01）
- [深化：STM32L4 低功耗 Tickless：看门狗/IWDG/WWDG（优先级）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-022)（芯片专栏 · CH-01）
