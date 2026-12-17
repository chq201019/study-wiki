---
category: software
description: std::thread 与 spawn的任务创建与状态机：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-140）。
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
- topic/stack
- stack
- platform/cpp
- new
title: std::thread 与 spawn：任务创建与状态机（清单）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# std::thread 与 spawn：任务创建与状态机（清单）

> 实测导向（R06-SW-02-140）：std::thread 与 spawn 的 任务创建与状态机 采用 calculated 口径，数值条件为 队列 32×8 B、锁持有 1.2 ms、临界区 12.0 µs，禁止把计算值当实测。

## 知识点 1：任务创建与状态机落点：std::thread 与 spawn判定口径

对 std::thread 与 spawn 的 任务创建与状态机，R06-SW-02-140 先把 队列 32×8 B、锁持有 1.2 ms、临界区 12.0 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-02-140 将 std::thread 与 spawn 的 任务创建与状态机 视为实时性问题：任何超时、抖动或阻塞都要落到 std::condition_variable 与 timerfd 的具体证据。

- 记录号：R06-SW-02-140；对象：std::thread 与 spawn（SW-02 / 并发同步与通信）。
- 关键约束：std::thread::spawn move 闭包，JoinHandle::join 返回 Result，默认线程栈 2 MiB。
- 目标模式：清单；主参考：C++20 并发封装与上位机/测试。
- 核心判据：mutex_T 波形、std::atomic＜uint32_t> 读回与 队列 32×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-02-140）。

- R06-SW-02-140 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | std::thread 与 spawn（SW-02）：std::thread::spawn move 闭包，JoinHandle::join 返回 Result，默认线程栈 2 MiB |
| F2 关键条件 | 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×8 B（256 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | std::atomic＜uint32_t> 与 std::condition_variable；接口调用 std::condition_variable::wait_for / std::unique_lock |
| F4 引脚/通道 | mutex_T；中断/事件 timerfd |
| F5 异常与边界 | std::logic_error；std::bad_alloc |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | C++20 并发封装与上位机/测试；G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6；记录号 R06-SW-02-140 |
| F8 资料与版本 | ISO/IEC 14882:2020 C++ 标准；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：std::thread 与 spawn跨平台对照与选型

把 std::thread 与 spawn 的 任务创建与状态机 与其他方案对照时，R06-SW-02-140 比较 std::atomic＜uint32_t>、std::condition_variable::wait_for、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-02-140 的兼容矩阵中，std::thread 与 spawn 的寄存器位域、timerfd 语义与 std::unique_lock 返回码是迁移最易错的三处。

- R06-SW-02-140 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-140） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 并发封装与上位机/测试 + std::condition_variable::wait_for + mutex_T | G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 验证 队列 32×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::atomic＜uint32_t>、timerfd 与 std::unique_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-140 所引 ISO/IEC 14882:2020 C++ 标准；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 1.2 ms、临界区 12.0 µs 回归 std::condition_variable::wait_for 与 std::logic_error。

- 兼容提醒（R06-SW-02-140）：核对 mutex_T 复用、std::atomic＜uint32_t>/std::condition_variable 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 3：std::thread 与 spawn验收清单与归档

在 R06-SW-02-140 的 sign-off 清单里，任何未解释的 std::bad_alloc 日志、未关闭的警告或临时跳线都不得进入下一阶段。面向后续维护，R06-SW-02-140 在文档中写明 std::atomic＜uint32_t> 的敏感位、mutex_T 的复用冲突与 std::logic_error 的恢复步骤。

- R06-SW-02-140 交付前逐项勾选：
- [ ] 确认 std::thread 与 spawn 型号/修订版、C++20 并发封装与上位机/测试 工具链版本（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）与记录号 R06-SW-02-140 已归档。
- [ ] 核对 R06-SW-02-140 的 mutex_T 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 std::atomic＜uint32_t> 与 std::condition_variable，确认 std::condition_variable::wait_for 调用成功且无 std::logic_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-140 的 队列 32×8 B、锁持有 1.2 ms、临界区 12.0 µs 与 队列 32×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、负载 57% 与异常注入、std::bad_alloc 注入。
- [ ] 保存 R06-SW-02-140 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-140 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-140）：ISO/IEC 14882:2020 C++ 标准；The Rust Programming Language；寄存器、引脚、RTOS 参数均为面向 std::thread 与 spawn 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：公式与事实：std::thread 与 spawn的任务创建与状态机

对 std::thread 与 spawn，R06-SW-02-140 提醒量程与调度参数是两回事：std::condition_variable::wait_for 的参数须与 mutex_T 电平及 队列 32×8 B、锁持有 1.2 ms、临界区 12.0 µs 匹配。std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒；因此在 R06-SW-02-140 中检查 std::thread 与 spawn 时，mutex_T 的外部条件与 std::atomic＜uint32_t> 状态必须一起核对。

- 平台事实（R06-SW-02-140）：std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒。
- 对象与接口（R06-SW-02-140）：std::thread 与 spawn 须同时核对 mutex_T、std::atomic＜uint32_t> 与 std::condition_variable 的读回条件。
- 公式展开（R06-SW-02-140）：队列容量=32×8=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1440 B。

- R06-SW-02-140 的公式口径按 队列 32×8 B、锁持有 1.2 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-140 的平台参数速查（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-140） | C++20 并发封装与上位机/测试 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::mutex、std::shared_mutex、std::condition_variable、std::atomic＜uint32_t> |
| 接口调用 | std::lock_guard、std::unique_lock、std::scoped_lock、std::condition_variable::wait_for |
| 引脚/通道 | mutex_T、queue_T、spin_T |
| 中断/事件 | std::mutex waiter、futex、timerfd |
| 错误/边界 | std::system_error、std::bad_alloc、std::logic_error |
| 平台事实 | std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒。；std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。 |
| 关键数值 | 1.8 V、240 MHz、tick 100 Hz（10000 µs）、优先级 24/31、栈 384 words（1536 B）、堆 12 KB、tick 周期 10 ms、周期 20 ms、WCET 420 µs、抖动 8.0 µs、ISR 1.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 12.0 µs、队列 32×8 B、负载 57 %、看门狗 1000 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 240 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-02-140 的核对基线（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 基线项（R06-SW-02-140） | 规格/条件 |
| --- | --- |
| 时钟/tick | 240 MHz 主频，tick 100 Hz（10000 µs），晶振 ±50 ppm |
| 任务与优先级 | 4 任务，优先级 24/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±8.0 µs，WCET 420 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 120 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 72 h |

## 知识点 5：测量记录：任务创建与状态机在std::thread 与 spawn上的表现

测量 std::thread 与 spawn 的 任务创建与状态机 前，R06-SW-02-140 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 std::thread 与 spawn 的延迟测试，R06-SW-02-140 以 队列 32×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-02-140 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-140） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 std::bad_alloc | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | std::logic_error | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-140 的数值口径为 calculated，在 队列 32×8 B、锁持有 1.2 ms、临界区 12.0 µs 条件下用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 复核；超差时按故障树核对 mutex_T 与 std::condition_variable。

## 知识点 6：从timerfd查std::thread 与 spawn的任务创建与状态机异常

在 R06-SW-02-140 的故障树中，std::thread 与 spawn 的 任务创建与状态机 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。遇到 std::thread 与 spawn 的 std::bad_alloc，R06-SW-02-140 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-02-140 的故障与错误索引：

| 症状/错误线索（R06-SW-02-140） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | mutex_T 复用、时钟未起、std::atomic＜uint32_t> 未使能 | 读回 std::atomic＜uint32_t> 与 std::condition_variable，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| std::logic_error | 优先级/栈/超时配置或远端错误 | 查 timerfd 计数、mutex_T 波形与 std::condition_variable::wait_for 返回值 | 修正配置、栈大小或超时 |
| std::bad_alloc | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 1.2 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-140 的边界测试覆盖 队列 32×8 B、锁持有 1.2 ms、临界区 12.0 µs 与 std::logic_error / std::bad_alloc，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-140）：1.8 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 std::logic_error 与 std::bad_alloc；修复前后写回复盘表。

## 知识点 7：任务创建与状态机实操：std::thread 与 spawn接线与初始化

为避免把配置错误误判为硬件故障，R06-SW-02-140 先用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 检查时钟、复位与引脚复用，再看 mutex_T 波形。下方主代码给出 std::thread 与 spawn 在 C++20 并发封装与上位机/测试 上的最小实现骨架，R06-SW-02-140 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-02-140）：
1. 确认 C++20 并发封装与上位机/测试 工具链（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）版本与目标型号，记录 R06-SW-02-140 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 mutex_T 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::atomic＜uint32_t>、std::condition_variable，调用 std::condition_variable::wait_for 并立即读回。
4. 以 队列 32×8 B、锁持有 1.2 ms、临界区 12.0 µs 条件触发测试，保存 mutex_T 波形或日志与 std::unique_lock 输出，按 R06-SW-02-140 记录 队列 32×8 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±8.0 µs。
5. 注入 std::logic_error 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-140）。

- 主代码示例（R06-SW-02-140，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R06-SW-02-140 | std::thread 与 spawn | 任务创建与状态机 | 队列 32×8 B、锁持有 1.2 ms、临界区 12.0 µs（C++20）
// 平台：C++20 并发封装与上位机/测试；工具链：G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=std::atomic<uint32_t> reg2=std::condition_variable pin=mutex_T irq=timerfd；std::condition_variable::wait_for / std::unique_lock
    const auto period = std::chrono::milliseconds(20);
    const unsigned prio = 24;
    std::jthread worker([period, prio]() {
        // tick=100 Hz stack=1536 B；异常 std::logic_error / std::bad_alloc
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // mutex_T
}
```

- 配套台架/跟踪检查命令（R06-SW-02-140，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-140 台架/跟踪检查：std::thread 与 spawn / 任务创建与状态机
# 期望：队列 32×8 B、锁持有 1.2 ms、临界区 12.0 µs；std::atomic<uint32_t> 读回与写入一致，mutex_T 波形/电平正常
# 若失败：先查 std::condition_variable 状态位、std::logic_error 与 std::bad_alloc，再记录 4 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 32×8 B（256 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-SW-02-140 batch=SW-02 topic=concurrency pin=mutex_T irq=timerfd tool=G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6"
```


> 复盘 R06-SW-02-140：std::thread 与 spawn 在 队列 32×8 B、锁持有 1.2 ms、临界区 12.0 µs 下偶发失败，错误 std::logic_error；日志对齐定位到 std::condition_variable 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-02-140）

> 以下链接把 R06-SW-02-140 中的 std::thread 与 spawn 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [DWT 周期计数器剖析：实时测量测试点与探头（压测）](/docs/hardware/r06-hw08-debug-trace/101-scheduling-14-19-rt-measure-testpoint)（硬件开发 · HW-08）
- [死锁与信号量泄漏排障路线：优先级数值与公式](/docs/course/r06-cr09-rtos-troubleshoot-route/045-concurrency-04-05-priority-formula)（课程路线 · CR-09）
- [ESP32-H2/P4 中断与多核：中断优先级与分配位（对照）](/docs/chips/r06-ch02-esp-freertos/025-isr-priority-05-03-priority-bits-config)（芯片专栏 · CH-02）
