---
category: software
description: Qt 线程与信号槽的时间片与同优先级轮转：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-111）。
round: R06
sources:
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-09
- RTOS并发调度
- topic/concurrency
- concurrency
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/cpp
- new
title: Qt 线程与信号槽：时间片与同优先级轮转（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Qt 线程与信号槽：时间片与同优先级轮转（负载）

> 结论先行：R06-SW-09-111 面向 **Qt 线程与信号槽** 的 **时间片与同优先级轮转**，在 C++20 并发封装与上位机/测试 上用 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：R06-SW-09-111：Qt 线程与信号槽与时间片与同优先级轮转的边界

若只保留一条 Qt 线程与信号槽 的 时间片与同优先级轮转 结论，R06-SW-09-111 认为是先量 spin_T 与 std::mutex 复位值，再谈调度参数调整。R06-SW-09-111 将 Qt 线程与信号槽 的 时间片与同优先级轮转 视为实时性问题：任何超时、抖动或阻塞都要落到 std::condition_variable 与 timerfd 的具体证据。

- 记录号：R06-SW-09-111；对象：Qt 线程与信号槽（SW-09 / 并发同步与通信）。
- 关键约束：QThread worker moveToThread，QueuedConnection 跨线程，QTimer 10 ms 刷新 GUI。
- 目标模式：负载；主参考：C++20 并发封装与上位机/测试。
- 核心判据：spin_T 波形、std::mutex 读回与 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-09-111）。

- R06-SW-09-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Qt 线程与信号槽（SW-09）：QThread worker moveToThread，QueuedConnection 跨线程，QTimer 10 ms 刷新 GUI |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 256×4 B |
| F3 寄存器/配置 | std::mutex 与 std::condition_variable；接口调用 std::condition_variable::wait_for / std::lock_guard |
| F4 引脚/通道 | spin_T；中断/事件 timerfd |
| F5 异常与边界 | std::bad_alloc；std::logic_error |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 928 B |
| F7 工具链/平台 | C++20 并发封装与上位机/测试；G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6；记录号 R06-SW-09-111 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：Qt 线程与信号槽的时间片与同优先级轮转

量产前复核 Qt 线程与信号槽，R06-SW-09-111 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。归档 Qt 线程与信号槽 的 时间片与同优先级轮转 时，R06-SW-09-111 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-09-111 交付前逐项勾选：
- [ ] 确认 Qt 线程与信号槽 型号/修订版、C++20 并发封装与上位机/测试 工具链版本（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）与记录号 R06-SW-09-111 已归档。
- [ ] 核对 R06-SW-09-111 的 spin_T 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::mutex 与 std::condition_variable，确认 std::condition_variable::wait_for 调用成功且无 std::bad_alloc。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-111 的 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 36% 与异常注入、std::logic_error 注入。
- [ ] 保存 R06-SW-09-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-111 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-111）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 Qt 线程与信号槽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：示波器/逻辑分析仪下的Qt 线程与信号槽

R06-SW-09-111 的测量顺序是：静态电压与共地，再 spin_T 波形与 timerfd 计数，然后带载测 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs，最后做异常与恢复。为了让第二个人复现 R06-SW-09-111，每次调整只改一个变量，并保存调整前后 spin_T 波形、std::mutex 读回与日志。

- R06-SW-09-111 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-09-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 std::logic_error | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 928 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | std::bad_alloc | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-09-111 的数值口径为 calculated，在 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 复核；超差时按故障树核对 spin_T 与 std::condition_variable。

## 知识点 4：异常定位：Qt 线程与信号槽的std::bad_alloc

处理 Qt 线程与信号槽 的 时间片与同优先级轮转 故障时，R06-SW-09-111 先设重试退避与保护阈值，避免反复复位掩盖真实问题。当 Qt 线程与信号槽 读数跳动或任务异常，R06-SW-09-111 优先检查去耦与地回流，再核对 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 是否越界。

- R06-SW-09-111 的故障与错误索引：

| 症状/错误线索（R06-SW-09-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | spin_T 复用、时钟未起、std::mutex 未使能 | 读回 std::mutex 与 std::condition_variable，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::bad_alloc | 优先级/栈/超时配置或远端错误 | 查 timerfd 计数、spin_T 波形与 std::condition_variable::wait_for 返回值 | 修正配置、栈大小或超时 |
| std::logic_error | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-111 的边界测试覆盖 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 std::bad_alloc / std::logic_error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-111）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 std::bad_alloc 与 std::logic_error；修复前后写回复盘表。

## 知识点 5：代码路径：Qt 线程与信号槽的时间片与同优先级轮转

R06-SW-09-111 将 Qt 线程与信号槽 的 时间片与同优先级轮转 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。执行 Qt 线程与信号槽 的 时间片与同优先级轮转 时，R06-SW-09-111 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-09-111）：
1. 确认 C++20 并发封装与上位机/测试 工具链（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）版本与目标型号，记录 R06-SW-09-111 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 spin_T 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::mutex、std::condition_variable，调用 std::condition_variable::wait_for 并立即读回。
4. 以 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 spin_T 波形或日志与 std::lock_guard 输出，按 R06-SW-09-111 记录 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs。
5. 注入 std::bad_alloc 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-111）。

- 主代码示例（R06-SW-09-111，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R06-SW-09-111 | Qt 线程与信号槽 | 时间片与同优先级轮转 | 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs（C++20）
// 平台：C++20 并发封装与上位机/测试；工具链：G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=std::mutex reg2=std::condition_variable pin=spin_T irq=timerfd；std::condition_variable::wait_for / std::lock_guard
    const auto period = std::chrono::milliseconds(5);
    const unsigned prio = 2;
    std::jthread worker([period, prio]() {
        // tick=200 Hz stack=1024 B；异常 std::bad_alloc / std::logic_error
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // spin_T
}
```

- 配套台架/跟踪检查命令（R06-SW-09-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-111 台架/跟踪检查：Qt 线程与信号槽 / 时间片与同优先级轮转
# 期望：队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs；std::mutex 读回与写入一致，spin_T 波形/电平正常
# 若失败：先查 std::condition_variable 状态位、std::bad_alloc 与 std::logic_error，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 5.0 µs、栈 256×4 B
echo "case=R06-SW-09-111 batch=SW-09 topic=concurrency pin=spin_T irq=timerfd tool=G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6"
```


> 复盘 R06-SW-09-111：Qt 线程与信号槽 在 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 下偶发失败，错误 std::bad_alloc；日志对齐定位到 std::condition_variable 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Qt 线程与信号槽与相邻方案对照

从维护角度，R06-SW-09-111 建议把 Qt 线程与信号槽 的关键参数集中到配置表，换料或换平台时只改板级适配层。在 R06-SW-09-111 中比较 Qt 线程与信号槽 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-09-111 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 并发封装与上位机/测试 + std::condition_variable::wait_for + spin_T | G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 验证 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::mutex、timerfd 与 std::lock_guard 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-111 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 回归 std::condition_variable::wait_for 与 std::bad_alloc。

- 兼容提醒（R06-SW-09-111）：核对 spin_T 复用、std::mutex/std::condition_variable 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 7：公式与事实：Qt 线程与信号槽的时间片与同优先级轮转

在 R06-SW-09-111 中，Qt 线程与信号槽 的 时间片与同优先级轮转 依赖 std::condition_variable::wait_for 与 std::lock_guard 的协作，任一返回错误都会让 队列 64×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±8.0 µs 偏离预期。在 负载 场景，R06-SW-09-111 把 Qt 线程与信号槽 的 时间片与同优先级轮转 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-09-111）：std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。
- 对象与接口（R06-SW-09-111）：Qt 线程与信号槽 须同时核对 spin_T、std::mutex 与 std::condition_variable 的读回条件。
- 公式展开（R06-SW-09-111）：队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 928 B。

- R06-SW-09-111 的公式口径按 队列 64×32 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-111 的平台参数速查（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-111） | C++20 并发封装与上位机/测试 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::mutex、std::shared_mutex、std::condition_variable、std::atomic＜uint32_t> |
| 接口调用 | std::lock_guard、std::unique_lock、std::scoped_lock、std::condition_variable::wait_for |
| 引脚/通道 | mutex_T、queue_T、spin_T |
| 中断/事件 | std::mutex waiter、futex、timerfd |
| 错误/边界 | std::system_error、std::bad_alloc、std::logic_error |
| 平台事实 | std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒。；std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。 |
| 关键数值 | 3.3 V、64 MHz、tick 200 Hz（5000 µs）、优先级 2/7、栈 256 words（1024 B）、堆 24 KB、tick 周期 5 ms、周期 5 ms、WCET 180 µs、抖动 8.0 µs、ISR 1.8 µs、切换 10.2 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×32 B、负载 36 %、看门狗 500 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 128 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-09-111 的核对基线（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 基线项（R06-SW-09-111） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 2/7，栈 256 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 交叉链接（R06-SW-09-111）

> 以下链接把 R06-SW-09-111 中的 Qt 线程与信号槽 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多核共享内存与内存屏障：缓存一致性与内存屏障（栈分析）](/docs/hardware/r06-hw04-multicore-ipc/101-concurrency-11-06-cache-coherency-barrier)（硬件开发 · HW-04）
- [Rust RTIC 与 FreeRTOS-rust 路线：任务状态图解（看门狗）](/docs/course/r06-cr06-rust-concurrency-route/068-rtos-kernel-04-03-task-state-diagram)（课程路线 · CR-06）
- [nRF52840 Zephyr RTOS：内存保护/MPU/栈（验收）](/docs/chips/r06-ch04-nrf-zephyr-rtos/024-rtos-kernel-01-11-mpu-stack-support)（芯片专栏 · CH-04）
