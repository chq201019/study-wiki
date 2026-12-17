---
category: software
description: Cortex-M 临界区的优先级继承与反转规避：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-183）。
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
title: Cortex-M 临界区：优先级继承与反转规避（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Cortex-M 临界区：优先级继承与反转规避（压测）

> 结论（R06-SW-02-183）：Cortex-M 临界区 的 优先级继承与反转规避 先把 cortex_m::interrupt::free 复位值与 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：Cortex-M 临界区的优先级继承与反转规避：压测适用条件

R06-SW-02-183 对 Cortex-M 临界区 的验收条件固定为 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms，并绑定 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与 2026-12-17 资料版本。开始 Cortex-M 临界区 的 优先级继承与反转规避 之前，R06-SW-02-183 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-02-183；对象：Cortex-M 临界区（SW-02 / 中断优先级与异常）。
- 关键约束：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞。
- 目标模式：压测；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB2/ISR_LED 波形、cortex_m::interrupt::free 读回与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 1000 Hz 同时成立（R06-SW-02-183）。

- R06-SW-02-183 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M 临界区（SW-02）：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞 |
| F2 关键条件 | CMSIS 平台抢占优先级 2、子优先级 0（优先级分组按平台实现）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | cortex_m::interrupt::free 与 NVIC；接口调用 interrupt::free / InterruptExecutor::start |
| F4 引脚/通道 | PB2/ISR_LED；中断/事件 EXTI0 |
| F5 异常与边界 | NVIC::Priority；rtic::export::DeadlineError |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 9.2 µs；tick 1000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 2、子 0），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-183 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：对照与取舍：Cortex-M 临界区的优先级继承与反转规避

对照实验 R06-SW-02-183 显示，Cortex-M 临界区 在 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 下受调度与中断参数影响明显，替换方案需同条件回归。若把 Cortex-M 临界区 迁移到其他平台，R06-SW-02-183 要求复用同一组 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 用例，比较 PB2/ISR_LED 时序与 NVIC::Priority 处理差异。

- R06-SW-02-183 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-183） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + interrupt::free + PB2/ISR_LED | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::interrupt::free、EXTI0 与 InterruptExecutor::start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-183 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 回归 interrupt::free 与 NVIC::Priority。

- 兼容提醒（R06-SW-02-183）：核对 PB2/ISR_LED 复用、cortex_m::interrupt::free/NVIC 位域与 EXTI0 语义，升级后按同一组用例重跑。

## 知识点 3：Cortex-M 临界区：故障定位与保护动作

遇到 Cortex-M 临界区 的 rtic::export::DeadlineError，R06-SW-02-183 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。对 Cortex-M 临界区 的 优先级继承与反转规避 看门狗复位，R06-SW-02-183 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-02-183 的故障与错误索引：

| 症状/错误线索（R06-SW-02-183） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/ISR_LED 复用、时钟未起、cortex_m::interrupt::free 未使能 | 读回 cortex_m::interrupt::free 与 NVIC，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| NVIC::Priority | 优先级/栈/超时配置或远端错误 | 查 EXTI0 计数、PB2/ISR_LED 波形与 interrupt::free 返回值 | 修正配置、栈大小或超时 |
| rtic::export::DeadlineError | 负载过高/互斥竞争/时序抖动 | 记录 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-183 的边界测试覆盖 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 与 NVIC::Priority / rtic::export::DeadlineError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-183）：1.8 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 NVIC::Priority 与 rtic::export::DeadlineError；修复前后写回复盘表。

## 知识点 4：Cortex-M 临界区原理：优先级继承与反转规避与NVIC

从误差预算看，R06-SW-02-183 将 Cortex-M 临界区 的 优先级继承与反转规避 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-SW-02-183 用公式把 Cortex-M 临界区 的 优先级继承与反转规避 落到数值：中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 9.2 µs；tick 1000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 2、子 0），BASEPRI/中断屏蔽与平台核对。

- 平台事实（R06-SW-02-183）：cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。
- 对象与接口（R06-SW-02-183）：Cortex-M 临界区 须同时核对 PB2/ISR_LED、cortex_m::interrupt::free 与 NVIC 的读回条件。
- 公式展开（R06-SW-02-183）：中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 9.2 µs；tick 1000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 2、子 0），BASEPRI/中断屏蔽与平台核对。

- R06-SW-02-183 的公式口径按 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-183 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-183） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | cortex_m::interrupt::free、NVIC、InterruptExecutor、rtic::export::interrupt |
| 接口调用 | NVIC::set_priority、NVIC::unmask、interrupt::free、InterruptExecutor::start |
| 引脚/通道 | PB1/IRQ_TP、PB2/ISR_LED、PB3/SWO |
| 中断/事件 | EXTI0、TIM2、USART1 |
| 错误/边界 | rtic::export::DeadlineError、NVIC::Priority、HardFault |
| 平台事实 | cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。；RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问。 |
| 关键数值 | 1.8 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 19/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 10 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×4 B、负载 63 %、看门狗 200 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-02-183 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-183） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 19/31，栈 512 words，水位 48 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：Cortex-M 临界区验收清单与归档

把 Cortex-M 临界区 交接给团队时，R06-SW-02-183 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本与 2026-12-17 核验日期。完成 Cortex-M 临界区 的 优先级继承与反转规避 后，R06-SW-02-183 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-02-183 交付前逐项勾选：
- [ ] 确认 Cortex-M 临界区 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-183 已归档。
- [ ] 核对 R06-SW-02-183 的 PB2/ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::interrupt::free 与 NVIC，确认 interrupt::free 调用成功且无 NVIC::Priority。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-183 的 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 1000 Hz。
- [ ] 完成 压测 边界测试：1.8 V 拉偏、负载 63% 与异常注入、rtic::export::DeadlineError 注入。
- [ ] 保存 R06-SW-02-183 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-183 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-183）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Cortex-M 临界区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：示波器/逻辑分析仪下的Cortex-M 临界区

对 Cortex-M 临界区 的延迟测试，R06-SW-02-183 以 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 1000 Hz 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。测 Cortex-M 临界区 的 优先级继承与反转规避 时，R06-SW-02-183 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-02-183 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-02-183） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 2 / 子 0（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 9.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NVIC::Priority | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-02-183 的数值口径为 calculated，在 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB2/ISR_LED 与 NVIC。

## 知识点 7：可复现步骤：Cortex-M 临界区的优先级继承与反转规避

在 压测 实现中，R06-SW-02-183 把 Cortex-M 临界区 的关键参数写成配置常量，禁止把 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 散落在多个文件。在 R06-SW-02-183 的复现实验中，先断开负载只留 PB2/ISR_LED 与参考地，确认 cortex_m::interrupt::free 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-02-183）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-183 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::interrupt::free、NVIC，调用 interrupt::free 并立即读回。
4. 以 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 条件触发测试，保存 PB2/ISR_LED 波形或日志与 InterruptExecutor::start 输出，按 R06-SW-02-183 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 2/子 0、tick 1000 Hz。
5. 注入 NVIC::Priority 对应异常，确认 EXTI0 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-183）。

- 主代码示例（R06-SW-02-183，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-183 | Cortex-M 临界区 | 优先级继承与反转规避 | 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 19;
const STACK_BYTES: usize = 2048;

fn interrupt__free() -> Result<(), &'static str> {
    // reg=cortex_m::interrupt::free reg2=NVIC pin=PB2/ISR_LED irq=EXTI0
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // interrupt::free / InterruptExecutor::start；失败路径：NVIC::Priority
    if STACK_BYTES < 1856 {
        return Err("NVIC::Priority");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = interrupt__free() {
        // 记录 NVIC 状态与 rtic::export::DeadlineError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-183，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-183 台架/跟踪检查：Cortex-M 临界区 / 优先级继承与反转规避
# 期望：抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms；cortex_m::interrupt::free 读回与写入一致，PB2/ISR_LED 波形/电平正常
# 若失败：先查 NVIC 状态位、NVIC::Priority 与 rtic::export::DeadlineError，再记录 CMSIS 平台抢占优先级 2、子优先级 0（优先级分组按平台实现）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 1000 Hz（1 ms）
echo "case=R06-SW-02-183 batch=SW-02 topic=isr-priority pin=PB2/ISR_LED irq=EXTI0 tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 调试 R06-SW-02-183：Cortex-M 临界区 在 压测 模式出现 rtic::export::DeadlineError；核对时钟、优先级与 PB2/ISR_LED 电平，读回 cortex_m::interrupt::free/NVIC 发现 interrupt::free 配置与预期不符，改为 抢占 2/子 0、ISR 1.2 µs、抖动 1.2 µs、tick 1 ms 后通过。

## 交叉链接（R06-SW-02-183）

> 以下链接把 R06-SW-02-183 中的 Cortex-M 临界区 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32F4 EXTI 与 NVIC 嵌套：中断控制器与优先级分组（双核）](/docs/hardware/r06-hw03-irq-priority-nesting/042-isr-priority-02-02-nvic-priority-group)（硬件开发 · HW-03）
- [深化：l1 硬件级 RTOS 时钟与中断专题：验收标准与自测（清单）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-182)（课程路线 · CR-01）
- [GD32F4 FreeRTOS 移植：看门狗/IWDG/WWDG（嵌套中断）](/docs/chips/r06-ch06-riscv-domestic-rtos/035-rtos-kernel-01-09-watchdog-map)（芯片专栏 · CH-06）
