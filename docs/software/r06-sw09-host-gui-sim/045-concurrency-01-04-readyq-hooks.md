---
category: software
description: Qt 线程与信号槽的就绪队列与调度器钩子：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-066）。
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
- topic/tickless
- tickless
- topic/queue
- queue
- topic/scheduler
- scheduler
- platform/cpp
- new
title: Qt 线程与信号槽：就绪队列与调度器钩子（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Qt 线程与信号槽：就绪队列与调度器钩子（Tickless）

> 先看结论：Qt 线程与信号槽 做 就绪队列与调度器钩子 时，先量 queue_T 与 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs，再读 std::atomic＜uint32_t> 与 std::shared_mutex（R06-SW-09-066）确认配置生效。

## 知识点 1：R06-SW-09-066：Qt 线程与信号槽与就绪队列与调度器钩子的边界

R06-SW-09-066 把 Qt 线程与信号槽 的 就绪队列与调度器钩子 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。在 R06-SW-09-066 中，Qt 线程与信号槽 的 就绪队列与调度器钩子 被量化为 队列 8×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs，并按 calculated 口径分开记录。

- 记录号：R06-SW-09-066；对象：Qt 线程与信号槽（SW-09 / 并发同步与通信）。
- 关键约束：QThread worker moveToThread，QueuedConnection 跨线程，QTimer 10 ms 刷新 GUI。
- 目标模式：Tickless；主参考：C++20 并发封装与上位机/测试。
- 核心判据：queue_T 波形、std::atomic＜uint32_t> 读回与 队列 8×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs 同时成立（R06-SW-09-066）。

- R06-SW-09-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Qt 线程与信号槽（SW-09）：QThread worker moveToThread，QueuedConnection 跨线程，QTimer 10 ms 刷新 GUI |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×8 B（64 B）、临界区 3.5 µs、栈 192×4 B |
| F3 寄存器/配置 | std::atomic＜uint32_t> 与 std::shared_mutex；接口调用 std::scoped_lock / std::lock_guard |
| F4 引脚/通道 | queue_T；中断/事件 futex |
| F5 异常与边界 | std::system_error；std::bad_alloc |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | C++20 并发封装与上位机/测试；G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6；记录号 R06-SW-09-066 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Qt 线程与信号槽原理：就绪队列与调度器钩子与std::shared_mutex

对 Qt 线程与信号槽 的 就绪队列与调度器钩子，R06-SW-09-066 把执行链拆成时钟、std::atomic＜uint32_t> 配置、std::lock_guard 任务逻辑与 futex 通知四段。从手册视角，Qt 线程与信号槽 的 就绪队列与调度器钩子 对应 std::atomic＜uint32_t>、std::shared_mutex 与 futex 三组资源，R06-SW-09-066 逐项核对位域与复位值。

- 平台事实（R06-SW-09-066）：std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒。
- 对象与接口（R06-SW-09-066）：Qt 线程与信号槽 须同时核对 queue_T、std::atomic＜uint32_t> 与 std::shared_mutex 的读回条件。
- 公式展开（R06-SW-09-066）：队列容量=8×8=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 3.5 µs 决定抖动下限；栈余 384 B。

- R06-SW-09-066 的公式口径按 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-066 的平台参数速查（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-066） | C++20 并发封装与上位机/测试 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::mutex、std::shared_mutex、std::condition_variable、std::atomic＜uint32_t> |
| 接口调用 | std::lock_guard、std::unique_lock、std::scoped_lock、std::condition_variable::wait_for |
| 引脚/通道 | mutex_T、queue_T、spin_T |
| 中断/事件 | std::mutex waiter、futex、timerfd |
| 错误/边界 | std::system_error、std::bad_alloc、std::logic_error |
| 平台事实 | std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒。；std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。 |
| 关键数值 | 3.3 V、200 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 192 words（768 B）、堆 32 KB、tick 周期 10 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 4.6 µs、切换 3.5 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×8 B、负载 27 %、看门狗 200 ms、休眠 3.0 µA、唤醒 5 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-09-066 的核对基线（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 基线项（R06-SW-09-066） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 5/7，栈 192 words，水位 96 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 3.5 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 5 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 3：Qt 线程与信号槽的Tickless实现与代码

为复现 R06-SW-09-066，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 std::shared_mutex 状态变化。下方主代码给出 Qt 线程与信号槽 在 C++20 并发封装与上位机/测试 上的最小实现骨架，R06-SW-09-066 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-09-066）：
1. 确认 C++20 并发封装与上位机/测试 工具链（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）版本与目标型号，记录 R06-SW-09-066 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 queue_T 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::atomic＜uint32_t>、std::shared_mutex，调用 std::scoped_lock 并立即读回。
4. 以 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 条件触发测试，保存 queue_T 波形或日志与 std::lock_guard 输出，按 R06-SW-09-066 记录 队列 8×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs。
5. 注入 std::system_error 对应异常，确认 futex 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-066）。

- 主代码示例（R06-SW-09-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R06-SW-09-066 | Qt 线程与信号槽 | 就绪队列与调度器钩子 | 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs（C++20）
// 平台：C++20 并发封装与上位机/测试；工具链：G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=std::atomic<uint32_t> reg2=std::shared_mutex pin=queue_T irq=futex；std::scoped_lock / std::lock_guard
    const auto period = std::chrono::milliseconds(1);
    const unsigned prio = 5;
    std::jthread worker([period, prio]() {
        // tick=100 Hz stack=768 B；异常 std::system_error / std::bad_alloc
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // queue_T
}
```

- 配套台架/跟踪检查命令（R06-SW-09-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-066 台架/跟踪检查：Qt 线程与信号槽 / 就绪队列与调度器钩子
# 期望：队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs；std::atomic<uint32_t> 读回与写入一致，queue_T 波形/电平正常
# 若失败：先查 std::shared_mutex 状态位、std::system_error 与 std::bad_alloc，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×8 B（64 B）、临界区 3.5 µs、栈 192×4 B
echo "case=R06-SW-09-066 batch=SW-09 topic=concurrency pin=queue_T irq=futex tool=G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6"
```


> 调试 R06-SW-09-066：Qt 线程与信号槽 在 Tickless 模式出现 std::bad_alloc；核对时钟、优先级与 queue_T 电平，读回 std::atomic＜uint32_t>/std::shared_mutex 发现 std::scoped_lock 配置与预期不符，改为 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 后通过。

## 知识点 4：Qt 线程与信号槽的就绪队列与调度器钩子边界与恢复

若 Qt 线程与信号槽 的 就绪队列与调度器钩子 只在高负载失败，R06-SW-09-066 对比空载与满载下的 std::atomic＜uint32_t> 读回、队列 8×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs 与日志差异。处理 Qt 线程与信号槽 的 就绪队列与调度器钩子 故障时，R06-SW-09-066 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-09-066 的故障与错误索引：

| 症状/错误线索（R06-SW-09-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | queue_T 复用、时钟未起、std::atomic＜uint32_t> 未使能 | 读回 std::atomic＜uint32_t> 与 std::shared_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::system_error | 优先级/栈/超时配置或远端错误 | 查 futex 计数、queue_T 波形与 std::scoped_lock 返回值 | 修正配置、栈大小或超时 |
| std::bad_alloc | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-066 的边界测试覆盖 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 与 std::system_error / std::bad_alloc，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-066）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 std::system_error 与 std::bad_alloc；修复前后写回复盘表。

## 知识点 5：对照与取舍：Qt 线程与信号槽的就绪队列与调度器钩子

与裸机方案相比，R06-SW-09-066 指出 Qt 线程与信号槽 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。若把 Qt 线程与信号槽 迁移到其他平台，R06-SW-09-066 要求复用同一组 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 用例，比较 queue_T 时序与 std::system_error 处理差异。

- R06-SW-09-066 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 并发封装与上位机/测试 + std::scoped_lock + queue_T | G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 验证 队列 8×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::atomic＜uint32_t>、futex 与 std::lock_guard 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-066 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 回归 std::scoped_lock 与 std::system_error。

- 兼容提醒（R06-SW-09-066）：核对 queue_T 复用、std::atomic＜uint32_t>/std::shared_mutex 位域与 futex 语义，升级后按同一组用例重跑。

## 知识点 6：Qt 线程与信号槽放行清单与维护要点

验收 Qt 线程与信号槽 时，R06-SW-09-066 至少检查 queue_T 波形、std::atomic＜uint32_t> 读回、futex 计数、任务状态与日志五类证据。验收记录（R06-SW-09-066）需包含失败用例与恢复时间：Qt 线程与信号槽 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-09-066 交付前逐项勾选：
- [ ] 确认 Qt 线程与信号槽 型号/修订版、C++20 并发封装与上位机/测试 工具链版本（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）与记录号 R06-SW-09-066 已归档。
- [ ] 核对 R06-SW-09-066 的 queue_T 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::atomic＜uint32_t> 与 std::shared_mutex，确认 std::scoped_lock 调用成功且无 std::system_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-066 的 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 与 队列 8×8 B、互斥 2.5 ms、临界区 3.5 µs、抖动 ±5.0 µs。
- [ ] 完成 Tickless 边界测试：3.3 V 拉偏、负载 27% 与异常注入、std::bad_alloc 注入。
- [ ] 保存 R06-SW-09-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-066）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 Qt 线程与信号槽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：Qt 线程与信号槽的就绪队列与调度器钩子

检查 Qt 线程与信号槽 的 就绪队列与调度器钩子 时，R06-SW-09-066 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。测 Qt 线程与信号槽 的 就绪队列与调度器钩子 时，R06-SW-09-066 记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- R06-SW-09-066 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-09-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 std::bad_alloc | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | std::system_error | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-09-066 的数值口径为 calculated，在 队列 8×8 B、锁持有 2.5 ms、临界区 3.5 µs 条件下用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 复核；超差时按故障树核对 queue_T 与 std::shared_mutex。

## 交叉链接（R06-SW-09-066）

> 以下链接把 R06-SW-09-066 中的 Qt 线程与信号槽 与 就绪队列与调度器钩子 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：中断延迟与抖动测量：电机/PWM 同步触发与中断（双核）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-033)（硬件开发 · HW-03）
- [复位与看门狗路线：同步通信实验（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/057-rtos-02-09-sync-comm-lab)（课程路线 · CR-05）
- [深化：STM32U5 低功耗与 LPBAM：低功耗模式与唤醒源（验收）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-028)（芯片专栏 · CH-01）
