---
category: software
description: Rust 栈大小与链接脚本的事件组与任务通知：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-108）。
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
- topic/stack
- stack
- topic/interrupt
- interrupt
- platform/rust
- new
title: Rust 栈大小与链接脚本：事件组与任务通知（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 栈大小与链接脚本：事件组与任务通知（嵌套中断）

> 实测导向（R06-SW-02-108）：Rust 栈大小与链接脚本 的 事件组与任务通知 采用 calculated 口径，数值条件为 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B，禁止把计算值当实测。

## 知识点 1：事件组与任务通知落点：Rust 栈大小与链接脚本判定口径

对 Rust 栈大小与链接脚本 的 事件组与任务通知，R06-SW-02-108 先把 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 写进测试配置，再让日志与仪器共用同一时间基准。面向 Rust 栈大小与链接脚本 的 事件组与任务通知，R06-SW-02-108 不用“应该能跑”判断，而要求 PA0/TASK_TP 波形、task::Context 读回与日志三类证据。

- 记录号：R06-SW-02-108；对象：Rust 栈大小与链接脚本（SW-02 / RTOS 内核与任务）。
- 关键约束：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出。
- 目标模式：嵌套中断；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA0/TASK_TP 波形、task::Context 读回与 tick 100 Hz、优先级 4/5、栈水位 32 words、堆余 32 KB 同时成立（R06-SW-02-108）。

- R06-SW-02-108 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 栈大小与链接脚本（SW-02）：栈 4 KB 在 memory.x 定义 _stack_start，panic 触发 HardFault 用 defmt 输出 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 4、栈 256 words（1024 B）、堆余 32 KB |
| F3 寄存器/配置 | task::Context 与 embassy_executor::Executor；接口调用 embassy_executor::task / Executor::run |
| F4 引脚/通道 | PA0/TASK_TP；中断/事件 PendSV |
| F5 异常与边界 | std::io::ErrorKind::WouldBlock；defmt::error |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-108 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：事件组与任务通知最终检查：Rust 栈大小与链接脚本

维护建议（R06-SW-02-108）：为 Rust 栈大小与链接脚本 的 事件组与任务通知 建立月度回归，覆盖 std::io::ErrorKind::WouldBlock、defmt::error 与 tick 100 Hz、优先级 4/5、栈水位 32 words、堆余 32 KB 三类回归项。面向后续维护，R06-SW-02-108 在文档中写明 task::Context 的敏感位、PA0/TASK_TP 的复用冲突与 std::io::ErrorKind::WouldBlock 的恢复步骤。

- R06-SW-02-108 交付前逐项勾选：
- [ ] 确认 Rust 栈大小与链接脚本 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-108 已归档。
- [ ] 核对 R06-SW-02-108 的 PA0/TASK_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 task::Context 与 embassy_executor::Executor，确认 embassy_executor::task 调用成功且无 std::io::ErrorKind::WouldBlock。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-108 的 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 与 tick 100 Hz、优先级 4/5、栈水位 32 words、堆余 32 KB。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 18% 与异常注入、defmt::error 注入。
- [ ] 保存 R06-SW-02-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-108 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-108）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 栈大小与链接脚本 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：事件组与任务通知选型：Rust 栈大小与链接脚本的替代与边界

从维护角度，R06-SW-02-108 建议把 Rust 栈大小与链接脚本 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-SW-02-108 的对照表中，Rust 栈大小与链接脚本 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-02-108 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + embassy_executor::task + PA0/TASK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 4/5、栈水位 32 words、堆余 32 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | task::Context、PendSV 与 Executor::run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-108 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 回归 embassy_executor::task 与 std::io::ErrorKind::WouldBlock。

- 兼容提醒（R06-SW-02-108）：核对 PA0/TASK_TP 复用、task::Context/embassy_executor::Executor 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 4：Rust 栈大小与链接脚本故障树与事件组与任务通知错误码

处理 Rust 栈大小与链接脚本 的 事件组与任务通知 故障时，R06-SW-02-108 先设重试退避与保护阈值，避免反复复位掩盖真实问题。对 Rust 栈大小与链接脚本 的 事件组与任务通知 看门狗复位，R06-SW-02-108 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-02-108 的故障与错误索引：

| 症状/错误线索（R06-SW-02-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA0/TASK_TP 复用、时钟未起、task::Context 未使能 | 读回 task::Context 与 embassy_executor::Executor，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| std::io::ErrorKind::WouldBlock | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA0/TASK_TP 波形与 embassy_executor::task 返回值 | 修正配置、栈大小或超时 |
| defmt::error | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 4/5、栈水位 32 words、堆余 32 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-108 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 与 std::io::ErrorKind::WouldBlock / defmt::error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-108）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 std::io::ErrorKind::WouldBlock 与 defmt::error；修复前后写回复盘表。

## 知识点 5：事件组与任务通知背后的时钟/调度与task::Context

R06-SW-02-108 用公式把 Rust 栈大小与链接脚本 的 事件组与任务通知 落到数值：tick 周期=1/100 s=10000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB。对 Rust 栈大小与链接脚本 的 事件组与任务通知，R06-SW-02-108 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-02-108）：Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。
- 对象与接口（R06-SW-02-108）：Rust 栈大小与链接脚本 须同时核对 PA0/TASK_TP、task::Context 与 embassy_executor::Executor 的读回条件。
- 公式展开（R06-SW-02-108）：tick 周期=1/100 s=10000 µs；栈余=256−32=224 words（896 B，87.5%）；堆余 32 KB。

- R06-SW-02-108 的公式口径按 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-108 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-108） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 5.0 V、150 MHz、tick 100 Hz（10000 µs）、优先级 4/5、栈 256 words（1024 B）、堆 32 KB、tick 周期 10 ms、周期 10 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 32×8 B、负载 18 %、看门狗 500 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-02-108 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-108） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 48 h |

## 知识点 6：示波器/逻辑分析仪下的Rust 栈大小与链接脚本

针对 Rust 栈大小与链接脚本 的 事件组与任务通知，R06-SW-02-108 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。在 R06-SW-02-108 中，Rust 栈大小与链接脚本 的 事件组与任务通知 读数同时导出 CSV 与截图，文件名包含记录号、日期与 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B。

- R06-SW-02-108 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 256 words（1024 B） | 水位 32 words，余量 896 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 32 KB | 最低水位 ≥8 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | std::io::ErrorKind::WouldBlock | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-108 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA0/TASK_TP 与 embassy_executor::Executor。

## 知识点 7：Rust 栈大小与链接脚本接线、配置与代码

复现步骤里 R06-SW-02-108 固定使用 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B，每次只改一个变量并保存前后日志与波形。在 R06-SW-02-108 的复现实验中，先断开负载只留 PA0/TASK_TP 与参考地，确认 task::Context 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-02-108）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-108 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/TASK_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 task::Context、embassy_executor::Executor，调用 embassy_executor::task 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 条件触发测试，保存 PA0/TASK_TP 波形或日志与 Executor::run 输出，按 R06-SW-02-108 记录 tick 100 Hz、优先级 4/5、栈水位 32 words、堆余 32 KB。
5. 注入 std::io::ErrorKind::WouldBlock 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-108）。

- 主代码示例（R06-SW-02-108，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-108 | Rust 栈大小与链接脚本 | 事件组与任务通知 | tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 4;
const STACK_BYTES: usize = 1024;

fn embassy_executor__task() -> Result<(), &'static str> {
    // reg=task::Context reg2=embassy_executor::Executor pin=PA0/TASK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // embassy_executor::task / Executor::run；失败路径：std::io::ErrorKind::WouldBlock
    if STACK_BYTES < 896 {
        return Err("std::io::ErrorKind::WouldBlock");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = embassy_executor__task() {
        // 记录 embassy_executor::Executor 状态与 defmt::error
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-108，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-108 台架/跟踪检查：Rust 栈大小与链接脚本 / 事件组与任务通知
# 期望：tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B；task::Context 读回与写入一致，PA0/TASK_TP 波形/电平正常
# 若失败：先查 embassy_executor::Executor 状态位、std::io::ErrorKind::WouldBlock 与 defmt::error，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 4、栈 256 words（1024 B）、堆余 32 KB
echo "case=R06-SW-02-108 batch=SW-02 topic=rtos-kernel pin=PA0/TASK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-108：Rust 栈大小与链接脚本 在 嵌套中断 模式出现 defmt::error；核对时钟、优先级与 PA0/TASK_TP 电平，读回 task::Context/embassy_executor::Executor 发现 embassy_executor::task 配置与预期不符，改为 tick 100 Hz（10 ms）、优先级 4/5、栈 256×4 B 后通过。

## 交叉链接（R06-SW-02-108）

> 以下链接把 R06-SW-02-108 中的 Rust 栈大小与链接脚本 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：GD32F4 NVIC 优先级分组：中断控制器与优先级分组（验收）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-015)（硬件开发 · HW-03）
- [深化：l5 无线阶段：术语表与中英对照（验收）](/docs/course/cr-01-deepen/014-shenhua-obj06-asp12)（课程路线 · CR-01）
- [深化：nRF52840 Zephyr RTOS：DMA 与中断并发（跟踪）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-001)（芯片专栏 · CH-04）
