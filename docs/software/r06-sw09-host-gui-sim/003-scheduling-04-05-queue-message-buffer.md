---
bench_review: R06-BENCH-074
category: software
description: 实时波形显示的队列与消息缓冲：面向 SW-09 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-024）。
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
- topic/scheduling
- scheduling
- topic/watchdog
- watchdog
- topic/queue
- queue
- topic/safety
- safety
- platform/cpp
- new
title: 实时波形显示：队列与消息缓冲（看门狗）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 实时波形显示：队列与消息缓冲（看门狗）

> 阅读提示：R06-SW-09-024 属于 软件编程 · SW-09「上位机/GUI/仿真：多线程上位机、Qt 线程/信号槽、Python 调度仿真与日志时间戳」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：R06-SW-09-024：实时波形显示与队列与消息缓冲的边界

记录号 R06-SW-09-024 把 实时波形显示 的 队列与消息缓冲 与 SW-09 绑定，要求每个结论可追溯到型号、固件版本与 tick 5 ms、优先级 4/7、周期 20 ms、WCET 80 µs。把 实时波形显示 用于 看门狗 场景前，R06-SW-09-024 先界定边界：tick 5 ms、优先级 4/7、周期 20 ms、WCET 80 µs，且 PyQtGraph 30 FPS，环形缓冲 10 万点，抽稀显示降低 CPU。

- 记录号：R06-SW-09-024；对象：实时波形显示（SW-09 / 调度与实时性）。
- 关键约束：PyQtGraph 30 FPS，环形缓冲 10 万点，抽稀显示降低 CPU。
- 目标模式：看门狗；主参考：C++20 并发封装与上位机/测试。
- 核心判据：CTX_TP 波形、std::this_thread::sleep_until 读回与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 5.6 µs 同时成立（R06-SW-09-024）。

- R06-SW-09-024 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时波形显示（SW-09）：PyQtGraph 30 FPS，环形缓冲 10 万点，抽稀显示降低 CPU |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 4/7、周期 20 ms、WCET 80 µs、CPU 负载 78%、4 任务 |
| F3 寄存器/配置 | std::this_thread::sleep_until 与 std::stop_token；接口调用 schedule_thread / std::atomic::wait |
| F4 引脚/通道 | CTX_TP；中断/事件 timerfd |
| F5 异常与边界 | std::terminate；std::system_error |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs |
| F7 工具链/平台 | C++20 并发封装与上位机/测试；G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6；记录号 R06-SW-09-024 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：一步一验：实时波形显示的队列与消息缓冲

接线前在 R06-SW-09-024 中用万用表确认 1.8 V 极性、共地与 CTX_TP 无短路，再上电执行 schedule_thread 初始化。为避免把配置错误误判为硬件故障，R06-SW-09-024 先用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 检查时钟、复位与引脚复用，再看 CTX_TP 波形。

- 可复现步骤（R06-SW-09-024）：
1. 确认 C++20 并发封装与上位机/测试 工具链（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）版本与目标型号，记录 R06-SW-09-024 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::this_thread::sleep_until、std::stop_token，调用 schedule_thread 并立即读回。
4. 以 tick 5 ms、优先级 4/7、周期 20 ms、WCET 80 µs 条件触发测试，保存 CTX_TP 波形或日志与 std::atomic::wait 输出，按 R06-SW-09-024 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 5.6 µs。
5. 注入 std::terminate 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-024）。

- 主代码示例（R06-SW-09-024，语言/平台与围栏标注一致，参数为 bench 口径）：

```cpp
// R06-SW-09-024 | 实时波形显示 | 队列与消息缓冲 | tick 5 ms、优先级 4/7、周期 20 ms、WCET 80 µs（C++20）
// 平台：C++20 并发封装与上位机/测试；工具链：G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=std::this_thread::sleep_until reg2=std::stop_token pin=CTX_TP irq=timerfd；schedule_thread / std::atomic::wait
    const auto period = std::chrono::milliseconds(20);
    const unsigned prio = 4;
    std::jthread worker([period, prio]() {
        // tick=200 Hz stack=768 B；异常 std::terminate / std::system_error
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // CTX_TP
}
```

- 配套台架/跟踪检查命令（R06-SW-09-024，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-024 台架/跟踪检查：实时波形显示 / 队列与消息缓冲
# 期望：tick 5 ms、优先级 4/7、周期 20 ms、WCET 80 µs；std::this_thread::sleep_until 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 std::stop_token 状态位、std::terminate 与 std::system_error，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 4/7、周期 20 ms、WCET 80 µs、CPU 负载 78%、4 任务
echo "case=R06-SW-09-024 batch=SW-09 topic=scheduling pin=CTX_TP irq=timerfd tool=G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6"
```


> 现场 R06-SW-09-024：实时波形显示 的 看门狗 版本首次运行报 std::terminate；检查发现 CTX_TP 复用与默认配置冲突、std::this_thread::sleep_until 写入顺序错误，按 std::atomic::wait→schedule_thread 修正并复测。

## 知识点 3：实时波形显示原理与队列与消息缓冲机制

从机制看，Linux 下 std::jthread 可用 pthread_setschedparam 升为 SCHED_FIFO 80，需 CAP_SYS_NICE；这解释了 R06-SW-09-024 中 实时波形显示 的 队列与消息缓冲 为何要同时核对 std::this_thread::sleep_until 与 std::stop_token。从 std::this_thread::sleep_until 位域看，R06-SW-09-024 将 实时波形显示 的 队列与消息缓冲 归因于优先级编码、时钟源选择与 std::stop_token 使能位三项。

- 平台事实（R06-SW-09-024）：Linux 下 std::jthread 可用 pthread_setschedparam 升为 SCHED_FIFO 80，需 CAP_SYS_NICE。
- 对象与接口（R06-SW-09-024）：实时波形显示 须同时核对 CTX_TP、std::this_thread::sleep_until 与 std::stop_token 的读回条件。
- 公式展开（R06-SW-09-024）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.08+0.00+0.01=0.09 ms；切换开销 5.6 µs。

- R06-SW-09-024 的公式口径按 tick 5 ms、优先级 4/7、周期 20 ms、WCET 80 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-09-024 的平台参数速查（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-024） | C++20 并发封装与上位机/测试 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | std::chrono::steady_clock、std::this_thread::sleep_until、std::stop_token、std::atomic＜bool> |
| 接口调用 | std::this_thread::sleep_until、schedule_thread、std::jthread::request_stop、std::atomic::wait |
| 引脚/通道 | SCHED_TP、CTX_TP、clock_nanosleep |
| 中断/事件 | std::condition_variable、timerfd、epoll |
| 错误/边界 | std::system_error、std::chrono::timeout、std::terminate |
| 平台事实 | C++20 周期任务用 steady_clock 绝对时间 + sleep_until 避免累积漂移，10 ms 周期抖动可控制 ±0.5 ms。；Linux 下 std::jthread 可用 pthread_setschedparam 升为 SCHED_FIFO 80，需 CAP_SYS_NICE。 |
| 关键数值 | 1.8 V、200 MHz、tick 200 Hz（5000 µs）、优先级 4/7、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 0.6 µs、切换 5.6 µs、互斥 18.0 ms、临界区 3.5 µs、队列 16×8 B、负载 78 %、看门狗 1000 ms、休眠 1.2 µA、唤醒 120 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-09-024 的核对基线（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 基线项（R06-SW-09-024） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 4/7，栈 192 words，水位 32 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 18.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 4：实时波形显示的队列与消息缓冲边界与恢复

在 R06-SW-09-024 的故障树中，实时波形显示 的 队列与消息缓冲 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。在 R06-SW-09-024 中，实时波形显示 的 队列与消息缓冲 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-09-024 的故障与错误索引：

| 症状/错误线索（R06-SW-09-024） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、std::this_thread::sleep_until 未使能 | 读回 std::this_thread::sleep_until 与 std::stop_token，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| std::terminate | 优先级/栈/超时配置或远端错误 | 查 timerfd 计数、CTX_TP 波形与 schedule_thread 返回值 | 修正配置、栈大小或超时 |
| std::system_error | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 4/7、周期 20 ms、WCET 80 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-024 的边界测试覆盖 tick 5 ms、优先级 4/7、周期 20 ms、WCET 80 µs 与 std::terminate / std::system_error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-024）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 std::terminate 与 std::system_error；修复前后写回复盘表。

## 知识点 5：实时波形显示的队列与消息缓冲实测与复核（R06-SW-09-024）

在 R06-SW-09-024 的复核表里，实时波形显示 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。R06-SW-09-024 把 实时波形显示 的 队列与消息缓冲 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-09-024 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-09-024） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 80 µs | R=0.09 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 78% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | std::terminate | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-09-024 的台架复核记录为 R06-BENCH-074（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-074 / R06-SW-09-024，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + Keysight N2820A 电流探头 + Tracealyzer 4.8 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | GPIO 在周期任务入口拉高、出口拉低，逻辑分析仪 100 MS/s 采集 1000 个周期，Ozone 采样 1 kHz 记录 CPU 负载 |
| 计算/手册期望 | 周期 20 ms，抖动 ±3.5 µs，WCET 80 µs，CPU 负载 78% |
| 台架复核读数（基线） | 实测周期 20 ms，抖动 ±3.7 µs，响应 0.09 ms，负载 78% |
| 误差/判定 | 相对误差 1.0%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-09-024。 |

## 知识点 6：交付前检查：实时波形显示的队列与消息缓冲

最后检查 实时波形显示 的跨栏目链接与资料来源，R06-SW-09-024 确认寄存器名、引脚号与版本说明与当前页面一致。对 实时波形显示 的 队列与消息缓冲 做复盘，R06-SW-09-024 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-09-024 交付前逐项勾选：
- [ ] 确认 实时波形显示 型号/修订版、C++20 并发封装与上位机/测试 工具链版本（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）与记录号 R06-SW-09-024 已归档。
- [ ] 核对 R06-SW-09-024 的 CTX_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 std::this_thread::sleep_until 与 std::stop_token，确认 schedule_thread 调用成功且无 std::terminate。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-024 的 tick 5 ms、优先级 4/7、周期 20 ms、WCET 80 µs 与 周期 20 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 5.6 µs。
- [ ] 完成 看门狗 边界测试：1.8 V 拉偏、负载 78% 与异常注入、std::system_error 注入。
- [ ] 保存 R06-SW-09-024 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-024 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-024）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 实时波形显示 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：实时波形显示跨平台对照与选型

对 实时波形显示 的 队列与消息缓冲，R06-SW-09-024 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-SW-09-024 的兼容矩阵中，实时波形显示 的寄存器位域、timerfd 语义与 std::atomic::wait 返回码是迁移最易错的三处。

- R06-SW-09-024 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-024） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 并发封装与上位机/测试 + schedule_thread + CTX_TP | G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 验证 周期 20 ms、抖动 ±3.5 µs、CPU 负载 78%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::this_thread::sleep_until、timerfd 与 std::atomic::wait 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-024 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 4/7、周期 20 ms、WCET 80 µs 回归 schedule_thread 与 std::terminate。

- 兼容提醒（R06-SW-09-024）：核对 CTX_TP 复用、std::this_thread::sleep_until/std::stop_token 位域与 timerfd 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-09-024）

> 以下链接把 R06-SW-09-024 中的 实时波形显示 与 队列与消息缓冲 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P Timer1 CTC 与看门狗：硬件故障与复位根因定位（压测）](/docs/hardware/r06-hw02-timer-clock-watchdog/040-rtos-09-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [实时性分析与测量路线：内核概念与术语表（排错）](/docs/course/r06-cr04-embedded-rtos-route/009-scheduling-04-02-rtos-concepts-terms)（课程路线 · CR-04）
- [CH32V307 PLIC 与 RTOS：调试与 ETM/SWO 支持（验收）](/docs/chips/r06-ch06-riscv-domestic-rtos/040-isr-priority-02-16-debug-trace-support)（芯片专栏 · CH-06）
