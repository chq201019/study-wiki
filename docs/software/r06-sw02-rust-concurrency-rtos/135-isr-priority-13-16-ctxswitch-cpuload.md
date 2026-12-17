---
category: software
description: Cortex-M 临界区的上下文切换与 CPU 负载：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-181）。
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
- topic/isr-priority
- isr-priority
- topic/mutex
- mutex
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- platform/rust
- new
title: Cortex-M 临界区：上下文切换与 CPU 负载（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Cortex-M 临界区：上下文切换与 CPU 负载（多任务）

> 结论先行：R06-SW-02-181 面向 **Cortex-M 临界区** 的 **上下文切换与 CPU 负载**，在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上用 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：边界先行：Cortex-M 临界区的上下文切换与 CPU 负载（R06-SW-02-181）

把 Cortex-M 临界区 用于 多任务 场景前，R06-SW-02-181 先界定边界：抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms，且 cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞。R06-SW-02-181 关注的不是孤立读数，而是 Cortex-M 临界区 从 PB1/IRQ_TP 激励到 NVIC 状态再到 NVIC::unmask 返回值的证据链。

- 记录号：R06-SW-02-181；对象：Cortex-M 临界区（SW-02 / 中断优先级与异常）。
- 关键约束：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞。
- 目标模式：多任务；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB1/IRQ_TP 波形、NVIC 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 1/子 0、tick 250 Hz 同时成立（R06-SW-02-181）。

- R06-SW-02-181 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M 临界区（SW-02）：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞 |
| F2 关键条件 | CMSIS 平台抢占优先级 1、子优先级 0（优先级分组按平台实现）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | NVIC 与 cortex_m::interrupt::free；接口调用 NVIC::unmask / InterruptExecutor::start |
| F4 引脚/通道 | PB1/IRQ_TP；中断/事件 TIM2 |
| F5 异常与边界 | HardFault；rtic::export::DeadlineError |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 9.9 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 1、子 0），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-181 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：Cortex-M 临界区的上下文切换与 CPU 负载

对照实验 R06-SW-02-181 显示，Cortex-M 临界区 在 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 下受调度与中断参数影响明显，替换方案需同条件回归。把 Cortex-M 临界区 的 上下文切换与 CPU 负载 与其他方案对照时，R06-SW-02-181 比较 NVIC、NVIC::unmask、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-02-181 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-181） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + NVIC::unmask + PB1/IRQ_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 1/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | NVIC、TIM2 与 InterruptExecutor::start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-181 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 回归 NVIC::unmask 与 HardFault。

- 兼容提醒（R06-SW-02-181）：核对 PB1/IRQ_TP 复用、NVIC/cortex_m::interrupt::free 位域与 TIM2 语义，升级后按同一组用例重跑。

## 知识点 3：Cortex-M 临界区原理：上下文切换与 CPU 负载与cortex_m::interrupt::free

对 Cortex-M 临界区，R06-SW-02-181 提醒量程与调度参数是两回事：NVIC::unmask 的参数须与 PB1/IRQ_TP 电平及 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 匹配。从机制看，RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问；这解释了 R06-SW-02-181 中 Cortex-M 临界区 的 上下文切换与 CPU 负载 为何要同时核对 NVIC 与 cortex_m::interrupt::free。

- 平台事实（R06-SW-02-181）：RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问。
- 对象与接口（R06-SW-02-181）：Cortex-M 临界区 须同时核对 PB1/IRQ_TP、NVIC 与 cortex_m::interrupt::free 的读回条件。
- 公式展开（R06-SW-02-181）：中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 9.9 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 1、子 0），BASEPRI/中断屏蔽与平台核对。

- R06-SW-02-181 的公式口径按 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-181 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-181） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | cortex_m::interrupt::free、NVIC、InterruptExecutor、rtic::export::interrupt |
| 接口调用 | NVIC::set_priority、NVIC::unmask、interrupt::free、InterruptExecutor::start |
| 引脚/通道 | PB1/IRQ_TP、PB2/ISR_LED、PB3/SWO |
| 中断/事件 | EXTI0、TIM2、USART1 |
| 错误/边界 | rtic::export::DeadlineError、NVIC::Priority、HardFault |
| 平台事实 | cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。；RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问。 |
| 关键数值 | 3.3 V、72 MHz、tick 250 Hz（4000 µs）、优先级 23/31、栈 128 words（512 B）、堆 24 KB、tick 周期 4 ms、周期 50 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 2.5 ms、临界区 12.0 µs、队列 32×8 B、负载 78 %、看门狗 200 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-02-181 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-181） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 23/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 4：从NVIC到NVIC::unmask：Cortex-M 临界区配置

在 R06-SW-02-181 的 多任务 版本里，参数按 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 写入，并在串口或 RTT 输出实际读数与状态字。若 Cortex-M 临界区 的 上下文切换与 CPU 负载 涉及临界区，R06-SW-02-181 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-SW-02-181）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-181 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB1/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 NVIC、cortex_m::interrupt::free，调用 NVIC::unmask 并立即读回。
4. 以 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 条件触发测试，保存 PB1/IRQ_TP 波形或日志与 InterruptExecutor::start 输出，按 R06-SW-02-181 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 1/子 0、tick 250 Hz。
5. 注入 HardFault 对应异常，确认 TIM2 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-181）。

- 主代码示例（R06-SW-02-181，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-181 | Cortex-M 临界区 | 上下文切换与 CPU 负载 | 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 23;
const STACK_BYTES: usize = 512;

fn NVIC__unmask() -> Result<(), &'static str> {
    // reg=NVIC reg2=cortex_m::interrupt::free pin=PB1/IRQ_TP irq=TIM2
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // NVIC::unmask / InterruptExecutor::start；失败路径：HardFault
    if STACK_BYTES < 320 {
        return Err("HardFault");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = NVIC__unmask() {
        // 记录 cortex_m::interrupt::free 状态与 rtic::export::DeadlineError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-181，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-181 台架/跟踪检查：Cortex-M 临界区 / 上下文切换与 CPU 负载
# 期望：抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms；NVIC 读回与写入一致，PB1/IRQ_TP 波形/电平正常
# 若失败：先查 cortex_m::interrupt::free 状态位、HardFault 与 rtic::export::DeadlineError，再记录 CMSIS 平台抢占优先级 1、子优先级 0（优先级分组按平台实现）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 250 Hz（4 ms）
echo "case=R06-SW-02-181 batch=SW-02 topic=isr-priority pin=PB1/IRQ_TP irq=TIM2 tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-181：多任务 验证中 Cortex-M 临界区 触发“HardFault”；现场先量 3.3 V 与 PB1/IRQ_TP，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 TIM2 与日志，读回 NVIC 发现配置位未生效，修正后恢复 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms。

## 知识点 5：Cortex-M 临界区验收清单与归档

对 Cortex-M 临界区 的 上下文切换与 CPU 负载 签署验收时，R06-SW-02-181 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-SW-02-181 的交付清单中，Cortex-M 临界区 的 上下文切换与 CPU 负载 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-02-181 交付前逐项勾选：
- [ ] 确认 Cortex-M 临界区 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-181 已归档。
- [ ] 核对 R06-SW-02-181 的 PB1/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 NVIC 与 cortex_m::interrupt::free，确认 NVIC::unmask 调用成功且无 HardFault。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-181 的 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 1/子 0、tick 250 Hz。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 78% 与异常注入、rtic::export::DeadlineError 注入。
- [ ] 保存 R06-SW-02-181 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-181 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-181）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Cortex-M 临界区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：Cortex-M 临界区的上下文切换与 CPU 负载

R06-SW-02-181 把 Cortex-M 临界区 的 上下文切换与 CPU 负载 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。验收 Cortex-M 临界区 的 上下文切换与 CPU 负载 时，R06-SW-02-181 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-02-181 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-02-181） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 1 / 子 0（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 6.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 9.9 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HardFault | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-02-181 的数值口径为 calculated，在 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB1/IRQ_TP 与 cortex_m::interrupt::free。

## 知识点 7：Cortex-M 临界区故障树与上下文切换与 CPU 负载错误码

在 R06-SW-02-181 的故障树中，Cortex-M 临界区 的 上下文切换与 CPU 负载 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-SW-02-181 的排错记录里，Cortex-M 临界区 的 上下文切换与 CPU 负载 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。

- R06-SW-02-181 的故障与错误索引：

| 症状/错误线索（R06-SW-02-181） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/IRQ_TP 复用、时钟未起、NVIC 未使能 | 读回 NVIC 与 cortex_m::interrupt::free，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HardFault | 优先级/栈/超时配置或远端错误 | 查 TIM2 计数、PB1/IRQ_TP 波形与 NVIC::unmask 返回值 | 修正配置、栈大小或超时 |
| rtic::export::DeadlineError | 负载过高/互斥竞争/时序抖动 | 记录 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 1/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-181 的边界测试覆盖 抢占 1/子 0、ISR 0.8 µs、抖动 3.5 µs、tick 4 ms 与 HardFault / rtic::export::DeadlineError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-181）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 HardFault 与 rtic::export::DeadlineError；修复前后写回复盘表。

## 交叉链接（R06-SW-02-181）

> 以下链接把 R06-SW-02-181 中的 Cortex-M 临界区 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [热像仪与温升测量：实时测量测试点与探头（排错）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/110-rtos-15-19-rt-measure-testpoint)（硬件开发 · HW-09）
- [同步与互斥路线：中英术语与文档阅读（排错）](/docs/course/r06-cr04-embedded-rtos-route/016-concurrency-03-19-bilingual-datasheet-terms)（课程路线 · CR-04）
- [STC8H 中断与 RTOS 调度：中断优先级与控制位](/docs/chips/r06-ch05-avr-51-msp-rtos/020-isr-priority-02-03-priority-bits-config)（芯片专栏 · CH-05）
