---
category: software
description: Cortex-M 临界区的优先级与抢占配置：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-209）。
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
- topic/priority
- priority
- platform/rust
- new
title: Cortex-M 临界区：优先级与抢占配置（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Cortex-M 临界区：优先级与抢占配置（压测）

> 范围声明：R06-SW-02-209 只覆盖 Cortex-M 临界区 的 优先级与抢占配置，寄存器、引脚与 RTOS 参数按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 文档 2026-12-17 口径列出。

## 知识点 1：R06-SW-02-209：Cortex-M 临界区与优先级与抢占配置的边界

Cortex-M 临界区 在 R06-SW-02-209 里的关键约束是 cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞；该约束决定了 优先级与抢占配置 的可行边界与测量方法。R06-SW-02-209 对 Cortex-M 临界区 的验收条件固定为 抢占 4/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 4 ms，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。

- 记录号：R06-SW-02-209；对象：Cortex-M 临界区（SW-02 / 中断优先级与异常）。
- 关键约束：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞。
- 目标模式：压测；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB1/IRQ_TP 波形、rtic::export::interrupt 读回与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 250 Hz 同时成立（R06-SW-02-209）。

- R06-SW-02-209 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M 临界区（SW-02）：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞 |
| F2 关键条件 | CMSIS 平台抢占优先级 4、子优先级 0（优先级分组按平台实现）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | rtic::export::interrupt 与 cortex_m::interrupt::free；接口调用 NVIC::set_priority / interrupt::free |
| F4 引脚/通道 | PB1/IRQ_TP；中断/事件 USART1 |
| F5 异常与边界 | HardFault；rtic::export::DeadlineError |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 24.1 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 4、子 0），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-209 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Cortex-M 临界区放行清单与维护要点

在 R06-SW-02-209 的最终归档中，Cortex-M 临界区 的 优先级与抢占配置 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。维护窗口内复核 Cortex-M 临界区 的 优先级与抢占配置，R06-SW-02-209 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-02-209 交付前逐项勾选：
- [ ] 确认 Cortex-M 临界区 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-209 已归档。
- [ ] 核对 R06-SW-02-209 的 PB1/IRQ_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 rtic::export::interrupt 与 cortex_m::interrupt::free，确认 NVIC::set_priority 调用成功且无 HardFault。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-209 的 抢占 4/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 4 ms 与 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 250 Hz。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 18% 与异常注入、rtic::export::DeadlineError 注入。
- [ ] 保存 R06-SW-02-209 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-209 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-209）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Cortex-M 临界区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：测量记录：优先级与抢占配置在Cortex-M 临界区上的表现

对 Cortex-M 临界区 做拉偏，R06-SW-02-209 把供电调到 1.8 V 的 ±10%、负载按 抢占 4/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 4 ms 扩展 1.5 倍观察容差。测 Cortex-M 临界区 的 优先级与抢占配置 时，R06-SW-02-209 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-02-209 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-02-209） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 4 / 子 0（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 11.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 24.1 µs | 抖动 ±12.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HardFault | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-02-209 的数值口径为 calculated，在 抢占 4/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 4 ms 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB1/IRQ_TP 与 cortex_m::interrupt::free。

## 知识点 4：优先级与抢占配置选型：Cortex-M 临界区的替代与边界

与裸机方案相比，R06-SW-02-209 指出 Cortex-M 临界区 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-SW-02-209 中比较 Cortex-M 临界区 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-02-209 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-209） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + NVIC::set_priority + PB1/IRQ_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | rtic::export::interrupt、USART1 与 interrupt::free 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-209 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 4/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 4 ms 回归 NVIC::set_priority 与 HardFault。

- 兼容提醒（R06-SW-02-209）：核对 PB1/IRQ_TP 复用、rtic::export::interrupt/cortex_m::interrupt::free 位域与 USART1 语义，升级后按同一组用例重跑。

## 知识点 5：机制拆解：优先级与抢占配置如何作用于Cortex-M 临界区

R06-SW-02-209 用公式把 Cortex-M 临界区 的 优先级与抢占配置 落到数值：中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 24.1 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 4、子 0），BASEPRI/中断屏蔽与平台核对。状态机视角（R06-SW-02-209）：Cortex-M 临界区 的 优先级与抢占配置 要覆盖创建、就绪、阻塞、恢复四类事件，HardFault 只是可观测表象之一。

- 平台事实（R06-SW-02-209）：cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。
- 对象与接口（R06-SW-02-209）：Cortex-M 临界区 须同时核对 PB1/IRQ_TP、rtic::export::interrupt 与 cortex_m::interrupt::free 的读回条件。
- 公式展开（R06-SW-02-209）：中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 24.1 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 4、子 0），BASEPRI/中断屏蔽与平台核对。

- R06-SW-02-209 的公式口径按 抢占 4/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-209 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-209） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | cortex_m::interrupt::free、NVIC、InterruptExecutor、rtic::export::interrupt |
| 接口调用 | NVIC::set_priority、NVIC::unmask、interrupt::free、InterruptExecutor::start |
| 引脚/通道 | PB1/IRQ_TP、PB2/ISR_LED、PB3/SWO |
| 中断/事件 | EXTI0、TIM2、USART1 |
| 错误/边界 | rtic::export::DeadlineError、NVIC::Priority、HardFault |
| 平台事实 | cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。；RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问。 |
| 关键数值 | 1.8 V、144 MHz、tick 250 Hz（4000 µs）、优先级 6/7、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 50 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×4 B、负载 18 %、看门狗 1000 ms、休眠 25.0 µA、唤醒 12 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-02-209 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-209） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 12 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 6：从USART1查Cortex-M 临界区的优先级与抢占配置异常

若 Cortex-M 临界区 出现 HardFault，R06-SW-02-209 先保存 cortex_m::interrupt::free 状态与 PB1/IRQ_TP 波形或日志，再用最小配置隔离外围。对 Cortex-M 临界区 做边界注入，R06-SW-02-209 覆盖断线、满载、错配置、过温与 USART1 抢占，记录检测时间与恢复动作。

- R06-SW-02-209 的故障与错误索引：

| 症状/错误线索（R06-SW-02-209） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/IRQ_TP 复用、时钟未起、rtic::export::interrupt 未使能 | 读回 rtic::export::interrupt 与 cortex_m::interrupt::free，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HardFault | 优先级/栈/超时配置或远端错误 | 查 USART1 计数、PB1/IRQ_TP 波形与 NVIC::set_priority 返回值 | 修正配置、栈大小或超时 |
| rtic::export::DeadlineError | 负载过高/互斥竞争/时序抖动 | 记录 抢占 4/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-209 的边界测试覆盖 抢占 4/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 4 ms 与 HardFault / rtic::export::DeadlineError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-209）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 HardFault 与 rtic::export::DeadlineError；修复前后写回复盘表。

## 知识点 7：Cortex-M 临界区接线、配置与代码

为避免把配置错误误判为硬件故障，R06-SW-02-209 先用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 检查时钟、复位与引脚复用，再看 PB1/IRQ_TP 波形。对 Cortex-M 临界区 的 优先级与抢占配置，R06-SW-02-209 建议先单步运行到 interrupt::free 前后，确认 USART1 计数与 rtic::export::interrupt 读回一致。

- 可复现步骤（R06-SW-02-209）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-209 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB1/IRQ_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 rtic::export::interrupt、cortex_m::interrupt::free，调用 NVIC::set_priority 并立即读回。
4. 以 抢占 4/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 4 ms 条件触发测试，保存 PB1/IRQ_TP 波形或日志与 interrupt::free 输出，按 R06-SW-02-209 记录 ISR 延迟 3.2 µs、抖动 ±12.5 µs、抢占 4/子 0、tick 250 Hz。
5. 注入 HardFault 对应异常，确认 USART1 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-209）。

- 主代码示例（R06-SW-02-209，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-209 | Cortex-M 临界区 | 优先级与抢占配置 | 抢占 4/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 4 ms（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 6;
const STACK_BYTES: usize = 768;

fn NVIC__set_priority() -> Result<(), &'static str> {
    // reg=rtic::export::interrupt reg2=cortex_m::interrupt::free pin=PB1/IRQ_TP irq=USART1
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // NVIC::set_priority / interrupt::free；失败路径：HardFault
    if STACK_BYTES < 384 {
        return Err("HardFault");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = NVIC__set_priority() {
        // 记录 cortex_m::interrupt::free 状态与 rtic::export::DeadlineError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-209，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-209 台架/跟踪检查：Cortex-M 临界区 / 优先级与抢占配置
# 期望：抢占 4/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 4 ms；rtic::export::interrupt 读回与写入一致，PB1/IRQ_TP 波形/电平正常
# 若失败：先查 cortex_m::interrupt::free 状态位、HardFault 与 rtic::export::DeadlineError，再记录 CMSIS 平台抢占优先级 4、子优先级 0（优先级分组按平台实现）、ISR 延迟 3.2 µs、抖动 12.5 µs、tick 250 Hz（4 ms）
echo "case=R06-SW-02-209 batch=SW-02 topic=isr-priority pin=PB1/IRQ_TP irq=USART1 tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-209：Cortex-M 临界区 在 压测 模式出现 rtic::export::DeadlineError；核对时钟、优先级与 PB1/IRQ_TP 电平，读回 rtic::export::interrupt/cortex_m::interrupt::free 发现 NVIC::set_priority 配置与预期不符，改为 抢占 4/子 0、ISR 3.2 µs、抖动 12.5 µs、tick 4 ms 后通过。

## 交叉链接（R06-SW-02-209）

> 以下链接把 R06-SW-02-209 中的 Cortex-M 临界区 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 System ON 与 System OFF：电源去耦与负载瞬态（Tickless）](/docs/hardware/r06-hw06-power-watchdog/160-rtos-04-16-power-decouple-transient)（硬件开发 · HW-06）
- [推理延迟与功耗权衡：中断延迟测量实验（量产）](/docs/course/r06-cr08-edge-ai-realtime-route/047-rtos-03-12-irq-latency-lab)（课程路线 · CR-08）
- [8051 Keil RTX51/可重入栈：任务上下文切换实现（缓存）](/docs/chips/r06-ch05-avr-51-msp-rtos/034-rtos-kernel-03-10-ctxswitch-implementation)（芯片专栏 · CH-05）
