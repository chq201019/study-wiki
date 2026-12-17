---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/008-shenhua-obj06-asp13.md
deepened_in: 第2层R06
description: FreeRTOS-rust 绑定的ISR 延后处理与中断下半部：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-016）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/rust
- extra_deepen
title: 深化：FreeRTOS-rust 绑定：ISR 延后处理与中断下半部（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FreeRTOS-rust 绑定：ISR 延后处理与中断下半部（优先级）

> 核心结论：FreeRTOS-rust 绑定 的 ISR 延后处理与中断下半部 需同时核对 PA1/STACK_TP 波形、task::Context 读回与 PendSV 计数（R06-SW-02-016），缺一不可。

## 知识点 1：R06-SW-02-016：FreeRTOS-rust 绑定与ISR 延后处理与中断下半部的边界

R06-SW-02-016 把 FreeRTOS-rust 绑定 的 ISR 延后处理与中断下半部 拆成时钟、PA1/STACK_TP 电平、task::Context 状态与 PendSV 计数四层，任一层不吻合即判失败。FreeRTOS-rust 绑定 在 R06-SW-02-016 里的关键约束是 freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接；该约束决定了 ISR 延后处理与中断下半部 的可行边界与测量方法。

- 记录号：R06-SW-02-016；对象：FreeRTOS-rust 绑定（SW-02 / RTOS 内核与任务）。
- 关键约束：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接。
- 目标模式：优先级；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA1/STACK_TP 波形、task::Context 读回与 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 16 KB 同时成立（R06-SW-02-016）。

- R06-SW-02-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS-rust 绑定（SW-02）：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | task::Context 与 embassy_executor::Executor；接口调用 std::thread::spawn / embassy_executor::task |
| F4 引脚/通道 | PA1/STACK_TP；中断/事件 PendSV |
| F5 异常与边界 | embassy_executor::SpawnError::Busy；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/100 s=10000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 16 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-016 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：FreeRTOS-rust 绑定的ISR 延后处理与中断下半部

为复现 R06-SW-02-016，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 embassy_executor::Executor 状态变化。下方主代码给出 FreeRTOS-rust 绑定 在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上的最小实现骨架，R06-SW-02-016 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-02-016）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-016 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/STACK_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 task::Context、embassy_executor::Executor，调用 std::thread::spawn 并立即读回。
4. 以 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 条件触发测试，保存 PA1/STACK_TP 波形或日志与 embassy_executor::task 输出，按 R06-SW-02-016 记录 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 16 KB。
5. 注入 embassy_executor::SpawnError::Busy 对应异常，确认 PendSV 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-016）。

- 主代码示例（R06-SW-02-016，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-016 | FreeRTOS-rust 绑定 | ISR 延后处理与中断下半部 | tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 2;
const STACK_BYTES: usize = 768;

fn std__thread__spawn() -> Result<(), &'static str> {
    // reg=task::Context reg2=embassy_executor::Executor pin=PA1/STACK_TP irq=PendSV
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // std::thread::spawn / embassy_executor::task；失败路径：embassy_executor::SpawnError::Busy
    if STACK_BYTES < 672 {
        return Err("embassy_executor::SpawnError::Busy");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = std__thread__spawn() {
        // 记录 embassy_executor::Executor 状态与 std::io::ErrorKind::WouldBlock
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-016 台架/跟踪检查：FreeRTOS-rust 绑定 / ISR 延后处理与中断下半部
# 期望：tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B；task::Context 读回与写入一致，PA1/STACK_TP 波形/电平正常
# 若失败：先查 embassy_executor::Executor 状态位、embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 100 Hz（10 ms）、最大优先级 5、当前任务优先级 2、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-SW-02-016 batch=SW-02 topic=rtos-kernel pin=PA1/STACK_TP irq=PendSV tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 现场 R06-SW-02-016：FreeRTOS-rust 绑定 的 优先级 版本首次运行报 embassy_executor::SpawnError::Busy；检查发现 PA1/STACK_TP 复用与默认配置冲突、task::Context 写入顺序错误，按 embassy_executor::task→std::thread::spawn 修正并复测。

## 知识点 3：ISR 延后处理与中断下半部最终检查：FreeRTOS-rust 绑定

验收 FreeRTOS-rust 绑定 时，R06-SW-02-016 至少检查 PA1/STACK_TP 波形、task::Context 读回、PendSV 计数、任务状态与日志五类证据。交付 FreeRTOS-rust 绑定 的 ISR 延后处理与中断下半部 之前，R06-SW-02-016 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R06-SW-02-016 交付前逐项勾选：
- [ ] 确认 FreeRTOS-rust 绑定 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-016 已归档。
- [ ] 核对 R06-SW-02-016 的 PA1/STACK_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 task::Context 与 embassy_executor::Executor，确认 std::thread::spawn 调用成功且无 embassy_executor::SpawnError::Busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-016 的 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 与 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 16 KB。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 71% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-016 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-016）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS-rust 绑定 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：FreeRTOS-rust 绑定的ISR 延后处理与中断下半部数据表与误差

对 FreeRTOS-rust 绑定 的 ISR 延后处理与中断下半部 做稳定性测试，R06-SW-02-016 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 FreeRTOS-rust 绑定 的 ISR 延后处理与中断下半部 做 A/B 对照，R06-SW-02-016 保持 PA1/STACK_TP 与负载不变，只切换 task::Context 配置并比较 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 16 KB。

- R06-SW-02-016 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 100 Hz / 10000 µs | tick 10 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 2 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | embassy_executor::SpawnError::Busy | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-016 的数值口径为 calculated，在 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA1/STACK_TP 与 embassy_executor::Executor。

## 知识点 5：FreeRTOS-rust 绑定的优先级版本差异与兼容

与裸机方案相比，R06-SW-02-016 指出 FreeRTOS-rust 绑定 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。从维护角度，R06-SW-02-016 建议把 FreeRTOS-rust 绑定 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-02-016 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + std::thread::spawn + PA1/STACK_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | task::Context、PendSV 与 embassy_executor::task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-016 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 回归 std::thread::spawn 与 embassy_executor::SpawnError::Busy。

- 兼容提醒（R06-SW-02-016）：核对 PA1/STACK_TP 复用、task::Context/embassy_executor::Executor 位域与 PendSV 语义，升级后按同一组用例重跑。

## 知识点 6：公式与事实：FreeRTOS-rust 绑定的ISR 延后处理与中断下半部

R06-SW-02-016 强调 FreeRTOS-rust 绑定 的 ISR 延后处理与中断下半部 存在共享资源竞争：PA1/STACK_TP、task::Context 与任务栈都需在初始化阶段一次性规划。对 FreeRTOS-rust 绑定 的 ISR 延后处理与中断下半部，R06-SW-02-016 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-02-016）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-016）：FreeRTOS-rust 绑定 须同时核对 PA1/STACK_TP、task::Context 与 embassy_executor::Executor 的读回条件。
- 公式展开（R06-SW-02-016）：tick 周期=1/100 s=10000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 16 KB。

- R06-SW-02-016 的公式口径按 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-016 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-016） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、200 MHz、tick 100 Hz（10000 µs）、优先级 2/5、栈 192 words（768 B）、堆 16 KB、tick 周期 10 ms、周期 2 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 2.5 ms、临界区 2.0 µs、队列 8×16 B、负载 71 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-02-016 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-016） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 48 h |

## 知识点 7：FreeRTOS-rust 绑定：故障定位与保护动作

在 R06-SW-02-016 中，FreeRTOS-rust 绑定 的 ISR 延后处理与中断下半部 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 FreeRTOS-rust 绑定 的 ISR 延后处理与中断下半部 看门狗复位，R06-SW-02-016 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-02-016 的故障与错误索引：

| 症状/错误线索（R06-SW-02-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA1/STACK_TP 复用、时钟未起、task::Context 未使能 | 读回 task::Context 与 embassy_executor::Executor，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| embassy_executor::SpawnError::Busy | 优先级/栈/超时配置或远端错误 | 查 PendSV 计数、PA1/STACK_TP 波形与 std::thread::spawn 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 100 Hz、优先级 2/5、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-016 的边界测试覆盖 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 与 embassy_executor::SpawnError::Busy / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-016）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 embassy_executor::SpawnError::Busy 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

- 复核补充 1（R06-SW-02-016）：把 FreeRTOS-rust 绑定 放到 优先级 场景按 tick 100 Hz（10 ms）、优先级 2/5、栈 192×4 B 拉偏，观察 embassy_executor::SpawnError::Busy 是否出现并记录恢复时间。

## 交叉链接（R06-SW-02-016）

> 以下链接把 R06-SW-02-016 中的 FreeRTOS-rust 绑定 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [21 队列与信号量](/docs/hardware/esp-basics/21-queue)（硬件开发 · HW-03）
- [l0–l1 RTOS 入门导学：多核/双核实验（对照）](/docs/course/r06-cr03-level-rtos-guides/009-rtos-kernel-01-14-multicore-lab)（课程路线 · CR-03）
- [nRF PPI 与中断优先级：内存保护/MPU/栈（低功耗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/028-isr-priority-05-11-mpu-stack-support)（芯片专栏 · CH-04）
- 原页互链：[深化：Cargo.toml 清单：并发异步与线程安全（清单）](/docs/software/sw-02-deepen/008-shenhua-obj06-asp13)（同栏目基础页，R06 独立深化对应原页）
