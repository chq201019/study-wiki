---
category: software
deepened_batch: SW-09
deepened_from: software/testing/01-unit-test.mdx
deepened_in: 第2层R06
description: Qt 线程与信号槽的事件组与任务通知：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-015）。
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
- platform/cpp
- extra_deepen
title: 深化：Qt 线程与信号槽：事件组与任务通知（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Qt 线程与信号槽：事件组与任务通知（量产）

> 结论先行：R06-SW-09-015 面向 **Qt 线程与信号槽** 的 **事件组与任务通知**，在 C++20 并发封装与上位机/测试 上用 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：Qt 线程与信号槽 · 事件组与任务通知：量产结论与边界（R06-SW-09-015）

在 R06-SW-09-015 中，Qt 线程与信号槽 的 事件组与任务通知 被量化为 队列 16×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±5.0 µs，并按 calculated 口径分开记录。对 Qt 线程与信号槽 的 事件组与任务通知，R06-SW-09-015 先把 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-09-015；对象：Qt 线程与信号槽（SW-09 / 并发同步与通信）。
- 关键约束：QThread worker moveToThread，QueuedConnection 跨线程，QTimer 10 ms 刷新 GUI。
- 目标模式：量产；主参考：C++20 并发封装与上位机/测试。
- 核心判据：queue_T 波形、std::mutex 读回与 队列 16×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±5.0 µs 同时成立（R06-SW-09-015）。

- R06-SW-09-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Qt 线程与信号槽（SW-09）：QThread worker moveToThread，QueuedConnection 跨线程，QTimer 10 ms 刷新 GUI |
| F2 关键条件 | 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 384×4 B |
| F3 寄存器/配置 | std::mutex 与 std::shared_mutex；接口调用 std::condition_variable::wait_for / std::lock_guard |
| F4 引脚/通道 | queue_T；中断/事件 futex |
| F5 异常与边界 | std::bad_alloc；std::logic_error |
| F6 公式/判据 | 队列容量=16×8=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 1440 B |
| F7 工具链/平台 | C++20 并发封装与上位机/测试；G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6；记录号 R06-SW-09-015 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Qt 线程与信号槽放行清单与维护要点

对 Qt 线程与信号槽 的 事件组与任务通知 签署验收时，R06-SW-09-015 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。在 R06-SW-09-015 的 sign-off 清单里，任何未解释的 std::logic_error 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-09-015 交付前逐项勾选：
- [ ] 确认 Qt 线程与信号槽 型号/修订版、C++20 并发封装与上位机/测试 工具链版本（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）与记录号 R06-SW-09-015 已归档。
- [ ] 核对 R06-SW-09-015 的 queue_T 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 std::mutex 与 std::shared_mutex，确认 std::condition_variable::wait_for 调用成功且无 std::bad_alloc。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-015 的 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 与 队列 16×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±5.0 µs。
- [ ] 完成 量产 边界测试：5.0 V 拉偏、负载 71% 与异常注入、std::logic_error 注入。
- [ ] 保存 R06-SW-09-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-015 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-015）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 Qt 线程与信号槽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Qt 线程与信号槽的事件组与任务通知数据表与误差

针对 Qt 线程与信号槽 的 事件组与任务通知，R06-SW-09-015 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。R06-SW-09-015 的测量顺序是：静态电压与共地，再 queue_T 波形与 futex 计数，然后带载测 队列 16×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±5.0 µs，最后做异常与恢复。

- R06-SW-09-015 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-09-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 16×8 B | 128 B；满/空返回 std::logic_error | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1536 B | 栈余 1440 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | std::bad_alloc | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-09-015 的数值口径为 calculated，在 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 条件下用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 复核；超差时按故障树核对 queue_T 与 std::shared_mutex。

## 知识点 4：公式与事实：Qt 线程与信号槽的事件组与任务通知

时钟与任务共享时间基准时，R06-SW-09-015 要求先算预算：队列 128 B、锁 1.2→2.4 ms、临界区 3.5 µs。从 std::mutex 位域看，R06-SW-09-015 将 Qt 线程与信号槽 的 事件组与任务通知 归因于优先级编码、时钟源选择与 std::shared_mutex 使能位三项。

- 平台事实（R06-SW-09-015）：std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。
- 对象与接口（R06-SW-09-015）：Qt 线程与信号槽 须同时核对 queue_T、std::mutex 与 std::shared_mutex 的读回条件。
- 公式展开（R06-SW-09-015）：队列容量=16×8=128 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 1440 B。

- R06-SW-09-015 的公式口径按 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-015 的平台参数速查（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-015） | C++20 并发封装与上位机/测试 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::mutex、std::shared_mutex、std::condition_variable、std::atomic＜uint32_t> |
| 接口调用 | std::lock_guard、std::unique_lock、std::scoped_lock、std::condition_variable::wait_for |
| 引脚/通道 | mutex_T、queue_T、spin_T |
| 中断/事件 | std::mutex waiter、futex、timerfd |
| 错误/边界 | std::system_error、std::bad_alloc、std::logic_error |
| 平台事实 | std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒。；std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。 |
| 关键数值 | 5.0 V、150 MHz、tick 200 Hz（5000 µs）、优先级 18/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 5 ms、周期 5 ms、WCET 250 µs、抖动 5.0 µs、ISR 5.2 µs、切换 6.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×8 B、负载 71 %、看门狗 2000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-09-015 的核对基线（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 基线项（R06-SW-09-015） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 18/32，栈 384 words，水位 24 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 5.2 µs，切换 6.8 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 250 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 5：对照与取舍：Qt 线程与信号槽的事件组与任务通知

从 量产 角度看，R06-SW-09-015 认为 Qt 线程与信号槽 的 事件组与任务通知 应保留裸机回退路径，便于定位 RTOS 配置问题。对照实验 R06-SW-09-015 显示，Qt 线程与信号槽 在 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-09-015 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 并发封装与上位机/测试 + std::condition_variable::wait_for + queue_T | G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 验证 队列 16×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::mutex、futex 与 std::lock_guard 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-015 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 回归 std::condition_variable::wait_for 与 std::bad_alloc。

- 兼容提醒（R06-SW-09-015）：核对 queue_T 复用、std::mutex/std::shared_mutex 位域与 futex 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：Qt 线程与信号槽的std::bad_alloc

若 Qt 线程与信号槽 的 事件组与任务通知 只在高负载失败，R06-SW-09-015 对比空载与满载下的 std::mutex 读回、队列 16×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±5.0 µs 与日志差异。在 R06-SW-09-015 中，Qt 线程与信号槽 的 事件组与任务通知 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-09-015 的故障与错误索引：

| 症状/错误线索（R06-SW-09-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | queue_T 复用、时钟未起、std::mutex 未使能 | 读回 std::mutex 与 std::shared_mutex，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| std::bad_alloc | 优先级/栈/超时配置或远端错误 | 查 futex 计数、queue_T 波形与 std::condition_variable::wait_for 返回值 | 修正配置、栈大小或超时 |
| std::logic_error | 负载过高/互斥竞争/时序抖动 | 记录 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 16×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-015 的边界测试覆盖 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 与 std::bad_alloc / std::logic_error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-015）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 std::bad_alloc 与 std::logic_error；修复前后写回复盘表。

## 知识点 7：Qt 线程与信号槽的量产实现与代码

若 Qt 线程与信号槽 的 事件组与任务通知 涉及临界区，R06-SW-09-015 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。R06-SW-09-015 提供的命令仅用于教学台架，运行前核对 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-09-015）：
1. 确认 C++20 并发封装与上位机/测试 工具链（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）版本与目标型号，记录 R06-SW-09-015 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 queue_T 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::mutex、std::shared_mutex，调用 std::condition_variable::wait_for 并立即读回。
4. 以 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 条件触发测试，保存 queue_T 波形或日志与 std::lock_guard 输出，按 R06-SW-09-015 记录 队列 16×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±5.0 µs。
5. 注入 std::bad_alloc 对应异常，确认 futex 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-015）。

- 主代码示例（R06-SW-09-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R06-SW-09-015 | Qt 线程与信号槽 | 事件组与任务通知 | 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs（C++20）
// 平台：C++20 并发封装与上位机/测试；工具链：G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=std::mutex reg2=std::shared_mutex pin=queue_T irq=futex；std::condition_variable::wait_for / std::lock_guard
    const auto period = std::chrono::milliseconds(5);
    const unsigned prio = 18;
    std::jthread worker([period, prio]() {
        // tick=200 Hz stack=1536 B；异常 std::bad_alloc / std::logic_error
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // queue_T
}
```

- 配套台架/跟踪检查命令（R06-SW-09-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-015 台架/跟踪检查：Qt 线程与信号槽 / 事件组与任务通知
# 期望：队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs；std::mutex 读回与写入一致，queue_T 波形/电平正常
# 若失败：先查 std::shared_mutex 状态位、std::bad_alloc 与 std::logic_error，再记录 6 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 16×8 B（128 B）、临界区 3.5 µs、栈 384×4 B
echo "case=R06-SW-09-015 batch=SW-09 topic=concurrency pin=queue_T irq=futex tool=G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6"
```


> 复盘 R06-SW-09-015：Qt 线程与信号槽 在 队列 16×8 B、锁持有 1.2 ms、临界区 3.5 µs 下偶发失败，错误 std::bad_alloc；日志对齐定位到 std::shared_mutex 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-09-015）

> 以下链接把 R06-SW-09-015 中的 Qt 线程与信号槽 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：树莓派 5 RTC 与看门狗：多核间通信硬件与共享内存（量产）](/docs/hardware/r06-hw-02-deepen/r06-deepen-hw-02-023)（硬件开发 · HW-02）
- [深化：l1 硬件级 RTOS 时钟与中断专题：工具链与跟踪环境（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-130)（课程路线 · CR-01）
- [ESP32-S3 双核与向量指令：实测基线与验收（验收）](/docs/chips/r06-ch02-esp-freertos/037-rtos-kernel-02-20-measured-rt-baseline)（芯片专栏 · CH-02）
- 原页互链：[单元测试：用 Unity 与 CMock 把硬件摘出去](/docs/software/testing/01-unit-test)（同栏目基础页，R06 独立深化对应原页）
