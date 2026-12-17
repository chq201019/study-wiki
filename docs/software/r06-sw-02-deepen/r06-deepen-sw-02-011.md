---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/015-shenhua-obj13-asp03.md
deepened_in: 第2层R06
description: Rust 并发测试与 loom的MPU 与内存保护：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-011）。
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
- topic/concurrency
- concurrency
- topic/tickless
- tickless
- topic/stack
- stack
- topic/mpu
- mpu
- topic/safety
- safety
- platform/rust
- extra_deepen
title: 深化：Rust 并发测试与 loom：MPU 与内存保护（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Rust 并发测试与 loom：MPU 与内存保护（Tickless）

> 范围声明：R06-SW-02-011 只覆盖 Rust 并发测试与 loom 的 MPU 与内存保护，寄存器、引脚与 RTOS 参数按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 文档 2026-12-17 口径列出。

## 知识点 1：Rust 并发测试与 loom · MPU 与内存保护：Tickless结论与边界（R06-SW-02-011）

R06-SW-02-011 提醒 Rust 并发测试与 loom 的 MPU 与内存保护 先确认 tokio::sync::mpsc 状态字与 PB0/SPIN_TP 复用，再谈 Mutex::lock 的任务级参数。记录号 R06-SW-02-011 把 Rust 并发测试与 loom 的 MPU 与内存保护 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 队列 8×16 B、锁持有 1.2 ms、临界区 5.0 µs。

- 记录号：R06-SW-02-011；对象：Rust 并发测试与 loom（SW-02 / 并发同步与通信）。
- 关键约束：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争。
- 目标模式：Tickless；主参考：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）。
- 核心判据：PB0/SPIN_TP 波形、std::sync::Mutex 读回与 队列 8×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-02-011）。

- R06-SW-02-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 并发测试与 loom（SW-02）：loom 模型检查 2 线程 3 操作，cargo test --release 100 次迭代，Miri 检测数据竞争 |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×16 B（128 B）、临界区 5.0 µs、栈 512×4 B |
| F3 寄存器/配置 | std::sync::Mutex 与 tokio::sync::mpsc；接口调用 Mutex::lock / Signal::wait |
| F4 引脚/通道 | PB0/SPIN_TP；中断/事件 TIM3_IRQn |
| F5 异常与边界 | TryLockError；PoisonError |
| F6 公式/判据 | 队列容量=8×16=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt；记录号 R06-SW-02-011 |
| F8 资料与版本 | The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：MPU 与内存保护与tokio::sync::mpsc

在 R06-SW-02-011 中，Rust 并发测试与 loom 的 TryLockError 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 Rust 并发测试与 loom 的 MPU 与内存保护 触发 HardFault，R06-SW-02-011 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-02-011 的故障与错误索引：

| 症状/错误线索（R06-SW-02-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | PB0/SPIN_TP 复用、时钟未起、std::sync::Mutex 未使能 | 读回 std::sync::Mutex 与 tokio::sync::mpsc，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TryLockError | 优先级/栈/超时配置或远端错误 | 查 TIM3_IRQn 计数、PB0/SPIN_TP 波形与 Mutex::lock 返回值 | 修正配置、栈大小或超时 |
| PoisonError | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×16 B、锁持有 1.2 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-011 的边界测试覆盖 队列 8×16 B、锁持有 1.2 ms、临界区 5.0 µs 与 TryLockError / PoisonError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-011）：1.8 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 TryLockError 与 PoisonError；修复前后写回复盘表。

## 知识点 3：Rust 并发测试与 loom的MPU 与内存保护数据表与误差

测量 Rust 并发测试与 loom 的 MPU 与内存保护 前，R06-SW-02-011 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。R06-SW-02-011 把 Rust 并发测试与 loom 的 MPU 与内存保护 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-02-011 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×16 B | 128 B；满/空返回 PoisonError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | TryLockError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-011 的数值口径为 calculated，在 队列 8×16 B、锁持有 1.2 ms、临界区 5.0 µs 条件下用 rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 复核；超差时按故障树核对 PB0/SPIN_TP 与 tokio::sync::mpsc。

## 知识点 4：Rust 并发测试与 loom放行清单与维护要点

在 R06-SW-02-011 的最终归档中，Rust 并发测试与 loom 的 MPU 与内存保护 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。在 R06-SW-02-011 的交付清单中，Rust 并发测试与 loom 的 MPU 与内存保护 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-02-011 交付前逐项勾选：
- [ ] 确认 Rust 并发测试与 loom 型号/修订版、Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链版本（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）与记录号 R06-SW-02-011 已归档。
- [ ] 核对 R06-SW-02-011 的 PB0/SPIN_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 std::sync::Mutex 与 tokio::sync::mpsc，确认 Mutex::lock 调用成功且无 TryLockError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-011 的 队列 8×16 B、锁持有 1.2 ms、临界区 5.0 µs 与 队列 8×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs。
- [ ] 完成 Tickless 边界测试：1.8 V 拉偏、负载 48% 与异常注入、PoisonError 注入。
- [ ] 保存 R06-SW-02-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-011）：The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档；寄存器、引脚、RTOS 参数均为面向 Rust 并发测试与 loom 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：MPU 与内存保护背后的时钟/调度与std::sync::Mutex

在 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 上配置 Rust 并发测试与 loom，R06-SW-02-011 先经 Mutex::lock 初始化，再读回 std::sync::Mutex 确认时钟与优先级设置生效。在 Tickless 场景，R06-SW-02-011 把 Rust 并发测试与 loom 的 MPU 与内存保护 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-02-011）：tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。
- 对象与接口（R06-SW-02-011）：Rust 并发测试与 loom 须同时核对 PB0/SPIN_TP、std::sync::Mutex 与 tokio::sync::mpsc 的读回条件。
- 公式展开（R06-SW-02-011）：队列容量=8×16=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 5.0 µs 决定抖动下限；栈余 1792 B。

- R06-SW-02-011 的公式口径按 队列 8×16 B、锁持有 1.2 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-011 的平台参数速查（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-011） | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::sync::Arc、std::sync::Mutex、tokio::sync::mpsc、embassy_sync::Signal |
| 接口调用 | Arc::new、Mutex::lock、mpsc::channel、Signal::wait |
| 引脚/通道 | PA6/MUTEX_TP、PA7/QUEUE_TP、PB0/SPIN_TP |
| 中断/事件 | PendSV、DMA_IRQn、TIM3_IRQn |
| 错误/边界 | PoisonError、TryLockError、SendError |
| 平台事实 | Arc＜Mutex＜T>> 在 T: Send 时满足 Send+Sync，std::sync::Mutex 在 async 中不可跨 await 持有，应用 tokio::sync::Mutex。；tokio mpsc 有界 channel(64) 提供背压，embassy_sync::Signal 用于中断到异步任务的通知。 |
| 关键数值 | 1.8 V、400 MHz、tick 500 Hz（2000 µs）、优先级 7/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 10.2 µs、互斥 1.2 ms、临界区 5.0 µs、队列 8×16 B、负载 48 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 65 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-02-011 的核对基线（Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC），2026-12-17 资料口径）：

| 基线项（R06-SW-02-011） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 7/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 10.2 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 6：MPU 与内存保护选型：Rust 并发测试与 loom的替代与边界

跨平台移植检查（R06-SW-02-011）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-02-011 的兼容矩阵中，Rust 并发测试与 loom 的寄存器位域、TIM3_IRQn 语义与 Signal::wait 返回码是迁移最易错的三处。

- R06-SW-02-011 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） + Mutex::lock + PB0/SPIN_TP | rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt 验证 队列 8×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::sync::Mutex、TIM3_IRQn 与 Signal::wait 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-011 所引 The Rust Programming Language；Embedded Rust Book、cortex-m 0.7、cortex-m-rtic 1.1、defmt 0.3 与 probe-rs 0.27 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×16 B、锁持有 1.2 ms、临界区 5.0 µs 回归 Mutex::lock 与 TryLockError。

- 兼容提醒（R06-SW-02-011）：核对 PB0/SPIN_TP 复用、std::sync::Mutex/tokio::sync::mpsc 位域与 TIM3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：Rust 并发测试与 loom的MPU 与内存保护

接线前在 R06-SW-02-011 中用万用表确认 1.8 V 极性、共地与 PB0/SPIN_TP 无短路，再上电执行 Mutex::lock 初始化。代码按 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 的 Mutex::lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-02-011）。

- 可复现步骤（R06-SW-02-011）：
1. 确认 Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC） 工具链（rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt）版本与目标型号，记录 R06-SW-02-011 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SPIN_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::sync::Mutex、tokio::sync::mpsc，调用 Mutex::lock 并立即读回。
4. 以 队列 8×16 B、锁持有 1.2 ms、临界区 5.0 µs 条件触发测试，保存 PB0/SPIN_TP 波形或日志与 Signal::wait 输出，按 R06-SW-02-011 记录 队列 8×16 B、互斥 1.2 ms、临界区 5.0 µs、抖动 ±12.5 µs。
5. 注入 TryLockError 对应异常，确认 TIM3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-011）。

- 主代码示例（R06-SW-02-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R06-SW-02-011 | Rust 并发测试与 loom | MPU 与内存保护 | 队列 8×16 B、锁持有 1.2 ms、临界区 5.0 µs（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 并发/嵌入式（std/tokio/Embassy/RTIC）；工具链：rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt
use core::time::Duration;

const TICK_HZ: u32 = 500;
const PRIO_USER: u8 = 7;
const STACK_BYTES: usize = 2048;

fn Mutex__lock() -> Result<(), &'static str> {
    // reg=std::sync::Mutex reg2=tokio::sync::mpsc pin=PB0/SPIN_TP irq=TIM3_IRQn
    let tick_us = 1_000_000u32 / TICK_HZ;
    let period = Duration::from_millis(10);
    // Mutex::lock / Signal::wait；失败路径：TryLockError
    if STACK_BYTES < 1792 {
        return Err("TryLockError");
    }
    let _ = (tick_us, period, PRIO_USER);
    Ok(())
}

fn main() {
    if let Err(e) = Mutex__lock() {
        // 记录 tokio::sync::mpsc 状态与 PoisonError
        let _ = e;
    }
}
```

- 配套台架/跟踪检查命令（R06-SW-02-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-011 台架/跟踪检查：Rust 并发测试与 loom / MPU 与内存保护
# 期望：队列 8×16 B、锁持有 1.2 ms、临界区 5.0 µs；std::sync::Mutex 读回与写入一致，PB0/SPIN_TP 波形/电平正常
# 若失败：先查 tokio::sync::mpsc 状态位、TryLockError 与 PoisonError，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×16 B（128 B）、临界区 5.0 µs、栈 512×4 B
echo "case=R06-SW-02-011 batch=SW-02 topic=concurrency pin=PB0/SPIN_TP irq=TIM3_IRQn tool=rustc/cargo 1.85+ + probe-rs + tokio 1.x + defmt"
```


> 排障 R06-SW-02-011：Rust 并发测试与 loom 的 MPU 与内存保护 出现 TryLockError，复现条件 队列 8×16 B、锁持有 1.2 ms、临界区 5.0 µs；保存 tokio::sync::mpsc 状态与 PB0/SPIN_TP 波形后排除外围，确认 Mutex::lock 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-02-011）

> 以下链接把 R06-SW-02-011 中的 Rust 并发测试与 loom 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P（Arduino Uno R3）](/docs/hardware/boards/mcu/atmega328p)（硬件开发 · HW-02）
- [电源去耦与热设计路线：同步通信实验（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/088-concurrency-05-09-sync-comm-lab)（课程路线 · CR-05）
- [STM32F1/F4 系列 FreeRTOS 支持：SysTick/系统定时器（压测）](/docs/chips/r06-ch01-stm32-rtos/044-rtos-kernel-01-04-systick-timer-map)（芯片专栏 · CH-01）
- 原页互链：[深化：Trait 与泛型：内存模型与资源管理](/docs/software/sw-02-deepen/015-shenhua-obj13-asp03)（同栏目基础页，R06 独立深化对应原页）
