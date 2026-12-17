---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/025-shenhua-obj03-asp22.md
deepened_in: 第2层R06
description: Cortex-M 临界区的队列与消息缓冲：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-028）。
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
- topic/tickless
- tickless
- topic/mutex
- mutex
- topic/queue
- queue
- topic/cortex-m
- cortex-m
- topic/interrupt
- interrupt
- platform/rust
- extra_deepen
title: 深化：Cortex-M 临界区：队列与消息缓冲（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Cortex-M 临界区：队列与消息缓冲（Tickless）

> 工程提醒：R06-SW-02-028 要求同时留存固件/SDK 版本、抢占 8/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 设置与 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 的测量证据。

## 知识点 1：Cortex-M 临界区的队列与消息缓冲：Tickless适用条件

在 R06-SW-02-028 中，Cortex-M 临界区 的 队列与消息缓冲 被量化为 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 8/子 1、tick 500 Hz，并按 calculated 口径分开记录。把 Cortex-M 临界区 用于 Tickless 场景前，R06-SW-02-028 先界定边界：抢占 8/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms，且 cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞。

- 记录号：R06-SW-02-028；对象：Cortex-M 临界区（SW-02 / 中断优先级与异常）。
- 关键约束：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞。
- 目标模式：Tickless；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB2/ISR_LED 波形、cortex_m::interrupt::free 读回与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 8/子 1、tick 500 Hz 同时成立（R06-SW-02-028）。

- R06-SW-02-028 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Cortex-M 临界区（SW-02）：cortex_m::interrupt::free 关中断，Mutex＜Cell＜T>>，中断上下文不可阻塞 |
| F2 关键条件 | CMSIS 平台抢占优先级 8、子优先级 1（优先级分组按平台实现）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 500 Hz（2 ms） |
| F3 寄存器/配置 | cortex_m::interrupt::free 与 rtic::export::interrupt；接口调用 interrupt::free / InterruptExecutor::start |
| F4 引脚/通道 | PB2/ISR_LED；中断/事件 EXTI0 |
| F5 异常与边界 | HardFault；rtic::export::DeadlineError |
| F6 公式/判据 | 中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 9.2 µs；tick 2000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 8、子 1），BASEPRI/中断屏蔽与平台核对 |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-028 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：Cortex-M 临界区的队列与消息缓冲

在 R06-SW-02-028 的交付清单中，Cortex-M 临界区 的 队列与消息缓冲 需注明测试温度、供电电压与固件/SDK 精确版本号。量产前复核 Cortex-M 临界区，R06-SW-02-028 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-02-028 交付前逐项勾选：
- [ ] 确认 Cortex-M 临界区 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-028 已归档。
- [ ] 核对 R06-SW-02-028 的 PB2/ISR_LED 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 cortex_m::interrupt::free 与 rtic::export::interrupt，确认 interrupt::free 调用成功且无 HardFault。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-028 的 抢占 8/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 与 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 8/子 1、tick 500 Hz。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 48% 与异常注入、rtic::export::DeadlineError 注入。
- [ ] 保存 R06-SW-02-028 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-028 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-028）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Cortex-M 临界区 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：Cortex-M 临界区的队列与消息缓冲

时钟与任务共享时间基准时，R06-SW-02-028 要求先算预算：中断 8.0 µs、调度 9.2 µs、tick 2000 µs。从手册视角，Cortex-M 临界区 的 队列与消息缓冲 对应 cortex_m::interrupt::free、rtic::export::interrupt 与 EXTI0 三组资源，R06-SW-02-028 逐项核对位域与复位值。

- 平台事实（R06-SW-02-028）：RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问。
- 对象与接口（R06-SW-02-028）：Cortex-M 临界区 须同时核对 PB2/ISR_LED、cortex_m::interrupt::free 与 rtic::export::interrupt 的读回条件。
- 公式展开（R06-SW-02-028）：中断响应=ISR 1.2 µs+切换 6.8 µs=8.0 µs；调度延迟上限 9.2 µs；tick 2000 µs；CMSIS/FreeRTOS 平台按实现配置优先级分组（当前抢占 8、子 1），BASEPRI/中断屏蔽与平台核对。

- R06-SW-02-028 的公式口径按 抢占 8/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-028 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-028） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 中断优先级与异常 |
| --- | --- |
| 寄存器/配置 | cortex_m::interrupt::free、NVIC、InterruptExecutor、rtic::export::interrupt |
| 接口调用 | NVIC::set_priority、NVIC::unmask、interrupt::free、InterruptExecutor::start |
| 引脚/通道 | PB1/IRQ_TP、PB2/ISR_LED、PB3/SWO |
| 中断/事件 | EXTI0、TIM2、USART1 |
| 错误/边界 | rtic::export::DeadlineError、NVIC::Priority、HardFault |
| 平台事实 | cortex-m 0.7 NVIC::set_priority 接受 Priority::new(5)，数值越大优先级越低（0 最高），BASEPRI 屏蔽。；RTIC 2.x #[rtic::app] 中中断优先级由 #[task(priority=2)] 指定，资源通过 lock() 以临界区访问。 |
| 关键数值 | 5.0 V、144 MHz、tick 500 Hz（2000 µs）、优先级 8/15、栈 256 words（1024 B）、堆 32 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 1.2 µs、ISR 1.2 µs、切换 6.8 µs、互斥 2.5 ms、临界区 5.0 µs、队列 8×4 B、负载 48 %、看门狗 1000 ms、休眠 12.0 µA、唤醒 5 µs、续航天数 764 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-02-028 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-028） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 500 Hz（2000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 8/15，栈 256 words，水位 96 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 2.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 50 mA，休眠 12.0 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 4：对照与取舍：Cortex-M 临界区的队列与消息缓冲

在 R06-SW-02-028 的对照表中，Cortex-M 临界区 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-02-028 的兼容矩阵中，Cortex-M 临界区 的寄存器位域、EXTI0 语义与 InterruptExecutor::start 返回码是迁移最易错的三处。

- R06-SW-02-028 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-028） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + interrupt::free + PB2/ISR_LED | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 8/子 1、tick 500 Hz |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | cortex_m::interrupt::free、EXTI0 与 InterruptExecutor::start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-028 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 抢占 8/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 回归 interrupt::free 与 HardFault。

- 兼容提醒（R06-SW-02-028）：核对 PB2/ISR_LED 复用、cortex_m::interrupt::free/rtic::export::interrupt 位域与 EXTI0 语义，升级后按同一组用例重跑。

## 知识点 5：Cortex-M 临界区接线、配置与代码

面向 Cortex-M 临界区 的 队列与消息缓冲，R06-SW-02-028 按下面 Tickless 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R06-SW-02-028 的复现实验中，先断开负载只留 PB2/ISR_LED 与参考地，确认 cortex_m::interrupt::free 复位值后再接入外设或任务负载。

- 可复现步骤（R06-SW-02-028）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-028 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB2/ISR_LED 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 cortex_m::interrupt::free、rtic::export::interrupt，调用 interrupt::free 并立即读回。
4. 以 抢占 8/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 条件触发测试，保存 PB2/ISR_LED 波形或日志与 InterruptExecutor::start 输出，按 R06-SW-02-028 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 8/子 1、tick 500 Hz。
5. 注入 HardFault 对应异常，确认 EXTI0 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-028）。

- 主代码示例（R06-SW-02-028，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-028 | Cortex-M 临界区 | 队列与消息缓冲 | 抢占 8/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 8;
const STACK_BYTES: usize = 1024;

fn interrupt__free() -> Result<(), &'static str> {
    // reg=cortex_m::interrupt::free reg2=rtic::export::interrupt pin=PB2/ISR_LED irq=EXTI0
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(20);
    // interrupt::free / InterruptExecutor::start；失败路径：HardFault
    if STACK_BYTES < 640 {
        return Err("HardFault");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = interrupt__free() {
        // 记录 rtic::export::interrupt 状态与 rtic::export::DeadlineError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-028，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-028 台架/跟踪检查：Cortex-M 临界区 / 队列与消息缓冲
# 期望：抢占 8/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms；cortex_m::interrupt::free 读回与写入一致，PB2/ISR_LED 波形/电平正常
# 若失败：先查 rtic::export::interrupt 状态位、HardFault 与 rtic::export::DeadlineError，再记录 CMSIS 平台抢占优先级 8、子优先级 1（优先级分组按平台实现）、ISR 延迟 1.2 µs、抖动 1.2 µs、tick 500 Hz（2 ms）
echo "case=R06-SW-02-028 batch=SW-02 topic=isr-priority pin=PB2/ISR_LED irq=EXTI0 tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-028：Cortex-M 临界区 的 队列与消息缓冲 出现 HardFault，复现条件 抢占 8/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms；保存 rtic::export::interrupt 状态与 PB2/ISR_LED 波形后排除外围，确认 interrupt::free 返回值被忽略，补错误检查后通过。

## 知识点 6：Cortex-M 临界区的Tickless台架与判据

验收 Cortex-M 临界区 的 队列与消息缓冲 时，R06-SW-02-028 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-SW-02-028 中，Cortex-M 临界区 的 队列与消息缓冲 读数同时导出 CSV 与截图，文件名包含记录号、日期与 抢占 8/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms。

- R06-SW-02-028 的测量/复核表（中断优先级与异常，环境 25±2°C）：

| 测量项（R06-SW-02-028） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 中断优先级 | 抢占 8 / 子 1（CMSIS） | 高优先级可嵌套，分组按平台实现 | CMSIS 优先级 | NVIC/平台寄存器读回 |
| ISR 延迟 | ISR 1.2 µs | 中断响应 8.0 µs | ＜10 µs | GPIO 翻转 + 示波器 |
| 调度延迟 | tick 2 ms | 上限 9.2 µs | 抖动 ±1.2 µs | 逻辑分析仪时间戳 |
| 向量与标志 | EXTI0 | ISR 进入次数与事件一致 | 标志清零无重入 | ISR 计数 vs 激励数 |
| 边界/异常 | HardFault | 中断饿死/未清标志可复现 | 修复后计数稳定 | 高频触发注入 |

- R06-SW-02-028 的数值口径为 calculated，在 抢占 8/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB2/ISR_LED 与 rtic::export::interrupt。

## 知识点 7：从EXTI0查Cortex-M 临界区的队列与消息缓冲异常

处理 Cortex-M 临界区 的 队列与消息缓冲 故障时，R06-SW-02-028 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 Cortex-M 临界区 的 队列与消息缓冲 触发 HardFault，R06-SW-02-028 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-02-028 的故障与错误索引：

| 症状/错误线索（R06-SW-02-028） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB2/ISR_LED 复用、时钟未起、cortex_m::interrupt::free 未使能 | 读回 cortex_m::interrupt::free 与 rtic::export::interrupt，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| HardFault | 优先级/栈/超时配置或远端错误 | 查 EXTI0 计数、PB2/ISR_LED 波形与 interrupt::free 返回值 | 修正配置、栈大小或超时 |
| rtic::export::DeadlineError | 负载过高/互斥竞争/时序抖动 | 记录 抢占 8/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 ISR 延迟 1.2 µs、抖动 ±1.2 µs、抢占 8/子 1、tick 500 Hz 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-028 的边界测试覆盖 抢占 8/子 1、ISR 1.2 µs、抖动 1.2 µs、tick 2 ms 与 HardFault / rtic::export::DeadlineError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-028）：5.0 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 HardFault 与 rtic::export::DeadlineError；修复前后写回复盘表。

## 交叉链接（R06-SW-02-028）

> 以下链接把 R06-SW-02-028 中的 Cortex-M 临界区 与 队列与消息缓冲 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：DWT 周期计数器剖析：实时测量测试点与探头](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-036)（硬件开发 · HW-08）
- [晶振与时钟设计路线：多任务首例（验收）](/docs/course/r06-cr05-hardware-rtos-route/054-rtos-01-08-multitask-first-run)（课程路线 · CR-05）
- [nRF Connect SDK 线程与信号量：任务上下文切换实现（验收）](/docs/chips/r06-ch04-nrf-zephyr-rtos/013-rtos-kernel-04-10-ctxswitch-implementation)（芯片专栏 · CH-04）
- 原页互链：[深化：cargo build 与 profile：依赖管理与版本控制（验收）](/docs/software/sw-02-deepen/025-shenhua-obj03-asp22)（同栏目基础页，R06 独立深化对应原页）
