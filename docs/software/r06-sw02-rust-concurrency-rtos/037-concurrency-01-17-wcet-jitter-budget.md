---
category: software
description: std::thread 与 spawn的WCET 与抖动预算：面向 SW-02 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-02-083）。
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
- topic/scheduler
- scheduler
- platform/cpp
- new
title: std::thread 与 spawn：WCET 与抖动预算（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# std::thread 与 spawn：WCET 与抖动预算（负载）

> 工程提醒：R06-SW-02-083 要求同时留存固件/SDK 版本、队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 设置与 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 的测量证据。

## 知识点 1：std::thread 与 spawn · WCET 与抖动预算：负载结论与边界（R06-SW-02-083）

面向 std::thread 与 spawn 的 WCET 与抖动预算，R06-SW-02-083 不用“应该能跑”判断，而要求 queue_T 波形、std::shared_mutex 读回与日志三类证据。std::thread 与 spawn 在 R06-SW-02-083 里的关键约束是 std::thread::spawn move 闭包，JoinHandle::join 返回 Result，默认线程栈 2 MiB；该约束决定了 WCET 与抖动预算 的可行边界与测量方法。

- 记录号：R06-SW-02-083；对象：std::thread 与 spawn（SW-02 / 并发同步与通信）。
- 关键约束：std::thread::spawn move 闭包，JoinHandle::join 返回 Result，默认线程栈 2 MiB。
- 目标模式：负载；主参考：C++20 并发封装与上位机/测试。
- 核心判据：queue_T 波形、std::shared_mutex 读回与 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-02-083）。

- R06-SW-02-083 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | std::thread 与 spawn（SW-02）：std::thread::spawn move 闭包，JoinHandle::join 返回 Result，默认线程栈 2 MiB |
| F2 关键条件 | 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×32 B（256 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | std::shared_mutex 与 std::atomic＜uint32_t>；接口调用 std::unique_lock / std::scoped_lock |
| F4 引脚/通道 | queue_T；中断/事件 std::mutex waiter |
| F5 异常与边界 | std::system_error；std::logic_error |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | C++20 并发封装与上位机/测试；G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6；记录号 R06-SW-02-083 |
| F8 资料与版本 | ISO/IEC 14882:2020 C++ 标准；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从std::shared_mutex看std::thread 与 spawn的WCET 与抖动预算

在 负载 场景，R06-SW-02-083 把 std::thread 与 spawn 的 WCET 与抖动预算 与温度、供电波动联系起来，预留 20% 以上时序余量。从误差预算看，R06-SW-02-083 将 std::thread 与 spawn 的 WCET 与抖动预算 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。

- 平台事实（R06-SW-02-083）：std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。
- 对象与接口（R06-SW-02-083）：std::thread 与 spawn 须同时核对 queue_T、std::shared_mutex 与 std::atomic＜uint32_t> 的读回条件。
- 公式展开（R06-SW-02-083）：队列容量=8×32=256 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 640 B。

- R06-SW-02-083 的公式口径按 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-02-083 的平台参数速查（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-02-083） | C++20 并发封装与上位机/测试 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | std::mutex、std::shared_mutex、std::condition_variable、std::atomic＜uint32_t> |
| 接口调用 | std::lock_guard、std::unique_lock、std::scoped_lock、std::condition_variable::wait_for |
| 引脚/通道 | mutex_T、queue_T、spin_T |
| 中断/事件 | std::mutex waiter、futex、timerfd |
| 错误/边界 | std::system_error、std::bad_alloc、std::logic_error |
| 平台事实 | std::scoped_lock 多锁 C++17 死锁避免算法，std::condition_variable 需配合 while 谓词防虚假唤醒。；std::atomic＜uint32_t> 默认 seq_cst；无锁队列用 acquire/release，std::memory_order_relaxed 仅用于统计计数。 |
| 关键数值 | 3.3 V、150 MHz、tick 250 Hz（4000 µs）、优先级 4/5、栈 192 words（768 B）、堆 12 KB、tick 周期 4 ms、周期 2 ms、WCET 120 µs、抖动 2.0 µs、ISR 4.6 µs、切换 4.2 µs、互斥 10.0 ms、临界区 12.0 µs、队列 8×32 B、负载 71 %、看门狗 200 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 16 KB、主频 150 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-02-083 的核对基线（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 基线项（R06-SW-02-083） | 规格/条件 |
| --- | --- |
| 时钟/tick | 150 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 4/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 4.2 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 168 h |

## 知识点 3：WCET 与抖动预算最终检查：std::thread 与 spawn

放行前（R06-SW-02-083）确认 std::thread 与 spawn 的 WCET 与抖动预算 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。把 std::thread 与 spawn 交接给团队时，R06-SW-02-083 附上接线图、物料清单、固件版本、G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 版本与 2026-12-17 核验日期。

- R06-SW-02-083 交付前逐项勾选：
- [ ] 确认 std::thread 与 spawn 型号/修订版、C++20 并发封装与上位机/测试 工具链版本（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）与记录号 R06-SW-02-083 已归档。
- [ ] 核对 R06-SW-02-083 的 queue_T 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::shared_mutex 与 std::atomic＜uint32_t>，确认 std::unique_lock 调用成功且无 std::system_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-02-083 的 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 与 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 71% 与异常注入、std::logic_error 注入。
- [ ] 保存 R06-SW-02-083 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-02-083 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-02-083）：ISO/IEC 14882:2020 C++ 标准；The Rust Programming Language；寄存器、引脚、RTOS 参数均为面向 std::thread 与 spawn 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：std::thread 与 spawn常见失败模式与std::logic_error

在 R06-SW-02-083 中，std::thread 与 spawn 的 std::system_error 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 std::thread 与 spawn 的 WCET 与抖动预算 触发 HardFault，R06-SW-02-083 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-02-083 的故障与错误索引：

| 症状/错误线索（R06-SW-02-083） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | queue_T 复用、时钟未起、std::shared_mutex 未使能 | 读回 std::shared_mutex 与 std::atomic＜uint32_t>，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::system_error | 优先级/栈/超时配置或远端错误 | 查 std::mutex waiter 计数、queue_T 波形与 std::unique_lock 返回值 | 修正配置、栈大小或超时 |
| std::logic_error | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-02-083 的边界测试覆盖 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 与 std::system_error / std::logic_error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-02-083）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 std::system_error 与 std::logic_error；修复前后写回复盘表。

## 知识点 5：std::thread 与 spawn的WCET 与抖动预算数据表与误差

测量 std::thread 与 spawn 的 WCET 与抖动预算 前，R06-SW-02-083 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 std::thread 与 spawn 的 WCET 与抖动预算 做 A/B 对照，R06-SW-02-083 保持 queue_T 与负载不变，只切换 std::shared_mutex 配置并比较 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs。

- R06-SW-02-083 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-02-083） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 std::logic_error | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | std::system_error | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-02-083 的数值口径为 calculated，在 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 条件下用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 复核；超差时按故障树核对 queue_T 与 std::atomic＜uint32_t>。

## 知识点 6：从std::shared_mutex到std::unique_lock：std::thread 与 spawn配置

复现 std::thread 与 spawn 的 WCET 与抖动预算 时，R06-SW-02-083 先在本机或最小板验证状态机，再切换外部负载与真实周期。在 R06-SW-02-083 的 负载 版本里，参数按 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤（R06-SW-02-083）：
1. 确认 C++20 并发封装与上位机/测试 工具链（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）版本与目标型号，记录 R06-SW-02-083 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 queue_T 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::shared_mutex、std::atomic＜uint32_t>，调用 std::unique_lock 并立即读回。
4. 以 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 条件触发测试，保存 queue_T 波形或日志与 std::scoped_lock 输出，按 R06-SW-02-083 记录 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs。
5. 注入 std::system_error 对应异常，确认 std::mutex waiter 计数、恢复动作与恢复时间符合本页故障树（R06-SW-02-083）。

- 主代码示例（R06-SW-02-083，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R06-SW-02-083 | std::thread 与 spawn | WCET 与抖动预算 | 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs（C++20）
// 平台：C++20 并发封装与上位机/测试；工具链：G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=std::shared_mutex reg2=std::atomic<uint32_t> pin=queue_T irq=std::mutex waiter；std::unique_lock / std::scoped_lock
    const auto period = std::chrono::milliseconds(2);
    const unsigned prio = 4;
    std::jthread worker([period, prio]() {
        // tick=250 Hz stack=768 B；异常 std::system_error / std::logic_error
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // queue_T
}
```

- 配套台架/跟踪检查命令（R06-SW-02-083，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-02-083 台架/跟踪检查：std::thread 与 spawn / WCET 与抖动预算
# 期望：队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs；std::shared_mutex 读回与写入一致，queue_T 波形/电平正常
# 若失败：先查 std::atomic<uint32_t> 状态位、std::system_error 与 std::logic_error，再记录 4 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 8×32 B（256 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-SW-02-083 batch=SW-02 topic=concurrency pin=queue_T irq=std::mutex waiter tool=G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6"
```


> 案例 R06-SW-02-083：负载 验证中 std::thread 与 spawn 触发“std::system_error”；现场先量 3.3 V 与 queue_T，再用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 观察 std::mutex waiter 与日志，读回 std::shared_mutex 发现配置位未生效，修正后恢复 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs。

## 知识点 7：WCET 与抖动预算选型：std::thread 与 spawn的替代与边界

在 R06-SW-02-083 的对照表中，std::thread 与 spawn 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。在 R06-SW-02-083 的资源预算中，std::thread 与 spawn 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-02-083 的跨平台与替代方案对照：

| 对照维度（R06-SW-02-083） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 并发封装与上位机/测试 + std::unique_lock + queue_T | G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 验证 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::shared_mutex、std::mutex waiter 与 std::scoped_lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-02-083 所引 ISO/IEC 14882:2020 C++ 标准；The Rust Programming Language 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 10.0 ms、临界区 12.0 µs 回归 std::unique_lock 与 std::system_error。

- 兼容提醒（R06-SW-02-083）：核对 queue_T 复用、std::shared_mutex/std::atomic＜uint32_t> 位域与 std::mutex waiter 语义，升级后按同一组用例重跑。

- 复核补充 1（R06-SW-02-083）：用第二台仪表或跟踪工具复测 std::thread 与 spawn 的 队列 8×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±2.0 µs，与主台架读数比对并记录偏差。

## 交叉链接（R06-SW-02-083）

> 以下链接把 R06-SW-02-083 中的 std::thread 与 spawn 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32L432KC LPTIM 与 Tickless：系统节拍定时器与时钟源（跟踪）](/docs/hardware/r06-hw02-timer-clock-watchdog/172-rtos-01-03-systick-clock-source)（硬件开发 · HW-02）
- [并发同步面试题集：测量仪器与判据（缓存）](/docs/course/r06-cr10-rtos-interview-map/031-concurrency-02-15-rt-measure-criteria)（课程路线 · CR-10）
- [深化：STM32H7 系列：存储映射与Flash组织（对照）](/docs/chips/ch-01-deepen/007-shenhua-obj10-asp03)（芯片专栏 · CH-01）
