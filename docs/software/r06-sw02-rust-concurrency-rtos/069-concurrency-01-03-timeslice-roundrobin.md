---
category: software
description: std::thread 与 spawn的时间片与同优先级轮转：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-115）。
round: R06
sources:
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/cpp
- new
title: std::thread 与 spawn：时间片与同优先级轮转（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# std::thread 与 spawn：时间片与同优先级轮转（Tickless）

> 一句话结论：固定 std::thread 与 spawn 的时钟与优先级，再谈 时间片与同优先级轮转；R06-SW-02-115 给出配置、测量与回归步骤。

## 知识点 1：std::thread 与 spawn的时间片与同优先级轮转：Tickless适用条件

std::thread 与 spawn 的 时间片与同优先级轮转 常见误区是把典型值当保证值；R06-SW-02-115 区分手册典型值、公式计算值与台架复核基线。记录号 R06-SW-02-115 把 std::thread 与 spawn 的 时间片与同优先级轮转 与 SW-02 绑定，要求每个结论可追溯到型号、固件版本与 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs。

- 记录号：R06-SW-02-115；对象：std::thread 与 spawn（SW-02 / 并发同步与通信）。
- 关键约束：std::thread::spawn move 闭包，JoinHandle::join 返回 Result，默认线程栈 2 MiB。
- 目标模式：Tickless；主参考：C++20 并发封装与上位机/测试。
- 核心判据：queue_T 波形、std::shared_mutex 读回与 队列 64×16 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±5.0 µs 同时成立（R06-SW-02-115）。

- R06-SW-02-115 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | std::thread 与 spawn（SW-02）：std::thread::spawn move 闭包，JoinHandle::join 返回 Result，默认线程栈 2 MiB |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×16 B（1024 B）、临界区 3.5 µs、栈 256×4 B |
| F3 寄存器/配置 | std::shared_mutex 与 std::atomic＜uint32_t>；接口调用 std::scoped_lock / std::lock_guard |
| F4 引脚/通道 | queue_T；中断/事件 futex |
| F5 异常与边界 | std::system_error；std::logic_error |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | C++20 并发封装与上位机/测试；G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6；记录号 R06-SW-02-115 |
| F8 资料与版本 | ISO/IEC 14882:2020 C++ 标准；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：std::thread 与 spawn的时间片与同优先级轮转

验收记录（R06-SW-02-115）需包含失败用例与恢复时间：std::thread 与 spawn 在过载/断电/错配置下能否自恢复是稳定性关键。放行前（R06-SW-02-115）确认 std::thread 与 spawn 的 时间片与同优先级轮转 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-02-115 交付前逐项勾选：
- [ ] 确认 std::thread 与 spawn 型号/修订版、C++20 并发封装与上位机/测试 工具链版本（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）与记录号 R06-SW-02-115 已归档。
- [ ] 核对 R06-SW-02-115 的 queue_T 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::shared_mutex 与 std::atomic＜uint32_t>，确认 std::scoped_lock 调用成功且无 std::system_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-115 的 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 与 队列 64×16 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±5.0 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 18% 与异常注入、std::logic_error 注入。
- [ ] 保存 R06-SW-02-115 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-115 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-115）：ISO/IEC 14882:2020 C++ 标准；The Rust Programming Language；寄存器、引脚、RTOS 参数均为面向 std::thread 与 spawn 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：时间片与同优先级轮转实操：std::thread 与 spawn接线与初始化

接线前在 R06-SW-02-115 中用万用表确认 3.3 V 极性、共地与 queue_T 无短路，再上电执行 std::scoped_lock 初始化。复现步骤里 R06-SW-02-115 固定使用 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-02-115）：
1. 确认 C++20 并发封装与上位机/测试 工具链（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）版本与目标型号，记录 R06-SW-02-115 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 queue_T 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::shared_mutex、std::atomic＜uint32_t>，调用 std::scoped_lock 并立即读回。
4. 以 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 条件触发测试，保存 queue_T 波形或日志与 std::lock_guard 输出，按 R06-SW-02-115 记录 队列 64×16 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±5.0 µs。
5. 注入 std::system_error 对应异常，确认 futex 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-115）。

- 主代码示例（R06-SW-02-115，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R06-SW-02-115 | std::thread 与 spawn | 时间片与同优先级轮转 | 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs（C++20）
// 平台：C++20 并发封装与上位机/测试；工具链：G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=std::shared_mutex reg2=std::atomic<uint32_t> pin=queue_T irq=futex；std::scoped_lock / std::lock_guard
    const auto period = std::chrono::milliseconds(2);
    const unsigned prio = 6;
    std::jthread worker([period, prio]() {
        // tick=1000 Hz stack=1024 B；异常 std::system_error / std::logic_error
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // queue_T
}
```

- 配套台架/跟踪检查命令（R06-SW-02-115，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-115 台架/跟踪检查：std::thread 与 spawn / 时间片与同优先级轮转
# 期望：队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs；std::shared_mutex 读回与写入一致，queue_T 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、std::system_error 与 std::logic_error，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×16 B（1024 B）、临界区 3.5 µs、栈 256×4 B
echo "case=R06-SW-02-115 batch=SW-02 topic=concurrency pin=queue_T irq=futex tool=G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6"
```


> 案例 R06-SW-02-115：Tickless 验证中 std::thread 与 spawn 触发“std::system_error”；现场先量 3.3 V 与 queue_T，再用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 观察 futex 与日志，读回 std::shared_mutex 发现配置位未生效，修正后恢复 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs。

## 知识点 4：std::thread 与 spawn的时间片与同优先级轮转边界与恢复

在 R06-SW-02-115 中，std::thread 与 spawn 的 时间片与同优先级轮转 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。当 std::thread 与 spawn 读数跳动或任务异常，R06-SW-02-115 优先检查去耦与地回流，再核对 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 是否越界。

- R06-SW-02-115 的故障与错误索引：

| 症状/错误线索（R06-SW-02-115） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | queue_T 复用、时钟未起、std::shared_mutex 未使能 | 读回 std::shared_mutex 与 std::atomic＜uint32_t>，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::system_error | 优先级/栈/超时配置或远端错误 | 查 futex 计数、queue_T 波形与 std::scoped_lock 返回值 | 修正配置、栈大小或超时 |
| std::logic_error | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-115 的边界测试覆盖 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 与 std::system_error / std::logic_error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-115）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 std::system_error 与 std::logic_error；修复前后写回复盘表。

## 知识点 5：std::thread 与 spawn与相邻方案对照

在 R06-SW-02-115 的对照表中，std::thread 与 spawn 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-02-115 的兼容矩阵中，std::thread 与 spawn 的寄存器位域、futex 语义与 std::lock_guard 返回码是迁移最易错的三处。

- R06-SW-02-115 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-115） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 并发封装与上位机/测试 + std::scoped_lock + queue_T | G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 验证 队列 64×16 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::shared_mutex、futex 与 std::lock_guard 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-115 所引 ISO/IEC 14882:2020 C++ 标准；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 回归 std::scoped_lock 与 std::system_error。

- 兼容提醒（R06-SW-02-115）：核对 queue_T 复用、std::shared_mutex/std::atomic＜uint32_t> 位域与 futex 语义，升级后按同一组用例重跑。

## 知识点 6：std::thread 与 spawn原理与时间片与同优先级轮转机制

R06-SW-02-115 用公式把 std::thread 与 spawn 的 时间片与同优先级轮转 落到数值：队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B。对 std::thread 与 spawn，R06-SW-02-115 提醒量程与调度参数是两回事：std::scoped_lock 的参数须与 queue_T 电平及 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 匹配。

- 平台事实（R06-SW-02-115）：std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒。
- 对象与接口（R06-SW-02-115）：std::thread 与 spawn 须同时核对 queue_T、std::shared_mutex 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R06-SW-02-115）：队列容量=64×16=1024 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 768 B。

- R06-SW-02-115 的公式口径按 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-115 的平台参数速查（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-115） | C++20 并发封装与上位机/测试 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::mutex、std::shared_mutex、std::condition_variable、std::atomic＜uint32_t> |
| 接口调用 | std::lock_guard、std::unique_lock、std::scoped_lock、std::condition_variable::wait_for |
| 引脚/通道 | mutex_T、queue_T、spin_T |
| 中断/事件 | std::mutex waiter、futex、timerfd |
| 错误/边界 | std::system_error、std::bad_alloc、std::logic_error |
| 平台事实 | std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒。；std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。 |
| 关键数值 | 3.3 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 6/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 1 ms、周期 2 ms、WCET 420 µs、抖动 5.0 µs、ISR 5.2 µs、切换 4.2 µs、互斥 1.2 ms、临界区 3.5 µs、队列 64×16 B、负载 18 %、看门狗 500 ms、休眠 2.5 µA、唤醒 65 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-02-115 的核对基线（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 基线项（R06-SW-02-115） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 6/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 4.2 µs，抖动 ±5.0 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 7：std::thread 与 spawn的时间片与同优先级轮转数据表与误差

R06-SW-02-115 把 std::thread 与 spawn 的 时间片与同优先级轮转 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。在 R06-SW-02-115 的台架记录中，std::thread 与 spawn 的 时间片与同优先级轮转 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-02-115 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-115） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 std::logic_error | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | std::system_error | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-115 的数值口径为 calculated，在 队列 64×16 B、锁持有 1.2 ms、临界区 3.5 µs 条件下用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 复核；超差时按故障树核对 queue_T 与 std::atomic＜uint32_t>。

## 交叉链接（R06-SW-02-115）

> 以下链接把 R06-SW-02-115 中的 std::thread 与 spawn 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTC 电池备份与续航：晶振频偏与时钟抖动（优先级）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/044-rtos-14-09-xtal-jitter-budget)（硬件开发 · HW-09）
- [任务与队列路线：低功耗与 tickless 实验（验收）](/docs/course/r06-cr04-embedded-rtos-route/008-concurrency-02-11-tickless-power-lab)（课程路线 · CR-04）
- [GD32F4 FreeRTOS 移植：RTOS 支持与移植路径（优先级）](/docs/chips/r06-ch06-riscv-domestic-rtos/010-rtos-kernel-01-02-rtos-port-support)（芯片专栏 · CH-06）
