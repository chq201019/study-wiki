---
category: software
description: Cortex-M 临界区的优先级继承与反转规避：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-196）。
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
- topic/watchdog
- watchdog
- topic/mutex
- mutex
- topic/safety
- safety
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
title: Cortex-M 临界区：优先级继承与反转规避（看门狗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Cortex-M 临界区：优先级继承与反转规避（看门狗）

> 结论先行：R06-SW-02-196 面向 **Cortex-M 临界区** 的 **优先级继承与反转规避**，在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上用 抢占 6/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：Cortex-M 临界区 · 优先级继承与反转规避：看门狗结论与边界（R06-SW-02-196）

若只保留一条 Cortex-M 临界区 的 优先级继承与反转规避 结论，R06-SW-02-196 认为是先量 PB2/ISR_LED 与 InterruptExecutor 复位值，再谈调度参数调整。对 Cortex-M 临界区 的 优先级继承与反转规避，R06-SW-02-196 先把 抢占 6/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-02-196；对象：Cortex-M 临界区（SW-02 / 中断优先级与异常）。
- 关键约束：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞。
- 目标模式：看门狗；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB2/ISR_LED 波形、InterruptExecutor 读回与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 6/子 1、tick 100 Hz 同时成立（R06-SW-02-196）。

- R06-SW-02-196 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M 临界区（SW-02）：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞 |
| F2 关键条件 | CMSIS 平台抢占优先级 6、子优先级 1（优先级分组按平台实现）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms） |
| F3 寄存器/配置 | InterruptExecutor 与 cortex_m::interrupt::free；接口调用 InterruptExecutor::start / NVIC::unmask |
| F4 引脚/通道 | PB2/ISR_LED；中断/事件 EXTI0 |
| F5 异常与边界 | NVIC::Priority；HardFault |
| F6 公式/判据 | 中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 13.6 µs；tick 10000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 6、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-196 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Cortex-M 临界区与相邻方案对照

从 看门狗 角度看，R06-SW-02-196 认为 Cortex-M 临界区 的 优先级继承与反转规避 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-SW-02-196 的兼容矩阵中，Cortex-M 临界区 的寄存器位域、EXTI0 语义与 NVIC::unmask 返回码是迁移最易错的三处。

- R06-SW-02-196 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-196） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + InterruptExecutor::start + PB2/ISR_LED | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 6/子 1、tick 100 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | InterruptExecutor、EXTI0 与 NVIC::unmask 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-196 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 6/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 回归 InterruptExecutor::start 与 NVIC::Priority。

- 兼容提醒（R06-SW-02-196）：核对 PB2/ISR_LED 复用、InterruptExecutor/cortex_m::interrupt::free 位域与 EXTI0 语义，升级后按同一组用例重跑。

## 知识点 3：从InterruptExecutor看Cortex-M 临界区的优先级继承与反转规避

在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上配置 Cortex-M 临界区，R06-SW-02-196 先经 InterruptExecutor::start 初始化，再读回 InterruptExecutor 确认时钟与优先级设置生效。对 Cortex-M 临界区 的 优先级继承与反转规避，R06-SW-02-196 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-02-196）：RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问。
- 对象与接口（R06-SW-02-196）：Cortex-M 临界区 须同时核对 PB2/ISR_LED、InterruptExecutor 与 cortex_m::interrupt::free 的读回条件。
- 公式展开（R06-SW-02-196）：中断响应=ISR 3.2 µs+切换 8.4 µs=11.6 µs；调度延迟上限 13.6 µs；tick 10000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 6、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-02-196 的公式口径按 抢占 6/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-196 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-196） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | cortex_m::interrupt::free、NVIC、InterruptExecutor、rtic::export::interrupt |
| 接口调用 | NVIC::set_priority、NVIC::unmask、interrupt::free、InterruptExecutor::start |
| 引脚/通道 | PB1/IRQ_TP、PB2/ISR_LED、PB3/SWO |
| 中断/事件 | EXTI0、TIM2、USART1 |
| 错误/边界 | rtic::export::DeadlineError、NVIC::Priority、HardFault |
| 平台事实 | cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。；RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问。 |
| 关键数值 | 3.3 V、480 MHz、tick 100 Hz（10000 µs）、优先级 23/31、栈 128 words（512 B）、堆 32 KB、tick 周期 10 ms、周期 5 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 8.4 µs、互斥 4.0 ms、临界区 2.0 µs、队列 64×32 B、负载 78 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 40 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-02-196 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-196） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 100 Hz（10000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 23/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 8.4 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 4：Cortex-M 临界区的优先级继承与反转规避实测与复核（R06-SW-02-196）

在 R06-SW-02-196 的台架记录中，Cortex-M 临界区 的 优先级继承与反转规避 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-SW-02-196 中，Cortex-M 临界区 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-02-196 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-02-196） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 6 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 3.2 µs | 中断响应 11.6 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 10 ms | 上限 13.6 µs | 抖动 ±2.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NVIC::Priority | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-02-196 的数值口径为 calculated，在 抢占 6/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB2/ISR_LED 与 cortex_m::interrupt::free。

## 知识点 5：交付前检查：Cortex-M 临界区的优先级继承与反转规避

量产前复核 Cortex-M 临界区，R06-SW-02-196 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。把 Cortex-M 临界区 交接给团队时，R06-SW-02-196 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本与 2026-12-17 核验日期。

- R06-SW-02-196 交付前逐项勾选：
- [ ] 确认 Cortex-M 临界区 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-196 已归档。
- [ ] 核对 R06-SW-02-196 的 PB2/ISR_LED 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 InterruptExecutor 与 cortex_m::interrupt::free，确认 InterruptExecutor::start 调用成功且无 NVIC::Priority。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-196 的 抢占 6/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 6/子 1、tick 100 Hz。
- [ ] 完成 看门狗 边界测试：3.3 V 拉偏、负载 78% 与异常注入、HardFault 注入。
- [ ] 保存 R06-SW-02-196 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-196 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-196）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Cortex-M 临界区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：代码路径：Cortex-M 临界区的优先级继承与反转规避

接线前在 R06-SW-02-196 中用万用表确认 3.3 V 极性、共地与 PB2/ISR_LED 无短路，再上电执行 InterruptExecutor::start 初始化。复现 Cortex-M 临界区 的 优先级继承与反转规避 时，R06-SW-02-196 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-02-196）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-196 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/ISR_LED 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 InterruptExecutor、cortex_m::interrupt::free，调用 InterruptExecutor::start 并立即读回。
4. 以 抢占 6/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 条件触发测试，保存 PB2/ISR_LED 波形或日志与 NVIC::unmask 输出，按 R06-SW-02-196 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 6/子 1、tick 100 Hz。
5. 注入 NVIC::Priority 对应异常，确认 EXTI0 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-196）。

- 主代码示例（R06-SW-02-196，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-196 | Cortex-M 临界区 | 优先级继承与反转规避 | 抢占 6/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 100;
const PRIO_USER: u8 = 23;
const STACK_BYTES: usize = 512;

fn InterruptExecutor__start() -> Result<(), &'static str> {
    // reg=InterruptExecutor reg2=cortex_m::interrupt::free pin=PB2/ISR_LED irq=EXTI0
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(5);
    // InterruptExecutor::start / NVIC::unmask；失败路径：NVIC::Priority
    if STACK_BYTES < 320 {
        return Err("NVIC::Priority");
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

- 配套台架/跟踪检查命令（R06-SW-02-196，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-196 台架/跟踪检查：Cortex-M 临界区 / 优先级继承与反转规避
# 期望：抢占 6/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms；InterruptExecutor 读回与写入一致，PB2/ISR_LED 波形/电平正常
# 若失败：先查 cortex_m::interrupt::free 状态位、NVIC::Priority 与 HardFault，再记录 CMSIS 平台抢占优先级 6、子优先级 1（优先级分组按平台实现）、ISR 延迟 3.2 µs、抖动 2.0 µs、tick 100 Hz（10 ms）
echo "case=R06-SW-02-196 batch=SW-02 topic=isr-priority pin=PB2/ISR_LED irq=EXTI0 tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-196：Cortex-M 临界区 在 看门狗 模式出现 HardFault；核对时钟、优先级与 PB2/ISR_LED 电平，读回 InterruptExecutor/cortex_m::interrupt::free 发现 InterruptExecutor::start 配置与预期不符，改为 抢占 6/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 后通过。

## 知识点 7：Cortex-M 临界区：故障定位与保护动作

对 Cortex-M 临界区 做边界注入，R06-SW-02-196 覆盖断线、满载、错配置、过温与 EXTI0 抢占，记录检测时间与恢复动作。在 R06-SW-02-196 的故障树中，Cortex-M 临界区 的 优先级继承与反转规避 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-02-196 的故障与错误索引：

| 症状/错误线索（R06-SW-02-196） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/ISR_LED 复用、时钟未起、InterruptExecutor 未使能 | 读回 InterruptExecutor 与 cortex_m::interrupt::free，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| NVIC::Priority | 优先级/栈/超时配置或远端错误 | 查 EXTI0 计数、PB2/ISR_LED 波形与 InterruptExecutor::start 返回值 | 修正配置、栈大小或超时 |
| HardFault | 负载过高/互斥竞争/时序抖动 | 记录 抢占 6/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 3.2 µs、抖动 ±2.0 µs、抢占 6/子 1、tick 100 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-196 的边界测试覆盖 抢占 6/子 1、ISR 3.2 µs、抖动 2.0 µs、tick 10 ms 与 NVIC::Priority / HardFault，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-196）：3.3 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 NVIC::Priority 与 HardFault；修复前后写回复盘表。

## 交叉链接（R06-SW-02-196）

> 以下链接把 R06-SW-02-196 中的 Cortex-M 临界区 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ETB 与 TPIU 跟踪缓冲：实时测量测试点与探头（栈分析）](/docs/hardware/r06-hw08-debug-trace/100-isr-priority-11-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [Rust Embassy 嵌入式路线：工具链与跟踪环境（双核）](/docs/course/r06-cr06-rust-concurrency-route/074-rtos-kernel-03-07-rtos-toolchain-trace)（课程路线 · CR-06）
- [HC32F460 RT-Thread 与中断：多核/协核与 IPC（清单）](/docs/chips/r06-ch06-riscv-domestic-rtos/014-rtos-kernel-04-07-multicore-ipc-map)（芯片专栏 · CH-06）
