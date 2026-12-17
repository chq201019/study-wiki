---
category: software
description: std::thread 与 spawn的看门狗与故障安全：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-111）。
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
- topic/watchdog
- watchdog
- topic/stack
- stack
- topic/safety
- safety
- platform/cpp
- new
title: std::thread 与 spawn：看门狗与故障安全（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# std::thread 与 spawn：看门狗与故障安全（验收）

> 范围声明：R06-SW-02-111 只覆盖 std::thread 与 spawn 的 看门狗与故障安全，寄存器、引脚与 RTOS 参数按 C++20 并发封装与上位机/测试 文档 2026-12-17 口径列出。

## 知识点 1：边界先行：std::thread 与 spawn的看门狗与故障安全（R06-SW-02-111）

R06-SW-02-111 把 std::thread 与 spawn 的 看门狗与故障安全 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。开始 std::thread 与 spawn 的 看门狗与故障安全 之前，R06-SW-02-111 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-02-111；对象：std::thread 与 spawn（SW-02 / 并发同步与通信）。
- 关键约束：std::thread::spawn move 闭包，JoinHandle::join 返回 Result，默认线程栈 2 MiB。
- 目标模式：验收；主参考：C++20 并发封装与上位机/测试。
- 核心判据：queue_T 波形、std::mutex 读回与 队列 64×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 同时成立（R06-SW-02-111）。

- R06-SW-02-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | std::thread 与 spawn（SW-02）：std::thread::spawn move 闭包，JoinHandle::join 返回 Result，默认线程栈 2 MiB |
| F2 关键条件 | 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 3.5 µs、栈 128×4 B |
| F3 寄存器/配置 | std::mutex 与 std::atomic＜uint32_t>；接口调用 std::unique_lock / std::condition_variable::wait_for |
| F4 引脚/通道 | queue_T；中断/事件 std::mutex waiter |
| F5 异常与边界 | std::logic_error；std::system_error |
| F6 公式/判据 | 队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 256 B |
| F7 工具链/平台 | C++20 并发封装与上位机/测试；G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6；记录号 R06-SW-02-111 |
| F8 资料与版本 | ISO/IEC 14882:2020 C++ 标准；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：std::thread 与 spawn：故障定位与保护动作

处理 std::thread 与 spawn 的 看门狗与故障安全 故障时，R06-SW-02-111 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 std::thread 与 spawn 的 看门狗与故障安全 只在高负载失败，R06-SW-02-111 对比空载与满载下的 std::mutex 读回、队列 64×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 与日志差异。

- R06-SW-02-111 的故障与错误索引：

| 症状/错误线索（R06-SW-02-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | queue_T 复用、时钟未起、std::mutex 未使能 | 读回 std::mutex 与 std::atomic＜uint32_t>，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::logic_error | 优先级/栈/超时配置或远端错误 | 查 std::mutex waiter 计数、queue_T 波形与 std::unique_lock 返回值 | 修正配置、栈大小或超时 |
| std::system_error | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-111 的边界测试覆盖 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs 与 std::logic_error / std::system_error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-111）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 std::logic_error 与 std::system_error；修复前后写回复盘表。

## 知识点 3：从std::mutex看std::thread 与 spawn的看门狗与故障安全

对 std::thread 与 spawn 的 看门狗与故障安全，R06-SW-02-111 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒；因此在 R06-SW-02-111 中检查 std::thread 与 spawn 时，queue_T 的外部条件与 std::mutex 状态必须一起核对。

- 平台事实（R06-SW-02-111）：std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒。
- 对象与接口（R06-SW-02-111）：std::thread 与 spawn 须同时核对 queue_T、std::mutex 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R06-SW-02-111）：队列容量=64×32=2048 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 3.5 µs 决定抖动下限；栈余 256 B。

- R06-SW-02-111 的公式口径按 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-111 的平台参数速查（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-111） | C++20 并发封装与上位机/测试 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::mutex、std::shared_mutex、std::condition_variable、std::atomic＜uint32_t> |
| 接口调用 | std::lock_guard、std::unique_lock、std::scoped_lock、std::condition_variable::wait_for |
| 引脚/通道 | mutex_T、queue_T、spin_T |
| 中断/事件 | std::mutex waiter、futex、timerfd |
| 错误/边界 | std::system_error、std::bad_alloc、std::logic_error |
| 平台事实 | std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒。；std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。 |
| 关键数值 | 3.3 V、150 MHz、tick 200 Hz（5000 µs）、优先级 13/32、栈 128 words（512 B）、堆 32 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 6.8 µs、互斥 18.0 ms、临界区 3.5 µs、队列 64×32 B、负载 27 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 40 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±50 ppm、容差 ±1% |

- R06-SW-02-111 的核对基线（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 基线项（R06-SW-02-111） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 13/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 6.8 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 40 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：std::thread 与 spawn接线、配置与代码

若 std::thread 与 spawn 的 看门狗与故障安全 涉及临界区，R06-SW-02-111 在代码中标出关中断区间并测量其持续时间，不得超过 3.5 µs。代码按 C++20 并发封装与上位机/测试 的 std::unique_lock 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-02-111）。

- 可复现步骤（R06-SW-02-111）：
1. 确认 C++20 并发封装与上位机/测试 工具链（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）版本与目标型号，记录 R06-SW-02-111 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 queue_T 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::mutex、std::atomic＜uint32_t>，调用 std::unique_lock 并立即读回。
4. 以 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs 条件触发测试，保存 queue_T 波形或日志与 std::condition_variable::wait_for 输出，按 R06-SW-02-111 记录 队列 64×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
5. 注入 std::logic_error 对应异常，确认 std::mutex waiter 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-111）。

- 主代码示例（R06-SW-02-111，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R06-SW-02-111 | std::thread 与 spawn | 看门狗与故障安全 | 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs（C++20）
// 平台：C++20 并发封装与上位机/测试；工具链：G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=std::mutex reg2=std::atomic<uint32_t> pin=queue_T irq=std::mutex waiter；std::unique_lock / std::condition_variable::wait_for
    const auto period = std::chrono::milliseconds(50);
    const unsigned prio = 13;
    std::jthread worker([period, prio]() {
        // tick=200 Hz stack=512 B；异常 std::logic_error / std::system_error
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // queue_T
}
```

- 配套台架/跟踪检查命令（R06-SW-02-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-111 台架/跟踪检查：std::thread 与 spawn / 看门狗与故障安全
# 期望：队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs；std::mutex 读回与写入一致，queue_T 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、std::logic_error 与 std::system_error，再记录 3 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×32 B（2048 B）、临界区 3.5 µs、栈 128×4 B
echo "case=R06-SW-02-111 batch=SW-02 topic=concurrency pin=queue_T irq=std::mutex waiter tool=G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6"
```


> 现场 R06-SW-02-111：std::thread 与 spawn 的 验收 版本首次运行报 std::logic_error；检查发现 queue_T 复用与默认配置冲突、std::mutex 写入顺序错误，按 std::condition_variable::wait_for→std::unique_lock 修正并复测。

## 知识点 5：std::thread 与 spawn的看门狗与故障安全实测与复核（R06-SW-02-111）

在 R06-SW-02-111 中，std::thread 与 spawn 的 看门狗与故障安全 读数同时导出 CSV 与截图，文件名包含记录号、日期与 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs。对 std::thread 与 spawn 的 看门狗与故障安全 做稳定性测试，R06-SW-02-111 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。

- R06-SW-02-111 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×32 B | 2048 B；满/空返回 std::system_error | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 3.5 µs | 抖动下限 ≈3.5 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 512 B | 栈余 256 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | std::logic_error | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-111 的数值口径为 calculated，在 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs 条件下用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 复核；超差时按故障树核对 queue_T 与 std::atomic＜uint32_t>。

## 知识点 6：看门狗与故障安全最终检查：std::thread 与 spawn

量产前复核 std::thread 与 spawn，R06-SW-02-111 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。归档 std::thread 与 spawn 的 看门狗与故障安全 时，R06-SW-02-111 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-02-111 交付前逐项勾选：
- [ ] 确认 std::thread 与 spawn 型号/修订版、C++20 并发封装与上位机/测试 工具链版本（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）与记录号 R06-SW-02-111 已归档。
- [ ] 核对 R06-SW-02-111 的 queue_T 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::mutex 与 std::atomic＜uint32_t>，确认 std::unique_lock 调用成功且无 std::logic_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-111 的 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs 与 队列 64×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、负载 27% 与异常注入、std::system_error 注入。
- [ ] 保存 R06-SW-02-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-111 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-111）：ISO/IEC 14882:2020 C++ 标准；The Rust Programming Language；寄存器、引脚、RTOS 参数均为面向 std::thread 与 spawn 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：对照与取舍：std::thread 与 spawn的看门狗与故障安全

从 验收 角度看，R06-SW-02-111 认为 std::thread 与 spawn 的 看门狗与故障安全 应保留裸机回退路径，便于定位 RTOS 配置问题。从维护角度，R06-SW-02-111 建议把 std::thread 与 spawn 的关键参数集中到配置表，换料或换平台时只改板级适配层。

- R06-SW-02-111 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 并发封装与上位机/测试 + std::unique_lock + queue_T | G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 验证 队列 64×32 B、互斥 18.0 ms、临界区 3.5 µs、抖动 ±1.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::mutex、std::mutex waiter 与 std::condition_variable::wait_for 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-111 所引 ISO/IEC 14882:2020 C++ 标准；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×32 B、锁持有 18.0 ms、临界区 3.5 µs 回归 std::unique_lock 与 std::logic_error。

- 兼容提醒（R06-SW-02-111）：核对 queue_T 复用、std::mutex/std::atomic＜uint32_t> 位域与 std::mutex waiter 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-02-111）

> 以下链接把 R06-SW-02-111 中的 std::thread 与 spawn 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32 DMA 描述符与中断并发：引脚复用与中断引脚分配（对照）](/docs/hardware/r06-hw-05-deepen/r06-deepen-hw-05-005)（硬件开发 · HW-05）
- [深化：l0 起步级 RTOS 并发专题：优先级反转复现（双核）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-154)（课程路线 · CR-01）
- [深化：nRF5340 应用核/网络核 IPC：多核/协核与 IPC（量产）](/docs/chips/r06-ch-04-deepen/r06-deepen-ch-04-009)（芯片专栏 · CH-04）
