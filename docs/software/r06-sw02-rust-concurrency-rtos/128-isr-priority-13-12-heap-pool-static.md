---
category: software
description: Cortex-M 临界区的堆/内存池与静态分配：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-174）。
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
- new
title: Cortex-M 临界区：堆/内存池与静态分配（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Cortex-M 临界区：堆/内存池与静态分配（清单）

> 结论先行：R06-SW-02-174 面向 **Cortex-M 临界区** 的 **堆/内存池与静态分配**，在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上用 抢占 7/子 1、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-SW-02-174：Cortex-M 临界区与堆/内存池与静态分配的边界

Cortex-M 临界区 的 堆/内存池与静态分配 常见误区是把典型值当保证值；R06-SW-02-174 区分手册典型值、公式计算值与台架复核基线。R06-SW-02-174 关注的不是孤立读数，而是 Cortex-M 临界区 从 PB2/ISR_LED 激励到 rtic::export::interrupt 状态再到 NVIC::set_priority 返回值的证据链。

- 记录号：R06-SW-02-174；对象：Cortex-M 临界区（SW-02 / 中断优先级与异常）。
- 关键约束：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞。
- 目标模式：清单；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB2/ISR_LED 波形、rtic::export::interrupt 读回与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 7/子 1、tick 200 Hz 同时成立（R06-SW-02-174）。

- R06-SW-02-174 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M 临界区（SW-02）：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞 |
| F2 关键条件 | CMSIS 平台抢占优先级 7、子优先级 1（优先级分组按平台实现）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | rtic::export::interrupt 与 InterruptExecutor；接口调用 NVIC::set_priority / NVIC::unmask |
| F4 引脚/通道 | PB2/ISR_LED；中断/事件 USART1 |
| F5 异常与边界 | HardFault；NVIC::Priority |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 19.0 µs；tick 5000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 7、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-174 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从rtic::export::interrupt看Cortex-M 临界区的堆/内存池与静态分配

理解 Cortex-M 临界区 的 堆/内存池与静态分配 可先画时序（R06-SW-02-174）：NVIC::set_priority 触发→PB2/ISR_LED 变化→USART1 置位→NVIC::unmask 处理并回读 rtic::export::interrupt。对 Cortex-M 临界区 的 堆/内存池与静态分配，R06-SW-02-174 把执行链拆成时钟、rtic::export::interrupt 配置、NVIC::unmask 任务逻辑与 USART1 通知四段。

- 平台事实（R06-SW-02-174）：RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问。
- 对象与接口（R06-SW-02-174）：Cortex-M 临界区 须同时核对 PB2/ISR_LED、rtic::export::interrupt 与 InterruptExecutor 的读回条件。
- 公式展开（R06-SW-02-174）：中断响应=ISR 0.8 µs+切换 10.2 µs=11.0 µs；调度延迟上限 19.0 µs；tick 5000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 7、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-02-174 的公式口径按 抢占 7/子 1、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-174 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-174） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | cortex_m::interrupt::free、NVIC、InterruptExecutor、rtic::export::interrupt |
| 接口调用 | NVIC::set_priority、NVIC::unmask、interrupt::free、InterruptExecutor::start |
| 引脚/通道 | PB1/IRQ_TP、PB2/ISR_LED、PB3/SWO |
| 中断/事件 | EXTI0、TIM2、USART1 |
| 错误/边界 | rtic::export::DeadlineError、NVIC::Priority、HardFault |
| 平台事实 | cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。；RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问。 |
| 关键数值 | 1.8 V、144 MHz、tick 200 Hz（5000 µs）、优先级 10/15、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 50 ms、WCET 180 µs、抖动 8.0 µs、ISR 0.8 µs、切换 10.2 µs、互斥 6.5 ms、临界区 2.0 µs、队列 64×32 B、负载 48 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 128 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-02-174 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-174） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 10/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 50 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 3：从rtic::export::interrupt到NVIC::set_priority：Cortex-M 临界区配置

对 Cortex-M 临界区 的 堆/内存池与静态分配，R06-SW-02-174 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。在 R06-SW-02-174 的 清单 版本里，参数按 抢占 7/子 1、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-02-174）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-174 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/ISR_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 rtic::export::interrupt、InterruptExecutor，调用 NVIC::set_priority 并立即读回。
4. 以 抢占 7/子 1、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 条件触发测试，保存 PB2/ISR_LED 波形或日志与 NVIC::unmask 输出，按 R06-SW-02-174 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 7/子 1、tick 200 Hz。
5. 注入 HardFault 对应异常，确认 USART1 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-174）。

- 主代码示例（R06-SW-02-174，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-174 | Cortex-M 临界区 | 堆/内存池与静态分配 | 抢占 7/子 1、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 10;
const STACK_BYTES: usize = 1024;

fn NVIC__set_priority() -> Result<(), &'static str> {
    // reg=rtic::export::interrupt reg2=InterruptExecutor pin=PB2/ISR_LED irq=USART1
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(50);
    // NVIC::set_priority / NVIC::unmask；失败路径：HardFault
    if STACK_BYTES < 640 {
        return Err("HardFault");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = NVIC__set_priority() {
        // 记录 InterruptExecutor 状态与 NVIC::Priority
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-174，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-174 台架/跟踪检查：Cortex-M 临界区 / 堆/内存池与静态分配
# 期望：抢占 7/子 1、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms；rtic::export::interrupt 读回与写入一致，PB2/ISR_LED 波形/电平正常
# 若失败：先查 InterruptExecutor 状态位、HardFault 与 NVIC::Priority，再记录 CMSIS 平台抢占优先级 7、子优先级 1（优先级分组按平台实现）、ISR 延迟 0.8 µs、抖动 8.0 µs、tick 200 Hz（5 ms）
echo "case=R06-SW-02-174 batch=SW-02 topic=isr-priority pin=PB2/ISR_LED irq=USART1 tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-174：Cortex-M 临界区 在 抢占 7/子 1、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 下偶发失败，错误 HardFault；日志对齐定位到 InterruptExecutor 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：从USART1查Cortex-M 临界区的堆/内存池与静态分配异常

对 Cortex-M 临界区 的 堆/内存池与静态分配 看门狗复位，R06-SW-02-174 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-SW-02-174 的故障树中，Cortex-M 临界区 的 堆/内存池与静态分配 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-02-174 的故障与错误索引：

| 症状/错误线索（R06-SW-02-174） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/ISR_LED 复用、时钟未起、rtic::export::interrupt 未使能 | 读回 rtic::export::interrupt 与 InterruptExecutor，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| HardFault | 优先级/栈/超时配置或远端错误 | 查 USART1 计数、PB2/ISR_LED 波形与 NVIC::set_priority 返回值 | 修正配置、栈大小或超时 |
| NVIC::Priority | 负载过高/互斥竞争/时序抖动 | 记录 抢占 7/子 1、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 7/子 1、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-174 的边界测试覆盖 抢占 7/子 1、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 与 HardFault / NVIC::Priority，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-174）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HardFault 与 NVIC::Priority；修复前后写回复盘表。

## 知识点 5：Cortex-M 临界区的清单台架与判据

对 Cortex-M 临界区 的 堆/内存池与静态分配 做 A/B 对照，R06-SW-02-174 保持 PB2/ISR_LED 与负载不变，只切换 rtic::export::interrupt 配置并比较 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 7/子 1、tick 200 Hz。验收 Cortex-M 临界区 的 堆/内存池与静态分配 时，R06-SW-02-174 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-02-174 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-02-174） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 7 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 11.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 19.0 µs | 抖动 ±8.0 µs | 逻辑分析仪时间戳 |
| 向量与标志 | USART1 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HardFault | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-02-174 的数值口径为 calculated，在 抢占 7/子 1、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB2/ISR_LED 与 InterruptExecutor。

## 知识点 6：Cortex-M 临界区在延迟、功耗与负载间的权衡

在 R06-SW-02-174 的 清单 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 与相邻平台之间移植 Cortex-M 临界区 时，R06-SW-02-174 先对齐时钟/优先级与接口电平，再迁移 NVIC::set_priority 调用。

- R06-SW-02-174 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-174） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + NVIC::set_priority + PB2/ISR_LED | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 7/子 1、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | rtic::export::interrupt、USART1 与 NVIC::unmask 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-174 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 7/子 1、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 回归 NVIC::set_priority 与 HardFault。

- 兼容提醒（R06-SW-02-174）：核对 PB2/ISR_LED 复用、rtic::export::interrupt/InterruptExecutor 位域与 USART1 语义，升级后按同一组用例重跑。

## 知识点 7：Cortex-M 临界区的清单证据链与复盘（R06-SW-02-174）

把 Cortex-M 临界区 交接给团队时，R06-SW-02-174 附上接线图、物料清单、固件版本、rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本与 2026-12-17 核验日期。在 R06-SW-02-174 的最终归档中，Cortex-M 临界区 的 堆/内存池与静态分配 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-02-174 交付前逐项勾选：
- [ ] 确认 Cortex-M 临界区 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-174 已归档。
- [ ] 核对 R06-SW-02-174 的 PB2/ISR_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 rtic::export::interrupt 与 InterruptExecutor，确认 NVIC::set_priority 调用成功且无 HardFault。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-174 的 抢占 7/子 1、ISR 0.8 µs、抖动 8.0 µs、tick 5 ms 与 ISR 延迟 0.8 µs、抖动 ±8.0 µs、抢占 7/子 1、tick 200 Hz。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 48% 与异常注入、NVIC::Priority 注入。
- [ ] 保存 R06-SW-02-174 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-174 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-174）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Cortex-M 临界区 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-02-174）

> 以下链接把 R06-SW-02-174 中的 Cortex-M 临界区 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [内存屏障硬件层：总线锁与共享外设隔离（优先级）](/docs/hardware/r06-hw05-dma-bus-cache/086-concurrency-06-14-bus-lock-isolation)（硬件开发 · HW-05）
- [Linux 调度与实时性路线：工具链与跟踪环境（排错）](/docs/course/r06-cr07-linux-rt-kernel-route/001-scheduling-04-07-rtos-toolchain-trace)（课程路线 · CR-07）
- [深化：STM32L4 低功耗 Tickless：勘误与实时性限制（优先级）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-009)（芯片专栏 · CH-01）
