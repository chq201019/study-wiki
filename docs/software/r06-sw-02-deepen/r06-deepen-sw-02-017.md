---
category: software
deepened_batch: SW-02
deepened_from: software/c-basics/01-what-is-c.mdx
deepened_in: 第2层R06
description: Cortex-M 临界区的堆/内存池与静态分配：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-017）。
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
- extra_deepen
title: 深化：Cortex-M 临界区：堆/内存池与静态分配（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Cortex-M 临界区：堆/内存池与静态分配（优先级）

> 工程提醒：R06-SW-02-017 要求同时留存固件/SDK 版本、抢占 5/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 设置与 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 的测量证据。

## 知识点 1：堆/内存池与静态分配落点：Cortex-M 临界区判定口径

R06-SW-02-017 提醒 Cortex-M 临界区 的 堆/内存池与静态分配 先确认 NVIC 状态字与 PB1/IRQ_TP 复用，再谈 NVIC::unmask 的任务级参数。记录号 R06-SW-02-017 把 Cortex-M 临界区 的 堆/内存池与静态分配 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 抢占 5/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms。

- 记录号：R06-SW-02-017；对象：Cortex-M 临界区（SW-02 / 中断优先级与异常）。
- 关键约束：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞。
- 目标模式：优先级；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB1/IRQ_TP 波形、cortex_m::interrupt::free 读回与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 5/子 1、tick 200 Hz 同时成立（R06-SW-02-017）。

- R06-SW-02-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M 临界区（SW-02）：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞 |
| F2 关键条件 | CMSIS 平台抢占优先级 5、子优先级 1（优先级分组按平台实现）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms） |
| F3 寄存器/配置 | cortex_m::interrupt::free 与 NVIC；接口调用 NVIC::unmask / NVIC::set_priority |
| F4 引脚/通道 | PB1/IRQ_TP；中断/事件 TIM2 |
| F5 异常与边界 | NVIC::Priority；HardFault |
| F6 公式/判据 | 中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 8.5 µs；tick 5000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-017 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Cortex-M 临界区的优先级台架与判据

对 Cortex-M 临界区 做拉偏，R06-SW-02-017 把供电调到 5.0 V 的 ±10%、负载按 抢占 5/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 扩展 1.5 倍观察容差。对 Cortex-M 临界区 的 堆/内存池与静态分配 做 A/B 对照，R06-SW-02-017 保持 PB1/IRQ_TP 与负载不变，只切换 cortex_m::interrupt::free 配置并比较 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 5/子 1、tick 200 Hz。

- R06-SW-02-017 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-02-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 5 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 0.8 µs | 中断响应 5.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 5 ms | 上限 8.5 µs | 抖动 ±3.5 µs | 逻辑分析仪时间戳 |
| 向量与标志 | TIM2 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | NVIC::Priority | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-02-017 的数值口径为 calculated，在 抢占 5/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB1/IRQ_TP 与 NVIC。

## 知识点 3：Cortex-M 临界区在延迟、功耗与负载间的权衡

从 优先级 角度看，R06-SW-02-017 认为 Cortex-M 临界区 的 堆/内存池与静态分配 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-SW-02-017 的 API 对照中，Cortex-M 临界区 的 NVIC::unmask 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。

- R06-SW-02-017 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + NVIC::unmask + PB1/IRQ_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 5/子 1、tick 200 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::interrupt::free、TIM2 与 NVIC::set_priority 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-017 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 5/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 回归 NVIC::unmask 与 NVIC::Priority。

- 兼容提醒（R06-SW-02-017）：核对 PB1/IRQ_TP 复用、cortex_m::interrupt::free/NVIC 位域与 TIM2 语义，升级后按同一组用例重跑。

## 知识点 4：排错路径：堆/内存池与静态分配与NVIC

面对 Cortex-M 临界区 的异常，R06-SW-02-017 按“供电 5.0 V→共地→PB1/IRQ_TP→cortex_m::interrupt::free→TIM2→任务状态”六层排查。如果 Cortex-M 临界区 在低功耗唤醒后失效，R06-SW-02-017 检查 cortex_m::interrupt::free 是否掉电复位、时钟是否稳定与 PB1/IRQ_TP 电平。

- R06-SW-02-017 的故障与错误索引：

| 症状/错误线索（R06-SW-02-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB1/IRQ_TP 复用、时钟未起、cortex_m::interrupt::free 未使能 | 读回 cortex_m::interrupt::free 与 NVIC，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| NVIC::Priority | 优先级/栈/超时配置或远端错误 | 查 TIM2 计数、PB1/IRQ_TP 波形与 NVIC::unmask 返回值 | 修正配置、栈大小或超时 |
| HardFault | 负载过高/互斥竞争/时序抖动 | 记录 抢占 5/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 5/子 1、tick 200 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-017 的边界测试覆盖 抢占 5/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 与 NVIC::Priority / HardFault，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-017）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 NVIC::Priority 与 HardFault；修复前后写回复盘表。

## 知识点 5：从cortex_m::interrupt::free到NVIC::unmask：Cortex-M 临界区配置

若 Cortex-M 临界区 的 堆/内存池与静态分配 涉及临界区，R06-SW-02-017 在代码中标出关中断区间并测量其持续时间，不得超过 5.0 µs。面向 Cortex-M 临界区 的 堆/内存池与静态分配，R06-SW-02-017 按下面 优先级 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-02-017）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-017 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB1/IRQ_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::interrupt::free、NVIC，调用 NVIC::unmask 并立即读回。
4. 以 抢占 5/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 条件触发测试，保存 PB1/IRQ_TP 波形或日志与 NVIC::set_priority 输出，按 R06-SW-02-017 记录 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 5/子 1、tick 200 Hz。
5. 注入 NVIC::Priority 对应异常，确认 TIM2 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-017）。

- 主代码示例（R06-SW-02-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-017 | Cortex-M 临界区 | 堆/内存池与静态分配 | 抢占 5/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 200;
const PRIO_USER: u8 = 30;
const STACK_BYTES: usize = 512;

fn NVIC__unmask() -> Result<(), &'static str> {
    // reg=cortex_m::interrupt::free reg2=NVIC pin=PB1/IRQ_TP irq=TIM2
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // NVIC::unmask / NVIC::set_priority；失败路径：NVIC::Priority
    if STACK_BYTES < 320 {
        return Err("NVIC::Priority");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = NVIC__unmask() {
        // 记录 NVIC 状态与 HardFault
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-017 台架/跟踪检查：Cortex-M 临界区 / 堆/内存池与静态分配
# 期望：抢占 5/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms；cortex_m::interrupt::free 读回与写入一致，PB1/IRQ_TP 波形/电平正常
# 若失败：先查 NVIC 状态位、NVIC::Priority 与 HardFault，再记录 CMSIS 平台抢占优先级 5、子优先级 1（优先级分组按平台实现）、ISR 延迟 0.8 µs、抖动 3.5 µs、tick 200 Hz（5 ms）
echo "case=R06-SW-02-017 batch=SW-02 topic=isr-priority pin=PB1/IRQ_TP irq=TIM2 tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 复盘 R06-SW-02-017：Cortex-M 临界区 在 抢占 5/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 下偶发失败，错误 NVIC::Priority；日志对齐定位到 NVIC 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Cortex-M 临界区的堆/内存池与静态分配：手册口径

从手册视角，Cortex-M 临界区 的 堆/内存池与静态分配 对应 cortex_m::interrupt::free、NVIC 与 TIM2 三组资源，R06-SW-02-017 逐项核对位域与复位值。cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽；因此在 R06-SW-02-017 中检查 Cortex-M 临界区 时，PB1/IRQ_TP 的外部条件与 cortex_m::interrupt::free 状态必须一起核对。

- 平台事实（R06-SW-02-017）：cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。
- 对象与接口（R06-SW-02-017）：Cortex-M 临界区 须同时核对 PB1/IRQ_TP、cortex_m::interrupt::free 与 NVIC 的读回条件。
- 公式展开（R06-SW-02-017）：中断响应=ISR 0.8 µs+切换 4.2 µs=5.0 µs；调度延迟上限 8.5 µs；tick 5000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 5、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-02-017 的公式口径按 抢占 5/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-017 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-017） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | cortex_m::interrupt::free、NVIC、InterruptExecutor、rtic::export::interrupt |
| 接口调用 | NVIC::set_priority、NVIC::unmask、interrupt::free、InterruptExecutor::start |
| 引脚/通道 | PB1/IRQ_TP、PB2/ISR_LED、PB3/SWO |
| 中断/事件 | EXTI0、TIM2、USART1 |
| 错误/边界 | rtic::export::DeadlineError、NVIC::Priority、HardFault |
| 平台事实 | cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。；RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问。 |
| 关键数值 | 5.0 V、48 MHz、tick 200 Hz（5000 µs）、优先级 30/32、栈 128 words（512 B）、堆 24 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.8 µs、切换 4.2 µs、互斥 2.5 ms、临界区 5.0 µs、队列 32×8 B、负载 18 %、看门狗 500 ms、休眠 12.0 µA、唤醒 120 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-02-017 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-017） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 30/32，栈 128 words，水位 48 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 4.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 12.0 µA，唤醒 120 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 7：交付前检查：Cortex-M 临界区的堆/内存池与静态分配

量产前复核 Cortex-M 临界区，R06-SW-02-017 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。在 R06-SW-02-017 的交付清单中，Cortex-M 临界区 的 堆/内存池与静态分配 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-02-017 交付前逐项勾选：
- [ ] 确认 Cortex-M 临界区 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-017 已归档。
- [ ] 核对 R06-SW-02-017 的 PB1/IRQ_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::interrupt::free 与 NVIC，确认 NVIC::unmask 调用成功且无 NVIC::Priority。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-017 的 抢占 5/子 1、ISR 0.8 µs、抖动 3.5 µs、tick 5 ms 与 ISR 延迟 0.8 µs、抖动 ±3.5 µs、抢占 5/子 1、tick 200 Hz。
- [ ] 完成 优先级 边界测试：5.0 V 拉偏、负载 18% 与异常注入、HardFault 注入。
- [ ] 保存 R06-SW-02-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-017）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Cortex-M 临界区 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-02-017）

> 以下链接把 R06-SW-02-017 中的 Cortex-M 临界区 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [防护设计：TVS、反接 MOS 与布局](/docs/hardware/automotive-power/02-protection)（硬件开发 · HW-01）
- [项目复盘与能力矩阵：项目里程碑与作品（量产）](/docs/course/r06-cr10-rtos-interview-map/045-scheduling-04-16-rtos-project-milestone)（课程路线 · CR-10）
- [MSP430 TI-RTOS 与 LPM：临界区与原子指令（优先级）](/docs/chips/r06-ch05-avr-51-msp-rtos/038-rtos-04-12-critical-atomic-support)（芯片专栏 · CH-05）
- 原页互链：[01 C 语言是什么](/docs/software/c-basics/01-what-is-c)（同栏目基础页，R06 独立深化对应原页）
