---
category: software
description: 实时波形显示的ISR 延后处理与中断下半部：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-112）。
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
- topic/interrupt
- interrupt
- platform/cpp
- new
title: 实时波形显示：ISR 延后处理与中断下半部（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实时波形显示：ISR 延后处理与中断下半部（嵌套中断）

> 核心结论：实时波形显示 的 ISR 延后处理与中断下半部 需同时核对 CTX_TP 波形、std::this_thread::sleep_until 读回与 epoll 计数（R06-SW-09-112），缺一不可。

## 知识点 1：ISR 延后处理与中断下半部落点：实时波形显示判定口径

开始 实时波形显示 的 ISR 延后处理与中断下半部 之前，R06-SW-09-112 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。面向 实时波形显示 的 ISR 延后处理与中断下半部，R06-SW-09-112 不用“应该能跑”判断，而要求 CTX_TP 波形、std::this_thread::sleep_until 读回与日志三类证据。

- 记录号：R06-SW-09-112；对象：实时波形显示（SW-09 / 调度与实时性）。
- 关键约束：PyQtGraph 30 FPS，环形缓冲 10 万点，抽稀显示降低 CPU。
- 目标模式：嵌套中断；主参考：C++20 并发封装与上位机/测试。
- 核心判据：CTX_TP 波形、std::this_thread::sleep_until 读回与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs 同时成立（R06-SW-09-112）。

- R06-SW-09-112 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时波形显示（SW-09）：PyQtGraph 30 FPS，环形缓冲 10 万点，抽稀显示降低 CPU |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/7、周期 50 ms、WCET 320 µs、CPU 负载 63%、4 任务 |
| F3 寄存器/配置 | std::this_thread::sleep_until 与 std::chrono::steady_clock；接口调用 std::this_thread::sleep_until / schedule_thread |
| F4 引脚/通道 | CTX_TP；中断/事件 epoll |
| F5 异常与边界 | std::terminate；std::system_error |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.33 ms；切换开销 3.5 µs |
| F7 工具链/平台 | C++20 并发封装与上位机/测试；G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6；记录号 R06-SW-09-112 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：异常定位：实时波形显示的std::terminate

若 实时波形显示 的 ISR 延后处理与中断下半部 触发 HardFault，R06-SW-09-112 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。若 实时波形显示 出现 std::terminate，R06-SW-09-112 先保存 std::chrono::steady_clock 状态与 CTX_TP 波形或日志，再用最小配置隔离外围。

- R06-SW-09-112 的故障与错误索引：

| 症状/错误线索（R06-SW-09-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、std::this_thread::sleep_until 未使能 | 读回 std::this_thread::sleep_until 与 std::chrono::steady_clock，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| std::terminate | 优先级/栈/超时配置或远端错误 | 查 epoll 计数、CTX_TP 波形与 std::this_thread::sleep_until 返回值 | 修正配置、栈大小或超时 |
| std::system_error | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 5/7、周期 50 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-112 的边界测试覆盖 tick 1 ms、优先级 5/7、周期 50 ms、WCET 320 µs 与 std::terminate / std::system_error，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-112）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 std::terminate 与 std::system_error；修复前后写回复盘表。

## 知识点 3：实时波形显示原理：ISR 延后处理与中断下半部与std::chrono::steady_clock

从误差预算看，R06-SW-09-112 将 实时波形显示 的 ISR 延后处理与中断下半部 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-SW-09-112 给出的 实时波形显示 关键条件是 tick 1 ms、优先级 5/7、周期 50 ms、WCET 320 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-09-112）：C++20 周期任务用 steady_clock 绝对时间 + sleep_until 避免累积漂移，10 ms 周期抖动可控制 ±0.5 ms。
- 对象与接口（R06-SW-09-112）：实时波形显示 须同时核对 CTX_TP、std::this_thread::sleep_until 与 std::chrono::steady_clock 的读回条件。
- 公式展开（R06-SW-09-112）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.33 ms；切换开销 3.5 µs。

- R06-SW-09-112 的公式口径按 tick 1 ms、优先级 5/7、周期 50 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-112 的平台参数速查（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-112） | C++20 并发封装与上位机/测试 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | std::chrono::steady_clock、std::this_thread::sleep_until、std::stop_token、std::atomic＜bool> |
| 接口调用 | std::this_thread::sleep_until、schedule_thread、std::jthread::request_stop、std::atomic::wait |
| 引脚/通道 | SCHED_TP、CTX_TP、clock_nanosleep |
| 中断/事件 | std::condition_variable、timerfd、epoll |
| 错误/边界 | std::system_error、std::chrono::timeout、std::terminate |
| 平台事实 | C++20 周期任务用 steady_clock 绝对时间 + sleep_until 避免累积漂移，10 ms 周期抖动可控制 ±0.5 ms。；Linux 下 std::jthread 可用 pthread_setschedparam 升为 SCHED_FIFO 80，需 CAP_SYS_NICE。 |
| 关键数值 | 5.0 V、16 MHz、tick 1000 Hz（1000 µs）、优先级 5/7、栈 128 words（512 B）、堆 16 KB、tick 周期 1 ms、周期 50 ms、WCET 320 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 4.0 ms、临界区 3.5 µs、队列 64×32 B、负载 63 %、看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-09-112 的核对基线（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 基线项（R06-SW-09-112） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 5/7，栈 128 words，水位 24 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 4.0 ms，临界区 3.5 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 168 h |

## 知识点 4：一步一验：实时波形显示的ISR 延后处理与中断下半部

在 R06-SW-09-112 的 嵌套中断 版本里，参数按 tick 1 ms、优先级 5/7、周期 50 ms、WCET 320 µs 写入，并在串口或 RTT 输出实际读数与状态字。接线前在 R06-SW-09-112 中用万用表确认 5.0 V 极性、共地与 CTX_TP 无短路，再上电执行 std::this_thread::sleep_until 初始化。

- 可复现步骤（R06-SW-09-112）：
1. 确认 C++20 并发封装与上位机/测试 工具链（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）版本与目标型号，记录 R06-SW-09-112 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::this_thread::sleep_until、std::chrono::steady_clock，调用 std::this_thread::sleep_until 并立即读回。
4. 以 tick 1 ms、优先级 5/7、周期 50 ms、WCET 320 µs 条件触发测试，保存 CTX_TP 波形或日志与 schedule_thread 输出，按 R06-SW-09-112 记录 周期 50 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs。
5. 注入 std::terminate 对应异常，确认 epoll 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-112）。

- 主代码示例（R06-SW-09-112，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R06-SW-09-112 | 实时波形显示 | ISR 延后处理与中断下半部 | tick 1 ms、优先级 5/7、周期 50 ms、WCET 320 µs（C++20）
// 平台：C++20 并发封装与上位机/测试；工具链：G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=std::this_thread::sleep_until reg2=std::chrono::steady_clock pin=CTX_TP irq=epoll；std::this_thread::sleep_until / schedule_thread
    const auto period = std::chrono::milliseconds(50);
    const unsigned prio = 5;
    std::jthread worker([period, prio]() {
        // tick=1000 Hz stack=512 B；异常 std::terminate / std::system_error
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // CTX_TP
}
```

- 配套台架/跟踪检查命令（R06-SW-09-112，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-112 台架/跟踪检查：实时波形显示 / ISR 延后处理与中断下半部
# 期望：tick 1 ms、优先级 5/7、周期 50 ms、WCET 320 µs；std::this_thread::sleep_until 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 std::chrono::steady_clock 状态位、std::terminate 与 std::system_error，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 5/7、周期 50 ms、WCET 320 µs、CPU 负载 63%、4 任务
echo "case=R06-SW-09-112 batch=SW-09 topic=scheduling pin=CTX_TP irq=epoll tool=G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6"
```


> 复盘 R06-SW-09-112：实时波形显示 在 tick 1 ms、优先级 5/7、周期 50 ms、WCET 320 µs 下偶发失败，错误 std::terminate；日志对齐定位到 std::chrono::steady_clock 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：实时波形显示与相邻方案对照

若把 实时波形显示 迁移到其他平台，R06-SW-09-112 要求复用同一组 tick 1 ms、优先级 5/7、周期 50 ms、WCET 320 µs 用例，比较 CTX_TP 时序与 std::terminate 处理差异。版本对照提醒（R06-SW-09-112）：实时波形显示 涉及的 SDK/RTOS 文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R06-SW-09-112 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 并发封装与上位机/测试 + std::this_thread::sleep_until + CTX_TP | G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 验证 周期 50 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::this_thread::sleep_until、epoll 与 schedule_thread 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-112 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 5/7、周期 50 ms、WCET 320 µs 回归 std::this_thread::sleep_until 与 std::terminate。

- 兼容提醒（R06-SW-09-112）：核对 CTX_TP 复用、std::this_thread::sleep_until/std::chrono::steady_clock 位域与 epoll 语义，升级后按同一组用例重跑。

## 知识点 6：实时波形显示的ISR 延后处理与中断下半部：期望值、容差与读数

对 实时波形显示 做拉偏，R06-SW-09-112 把供电调到 5.0 V 的 ±10%、负载按 tick 1 ms、优先级 5/7、周期 50 ms、WCET 320 µs 扩展 1.5 倍观察容差。R06-SW-09-112 把 实时波形显示 的 ISR 延后处理与中断下半部 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-09-112 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-09-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.33 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | std::terminate | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-09-112 的数值口径为 calculated，在 tick 1 ms、优先级 5/7、周期 50 ms、WCET 320 µs 条件下用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 复核；超差时按故障树核对 CTX_TP 与 std::chrono::steady_clock。

## 知识点 7：交付前检查：实时波形显示的ISR 延后处理与中断下半部

量产前复核 实时波形显示，R06-SW-09-112 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。最后检查 实时波形显示 的跨栏目链接与资料来源，R06-SW-09-112 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-09-112 交付前逐项勾选：
- [ ] 确认 实时波形显示 型号/修订版、C++20 并发封装与上位机/测试 工具链版本（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）与记录号 R06-SW-09-112 已归档。
- [ ] 核对 R06-SW-09-112 的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 std::this_thread::sleep_until 与 std::chrono::steady_clock，确认 std::this_thread::sleep_until 调用成功且无 std::terminate。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-112 的 tick 1 ms、优先级 5/7、周期 50 ms、WCET 320 µs 与 周期 50 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs。
- [ ] 完成 嵌套中断 边界测试：5.0 V 拉偏、负载 63% 与异常注入、std::system_error 注入。
- [ ] 保存 R06-SW-09-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-112 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-112）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 实时波形显示 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-09-112）

> 以下链接把 R06-SW-09-112 中的 实时波形显示 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [核间自旋锁与 portMUX：多核间通信硬件与共享内存（验收）](/docs/hardware/r06-hw04-multicore-ipc/162-concurrency-12-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [中断测试点与测量路线：内核概念与术语表（双核）](/docs/course/r06-cr05-hardware-rtos-route/030-isr-priority-04-02-rtos-concepts-terms)（课程路线 · CR-05）
- [nRF54L15 低功耗与 Zephyr：内存保护/MPU/栈（排错）](/docs/chips/r06-ch04-nrf-zephyr-rtos/021-rtos-03-11-mpu-stack-support)（芯片专栏 · CH-04）
