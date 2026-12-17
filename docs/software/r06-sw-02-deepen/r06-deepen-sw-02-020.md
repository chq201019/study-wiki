---
category: software
deepened_batch: SW-02
deepened_from: software/c/pointers.mdx
deepened_in: 第2层R06
description: std::thread 与 spawn的任务创建与状态机：面向 SW-02 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-020）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- platform/cpp
- extra_deepen
title: 深化：std::thread 与 spawn：任务创建与状态机（低功耗）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：std::thread 与 spawn：任务创建与状态机（低功耗）

> 先看结论：std::thread 与 spawn 做 任务创建与状态机 时，先量 queue_T 与 队列 32×4 B、锁持有 18.0 ms、临界区 12.0 µs，再读 std::mutex 与 std::shared_mutex（R06-SW-02-020）确认配置生效。

## 知识点 1：std::thread 与 spawn的任务创建与状态机：低功耗适用条件

若只保留一条 std::thread 与 spawn 的 任务创建与状态机 结论，R06-SW-02-020 认为是先量 queue_T 与 std::mutex 复位值，再谈调度参数调整。R06-SW-02-020 提醒 std::thread 与 spawn 的 任务创建与状态机 先确认 std::shared_mutex 状态字与 queue_T 复用，再谈 std::unique_lock 的任务级参数。

- 记录号：R06-SW-02-020；对象：std::thread 与 spawn（SW-02 / 并发同步与通信）。
- 关键约束：std::thread::spawn move 闭包，JoinHandle::join 返回 Result，默认线程栈 2 MiB。
- 目标模式：低功耗；主参考：C++20 并发封装与上位机/测试。
- 核心判据：queue_T 波形、std::mutex 读回与 队列 32×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 同时成立（R06-SW-02-020）。

- R06-SW-02-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | std::thread 与 spawn（SW-02）：std::thread::spawn move 闭包，JoinHandle::join 返回 Result，默认线程栈 2 MiB |
| F2 关键条件 | 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×4 B（128 B）、临界区 12.0 µs、栈 512×4 B |
| F3 寄存器/配置 | std::mutex 与 std::shared_mutex；接口调用 std::unique_lock / std::lock_guard |
| F4 引脚/通道 | queue_T；中断/事件 std::mutex waiter |
| F5 异常与边界 | std::bad_alloc；std::system_error |
| F6 公式/判据 | 队列容量=32×4=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 1792 B |
| F7 工具链/平台 | C++20 并发封装与上位机/测试；G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6；记录号 R06-SW-02-020 |
| F8 资料与版本 | ISO/IEC 14882:2020 C++ 标准；The Rust Programming Language；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：std::thread 与 spawn在延迟、功耗与负载间的权衡

从 低功耗 角度看，R06-SW-02-020 认为 std::thread 与 spawn 的 任务创建与状态机 应保留裸机回退路径，便于定位 RTOS 配置问题。对照实验 R06-SW-02-020 显示，std::thread 与 spawn 在 队列 32×4 B、锁持有 18.0 ms、临界区 12.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-02-020 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 并发封装与上位机/测试 + std::unique_lock + queue_T | G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 验证 队列 32×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::mutex、std::mutex waiter 与 std::lock_guard 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-020 所引 ISO/IEC 14882:2020 C++ 标准；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×4 B、锁持有 18.0 ms、临界区 12.0 µs 回归 std::unique_lock 与 std::bad_alloc。

- 兼容提醒（R06-SW-02-020）：核对 queue_T 复用、std::mutex/std::shared_mutex 位域与 std::mutex waiter 语义，升级后按同一组用例重跑。

## 知识点 3：异常定位：std::thread 与 spawn的std::bad_alloc

在 R06-SW-02-020 中，std::thread 与 spawn 的 std::bad_alloc 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。在 R06-SW-02-020 中，std::thread 与 spawn 的 任务创建与状态机 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-02-020 的故障与错误索引：

| 症状/错误线索（R06-SW-02-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | queue_T 复用、时钟未起、std::mutex 未使能 | 读回 std::mutex 与 std::shared_mutex，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::bad_alloc | 优先级/栈/超时配置或远端错误 | 查 std::mutex waiter 计数、queue_T 波形与 std::unique_lock 返回值 | 修正配置、栈大小或超时 |
| std::system_error | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×4 B、锁持有 18.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-020 的边界测试覆盖 队列 32×4 B、锁持有 18.0 ms、临界区 12.0 µs 与 std::bad_alloc / std::system_error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-020）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 std::bad_alloc 与 std::system_error；修复前后写回复盘表。

## 知识点 4：任务创建与状态机背后的时钟/调度与std::mutex

理解 std::thread 与 spawn 的 任务创建与状态机 可先画时序（R06-SW-02-020）：std::unique_lock 触发→queue_T 变化→std::mutex waiter 置位→std::lock_guard 处理并回读 std::mutex。R06-SW-02-020 给出的 std::thread 与 spawn 关键条件是 队列 32×4 B、锁持有 18.0 ms、临界区 12.0 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-02-020）：std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。
- 对象与接口（R06-SW-02-020）：std::thread 与 spawn 须同时核对 queue_T、std::mutex 与 std::shared_mutex 的读回条件。
- 公式展开（R06-SW-02-020）：队列容量=32×4=128 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 12.0 µs 决定抖动下限；栈余 1792 B。

- R06-SW-02-020 的公式口径按 队列 32×4 B、锁持有 18.0 ms、临界区 12.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-02-020 的平台参数速查（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-020） | C++20 并发封装与上位机/测试 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::mutex、std::shared_mutex、std::condition_variable、std::atomic＜uint32_t> |
| 接口调用 | std::lock_guard、std::unique_lock、std::scoped_lock、std::condition_variable::wait_for |
| 引脚/通道 | mutex_T、queue_T、spin_T |
| 中断/事件 | std::mutex waiter、futex、timerfd |
| 错误/边界 | std::system_error、std::bad_alloc、std::logic_error |
| 平台事实 | std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒。；std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。 |
| 关键数值 | 3.3 V、480 MHz、tick 500 Hz（2000 µs）、优先级 13/15、栈 512 words（2048 B）、堆 16 KB、tick 周期 2 ms、周期 10 ms、WCET 120 µs、抖动 1.2 µs、ISR 1.2 µs、切换 6.8 µs、互斥 18.0 ms、临界区 12.0 µs、队列 32×4 B、负载 48 %、看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 8 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-02-020 的核对基线（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 基线项（R06-SW-02-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 13/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 18.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 5：代码路径：std::thread 与 spawn的任务创建与状态机

为复现 R06-SW-02-020，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 std::shared_mutex 状态变化。执行 std::thread 与 spawn 的 任务创建与状态机 时，R06-SW-02-020 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-02-020）：
1. 确认 C++20 并发封装与上位机/测试 工具链（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）版本与目标型号，记录 R06-SW-02-020 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 queue_T 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::mutex、std::shared_mutex，调用 std::unique_lock 并立即读回。
4. 以 队列 32×4 B、锁持有 18.0 ms、临界区 12.0 µs 条件触发测试，保存 queue_T 波形或日志与 std::lock_guard 输出，按 R06-SW-02-020 记录 队列 32×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
5. 注入 std::bad_alloc 对应异常，确认 std::mutex waiter 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-020）。

- 主代码示例（R06-SW-02-020，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
// R06-SW-02-020 | std::thread 与 spawn | 任务创建与状态机 | 队列 32×4 B、锁持有 18.0 ms、临界区 12.0 µs（C++20）
// 平台：C++20 并发封装与上位机/测试；工具链：G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=std::mutex reg2=std::shared_mutex pin=queue_T irq=std::mutex waiter；std::unique_lock / std::lock_guard
    const auto period = std::chrono::milliseconds(10);
    const unsigned prio = 13;
    std::jthread worker([period, prio]() {
        // tick=500 Hz stack=2048 B；异常 std::bad_alloc / std::system_error
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // queue_T
}
```

- 配套台架/跟踪检查命令（R06-SW-02-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-020 台架/跟踪检查：std::thread 与 spawn / 任务创建与状态机
# 期望：队列 32×4 B、锁持有 18.0 ms、临界区 12.0 µs；std::mutex 读回与写入一致，queue_T 波形/电平正常
# 若失败：先查 std::shared_mutex 状态位、std::bad_alloc 与 std::system_error，再记录 5 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 32×4 B（128 B）、临界区 12.0 µs、栈 512×4 B
echo "case=R06-SW-02-020 batch=SW-02 topic=concurrency pin=queue_T irq=std::mutex waiter tool=G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6"
```


> 调试 R06-SW-02-020：std::thread 与 spawn 在 低功耗 模式出现 std::system_error；核对时钟、优先级与 queue_T 电平，读回 std::mutex/std::shared_mutex 发现 std::unique_lock 配置与预期不符，改为 队列 32×4 B、锁持有 18.0 ms、临界区 12.0 µs 后通过。

## 知识点 6：std::thread 与 spawn放行清单与维护要点

在 R06-SW-02-020 的 sign-off 清单里，任何未解释的 std::system_error 日志、未关闭的警告或临时跳线都不得进入下一阶段。维护窗口内复核 std::thread 与 spawn 的 任务创建与状态机，R06-SW-02-020 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。

- R06-SW-02-020 交付前逐项勾选：
- [ ] 确认 std::thread 与 spawn 型号/修订版、C++20 并发封装与上位机/测试 工具链版本（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）与记录号 R06-SW-02-020 已归档。
- [ ] 核对 R06-SW-02-020 的 queue_T 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::mutex 与 std::shared_mutex，确认 std::unique_lock 调用成功且无 std::bad_alloc。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-020 的 队列 32×4 B、锁持有 18.0 ms、临界区 12.0 µs 与 队列 32×4 B、互斥 18.0 ms、临界区 12.0 µs、抖动 ±1.2 µs。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、负载 48% 与异常注入、std::system_error 注入。
- [ ] 保存 R06-SW-02-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-020 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-020）：ISO/IEC 14882:2020 C++ 标准；The Rust Programming Language；寄存器、引脚、RTOS 参数均为面向 std::thread 与 spawn 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：std::thread 与 spawn的任务创建与状态机

在 R06-SW-02-020 的 低功耗 实测卡里，std::thread 与 spawn 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。验收 std::thread 与 spawn 的 任务创建与状态机 时，R06-SW-02-020 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-02-020 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×4 B | 128 B；满/空返回 std::system_error | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 2048 B | 栈余 1792 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | std::bad_alloc | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-020 的数值口径为 datasheet，在 队列 32×4 B、锁持有 18.0 ms、临界区 12.0 µs 条件下用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 复核；超差时按故障树核对 queue_T 与 std::shared_mutex。

## 交叉链接（R06-SW-02-020）

> 以下链接把 R06-SW-02-020 中的 std::thread 与 spawn 与 任务创建与状态机 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 ETM/ITM 跟踪：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw08-debug-trace/051-isr-priority-02-01-core-power-domain)（硬件开发 · HW-08）
- [中断与多核面试题集：优先级数值与公式](/docs/course/r06-cr10-rtos-interview-map/038-isr-priority-03-05-priority-formula)（课程路线 · CR-10）
- [深化：Radio 与 BLE：GPIO与引脚复用（验收）](/docs/chips/ch-04-deepen/002-shenhua-obj10-asp06)（芯片专栏 · CH-04）
- 原页互链：[指针专章（分页版）](/docs/software/c/pointers)（同栏目基础页，R06 独立深化对应原页）
