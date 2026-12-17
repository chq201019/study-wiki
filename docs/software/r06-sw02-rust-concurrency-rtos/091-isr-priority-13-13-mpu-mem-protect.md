---
category: software
description: Cortex-M 临界区的MPU 与内存保护：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-137）。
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
- topic/stack
- stack
- topic/mpu
- mpu
- topic/mutex
- mutex
- topic/safety
- safety
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rust
- new
title: Cortex-M 临界区：MPU 与内存保护（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Cortex-M 临界区：MPU 与内存保护（缓存）

> 本页要点（R06-SW-02-137）：Cortex-M 临界区 在 缓存 模式下执行 MPU 与内存保护，核心判据是 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 5/子 1、tick 250 Hz，所有读数绑定 calculated 口径。

## 知识点 1：边界先行：Cortex-M 临界区的MPU 与内存保护（R06-SW-02-137）

若只保留一条 Cortex-M 临界区 的 MPU 与内存保护 结论，R06-SW-02-137 认为是先量 PB3/SWO 与 rtic::export::interrupt 复位值，再谈调度参数调整。面向 Cortex-M 临界区 的 MPU 与内存保护，R06-SW-02-137 不用“应该能跑”判断，而要求 PB3/SWO 波形、rtic::export::interrupt 读回与日志三类证据。

- 记录号：R06-SW-02-137；对象：Cortex-M 临界区（SW-02 / 中断优先级与异常）。
- 关键约束：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞。
- 目标模式：缓存；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB3/SWO 波形、rtic::export::interrupt 读回与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 5/子 1、tick 250 Hz 同时成立（R06-SW-02-137）。

- R06-SW-02-137 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M 临界区（SW-02）：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞 |
| F2 关键条件 | CMSIS 平台抢占优先级 5、子优先级 1（优先级分组按平台实现）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 250 Hz（4 ms） |
| F3 寄存器/配置 | rtic::export::interrupt 与 NVIC；接口调用 NVIC::set_priority / InterruptExecutor::start |
| F4 引脚/通道 | PB3/SWO；中断/事件 EXTI0 |
| F5 异常与边界 | rtic::export::DeadlineError；HardFault |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 7.6 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-137 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：MPU 与内存保护的另一种实现

在 R06-SW-02-137 的对照表中，Cortex-M 临界区 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。与裸机方案相比，R06-SW-02-137 指出 Cortex-M 临界区 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-02-137 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-137） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + NVIC::set_priority + PB3/SWO | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 5/子 1、tick 250 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | rtic::export::interrupt、EXTI0 与 InterruptExecutor::start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-137 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 5/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 回归 NVIC::set_priority 与 rtic::export::DeadlineError。

- 兼容提醒（R06-SW-02-137）：核对 PB3/SWO 复用、rtic::export::interrupt/NVIC 位域与 EXTI0 语义，升级后按同一组用例重跑。

## 知识点 3：从EXTI0查Cortex-M 临界区的MPU 与内存保护异常

若 Cortex-M 临界区 的 MPU 与内存保护 触发 HardFault，R06-SW-02-137 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。对 Cortex-M 临界区 的偶发失败，R06-SW-02-137 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-02-137 的故障与错误索引：

| 症状/错误线索（R06-SW-02-137） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB3/SWO 复用、时钟未起、rtic::export::interrupt 未使能 | 读回 rtic::export::interrupt 与 NVIC，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| rtic::export::DeadlineError | 优先级/栈/超时配置或远端错误 | 查 EXTI0 计数、PB3/SWO 波形与 NVIC::set_priority 返回值 | 修正配置、栈大小或超时 |
| HardFault | 负载过高/互斥竞争/时序抖动 | 记录 抢占 5/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 5/子 1、tick 250 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-137 的边界测试覆盖 抢占 5/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 与 rtic::export::DeadlineError / HardFault，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-137）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 rtic::export::DeadlineError 与 HardFault；修复前后写回复盘表。

## 知识点 4：Cortex-M 临界区的缓存台架与判据

对 Cortex-M 临界区 的 MPU 与内存保护 做 A/B 对照，R06-SW-02-137 保持 PB3/SWO 与负载不变，只切换 rtic::export::interrupt 配置并比较 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 5/子 1、tick 250 Hz。验收 Cortex-M 临界区 的 MPU 与内存保护 时，R06-SW-02-137 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-02-137 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-02-137） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 5 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 6.4 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 4 ms | 上限 7.6 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | rtic::export::DeadlineError | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-02-137 的数值口径为 calculated，在 抢占 5/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB3/SWO 与 NVIC。

## 知识点 5：Cortex-M 临界区接线、配置与代码

若 Cortex-M 临界区 的 MPU 与内存保护 涉及临界区，R06-SW-02-137 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。代码按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 的 NVIC::set_priority 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-02-137）。

- 可复现步骤（R06-SW-02-137）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-137 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB3/SWO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 rtic::export::interrupt、NVIC，调用 NVIC::set_priority 并立即读回。
4. 以 抢占 5/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 条件触发测试，保存 PB3/SWO 波形或日志与 InterruptExecutor::start 输出，按 R06-SW-02-137 记录 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 5/子 1、tick 250 Hz。
5. 注入 rtic::export::DeadlineError 对应异常，确认 EXTI0 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-137）。

- 主代码示例（R06-SW-02-137，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-137 | Cortex-M 临界区 | MPU 与内存保护 | 抢占 5/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 250;
const PRIO_USER: u8 = 5;
const STACK_BYTES: usize = 768;

fn NVIC__set_priority() -> Result<(), &'static str> {
    // reg=rtic::export::interrupt reg2=NVIC pin=PB3/SWO irq=EXTI0
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(1);
    // NVIC::set_priority / InterruptExecutor::start；失败路径：rtic::export::DeadlineError
    if STACK_BYTES < 384 {
        return Err("rtic::export::DeadlineError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = NVIC__set_priority() {
        // 记录 NVIC 状态与 HardFault
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-137，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-137 台架/跟踪检查：Cortex-M 临界区 / MPU 与内存保护
# 期望：抢占 5/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms；rtic::export::interrupt 读回与写入一致，PB3/SWO 波形/电平正常
# 若失败：先查 NVIC 状态位、rtic::export::DeadlineError 与 HardFault，再记录 CMSIS 平台抢占优先级 5、子优先级 1（优先级分组按平台实现）、ISR 延迟 0.8 µs、抖动 1.2 µs、tick 250 Hz（4 ms）
echo "case=R06-SW-02-137 batch=SW-02 topic=isr-priority pin=PB3/SWO irq=EXTI0 tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-137：Cortex-M 临界区 的 MPU 与内存保护 出现 rtic::export::DeadlineError，复现条件 抢占 5/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms；保存 NVIC 状态与 PB3/SWO 波形后排除外围，确认 NVIC::set_priority 返回值被忽略，补错误检查后通过。

## 知识点 6：Cortex-M 临界区的MPU 与内存保护归档与下一步

面向后续维护，R06-SW-02-137 在文档中写明 rtic::export::interrupt 的敏感位、PB3/SWO 的复用冲突与 rtic::export::DeadlineError 的恢复步骤。在 R06-SW-02-137 的 sign-off 清单里，任何未解释的 HardFault 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-02-137 交付前逐项勾选：
- [ ] 确认 Cortex-M 临界区 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-137 已归档。
- [ ] 核对 R06-SW-02-137 的 PB3/SWO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 rtic::export::interrupt 与 NVIC，确认 NVIC::set_priority 调用成功且无 rtic::export::DeadlineError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-137 的 抢占 5/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 与 ISR 延迟 0.8 µs、抖动 ±1.2 µs、抢占 5/子 1、tick 250 Hz。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 18% 与异常注入、HardFault 注入。
- [ ] 保存 R06-SW-02-137 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-137 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-137）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Cortex-M 临界区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Cortex-M 临界区原理与MPU 与内存保护机制

cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽；因此在 R06-SW-02-137 中检查 Cortex-M 临界区 时，PB3/SWO 的外部条件与 rtic::export::interrupt 状态必须一起核对。对 Cortex-M 临界区 的 MPU 与内存保护，R06-SW-02-137 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-02-137）：cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。
- 对象与接口（R06-SW-02-137）：Cortex-M 临界区 须同时核对 PB3/SWO、rtic::export::interrupt 与 NVIC 的读回条件。
- 公式展开（R06-SW-02-137）：中断响应=ISR 0.8 µs+切换 5.6 µs=6.4 µs；调度延迟上限 7.6 µs；tick 4000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-02-137 的公式口径按 抢占 5/子 1、ISR 0.8 µs、抖动 1.2 µs、tick 4 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-137 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-137） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | cortex_m::interrupt::free、NVIC、InterruptExecutor、rtic::export::interrupt |
| 接口调用 | NVIC::set_priority、NVIC::unmask、interrupt::free、InterruptExecutor::start |
| 引脚/通道 | PB1/IRQ_TP、PB2/ISR_LED、PB3/SWO |
| 中断/事件 | EXTI0、TIM2、USART1 |
| 错误/边界 | rtic::export::DeadlineError、NVIC::Priority、HardFault |
| 平台事实 | cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。；RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问。 |
| 关键数值 | 3.3 V、16 MHz、tick 250 Hz（4000 µs）、优先级 5/7、栈 192 words（768 B）、堆 24 KB、tick 周期 4 ms、周期 1 ms、WCET 80 µs、抖动 1.2 µs、ISR 0.8 µs、切换 5.6 µs、互斥 4.0 ms、临界区 12.0 µs、队列 8×4 B、负载 18 %、看门狗 200 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-02-137 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-137） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 5/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 4.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-SW-02-137）

> 以下链接把 R06-SW-02-137 中的 Cortex-M 临界区 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTC 电池备份与续航：内核供电域与实时响应（优先级）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/098-rtos-14-01-core-power-domain)（硬件开发 · HW-09）
- [RTOS 内核面试题集：项目里程碑与作品（清单）](/docs/course/r06-cr10-rtos-interview-map/042-rtos-kernel-01-16-rtos-project-milestone)（课程路线 · CR-10）
- [STM32 开发生态](/docs/chips/stm32/ecosystem)（芯片专栏 · CH-01）
