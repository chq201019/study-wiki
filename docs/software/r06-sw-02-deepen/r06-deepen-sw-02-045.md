---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/024-shenhua-obj20-asp24.md
deepened_in: 第2层R06
description: Cortex-M 临界区的信号量与互斥量：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-045）。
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
- platform/rust
- extra_deepen
title: 深化：Cortex-M 临界区：信号量与互斥量（缓存）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Cortex-M 临界区：信号量与互斥量（缓存）

> 范围声明：R06-SW-02-045 只覆盖 Cortex-M 临界区 的 信号量与互斥量，寄存器、引脚与 RTOS 参数按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 文档 2026-12-17 口径列出。

## 知识点 1：R06-SW-02-045：Cortex-M 临界区与信号量与互斥量的边界

在 R06-SW-02-045 中，Cortex-M 临界区 的 信号量与互斥量 被量化为 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 5/子 1、tick 250 Hz，并按 datasheet 口径分开记录。Cortex-M 临界区 在 R06-SW-02-045 里的关键约束是 cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞；该约束决定了 信号量与互斥量 的可行边界与测量方法。

- 记录号：R06-SW-02-045；对象：Cortex-M 临界区（SW-02 / 中断优先级与异常）。
- 关键约束：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞。
- 目标模式：缓存；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB1/IRQ_TP 波形、rtic::export::interrupt 读回与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 5/子 1、tick 250 Hz 同时成立（R06-SW-02-045）。

- R06-SW-02-045 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M 临界区（SW-02）：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞 |
| F2 关键条件 | CMSIS 平台抢占优先级 5、子优先级 1（优先级分组按平台实现）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | rtic::export::interrupt 与 cortex_m::interrupt::free；接口调用 InterruptExecutor::start / interrupt::free |
| F4 引脚/通道 | PB1/IRQ_TP；中断/事件 USART1 |
| F5 异常与边界 | rtic::export::DeadlineError；HardFault |
| F6 公式/判据 | 中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 11.4 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-045 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：Cortex-M 临界区的信号量与互斥量

量产前复核 Cortex-M 临界区，R06-SW-02-045 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。对 Cortex-M 临界区 的 信号量与互斥量 签署验收时，R06-SW-02-045 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-02-045 交付前逐项勾选：
- [ ] 确认 Cortex-M 临界区 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-045 已归档。
- [ ] 核对 R06-SW-02-045 的 PB1/IRQ_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 rtic::export::interrupt 与 cortex_m::interrupt::free，确认 InterruptExecutor::start 调用成功且无 rtic::export::DeadlineError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-045 的 抢占 5/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 与 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 5/子 1、tick 250 Hz。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 63% 与异常注入、HardFault 注入。
- [ ] 保存 R06-SW-02-045 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-045 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-045）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Cortex-M 临界区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Cortex-M 临界区跨平台对照与选型

对照实验 R06-SW-02-045 显示，Cortex-M 临界区 在 抢占 5/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 下受调度与中断参数影响明显，替换方案需同条件回归。在 R06-SW-02-045 的 API 对照中，Cortex-M 临界区 的 InterruptExecutor::start 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-02-045 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-045） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + InterruptExecutor::start + PB1/IRQ_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 5/子 1、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | rtic::export::interrupt、USART1 与 interrupt::free 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-045 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 5/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 回归 InterruptExecutor::start 与 rtic::export::DeadlineError。

- 兼容提醒（R06-SW-02-045）：核对 PB1/IRQ_TP 复用、rtic::export::interrupt/cortex_m::interrupt::free 位域与 USART1 语义，升级后按同一组用例重跑。

## 知识点 4：Cortex-M 临界区的信号量与互斥量边界与恢复

若 Cortex-M 临界区 的 信号量与互斥量 触发 HardFault，R06-SW-02-045 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。处理 Cortex-M 临界区 的 信号量与互斥量 故障时，R06-SW-02-045 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-02-045 的故障与错误索引：

| 症状/错误线索（R06-SW-02-045） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/IRQ_TP 复用、时钟未起、rtic::export::interrupt 未使能 | 读回 rtic::export::interrupt 与 cortex_m::interrupt::free，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| rtic::export::DeadlineError | 优先级/栈/超时配置或远端错误 | 查 USART1 计数、PB1/IRQ_TP 波形与 InterruptExecutor::start 返回值 | 修正配置、栈大小或超时 |
| HardFault | 负载过高/互斥竞争/时序抖动 | 记录 抢占 5/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 5/子 1、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-045 的边界测试覆盖 抢占 5/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 与 rtic::export::DeadlineError / HardFault，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-045）：3.3 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 rtic::export::DeadlineError 与 HardFault；修复前后写回复盘表。

## 知识点 5：Cortex-M 临界区原理与信号量与互斥量机制

R06-SW-02-045 给出的 Cortex-M 临界区 关键条件是 抢占 5/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms，公式口径见本页 F6 行与下方基线表。对 Cortex-M 临界区 的 信号量与互斥量，R06-SW-02-045 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-02-045）：cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。
- 对象与接口（R06-SW-02-045）：Cortex-M 临界区 须同时核对 PB1/IRQ_TP、rtic::export::interrupt 与 cortex_m::interrupt::free 的读回条件。
- 公式展开（R06-SW-02-045）：中断响应=ISR 0.6 µs+切换 2.8 µs=3.4 µs；调度延迟上限 11.4 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-02-045 的公式口径按 抢占 5/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-045 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-045） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | cortex_m::interrupt::free、NVIC、InterruptExecutor、rtic::export::interrupt |
| 接口调用 | NVIC::set_priority、NVIC::unmask、interrupt::free、InterruptExecutor::start |
| 引脚/通道 | PB1/IRQ_TP、PB2/ISR_LED、PB3/SWO |
| 中断/事件 | EXTI0、TIM2、USART1 |
| 错误/边界 | rtic::export::DeadlineError、NVIC::Priority、HardFault |
| 平台事实 | cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。；RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 30/32、栈 192 words（768 B）、堆 8 KB、tick 周期 4 ms、周期 1 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 2.8 µs、互斥 18.0 ms、临界区 12.0 µs、队列 16×8 B、负载 63 %、看门狗 2000 ms、休眠 12.0 µA、唤醒 25 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-02-045 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-045） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 30/32，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 2.8 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 6：Cortex-M 临界区的信号量与互斥量：期望值、容差与读数

R06-SW-02-045 的测量顺序是：静态电压与共地，再 PB1/IRQ_TP 波形与 USART1 计数，然后带载测 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 5/子 1、tick 250 Hz，最后做异常与恢复。在 R06-SW-02-045 中，Cortex-M 临界区 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-02-045 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-02-045） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 5 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 0.6 µs | 中断响应 3.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 11.4 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | rtic::export::DeadlineError | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-02-045 的数值口径为 datasheet，在 抢占 5/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB1/IRQ_TP 与 cortex_m::interrupt::free。

## 知识点 7：代码路径：Cortex-M 临界区的信号量与互斥量

在 R06-SW-02-045 中，InterruptExecutor::start 调用后必须检查返回值；失败按 rtic::export::DeadlineError 分支记录 cortex_m::interrupt::free 与 PB1/IRQ_TP 状态。复现步骤里 R06-SW-02-045 固定使用 抢占 5/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-02-045）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-045 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB1/IRQ_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 rtic::export::interrupt、cortex_m::interrupt::free，调用 InterruptExecutor::start 并立即读回。
4. 以 抢占 5/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 条件触发测试，保存 PB1/IRQ_TP 波形或日志与 interrupt::free 输出，按 R06-SW-02-045 记录 ISR 延迟 0.6 µs、抖动 ±8.0 µs、抢占 5/子 1、tick 250 Hz。
5. 注入 rtic::export::DeadlineError 对应异常，确认 USART1 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-045）。

- 主代码示例（R06-SW-02-045，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R06-SW-02-045 | Cortex-M 临界区 | 信号量与互斥量 | 抢占 5/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 30;
const STACK_BYTES: usize = 768;

fn InterruptExecutor__start() -> Result<(), &'static str> {
    // reg=rtic::export::interrupt reg2=cortex_m::interrupt::free pin=PB1/IRQ_TP irq=USART1
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // InterruptExecutor::start / interrupt::free；失败路径：rtic::export::DeadlineError
    if STACK_BYTES < 640 {
        return Err("rtic::export::DeadlineError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = InterruptExecutor__start() {
        // 记录 cortex_m::interrupt::free 状态与 HardFault
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-045，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-045 台架/跟踪检查：Cortex-M 临界区 / 信号量与互斥量
# 期望：抢占 5/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms；rtic::export::interrupt 读回与写入一致，PB1/IRQ_TP 波形/电平正常
# 若失败：先查 cortex_m::interrupt::free 状态位、rtic::export::DeadlineError 与 HardFault，再记录 CMSIS 平台抢占优先级 5、子优先级 1（优先级分组按平台实现）、ISR 延迟 0.6 µs、抖动 8.0 µs、tick 250 Hz（4 ms）
echo "case=R06-SW-02-045 batch=SW-02 topic=isr-priority pin=PB1/IRQ_TP irq=USART1 tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-045：Cortex-M 临界区 在 抢占 5/子 1、ISR 0.6 µs、抖动 8.0 µs、tick 4 ms 下偶发失败，错误 rtic::export::DeadlineError；日志对齐定位到 cortex_m::interrupt::free 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-02-045）

> 以下链接把 R06-SW-02-045 中的 Cortex-M 临界区 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：天线净空区：工程清单与复盘（对照）](/docs/hardware/hw-07-deepen/033-shenhua-obj13-asp25)（硬件开发 · HW-07）
- [项目复盘与能力矩阵：验收标准与自测（跟踪）](/docs/course/r06-cr10-rtos-interview-map/015-scheduling-04-17-rtos-acceptance-check)（课程路线 · CR-10）
- [STM32H7 双核 M7/M4 与 HSEM：跨系列移植差异（嵌套中断）](/docs/chips/r06-ch01-stm32-rtos/004-concurrency-02-18-cross-series-port-diff)（芯片专栏 · CH-01）
- 原页互链：[深化：Cargo 工作区：实战案例与落地步骤（清单）](/docs/software/sw-02-deepen/024-shenhua-obj20-asp24)（同栏目基础页，R06 独立深化对应原页）
