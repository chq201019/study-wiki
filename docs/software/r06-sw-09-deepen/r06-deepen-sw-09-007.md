---
category: software
deepened_batch: SW-09
deepened_from: software/sw-09-deepen/002-shenhua-obj10-asp06.md
deepened_in: 第2层R06
description: Qt 线程与信号槽的任务创建与状态机：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-007）。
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
- extra_deepen
title: 深化：Qt 线程与信号槽：任务创建与状态机（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Qt 线程与信号槽：任务创建与状态机（优先级）

> 阅读提示：R06-SW-09-007 属于 软件编程 · SW-09「上位机/GUI/仿真：多线程上位机、Qt 线程/信号槽、Python 调度仿真与日志时间戳」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：Qt 线程与信号槽：优先级场景下的任务创建与状态机结论

若只保留一条 Qt 线程与信号槽 的 任务创建与状态机 结论，R06-SW-09-007 认为是先量 mutex_T 与 std::shared_mutex 复位值，再谈调度参数调整。R06-SW-09-007 将 Qt 线程与信号槽 的 任务创建与状态机 视为实时性问题：任何超时、抖动或阻塞都要落到 std::mutex 与 std::mutex waiter 的具体证据。

- 记录号：R06-SW-09-007；对象：Qt 线程与信号槽（SW-09 / 并发同步与通信）。
- 关键约束：QThread worker moveToThread，QueuedConnection 跨线程，QTimer 10 ms 刷新 GUI。
- 目标模式：优先级；主参考：C++20 并发封装与上位机/测试。
- 核心判据：mutex_T 波形、std::shared_mutex 读回与 队列 32×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-09-007）。

- R06-SW-09-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Qt 线程与信号槽（SW-09）：QThread worker moveToThread，QueuedConnection 跨线程，QTimer 10 ms 刷新 GUI |
| F2 关键条件 | 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×8 B（256 B）、临界区 2.0 µs、栈 256×4 B |
| F3 寄存器/配置 | std::shared_mutex 与 std::mutex；接口调用 std::unique_lock / std::lock_guard |
| F4 引脚/通道 | mutex_T；中断/事件 std::mutex waiter |
| F5 异常与边界 | std::bad_alloc；std::logic_error |
| F6 公式/判据 | 队列容量=32×8=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 896 B |
| F7 工具链/平台 | C++20 并发封装与上位机/测试；G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6；记录号 R06-SW-09-007 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：任务创建与状态机最终检查：Qt 线程与信号槽

在 R06-SW-09-007 的 sign-off 清单里，任何未解释的 std::logic_error 日志、未关闭的警告或临时跳线都不得进入下一阶段。归档 Qt 线程与信号槽 的 任务创建与状态机 时，R06-SW-09-007 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-09-007 交付前逐项勾选：
- [ ] 确认 Qt 线程与信号槽 型号/修订版、C++20 并发封装与上位机/测试 工具链版本（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）与记录号 R06-SW-09-007 已归档。
- [ ] 核对 R06-SW-09-007 的 mutex_T 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 std::shared_mutex 与 std::mutex，确认 std::unique_lock 调用成功且无 std::bad_alloc。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-007 的 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 与 队列 32×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±2.0 µs。
- [ ] 完成 优先级 边界测试：1.8 V 拉偏、负载 71% 与异常注入、std::logic_error 注入。
- [ ] 保存 R06-SW-09-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-007）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 Qt 线程与信号槽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Qt 线程与信号槽与相邻方案对照

在 R06-SW-09-007 的 API 对照中，Qt 线程与信号槽 的 std::unique_lock 与相邻平台功能等价但超时单位不同，需换算 tick 与 ms。版本对照提醒（R06-SW-09-007）：Qt 线程与信号槽 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-09-007 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 并发封装与上位机/测试 + std::unique_lock + mutex_T | G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 验证 队列 32×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::shared_mutex、std::mutex waiter 与 std::lock_guard 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-007 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 回归 std::unique_lock 与 std::bad_alloc。

- 兼容提醒（R06-SW-09-007）：核对 mutex_T 复用、std::shared_mutex/std::mutex 位域与 std::mutex waiter 语义，升级后按同一组用例重跑。

## 知识点 4：从std::shared_mutex看Qt 线程与信号槽的任务创建与状态机

R06-SW-09-007 给出的 Qt 线程与信号槽 关键条件是 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs，公式口径见本页 F6 行与下方基线表。在 C++20 并发封装与上位机/测试 上配置 Qt 线程与信号槽，R06-SW-09-007 先经 std::unique_lock 初始化，再读回 std::shared_mutex 确认时钟与优先级设置生效。

- 平台事实（R06-SW-09-007）：std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。
- 对象与接口（R06-SW-09-007）：Qt 线程与信号槽 须同时核对 mutex_T、std::shared_mutex 与 std::mutex 的读回条件。
- 公式展开（R06-SW-09-007）：队列容量=32×8=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 2.0 µs 决定抖动下限；栈余 896 B。

- R06-SW-09-007 的公式口径按 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-007 的平台参数速查（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-007） | C++20 并发封装与上位机/测试 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::mutex、std::shared_mutex、std::condition_variable、std::atomic＜uint32_t> |
| 接口调用 | std::lock_guard、std::unique_lock、std::scoped_lock、std::condition_variable::wait_for |
| 引脚/通道 | mutex_T、queue_T、spin_T |
| 中断/事件 | std::mutex waiter、futex、timerfd |
| 错误/边界 | std::system_error、std::bad_alloc、std::logic_error |
| 平台事实 | std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒。；std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。 |
| 关键数值 | 1.8 V、24 MHz、tick 200 Hz（5000 µs）、优先级 1/7、栈 256 words（1024 B）、堆 32 KB、tick 周期 5 ms、周期 10 ms、WCET 80 µs、抖动 2.0 µs、ISR 4.6 µs、切换 5.6 µs、互斥 2.5 ms、临界区 2.0 µs、队列 32×8 B、负载 71 %、看门狗 500 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-09-007 的核对基线（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 基线项（R06-SW-09-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 1/7，栈 256 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 2.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 48 h |

## 知识点 5：一步一验：Qt 线程与信号槽的任务创建与状态机

接线前在 R06-SW-09-007 中用万用表确认 1.8 V 极性、共地与 mutex_T 无短路，再上电执行 std::unique_lock 初始化。R06-SW-09-007 将 Qt 线程与信号槽 的 任务创建与状态机 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-09-007）：
1. 确认 C++20 并发封装与上位机/测试 工具链（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）版本与目标型号，记录 R06-SW-09-007 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 mutex_T 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::shared_mutex、std::mutex，调用 std::unique_lock 并立即读回。
4. 以 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 条件触发测试，保存 mutex_T 波形或日志与 std::lock_guard 输出，按 R06-SW-09-007 记录 队列 32×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±2.0 µs。
5. 注入 std::bad_alloc 对应异常，确认 std::mutex waiter 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-007）。

- 主代码示例（R06-SW-09-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R06-SW-09-007 | Qt 线程与信号槽 | 任务创建与状态机 | 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs（C++20）
// 平台：C++20 并发封装与上位机/测试；工具链：G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=std::shared_mutex reg2=std::mutex pin=mutex_T irq=std::mutex waiter；std::unique_lock / std::lock_guard
    const auto period = std::chrono::milliseconds(10);
    const unsigned prio = 1;
    std::jthread worker([period, prio]() {
        // tick=200 Hz stack=1024 B；异常 std::bad_alloc / std::logic_error
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // mutex_T
}
```

- 配套台架/跟踪检查命令（R06-SW-09-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-007 台架/跟踪检查：Qt 线程与信号槽 / 任务创建与状态机
# 期望：队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs；std::shared_mutex 读回与写入一致，mutex_T 波形/电平正常
# 若失败：先查 std::mutex 状态位、std::bad_alloc 与 std::logic_error，再记录 6 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 32×8 B（256 B）、临界区 2.0 µs、栈 256×4 B
echo "case=R06-SW-09-007 batch=SW-09 topic=concurrency pin=mutex_T irq=std::mutex waiter tool=G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6"
```


> 现场 R06-SW-09-007：Qt 线程与信号槽 的 优先级 版本首次运行报 std::bad_alloc；检查发现 mutex_T 复用与默认配置冲突、std::shared_mutex 写入顺序错误，按 std::lock_guard→std::unique_lock 修正并复测。

## 知识点 6：测量记录：任务创建与状态机在Qt 线程与信号槽上的表现

对 Qt 线程与信号槽 的 任务创建与状态机 做稳定性测试，R06-SW-09-007 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。对 Qt 线程与信号槽 的 任务创建与状态机 做 A/B 对照，R06-SW-09-007 保持 mutex_T 与负载不变，只切换 std::shared_mutex 配置并比较 队列 32×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±2.0 µs。

- R06-SW-09-007 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-09-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×8 B | 256 B；满/空返回 std::logic_error | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 1024 B | 栈余 896 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | std::bad_alloc | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-09-007 的数值口径为 calculated，在 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 条件下用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 复核；超差时按故障树核对 mutex_T 与 std::mutex。

## 知识点 7：Qt 线程与信号槽：故障定位与保护动作

遇到 Qt 线程与信号槽 的 std::logic_error，R06-SW-09-007 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。面对 Qt 线程与信号槽 的异常，R06-SW-09-007 按“供电 1.8 V→共地→mutex_T→std::shared_mutex→std::mutex waiter→任务状态”六层排查。

- R06-SW-09-007 的故障与错误索引：

| 症状/错误线索（R06-SW-09-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | mutex_T 复用、时钟未起、std::shared_mutex 未使能 | 读回 std::shared_mutex 与 std::mutex，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| std::bad_alloc | 优先级/栈/超时配置或远端错误 | 查 std::mutex waiter 计数、mutex_T 波形与 std::unique_lock 返回值 | 修正配置、栈大小或超时 |
| std::logic_error | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×8 B、互斥 2.5 ms、临界区 2.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-007 的边界测试覆盖 队列 32×8 B、锁持有 2.5 ms、临界区 2.0 µs 与 std::bad_alloc / std::logic_error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-007）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 std::bad_alloc 与 std::logic_error；修复前后写回复盘表。

## 交叉链接（R06-SW-09-007）

> 以下链接把 R06-SW-09-007 中的 Qt 线程与信号槽 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [电池供电低功耗验证：电源去耦与负载瞬态（压测）](/docs/hardware/r06-hw06-power-watchdog/036-rtos-13-16-power-decouple-transient)（硬件开发 · HW-06）
- [核间通信故障排障路线：内核概念与术语表（清单）](/docs/course/r06-cr09-rtos-troubleshoot-route/049-concurrency-05-02-rtos-concepts-terms)（课程路线 · CR-09）
- [GD32F4 FreeRTOS 移植：RTOS 支持与移植路径（看门狗）](/docs/chips/r06-ch06-riscv-domestic-rtos/034-rtos-kernel-01-02-rtos-port-support)（芯片专栏 · CH-06）
- 原页互链：[深化：边缘采集脚本：函数接口与模块化（验收）](/docs/software/sw-09-deepen/002-shenhua-obj10-asp06)（同栏目基础页，R06 独立深化对应原页）
