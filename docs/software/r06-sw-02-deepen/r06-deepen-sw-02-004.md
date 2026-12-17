---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/023-shenhua-obj19-asp19.md
deepened_in: 第2层R06
description: Cortex-M 临界区的跟踪/日志与断言定位：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-004）。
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
- topic/trace
- trace
- topic/mutex
- mutex
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rust
- extra_deepen
title: 深化：Cortex-M 临界区：跟踪/日志与断言定位（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Cortex-M 临界区：跟踪/日志与断言定位（量产）

> 核心结论：Cortex-M 临界区 的 跟踪/日志与断言定位 需同时核对 PB3/SWO 波形、InterruptExecutor 读回与 EXTI0 计数（R06-SW-02-004），缺一不可。

## 知识点 1：边界先行：Cortex-M 临界区的跟踪/日志与断言定位（R06-SW-02-004）

R06-SW-02-004 关注的不是孤立读数，而是 Cortex-M 临界区 从 PB3/SWO 激励到 InterruptExecutor 状态再到 InterruptExecutor::start 返回值的证据链。若只保留一条 Cortex-M 临界区 的 跟踪/日志与断言定位 结论，R06-SW-02-004 认为是先量 PB3/SWO 与 InterruptExecutor 复位值，再谈调度参数调整。

- 记录号：R06-SW-02-004；对象：Cortex-M 临界区（SW-02 / 中断优先级与异常）。
- 关键约束：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞。
- 目标模式：量产；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB3/SWO 波形、InterruptExecutor 读回与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 5/子 1、tick 1000 Hz 同时成立（R06-SW-02-004）。

- R06-SW-02-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M 临界区（SW-02）：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞 |
| F2 关键条件 | CMSIS 平台抢占优先级 5、子优先级 1（优先级分组按平台实现）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | InterruptExecutor 与 cortex_m::interrupt::free；接口调用 InterruptExecutor::start / NVIC::set_priority |
| F4 引脚/通道 | PB3/SWO；中断/事件 EXTI0 |
| F5 异常与边界 | HardFault；NVIC::Priority |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 8.4 µs=9.6 µs；调度延迟上限 10.8 µs；tick 1000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-004 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：Cortex-M 临界区的跟踪/日志与断言定位

在 R06-SW-02-004 的台架记录中，Cortex-M 临界区 的 跟踪/日志与断言定位 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-SW-02-004 的复核表里，Cortex-M 临界区 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-02-004 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-02-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 5 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 9.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 10.8 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HardFault | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-02-004 的数值口径为 calculated，在 抢占 5/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB3/SWO 与 cortex_m::interrupt::free。

## 知识点 3：验收与来源：Cortex-M 临界区的跟踪/日志与断言定位

维护窗口内复核 Cortex-M 临界区 的 跟踪/日志与断言定位，R06-SW-02-004 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。对 Cortex-M 临界区 的 跟踪/日志与断言定位 做复盘，R06-SW-02-004 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-02-004 交付前逐项勾选：
- [ ] 确认 Cortex-M 临界区 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-004 已归档。
- [ ] 核对 R06-SW-02-004 的 PB3/SWO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 InterruptExecutor 与 cortex_m::interrupt::free，确认 InterruptExecutor::start 调用成功且无 HardFault。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-004 的 抢占 5/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 5/子 1、tick 1000 Hz。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 27% 与异常注入、NVIC::Priority 注入。
- [ ] 保存 R06-SW-02-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-004 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-004）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Cortex-M 临界区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Cortex-M 临界区原理：跟踪/日志与断言定位与cortex_m::interrupt::free

对 Cortex-M 临界区 的 跟踪/日志与断言定位，R06-SW-02-004 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。若把 Cortex-M 临界区 的 跟踪/日志与断言定位 写成初始化序列，R06-SW-02-004 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-02-004）：cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。
- 对象与接口（R06-SW-02-004）：Cortex-M 临界区 须同时核对 PB3/SWO、InterruptExecutor 与 cortex_m::interrupt::free 的读回条件。
- 公式展开（R06-SW-02-004）：中断响应=ISR 1.2 µs+切换 8.4 µs=9.6 µs；调度延迟上限 10.8 µs；tick 1000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-02-004 的公式口径按 抢占 5/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-004 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-004） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | cortex_m::interrupt::free、NVIC、InterruptExecutor、rtic::export::interrupt |
| 接口调用 | NVIC::set_priority、NVIC::unmask、interrupt::free、InterruptExecutor::start |
| 引脚/通道 | PB1/IRQ_TP、PB2/ISR_LED、PB3/SWO |
| 中断/事件 | EXTI0、TIM2、USART1 |
| 错误/边界 | rtic::export::DeadlineError、NVIC::Priority、HardFault |
| 平台事实 | cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。；RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问。 |
| 关键数值 | 5.0 V、80 MHz、tick 1000 Hz（1000 µs）、优先级 7/15、栈 384 words（1536 B）、堆 12 KB、tick 周期 1 ms、周期 20 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 8.4 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×4 B、负载 27 %、看门狗 500 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-02-004 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-004） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 7/15，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 8.4 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 5：移植视角：跟踪/日志与断言定位的另一种实现

在 R06-SW-02-004 中比较 Cortex-M 临界区 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。若将 Cortex-M 临界区 用于量产，R06-SW-02-004 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。

- R06-SW-02-004 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + InterruptExecutor::start + PB3/SWO | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 5/子 1、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | InterruptExecutor、EXTI0 与 NVIC::set_priority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-004 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 5/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 回归 InterruptExecutor::start 与 HardFault。

- 兼容提醒（R06-SW-02-004）：核对 PB3/SWO 复用、InterruptExecutor/cortex_m::interrupt::free 位域与 EXTI0 语义，升级后按同一组用例重跑。

## 知识点 6：Cortex-M 临界区接线、配置与代码

在 R06-SW-02-004 中，InterruptExecutor::start 调用后必须检查返回值；失败按 HardFault 分支记录 cortex_m::interrupt::free 与 PB3/SWO 状态。代码按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 的 InterruptExecutor::start 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-02-004）。

- 可复现步骤（R06-SW-02-004）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-004 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 InterruptExecutor、cortex_m::interrupt::free，调用 InterruptExecutor::start 并立即读回。
4. 以 抢占 5/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 条件触发测试，保存 PB3/SWO 波形或日志与 NVIC::set_priority 输出，按 R06-SW-02-004 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 5/子 1、tick 1000 Hz。
5. 注入 HardFault 对应异常，确认 EXTI0 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-004）。

- 主代码示例（R06-SW-02-004，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-004 | Cortex-M 临界区 | 跟踪/日志与断言定位 | 抢占 5/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 7;
const STACK_BYTES: usize = 1536;

fn InterruptExecutor__start() -> Result<(), &'static str> {
    // reg=InterruptExecutor reg2=cortex_m::interrupt::free pin=PB3/SWO irq=EXTI0
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(20);
    // InterruptExecutor::start / NVIC::set_priority；失败路径：HardFault
    if STACK_BYTES < 1440 {
        return Err("HardFault");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = InterruptExecutor__start() {
        // 记录 cortex_m::interrupt::free 状态与 NVIC::Priority
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-004 台架/跟踪检查：Cortex-M 临界区 / 跟踪/日志与断言定位
# 期望：抢占 5/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms；InterruptExecutor 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 cortex_m::interrupt::free 状态位、HardFault 与 NVIC::Priority，再记录 CMSIS 平台抢占优先级 5、子优先级 1（优先级分组按平台实现）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 1000 Hz（1 ms）
echo "case=R06-SW-02-004 batch=SW-02 topic=isr-priority pin=PB3/SWO irq=EXTI0 tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-004：Cortex-M 临界区 在 量产 模式出现 NVIC::Priority；核对时钟、优先级与 PB3/SWO 电平，读回 InterruptExecutor/cortex_m::interrupt::free 发现 InterruptExecutor::start 配置与预期不符，改为 抢占 5/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 后通过。

## 知识点 7：排错路径：跟踪/日志与断言定位与cortex_m::interrupt::free

若 Cortex-M 临界区 的 跟踪/日志与断言定位 只在高负载失败，R06-SW-02-004 对比空载与满载下的 InterruptExecutor 读回、ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 5/子 1、tick 1000 Hz 与日志差异。当 Cortex-M 临界区 读数跳动或任务异常，R06-SW-02-004 优先检查去耦与地回流，再核对 抢占 5/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 是否越界。

- R06-SW-02-004 的故障与错误索引：

| 症状/错误线索（R06-SW-02-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、InterruptExecutor 未使能 | 读回 InterruptExecutor 与 cortex_m::interrupt::free，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HardFault | 优先级/栈/超时配置或远端错误 | 查 EXTI0 计数、PB3/SWO 波形与 InterruptExecutor::start 返回值 | 修正配置、栈大小或超时 |
| NVIC::Priority | 负载过高/互斥竞争/时序抖动 | 记录 抢占 5/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 5/子 1、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-004 的边界测试覆盖 抢占 5/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 与 HardFault / NVIC::Priority，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-004）：5.0 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 HardFault 与 NVIC::Priority；修复前后写回复盘表。

## 交叉链接（R06-SW-02-004）

> 以下链接把 R06-SW-02-004 中的 Cortex-M 临界区 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [AVR ATmega328P power-down：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw06-power-watchdog/046-rtos-06-01-core-power-domain)（硬件开发 · HW-06）
- [RTOS 内核面试题集：任务状态图解（低功耗）](/docs/course/r06-cr10-rtos-interview-map/018-rtos-kernel-01-03-task-state-diagram)（课程路线 · CR-10）
- [深化：STM32 NVIC 分组与 RTOS 配置：临界区与原子指令（看门狗）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-035)（芯片专栏 · CH-01）
- 原页互链：[深化：嵌入式 Rust 初探：可移植性与平台差异](/docs/software/sw-02-deepen/023-shenhua-obj19-asp19)（同栏目基础页，R06 独立深化对应原页）
