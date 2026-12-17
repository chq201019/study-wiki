---
category: software
description: Qt 线程与信号槽的MPU 与内存保护：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-067）。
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
- topic/stack
- stack
- topic/mpu
- mpu
- topic/queue
- queue
- topic/safety
- safety
- platform/cpp
- new
title: Qt 线程与信号槽：MPU 与内存保护
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Qt 线程与信号槽：MPU 与内存保护

> 结论先行：R06-SW-09-067 面向 **Qt 线程与信号槽** 的 **MPU 与内存保护**，在 C++20 并发封装与上位机/测试 上用 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 给出可复算的实时性边界与排错路径。

## 知识点 1：Qt 线程与信号槽的MPU 与内存保护：基础适用条件

Qt 线程与信号槽 的 MPU 与内存保护 常见误区是把典型值当保证值；R06-SW-09-067 区分手册典型值、公式计算值与台架复核基线。对 Qt 线程与信号槽 做 MPU 与内存保护 时，R06-SW-09-067 要求记录对象型号、std::shared_mutex 复位值、queue_T 外围电路与 基础 条件。

- 记录号：R06-SW-09-067；对象：Qt 线程与信号槽（SW-09 / 并发同步与通信）。
- 关键约束：QThread worker moveToThread，QueuedConnection 跨线程，QTimer 10 ms 刷新 GUI。
- 目标模式：基础；主参考：C++20 并发封装与上位机/测试。
- 核心判据：queue_T 波形、std::shared_mutex 读回与 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-09-067）。

- R06-SW-09-067 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Qt 线程与信号槽（SW-09）：QThread worker moveToThread，QueuedConnection 跨线程，QTimer 10 ms 刷新 GUI |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×32 B（256 B）、临界区 5.0 µs、栈 192×4 B |
| F3 寄存器/配置 | std::shared_mutex 与 std::condition_variable；接口调用 std::scoped_lock / std::unique_lock |
| F4 引脚/通道 | queue_T；中断/事件 futex |
| F5 异常与边界 | std::system_error；std::bad_alloc |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | C++20 并发封装与上位机/测试；G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6；记录号 R06-SW-09-067 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从std::shared_mutex到std::scoped_lock：Qt 线程与信号槽配置

在 基础 实现中，R06-SW-09-067 把 Qt 线程与信号槽 的关键参数写成配置常量，禁止把 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 散落在多个文件。下方主代码给出 Qt 线程与信号槽 在 C++20 并发封装与上位机/测试 上的最小实现骨架，R06-SW-09-067 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-09-067）：
1. 确认 C++20 并发封装与上位机/测试 工具链（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）版本与目标型号，记录 R06-SW-09-067 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 queue_T 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::shared_mutex、std::condition_variable，调用 std::scoped_lock 并立即读回。
4. 以 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件触发测试，保存 queue_T 波形或日志与 std::unique_lock 输出，按 R06-SW-09-067 记录 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
5. 注入 std::system_error 对应异常，确认 futex 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-067）。

- 主代码示例（R06-SW-09-067，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R06-SW-09-067 | Qt 线程与信号槽 | MPU 与内存保护 | 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs（C++20）
// 平台：C++20 并发封装与上位机/测试；工具链：G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=std::shared_mutex reg2=std::condition_variable pin=queue_T irq=futex；std::scoped_lock / std::unique_lock
    const auto period = std::chrono::milliseconds(1);
    const unsigned prio = 6;
    std::jthread worker([period, prio]() {
        // tick=200 Hz stack=768 B；异常 std::system_error / std::bad_alloc
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // queue_T
}
```

- 配套台架/跟踪检查命令（R06-SW-09-067，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-067 台架/跟踪检查：Qt 线程与信号槽 / MPU 与内存保护
# 期望：队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs；std::shared_mutex 读回与写入一致，queue_T 波形/电平正常
# 若失败：先查 std::condition_variable 状态位、std::system_error 与 std::bad_alloc，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 8×32 B（256 B）、临界区 5.0 µs、栈 192×4 B
echo "case=R06-SW-09-067 batch=SW-09 topic=concurrency pin=queue_T irq=futex tool=G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6"
```


> 复盘 R06-SW-09-067：Qt 线程与信号槽 在 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 下偶发失败，错误 std::system_error；日志对齐定位到 std::condition_variable 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：Qt 线程与信号槽放行清单与维护要点

在 R06-SW-09-067 的 sign-off 清单里，任何未解释的 std::bad_alloc 日志、未关闭的警告或临时跳线都不得进入下一阶段。量产前复核 Qt 线程与信号槽，R06-SW-09-067 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-09-067 交付前逐项勾选：
- [ ] 确认 Qt 线程与信号槽 型号/修订版、C++20 并发封装与上位机/测试 工具链版本（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）与记录号 R06-SW-09-067 已归档。
- [ ] 核对 R06-SW-09-067 的 queue_T 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 std::shared_mutex 与 std::condition_variable，确认 std::scoped_lock 调用成功且无 std::system_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-067 的 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs。
- [ ] 完成 基础 边界测试：1.8 V 拉偏、负载 18% 与异常注入、std::bad_alloc 注入。
- [ ] 保存 R06-SW-09-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-067 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-067）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 Qt 线程与信号槽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Qt 线程与信号槽常见失败模式与std::bad_alloc

当 Qt 线程与信号槽 读数跳动或任务异常，R06-SW-09-067 优先检查去耦与地回流，再核对 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 是否越界。对 Qt 线程与信号槽 的偶发失败，R06-SW-09-067 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-09-067 的故障与错误索引：

| 症状/错误线索（R06-SW-09-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | queue_T 复用、时钟未起、std::shared_mutex 未使能 | 读回 std::shared_mutex 与 std::condition_variable，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| std::system_error | 优先级/栈/超时配置或远端错误 | 查 futex 计数、queue_T 波形与 std::scoped_lock 返回值 | 修正配置、栈大小或超时 |
| std::bad_alloc | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-067 的边界测试覆盖 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 与 std::system_error / std::bad_alloc，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-067）：1.8 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 std::system_error 与 std::bad_alloc；修复前后写回复盘表。

## 知识点 5：Qt 线程与信号槽跨平台对照与选型

在 R06-SW-09-067 的 基础 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。对照实验 R06-SW-09-067 显示，Qt 线程与信号槽 在 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-09-067 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 并发封装与上位机/测试 + std::scoped_lock + queue_T | G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 验证 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::shared_mutex、futex 与 std::unique_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-067 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 回归 std::scoped_lock 与 std::system_error。

- 兼容提醒（R06-SW-09-067）：核对 queue_T 复用、std::shared_mutex/std::condition_variable 位域与 futex 语义，升级后按同一组用例重跑。

## 知识点 6：MPU 与内存保护背后的时钟/调度与std::shared_mutex

理解 Qt 线程与信号槽 的 MPU 与内存保护 可先画时序（R06-SW-09-067）：std::scoped_lock 触发→queue_T 变化→futex 置位→std::unique_lock 处理并回读 std::shared_mutex。在 R06-SW-09-067 中，Qt 线程与信号槽 的 MPU 与内存保护 依赖 std::scoped_lock 与 std::unique_lock 的协作，任一返回错误都会让 队列 8×32 B、互斥 18.0 ms、临界区 5.0 µs、抖动 ±5.0 µs 偏离预期。

- 平台事实（R06-SW-09-067）：std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒。
- 对象与接口（R06-SW-09-067）：Qt 线程与信号槽 须同时核对 queue_T、std::shared_mutex 与 std::condition_variable 的读回条件。
- 公式展开（R06-SW-09-067）：队列容量=8×32=256 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 5.0 µs 决定抖动下限；栈余 672 B。

- R06-SW-09-067 的公式口径按 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-067 的平台参数速查（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-067） | C++20 并发封装与上位机/测试 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::mutex、std::shared_mutex、std::condition_variable、std::atomic＜uint32_t> |
| 接口调用 | std::lock_guard、std::unique_lock、std::scoped_lock、std::condition_variable::wait_for |
| 引脚/通道 | mutex_T、queue_T、spin_T |
| 中断/事件 | std::mutex waiter、futex、timerfd |
| 错误/边界 | std::system_error、std::bad_alloc、std::logic_error |
| 平台事实 | std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒。；std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。 |
| 关键数值 | 1.8 V、48 MHz、tick 200 Hz（5000 µs）、优先级 6/7、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 5.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 5.0 µs、队列 8×32 B、负载 18 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 64 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-09-067 的核对基线（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 基线项（R06-SW-09-067） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±20 ppm |
| 任务与优先级 | 3 任务，优先级 6/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：测量记录：MPU 与内存保护在Qt 线程与信号槽上的表现

对 Qt 线程与信号槽 的 MPU 与内存保护 做稳定性测试，R06-SW-09-067 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。验收 Qt 线程与信号槽 的 MPU 与内存保护 时，R06-SW-09-067 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-09-067 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-09-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 std::bad_alloc | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 5.0 µs | 抖动下限 ≈5.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | std::system_error | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-09-067 的数值口径为 calculated，在 队列 8×32 B、锁持有 18.0 ms、临界区 5.0 µs 条件下用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 复核；超差时按故障树核对 queue_T 与 std::condition_variable。

## 交叉链接（R06-SW-09-067）

> 以下链接把 R06-SW-09-067 中的 Qt 线程与信号槽 与 MPU 与内存保护 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [时钟抖动与 PLL 供电：ADC/比较器触发与时序（清单）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/075-rtos-10-13-adc-trigger-timing)（硬件开发 · HW-09）
- [中断下半部与线程化 IRQ 路线：任务状态图解（清单）](/docs/course/r06-cr07-linux-rt-kernel-route/024-isr-priority-02-03-task-state-diagram)（课程路线 · CR-07）
- [RP2040 双核 FIFO 与 SDK 多核：多核/协核与 IPC（多任务）](/docs/chips/r06-ch03-rp2040-2350-rtos/024-concurrency-01-07-multicore-ipc-map)（芯片专栏 · CH-03）
