---
category: software
description: Cortex-M 临界区的竞态检测与临界区：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-145）。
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
- topic/multicore
- multicore
- topic/smp
- smp
- topic/mutex
- mutex
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rust
- new
title: Cortex-M 临界区：竞态检测与临界区（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Cortex-M 临界区：竞态检测与临界区（双核）

> 结论（R06-SW-02-145）：Cortex-M 临界区 的 竞态检测与临界区 先把 rtic::export::interrupt 复位值与 抢占 7/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 对齐，若不一致先修硬件/配置再调任务。

## 知识点 1：竞态检测与临界区落点：Cortex-M 临界区判定口径

面向 Cortex-M 临界区 的 竞态检测与临界区，R06-SW-02-145 不用“应该能跑”判断，而要求 PB2/ISR_LED 波形、rtic::export::interrupt 读回与日志三类证据。R06-SW-02-145 关注的不是孤立读数，而是 Cortex-M 临界区 从 PB2/ISR_LED 激励到 rtic::export::interrupt 状态再到 NVIC::unmask 返回值的证据链。

- 记录号：R06-SW-02-145；对象：Cortex-M 临界区（SW-02 / 中断优先级与异常）。
- 关键约束：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞。
- 目标模式：双核；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB2/ISR_LED 波形、rtic::export::interrupt 读回与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 7/子 1、tick 1000 Hz 同时成立（R06-SW-02-145）。

- R06-SW-02-145 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M 临界区（SW-02）：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞 |
| F2 关键条件 | CMSIS 平台抢占优先级 7、子优先级 1（优先级分组按平台实现）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms） |
| F3 寄存器/配置 | rtic::export::interrupt 与 NVIC；接口调用 NVIC::unmask / NVIC::set_priority |
| F4 引脚/通道 | PB2/ISR_LED；中断/事件 TIM2 |
| F5 异常与边界 | rtic::export::DeadlineError；NVIC::Priority |
| F6 公式/判据 | 中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 15.5 µs；tick 1000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 7、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-145 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Cortex-M 临界区与相邻方案对照

与裸机方案相比，R06-SW-02-145 指出 Cortex-M 临界区 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。在 R06-SW-02-145 的 API 对照中，Cortex-M 临界区 的 NVIC::unmask 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-02-145 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-145） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + NVIC::unmask + PB2/ISR_LED | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 7/子 1、tick 1000 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | rtic::export::interrupt、TIM2 与 NVIC::set_priority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-145 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 7/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 回归 NVIC::unmask 与 rtic::export::DeadlineError。

- 兼容提醒（R06-SW-02-145）：核对 PB2/ISR_LED 复用、rtic::export::interrupt/NVIC 位域与 TIM2 语义，升级后按同一组用例重跑。

## 知识点 3：Cortex-M 临界区的竞态检测与临界区：手册口径

R06-SW-02-145 给出的 Cortex-M 临界区 关键条件是 抢占 7/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms，公式口径见本页 F6 行与下方基线表。时钟与任务共享时间基准时，R06-SW-02-145 要求先算预算：中断 12.0 µs、调度 15.5 µs、tick 1000 µs。

- 平台事实（R06-SW-02-145）：RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问。
- 对象与接口（R06-SW-02-145）：Cortex-M 临界区 须同时核对 PB2/ISR_LED、rtic::export::interrupt 与 NVIC 的读回条件。
- 公式展开（R06-SW-02-145）：中断响应=ISR 1.8 µs+切换 10.2 µs=12.0 µs；调度延迟上限 15.5 µs；tick 1000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 7、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-02-145 的公式口径按 抢占 7/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-145 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-145） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | cortex_m::interrupt::free、NVIC、InterruptExecutor、rtic::export::interrupt |
| 接口调用 | NVIC::set_priority、NVIC::unmask、interrupt::free、InterruptExecutor::start |
| 引脚/通道 | PB1/IRQ_TP、PB2/ISR_LED、PB3/SWO |
| 中断/事件 | EXTI0、TIM2、USART1 |
| 错误/边界 | rtic::export::DeadlineError、NVIC::Priority、HardFault |
| 平台事实 | cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。；RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问。 |
| 关键数值 | 5.0 V、200 MHz、tick 1000 Hz（1000 µs）、优先级 5/15、栈 192 words（768 B）、堆 8 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 6.5 ms、临界区 5.0 µs、队列 8×4 B、负载 36 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 12 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-02-145 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-145） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 5/15，栈 192 words，水位 48 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 3.0 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：一步一验：Cortex-M 临界区的竞态检测与临界区

R06-SW-02-145 提供的命令仅用于教学台架，运行前核对 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 版本、目标型号与接线图，避免地址误用。代码按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 的 NVIC::unmask 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-02-145）。

- 可复现步骤（R06-SW-02-145）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-145 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 rtic::export::interrupt、NVIC，调用 NVIC::unmask 并立即读回。
4. 以 抢占 7/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 条件触发测试，保存 PB2/ISR_LED 波形或日志与 NVIC::set_priority 输出，按 R06-SW-02-145 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 7/子 1、tick 1000 Hz。
5. 注入 rtic::export::DeadlineError 对应异常，确认 TIM2 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-145）。

- 主代码示例（R06-SW-02-145，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-145 | Cortex-M 临界区 | 竞态检测与临界区 | 抢占 7/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 1000;
const PRIO_USER: u8 = 5;
const STACK_BYTES: usize = 768;

fn NVIC__unmask() -> Result<(), &'static str> {
    // reg=rtic::export::interrupt reg2=NVIC pin=PB2/ISR_LED irq=TIM2
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(2);
    // NVIC::unmask / NVIC::set_priority；失败路径：rtic::export::DeadlineError
    if STACK_BYTES < 576 {
        return Err("rtic::export::DeadlineError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = NVIC__unmask() {
        // 记录 NVIC 状态与 NVIC::Priority
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-145，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-145 台架/跟踪检查：Cortex-M 临界区 / 竞态检测与临界区
# 期望：抢占 7/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms；rtic::export::interrupt 读回与写入一致，PB2/ISR_LED 波形/电平正常
# 若失败：先查 NVIC 状态位、rtic::export::DeadlineError 与 NVIC::Priority，再记录 CMSIS 平台抢占优先级 7、子优先级 1（优先级分组按平台实现）、ISR 延迟 1.8 µs、抖动 3.5 µs、tick 1000 Hz（1 ms）
echo "case=R06-SW-02-145 batch=SW-02 topic=isr-priority pin=PB2/ISR_LED irq=TIM2 tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 案例 R06-SW-02-145：双核 验证中 Cortex-M 临界区 触发“rtic::export::DeadlineError”；现场先量 5.0 V 与 PB2/ISR_LED，再用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 观察 TIM2 与日志，读回 rtic::export::interrupt 发现配置位未生效，修正后恢复 抢占 7/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms。

## 知识点 5：验收与来源：Cortex-M 临界区的竞态检测与临界区

最后检查 Cortex-M 临界区 的跨栏目链接与资料来源，R06-SW-02-145 确认寄存器名、引脚号与版本说明与当前页面一致。对 Cortex-M 临界区 的 竞态检测与临界区 签署验收时，R06-SW-02-145 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-02-145 交付前逐项勾选：
- [ ] 确认 Cortex-M 临界区 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-145 已归档。
- [ ] 核对 R06-SW-02-145 的 PB2/ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 rtic::export::interrupt 与 NVIC，确认 NVIC::unmask 调用成功且无 rtic::export::DeadlineError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-145 的 抢占 7/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 7/子 1、tick 1000 Hz。
- [ ] 完成 双核 边界测试：5.0 V 拉偏、负载 36% 与异常注入、NVIC::Priority 注入。
- [ ] 保存 R06-SW-02-145 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-145 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-145）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Cortex-M 临界区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从TIM2查Cortex-M 临界区的竞态检测与临界区异常

在 R06-SW-02-145 中，Cortex-M 临界区 的 rtic::export::DeadlineError 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。遇到 Cortex-M 临界区 的 NVIC::Priority，R06-SW-02-145 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-02-145 的故障与错误索引：

| 症状/错误线索（R06-SW-02-145） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/ISR_LED 复用、时钟未起、rtic::export::interrupt 未使能 | 读回 rtic::export::interrupt 与 NVIC，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| rtic::export::DeadlineError | 优先级/栈/超时配置或远端错误 | 查 TIM2 计数、PB2/ISR_LED 波形与 NVIC::unmask 返回值 | 修正配置、栈大小或超时 |
| NVIC::Priority | 负载过高/互斥竞争/时序抖动 | 记录 抢占 7/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.8 µs、抖动 ±3.5 µs、抢占 7/子 1、tick 1000 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-145 的边界测试覆盖 抢占 7/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 与 rtic::export::DeadlineError / NVIC::Priority，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-145）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 rtic::export::DeadlineError 与 NVIC::Priority；修复前后写回复盘表。

## 知识点 7：Cortex-M 临界区的双核台架与判据

检查 Cortex-M 临界区 的 竞态检测与临界区 时，R06-SW-02-145 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。针对 Cortex-M 临界区 的 竞态检测与临界区，R06-SW-02-145 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-02-145 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-02-145） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 7 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 1.8 µs | 中断响应 12.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 1 ms | 上限 15.5 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | rtic::export::DeadlineError | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-02-145 的数值口径为 calculated，在 抢占 7/子 1、ISR 1.8 µs、抖动 3.5 µs、tick 1 ms 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB2/ISR_LED 与 NVIC。

## 交叉链接（R06-SW-02-145）

> 以下链接把 R06-SW-02-145 中的 Cortex-M 临界区 与 竞态检测与临界区 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗复位诊断：晶振频偏与时钟抖动（低功耗）](/docs/hardware/r06-hw06-power-watchdog/034-rtos-14-09-xtal-jitter-budget)（硬件开发 · HW-06）
- [Rust async/tokio 路线：内核概念与术语表（排错）](/docs/course/r06-cr06-rust-concurrency-route/016-scheduling-02-02-rtos-concepts-terms)（课程路线 · CR-06）
- [nRF5340 应用核/网络核 IPC：SysTick/系统定时器（低功耗）](/docs/chips/r06-ch04-nrf-zephyr-rtos/002-concurrency-02-04-systick-timer-map)（芯片专栏 · CH-04）
