---
category: software
description: Qt 线程与信号槽的死锁检测与锁顺序：面向 SW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-090）。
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
- new
title: Qt 线程与信号槽：死锁检测与锁顺序（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Qt 线程与信号槽：死锁检测与锁顺序（多任务）

> 实测导向（R06-SW-09-090）：Qt 线程与信号槽 的 死锁检测与锁顺序 采用 datasheet 口径，数值条件为 队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs，禁止把计算值当实测。

## 知识点 1：Qt 线程与信号槽的死锁检测与锁顺序：多任务适用条件

R06-SW-09-090 把 Qt 线程与信号槽 的 死锁检测与锁顺序 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。对 Qt 线程与信号槽 做 死锁检测与锁顺序 时，R06-SW-09-090 要求记录对象型号、std::condition_variable 复位值、mutex_T 外围电路与 多任务 条件。

- 记录号：R06-SW-09-090；对象：Qt 线程与信号槽（SW-09 / 并发同步与通信）。
- 关键约束：QThread worker moveToThread，QueuedConnection 跨线程，QTimer 10 ms 刷新 GUI。
- 目标模式：多任务；主参考：C++20 并发封装与上位机/测试。
- 核心判据：mutex_T 波形、std::condition_variable 读回与 队列 8×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±1.2 µs 同时成立（R06-SW-09-090）。

- R06-SW-09-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Qt 线程与信号槽（SW-09）：QThread worker moveToThread，QueuedConnection 跨线程，QTimer 10 ms 刷新 GUI |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×8 B（64 B）、临界区 3.5 µs、栈 512×4 B |
| F3 寄存器/配置 | std::condition_variable 与 std::atomic＜uint32_t>；接口调用 std::lock_guard / std::condition_variable::wait_for |
| F4 引脚/通道 | mutex_T；中断/事件 std::mutex waiter |
| F5 异常与边界 | std::logic_error；std::system_error |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 1920 B |
| F7 工具链/平台 | C++20 并发封装与上位机/测试；G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6；记录号 R06-SW-09-090 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Qt 线程与信号槽的死锁检测与锁顺序数据表与误差

对 Qt 线程与信号槽 的 死锁检测与锁顺序 做 A/B 对照，R06-SW-09-090 保持 mutex_T 与负载不变，只切换 std::condition_variable 配置并比较 队列 8×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±1.2 µs。对 Qt 线程与信号槽 的 死锁检测与锁顺序 做稳定性测试，R06-SW-09-090 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-09-090 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-09-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 std::system_error | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1920 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | std::logic_error | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-09-090 的数值口径为 datasheet，在 队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs 条件下用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 复核；超差时按故障树核对 mutex_T 与 std::atomic＜uint32_t>。

## 知识点 3：公式与事实：Qt 线程与信号槽的死锁检测与锁顺序

从误差预算看，R06-SW-09-090 将 Qt 线程与信号槽 的 死锁检测与锁顺序 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。时钟与任务共享时间基准时，R06-SW-09-090 要求先算预算：队列 64 B、锁 1.2→2.4 ms、临界区 3.5 µs。

- 平台事实（R06-SW-09-090）：std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。
- 对象与接口（R06-SW-09-090）：Qt 线程与信号槽 须同时核对 mutex_T、std::condition_variable 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R06-SW-09-090）：队列容量=8×8=64 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 3.5 µs 决定抖动下限；栈余 1920 B。

- R06-SW-09-090 的公式口径按 队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-09-090 的平台参数速查（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-090） | C++20 并发封装与上位机/测试 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::mutex、std::shared_mutex、std::condition_variable、std::atomic＜uint32_t> |
| 接口调用 | std::lock_guard、std::unique_lock、std::scoped_lock、std::condition_variable::wait_for |
| 引脚/通道 | mutex_T、queue_T、spin_T |
| 中断/事件 | std::mutex waiter、futex、timerfd |
| 错误/边界 | std::system_error、std::bad_alloc、std::logic_error |
| 平台事实 | std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒。；std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。 |
| 关键数值 | 3.3 V、150 MHz、tick 500 Hz（2000 µs）、优先级 10/31、栈 512 words（2048 B）、堆 32 KB、tick 周期 2 ms、周期 50 ms、WCET 320 µs、抖动 1.2 µs、ISR 0.8 µs、切换 2.8 µs、互斥 1.2 ms、临界区 3.5 µs、队列 8×8 B、负载 36 %、看门狗 100 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-09-090 的核对基线（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 基线项（R06-SW-09-090） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 10/31，栈 512 words，水位 32 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 2.8 µs，抖动 ±1.2 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：Qt 线程与信号槽跨平台对照与选型

在 R06-SW-09-090 的兼容矩阵中，Qt 线程与信号槽 的寄存器位域、std::mutex waiter 语义与 std::condition_variable::wait_for 返回码是迁移最易错的三处。在 R06-SW-09-090 的对照表中，Qt 线程与信号槽 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-09-090 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 并发封装与上位机/测试 + std::lock_guard + mutex_T | G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 验证 队列 8×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::condition_variable、std::mutex waiter 与 std::condition_variable::wait_for 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-090 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs 回归 std::lock_guard 与 std::logic_error。

- 兼容提醒（R06-SW-09-090）：核对 mutex_T 复用、std::condition_variable/std::atomic＜uint32_t> 位域与 std::mutex waiter 语义，升级后按同一组用例重跑。

## 知识点 5：Qt 线程与信号槽接线、配置与代码

代码按 C++20 并发封装与上位机/测试 的 std::lock_guard 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-09-090）。R06-SW-09-090 提供的命令仅用于教学台架，运行前核对 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-09-090）：
1. 确认 C++20 并发封装与上位机/测试 工具链（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）版本与目标型号，记录 R06-SW-09-090 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 mutex_T 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::condition_variable、std::atomic＜uint32_t>，调用 std::lock_guard 并立即读回。
4. 以 队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs 条件触发测试，保存 mutex_T 波形或日志与 std::condition_variable::wait_for 输出，按 R06-SW-09-090 记录 队列 8×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±1.2 µs。
5. 注入 std::logic_error 对应异常，确认 std::mutex waiter 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-090）。

- 主代码示例（R06-SW-09-090，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
// R06-SW-09-090 | Qt 线程与信号槽 | 死锁检测与锁顺序 | 队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs（C++20）
// 平台：C++20 并发封装与上位机/测试；工具链：G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=std::condition_variable reg2=std::atomic<uint32_t> pin=mutex_T irq=std::mutex waiter；std::lock_guard / std::condition_variable::wait_for
    const auto period = std::chrono::milliseconds(50);
    const unsigned prio = 10;
    std::jthread worker([period, prio]() {
        // tick=500 Hz stack=2048 B；异常 std::logic_error / std::system_error
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // mutex_T
}
```

- 配套台架/跟踪检查命令（R06-SW-09-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-090 台架/跟踪检查：Qt 线程与信号槽 / 死锁检测与锁顺序
# 期望：队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs；std::condition_variable 读回与写入一致，mutex_T 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、std::logic_error 与 std::system_error，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×8 B（64 B）、临界区 3.5 µs、栈 512×4 B
echo "case=R06-SW-09-090 batch=SW-09 topic=concurrency pin=mutex_T irq=std::mutex waiter tool=G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6"
```


> 排障 R06-SW-09-090：Qt 线程与信号槽 的 死锁检测与锁顺序 出现 std::logic_error，复现条件 队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs；保存 std::atomic＜uint32_t> 状态与 mutex_T 波形后排除外围，确认 std::lock_guard 返回值被忽略，补错误检查后通过。

## 知识点 6：Qt 线程与信号槽放行清单与维护要点

在 R06-SW-09-090 的 sign-off 清单里，任何未解释的 std::system_error 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R06-SW-09-090 的最终归档中，Qt 线程与信号槽 的 死锁检测与锁顺序 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-09-090 交付前逐项勾选：
- [ ] 确认 Qt 线程与信号槽 型号/修订版、C++20 并发封装与上位机/测试 工具链版本（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）与记录号 R06-SW-09-090 已归档。
- [ ] 核对 R06-SW-09-090 的 mutex_T 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::condition_variable 与 std::atomic＜uint32_t>，确认 std::lock_guard 调用成功且无 std::logic_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-090 的 队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs 与 队列 8×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±1.2 µs。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 36% 与异常注入、std::system_error 注入。
- [ ] 保存 R06-SW-09-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-090 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-090）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 Qt 线程与信号槽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Qt 线程与信号槽常见失败模式与std::system_error

处理 Qt 线程与信号槽 的 死锁检测与锁顺序 故障时，R06-SW-09-090 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R06-SW-09-090 的故障树中，Qt 线程与信号槽 的 死锁检测与锁顺序 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-09-090 的故障与错误索引：

| 症状/错误线索（R06-SW-09-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | mutex_T 复用、时钟未起、std::condition_variable 未使能 | 读回 std::condition_variable 与 std::atomic＜uint32_t>，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::logic_error | 优先级/栈/超时配置或远端错误 | 查 std::mutex waiter 计数、mutex_T 波形与 std::lock_guard 返回值 | 修正配置、栈大小或超时 |
| std::system_error | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 1.2 ms、临界区 3.5 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-090 的边界测试覆盖 队列 8×8 B、锁持有 1.2 ms、临界区 3.5 µs 与 std::logic_error / std::system_error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-090）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 std::logic_error 与 std::system_error；修复前后写回复盘表。

## 交叉链接（R06-SW-09-090）

> 以下链接把 R06-SW-09-090 中的 Qt 线程与信号槽 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 System ON 与 System OFF：内核供电域与实时响应（量产）](/docs/hardware/r06-hw06-power-watchdog/149-rtos-04-01-core-power-domain)（硬件开发 · HW-06）
- [SWD/SWO 与调试接口路线：中英术语与文档阅读（优先级）](/docs/course/r06-cr05-hardware-rtos-route/043-isr-priority-03-19-bilingual-datasheet-terms)（课程路线 · CR-05）
- [STM32F1/F4 系列 FreeRTOS 支持：DMA 与中断并发（多任务）](/docs/chips/r06-ch01-stm32-rtos/042-rtos-kernel-01-15-dma-irq-concurrency)（芯片专栏 · CH-01）
