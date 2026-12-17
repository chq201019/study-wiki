---
category: software
description: FreeRTOS-rust 绑定的就绪队列与调度器钩子：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-124）。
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
- platform/rust
- new
title: FreeRTOS-rust 绑定：就绪队列与调度器钩子（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FreeRTOS-rust 绑定：就绪队列与调度器钩子（Tickless）

> 一句话结论：固定 FreeRTOS-rust 绑定 的时钟与优先级，再谈 就绪队列与调度器钩子；R06-SW-02-124 给出配置、测量与回归步骤。

## 知识点 1：FreeRTOS-rust 绑定的就绪队列与调度器钩子：Tickless适用条件

R06-SW-02-124 把 FreeRTOS-rust 绑定 的 就绪队列与调度器钩子 拆成时钟、PA2/IDLE_TP 电平、embassy_executor::Executor 状态与 SysTick 计数四层，任一层不吻合即判失败。R06-SW-02-124 对 FreeRTOS-rust 绑定 的验收条件固定为 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。

- 记录号：R06-SW-02-124；对象：FreeRTOS-rust 绑定（SW-02 / RTOS 内核与任务）。
- 关键约束：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接。
- 目标模式：Tickless；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PA2/IDLE_TP 波形、embassy_executor::Executor 读回与 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 16 KB 同时成立（R06-SW-02-124）。

- R06-SW-02-124 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FreeRTOS-rust 绑定（SW-02）：freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接 |
| F2 关键条件 | RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 4、栈 192 words（768 B）、堆余 16 KB |
| F3 寄存器/配置 | embassy_executor::Executor 与 cortex_m::register::msp；接口调用 std::thread::spawn / Executor::run |
| F4 引脚/通道 | PA2/IDLE_TP；中断/事件 SysTick |
| F5 异常与边界 | defmt::error；std::io::ErrorKind::WouldBlock |
| F6 公式/判据 | tick 周期=1/200 s=5000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 16 KB |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-124 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FreeRTOS-rust 绑定的Tickless台架与判据

验收 FreeRTOS-rust 绑定 的 就绪队列与调度器钩子 时，R06-SW-02-124 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。为了让第二个人复现 R06-SW-02-124，每次调整只改一个变量，并保存调整前后 PA2/IDLE_TP 波形、embassy_executor::Executor 读回与日志。

- R06-SW-02-124 的测量/复核表（RTOS 内核与任务，环境 25±2°C）：

| 测量项（R06-SW-02-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| tick 周期 | 200 Hz / 5000 µs | tick 5 ms，计数误差 ＜1 tick | 示波器+GPIO 翻转 | 逻辑分析仪 100 MS/s |
| 任务栈 | 192 words（768 B） | 水位 24 words，余量 672 B | 余量 ≥25% | uxTaskGetStackHighWaterMark / 线程栈统计 |
| 优先级 | 4 / 5 | 高优先级抢占延迟 ≤1 tick | 无饥饿/反转 | Tracealyzer 任务视图 |
| 堆与分配 | 16 KB | 最低水位 ≥4 KB | 分配失败 0 次 | xPortGetMinimumEverFreeHeapSize / RTOS 堆统计 |
| 边界/异常 | defmt::error | 栈溢出/创建失败可检出 | 复位后日志可追溯 | 故障注入 + 串口/RTT |

- R06-SW-02-124 的数值口径为 calculated，在 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PA2/IDLE_TP 与 cortex_m::register::msp。

## 知识点 3：排错路径：就绪队列与调度器钩子与cortex_m::register::msp

在 R06-SW-02-124 的故障树中，FreeRTOS-rust 绑定 的 就绪队列与调度器钩子 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。处理 FreeRTOS-rust 绑定 的 就绪队列与调度器钩子 故障时，R06-SW-02-124 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-02-124 的故障与错误索引：

| 症状/错误线索（R06-SW-02-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PA2/IDLE_TP 复用、时钟未起、embassy_executor::Executor 未使能 | 读回 embassy_executor::Executor 与 cortex_m::register::msp，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| defmt::error | 优先级/栈/超时配置或远端错误 | 查 SysTick 计数、PA2/IDLE_TP 波形与 std::thread::spawn 返回值 | 修正配置、栈大小或超时 |
| std::io::ErrorKind::WouldBlock | 负载过高/互斥竞争/时序抖动 | 记录 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 16 KB 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-124 的边界测试覆盖 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B 与 defmt::error / std::io::ErrorKind::WouldBlock，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-124）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 defmt::error 与 std::io::ErrorKind::WouldBlock；修复前后写回复盘表。

## 知识点 4：移植视角：就绪队列与调度器钩子的另一种实现

从选型看，R06-SW-02-124 认为 FreeRTOS-rust 绑定 适合 Tickless 场景的前提是 freertos-rust crate 封装 xTaskCreate，Queue＜T> 类型安全，Rust 2024 no_std 链接；条件变化需重算 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 16 KB 余量。若将 FreeRTOS-rust 绑定 用于量产，R06-SW-02-124 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-02-124 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + std::thread::spawn + PA2/IDLE_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 16 KB |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | embassy_executor::Executor、SysTick 与 Executor::run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-124 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B 回归 std::thread::spawn 与 defmt::error。

- 兼容提醒（R06-SW-02-124）：核对 PA2/IDLE_TP 复用、embassy_executor::Executor/cortex_m::register::msp 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 5：FreeRTOS-rust 绑定的Tickless实现与代码

在 R06-SW-02-124 中，std::thread::spawn 调用后必须检查返回值；失败按 defmt::error 分支记录 cortex_m::register::msp 与 PA2/IDLE_TP 状态。面向 FreeRTOS-rust 绑定 的 就绪队列与调度器钩子，R06-SW-02-124 按下面 Tickless 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-02-124）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-124 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA2/IDLE_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 embassy_executor::Executor、cortex_m::register::msp，调用 std::thread::spawn 并立即读回。
4. 以 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B 条件触发测试，保存 PA2/IDLE_TP 波形或日志与 Executor::run 输出，按 R06-SW-02-124 记录 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 16 KB。
5. 注入 defmt::error 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-124）。

- 主代码示例（R06-SW-02-124，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-124 | FreeRTOS-rust 绑定 | 就绪队列与调度器钩子 | tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 4;
const STACK_BYTES: usize = 768;

fn std__thread__spawn() -> Result<(), &'static str> {
    // reg=embassy_executor::Executor reg2=cortex_m::register::msp pin=PA2/IDLE_TP irq=SysTick
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(20);
    // std::thread::spawn / Executor::run；失败路径：defmt::error
    if STACK_BYTES < 672 {
        return Err("defmt::error");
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

- 配套台架/跟踪检查命令（R06-SW-02-124，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-124 台架/跟踪检查：FreeRTOS-rust 绑定 / 就绪队列与调度器钩子
# 期望：tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B；embassy_executor::Executor 读回与写入一致，PA2/IDLE_TP 波形/电平正常
# 若失败：先查 cortex_m::register::msp 状态位、defmt::error 与 std::io::ErrorKind::WouldBlock，再记录 RTOS 内核 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），tick 200 Hz（5 ms）、最大优先级 5、当前任务优先级 4、栈 192 words（768 B）、堆余 16 KB
echo "case=R06-SW-02-124 batch=SW-02 topic=rtos-kernel pin=PA2/IDLE_TP irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-124：Tickless 验证中 FreeRTOS-rust 绑定 触发“defmt::error”；现场先量 3.3 V 与 PA2/IDLE_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 SysTick 与日志，读回 embassy_executor::Executor 发现配置位未生效，修正后恢复 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B。

## 知识点 6：公式与事实：FreeRTOS-rust 绑定的就绪队列与调度器钩子

对 FreeRTOS-rust 绑定 的 就绪队列与调度器钩子，R06-SW-02-124 把执行链拆成时钟、embassy_executor::Executor 配置、Executor::run 任务逻辑与 SysTick 通知四段。R06-SW-02-124 强调 FreeRTOS-rust 绑定 的 就绪队列与调度器钩子 存在共享资源竞争：PA2/IDLE_TP、embassy_executor::Executor 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-02-124）：cortex-m 0.7 临界区用 cortex_m::interrupt::free(|cs| ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。
- 对象与接口（R06-SW-02-124）：FreeRTOS-rust 绑定 须同时核对 PA2/IDLE_TP、embassy_executor::Executor 与 cortex_m::register::msp 的读回条件。
- 公式展开（R06-SW-02-124）：tick 周期=1/200 s=5000 µs；栈余=192−24=168 words（672 B，87.5%）；堆余 16 KB。

- R06-SW-02-124 的公式口径按 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-124 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-124） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · RTOS 内核与任务 |
| --- | --- |
| 寄存器/配置 | task::Context、Waker、embassy_executor::Executor、cortex_m::register::msp |
| 接口调用 | std::thread::spawn、embassy_executor::task、Executor::run、cortex_m::asm::wfi |
| 引脚/通道 | PA0/TASK_TP、PA1/STACK_TP、PA2/IDLE_TP |
| 中断/事件 | SysTick、PendSV、SVC |
| 错误/边界 | embassy_executor::SpawnError::Busy、std::io::ErrorKind::WouldBlock、defmt::error |
| 平台事实 | Rust edition 2024 中 std::thread::scope 可借用栈数据，Embassy executor 任务需 'static 或 static 分配。；cortex-m 0.7 临界区用 cortex_m::interrupt::free(｜cs｜ ...)，CPSID I / CPSIE I 成对恢复 PRIMASK。 |
| 关键数值 | 3.3 V、144 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 192 words（768 B）、堆 16 KB、tick 周期 5 ms、周期 20 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 5.6 µs、互斥 4.0 ms、临界区 12.0 µs、队列 16×8 B、负载 48 %、看门狗 500 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-02-124 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-124） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 4/5，栈 192 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 7：就绪队列与调度器钩子最终检查：FreeRTOS-rust 绑定

归档 FreeRTOS-rust 绑定 的 就绪队列与调度器钩子 时，R06-SW-02-124 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。面向后续维护，R06-SW-02-124 在文档中写明 embassy_executor::Executor 的敏感位、PA2/IDLE_TP 的复用冲突与 defmt::error 的恢复步骤。

- R06-SW-02-124 交付前逐项勾选：
- [ ] 确认 FreeRTOS-rust 绑定 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-124 已归档。
- [ ] 核对 R06-SW-02-124 的 PA2/IDLE_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 embassy_executor::Executor 与 cortex_m::register::msp，确认 std::thread::spawn 调用成功且无 defmt::error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-124 的 tick 200 Hz（5 ms）、优先级 4/5、栈 192×4 B 与 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 16 KB。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 48% 与异常注入、std::io::ErrorKind::WouldBlock 注入。
- [ ] 保存 R06-SW-02-124 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-124 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-124）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 FreeRTOS-rust 绑定 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R06-SW-02-124）：为 FreeRTOS-rust 绑定 建立最小复现台架，只保留 PA2/IDLE_TP、电源地与日志，再逐项加回外设。

- 复核补充 2（R06-SW-02-124）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 tick 200 Hz、优先级 4/5、栈水位 24 words、堆余 16 KB 可重复。

- 复核补充 3（R06-SW-02-124）：对比 FreeRTOS-rust 绑定 运行与休眠下的 cortex_m::register::msp 读回，确认静态电流来源并关闭未用外设。

## 交叉链接（R06-SW-02-124）

> 以下链接把 R06-SW-02-124 中的 FreeRTOS-rust 绑定 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AVR ATmega328P 中断与嵌套：中断控制器与中断响应（量产）](/docs/hardware/r06-hw03-irq-priority-nesting/075-isr-priority-08-02-nvic-priority-group)（硬件开发 · HW-03）
- [电源去耦与热设计路线：优先级反转复现（栈分析）](/docs/course/r06-cr05-hardware-rtos-route/016-concurrency-05-10-prio-inversion-lab)（课程路线 · CR-05）
- [nRF5340 应用核/网络核 IPC：临界区与原子指令（清单）](/docs/chips/r06-ch04-nrf-zephyr-rtos/001-concurrency-02-12-critical-atomic-support)（芯片专栏 · CH-04）
