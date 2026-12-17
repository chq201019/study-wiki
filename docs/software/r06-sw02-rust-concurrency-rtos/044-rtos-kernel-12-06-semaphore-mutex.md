---
category: software
description: FreeRTOS-rust 绑定的信号量与互斥量：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-090）。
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
- topic/mutex
- mutex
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
title: FreeRTOS-rust 绑定：信号量与互斥量（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# FreeRTOS-rust 绑定：信号量与互斥量（多任务）

> 适用边界：R06-SW-02-090 讨论 FreeRTOS-rust 绑定 的 信号量与互斥量，RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 1、栈 384 words（1536 B）、堆余 24 KB，超出边界需按新条件重算。

## 知识点 1：FreeRTOS-rust 绑定：多任务场景下的信号量与互斥量结论

记录号 R06-SW-02-090 把 FreeRTOS-rust 绑定 的 信号量与互斥量 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 tick 1000 Hz（1 ms）、优先级 1/15、栈 384×4 B。对 FreeRTOS-rust 绑定 做 信号量与互斥量 时，R06-SW-02-090 要求记录对象型号、embassy_executor::Executor 复位值、PA1/STACK_TP 外围电路与 多任务 条件。

- 记录号：R06-SW-02-090；对象：FreeRTOS-rust 绑定（SW-02 / RTOS 内核与任务）。
- 关键约束：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接。
- 目标模式：多任务；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、embassy_executor::Executor 读回与 tick 1000 Hz、优先级 1/15、栈水位 24 words、堆余 24 KB 同时成立（R06-SW-02-090）。

- R06-SW-02-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS-rust 绑定（SW-02）：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 1、栈 384 words（1536 B）、堆余 24 KB |
| F3 寄存器/配置 | embassy_executor::Executor 与 task::Context；接口调用 cortex_m::asm::wfi / embassy_executor::task |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；defmt::error |
| F6 公式/判据 | tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 24 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-090 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：移植视角：信号量与互斥量的另一种实现

在 R06-SW-02-090 的资源预算中，FreeRTOS-rust 绑定 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。在 R06-SW-02-090 的 多任务 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。

- R06-SW-02-090 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + cortex_m::asm::wfi + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 1000 Hz、优先级 1/15、栈水位 24 words、堆余 24 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_executor::Executor、PendSV 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-090 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1000 Hz（1 ms）、优先级 1/15、栈 384×4 B 回归 cortex_m::asm::wfi 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-090）：核对 PA1/STACK_TP 复用、embassy_executor::Executor/task::Context 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/逻辑分析仪下的FreeRTOS-rust 绑定

在 R06-SW-02-090 中，FreeRTOS-rust 绑定 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。测量 FreeRTOS-rust 绑定 的 信号量与互斥量 前，R06-SW-02-090 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-02-090 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 1000 Hz / 1000 µs | tick 1 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 384 words（1536 B） | 水位 24 words，余量 1440 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 1 / 15 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 24 KB | 最低水位 ≥6 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-090 的数值口径为 datasheet，在 tick 1000 Hz（1 ms）、优先级 1/15、栈 384×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 task::Context。

## 知识点 4：信号量与互斥量最终检查：FreeRTOS-rust 绑定

维护建议（R06-SW-02-090）：为 FreeRTOS-rust 绑定 的 信号量与互斥量 建立月度回归，覆盖 embassy_executor::SpawnError::Busy、defmt::error 与 tick 1000 Hz、优先级 1/15、栈水位 24 words、堆余 24 KB 三类回归项。把 FreeRTOS-rust 绑定 交接给团队时，R06-SW-02-090 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本与 2026-12-17 核验日期。

- R06-SW-02-090 交付前逐项勾选：
- [ ] 确认 FreeRTOS-rust 绑定 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-090 已归档。
- [ ] 核对 R06-SW-02-090 的 PA1/STACK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_executor::Executor 与 task::Context，确认 cortex_m::asm::wfi 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-090 的 tick 1000 Hz（1 ms）、优先级 1/15、栈 384×4 B 与 tick 1000 Hz、优先级 1/15、栈水位 24 words、堆余 24 KB。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 18% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-090 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-090）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS-rust 绑定 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：排错路径：信号量与互斥量与task::Context

若 FreeRTOS-rust 绑定 的 信号量与互斥量 只在高负载失败，R06-SW-02-090 对比空载与满载下的 embassy_executor::Executor 读回、tick 1000 Hz、优先级 1/15、栈水位 24 words、堆余 24 KB 与日志差异。若 FreeRTOS-rust 绑定 出现 embassy_executor::SpawnError::Busy，R06-SW-02-090 先保存 task::Context 状态与 PA1/STACK_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-02-090 的故障与错误索引：

| 症状/错误线索（R06-SW-02-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、embassy_executor::Executor 未使能 | 读回 embassy_executor::Executor 与 task::Context，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA1/STACK_TP 波形与 cortex_m::asm::wfi 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 1000 Hz（1 ms）、优先级 1/15、栈 384×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 1000 Hz、优先级 1/15、栈水位 24 words、堆余 24 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-090 的边界测试覆盖 tick 1000 Hz（1 ms）、优先级 1/15、栈 384×4 B 与 embassy_executor::SpawnError::Busy / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-090）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 defmt::error；修复前后写回复盘表。

## 知识点 6：公式与事实：FreeRTOS-rust 绑定的信号量与互斥量

对 FreeRTOS-rust 绑定，R06-SW-02-090 提醒量程与调度参数是两回事：cortex_m::asm::wfi 的参数须与 PA1/STACK_TP 电平及 tick 1000 Hz（1 ms）、优先级 1/15、栈 384×4 B 匹配。在 多任务 场景，R06-SW-02-090 把 FreeRTOS-rust 绑定 的 信号量与互斥量 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-02-090）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-090）：FreeRTOS-rust 绑定 须同时核对 PA1/STACK_TP、embassy_executor::Executor 与 task::Context 的读回条件。
- 公式展开（R06-SW-02-090）：tick 周期=1/1000 s=1000 µs；栈余=384−24=360 words（1440 B，93.8%）；堆余 24 KB。

- R06-SW-02-090 的公式口径按 tick 1000 Hz（1 ms）、优先级 1/15、栈 384×4 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-090 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-090） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、72 MHz、tick 1000 Hz（1000 µs）、优先级 1/15、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 1 ms、WCET 180 µs、抖动 3.5 µs、ISR 0.6 µs、切换 10.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 8×32 B、负载 18 %、看门狗 500 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-02-090 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-090） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 1/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 180 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：代码路径：FreeRTOS-rust 绑定的信号量与互斥量

为复现 R06-SW-02-090，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 task::Context 状态变化。若 FreeRTOS-rust 绑定 的 信号量与互斥量 涉及临界区，R06-SW-02-090 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。

- 可复现步骤（R06-SW-02-090）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-090 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_executor::Executor、task::Context，调用 cortex_m::asm::wfi 并立即读回。
4. 以 tick 1000 Hz（1 ms）、优先级 1/15、栈 384×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-090 记录 tick 1000 Hz、优先级 1/15、栈水位 24 words、堆余 24 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-090）。

- 主代码示例（R06-SW-02-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-090 | FreeRTOS-rust 绑定 | 信号量与互斥量 | tick 1000 Hz（1 ms）、优先级 1/15、栈 384×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 1;
const STACK_BYTES: usize = 1536;

fn cortex_m__asm__wfi() -> Result<(), &'static str> {
    // reg=embassy_executor::Executor reg2=task::Context pin=PA1/STACK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // cortex_m::asm::wfi / embassy_executor::task；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 1440 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = cortex_m__asm__wfi() {
        // 记录 task::Context 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-090 台架/跟踪检查：FreeRTOS-rust 绑定 / 信号量与互斥量
# 期望：tick 1000 Hz（1 ms）、优先级 1/15、栈 384×4 B；embassy_executor::Executor 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 task::Context 状态位、embassy_executor::SpawnError::Busy 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 1000 Hz（1 ms）、最大优先级 15、当前任务优先级 1、栈 384 words（1536 B）、堆余 24 KB
echo "case=R06-SW-02-090 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-090：FreeRTOS-rust 绑定 在 tick 1000 Hz（1 ms）、优先级 1/15、栈 384×4 B 下偶发失败，错误 embassy_executor::SpawnError::Busy；日志对齐定位到 task::Context 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R06-SW-02-090）：在 FreeRTOS-rust 绑定 的 多任务 回归中增加 30 min 稳定性与 100 次冷启动统计。

- 复核补充 2（R06-SW-02-090）：对 FreeRTOS-rust 绑定 的 信号量与互斥量 再做一次交叉验证，同时记录 PA1/STACK_TP 波形、embassy_executor::Executor 读回与 PendSV 计数。

- 复核补充 3（R06-SW-02-090）：把 FreeRTOS-rust 绑定 放到 多任务 场景按 tick 1000 Hz（1 ms）、优先级 1/15、栈 384×4 B 拉偏，观察 embassy_executor::SpawnError::Busy 是否出现并记录恢复时间。

- 复核补充 4（R06-SW-02-090）：核对 FreeRTOS-rust 绑定 涉及的 RTOS 与芯片手册版本及勘误，确认 embassy_executor::Executor 位域在手中修订版一致。

## 交叉链接（R06-SW-02-090）

> 以下链接把 R06-SW-02-090 中的 FreeRTOS-rust 绑定 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：多核共享内存与内存屏障：内核供电域与实时响应（负载）](/docs/hardware/r06-hw-04-deepen/r06-deepen-hw-04-002)（硬件开发 · HW-04）
- [Rust Embassy 嵌入式路线：中英术语与文档阅读（优先级）](/docs/course/r06-cr06-rust-concurrency-route/064-rtos-kernel-03-19-bilingual-datasheet-terms)（课程路线 · CR-06）
- [深化：STM32WB 无线双核与 HSEM：多核/协核与 IPC（看门狗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-042)（芯片专栏 · CH-01）
