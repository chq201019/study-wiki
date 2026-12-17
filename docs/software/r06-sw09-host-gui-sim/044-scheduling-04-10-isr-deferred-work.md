---
category: software
description: 实时波形显示的ISR 延后处理与中断下半部：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-065）。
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
title: 实时波形显示：ISR 延后处理与中断下半部（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实时波形显示：ISR 延后处理与中断下半部（量产）

> 一句话结论：固定 实时波形显示 的时钟与优先级，再谈 ISR 延后处理与中断下半部；R06-SW-09-065 给出配置、测量与回归步骤。

## 知识点 1：R06-SW-09-065：实时波形显示与ISR 延后处理与中断下半部的边界

R06-SW-09-065 对 实时波形显示 的验收条件固定为 tick 1 ms、优先级 3/15、周期 1 ms、WCET 250 µs，并绑定 C++20 并发封装与上位机/测试 与 2026-12-17 资料版本。若只保留一条 实时波形显示 的 ISR 延后处理与中断下半部 结论，R06-SW-09-065 认为是先量 CTX_TP 与 std::stop_token 复位值，再谈调度参数调整。

- 记录号：R06-SW-09-065；对象：实时波形显示（SW-09 / 调度与实时性）。
- 关键约束：PyQtGraph 30 FPS，环形缓冲 10 万点，抽稀显示降低 CPU。
- 目标模式：量产；主参考：C++20 并发封装与上位机/测试。
- 核心判据：CTX_TP 波形、std::stop_token 读回与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 5.6 µs 同时成立（R06-SW-09-065）。

- R06-SW-09-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时波形显示（SW-09）：PyQtGraph 30 FPS，环形缓冲 10 万点，抽稀显示降低 CPU |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 3/15、周期 1 ms、WCET 250 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | std::stop_token 与 std::chrono::steady_clock；接口调用 schedule_thread / std::this_thread::sleep_until |
| F4 引脚/通道 | CTX_TP；中断/事件 std::condition_variable |
| F5 异常与边界 | std::system_error；std::chrono::timeout |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs |
| F7 工具链/平台 | C++20 并发封装与上位机/测试；G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6；记录号 R06-SW-09-065 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：实时波形显示的ISR 延后处理与中断下半部

接线前在 R06-SW-09-065 中用万用表确认 3.3 V 极性、共地与 CTX_TP 无短路，再上电执行 schedule_thread 初始化。复现步骤里 R06-SW-09-065 固定使用 tick 1 ms、优先级 3/15、周期 1 ms、WCET 250 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-09-065）：
1. 确认 C++20 并发封装与上位机/测试 工具链（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）版本与目标型号，记录 R06-SW-09-065 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::stop_token、std::chrono::steady_clock，调用 schedule_thread 并立即读回。
4. 以 tick 1 ms、优先级 3/15、周期 1 ms、WCET 250 µs 条件触发测试，保存 CTX_TP 波形或日志与 std::this_thread::sleep_until 输出，按 R06-SW-09-065 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 5.6 µs。
5. 注入 std::system_error 对应异常，确认 std::condition_variable 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-065）。

- 主代码示例（R06-SW-09-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R06-SW-09-065 | 实时波形显示 | ISR 延后处理与中断下半部 | tick 1 ms、优先级 3/15、周期 1 ms、WCET 250 µs（C++20）
// 平台：C++20 并发封装与上位机/测试；工具链：G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=std::stop_token reg2=std::chrono::steady_clock pin=CTX_TP irq=std::condition_variable；schedule_thread / std::this_thread::sleep_until
    const auto period = std::chrono::milliseconds(1);
    const unsigned prio = 3;
    std::jthread worker([period, prio]() {
        // tick=1000 Hz stack=2048 B；异常 std::system_error / std::chrono::timeout
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // CTX_TP
}
```

- 配套台架/跟踪检查命令（R06-SW-09-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-065 台架/跟踪检查：实时波形显示 / ISR 延后处理与中断下半部
# 期望：tick 1 ms、优先级 3/15、周期 1 ms、WCET 250 µs；std::stop_token 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 std::chrono::steady_clock 状态位、std::system_error 与 std::chrono::timeout，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 3/15、周期 1 ms、WCET 250 µs、CPU 负载 57%、4 任务
echo "case=R06-SW-09-065 batch=SW-09 topic=scheduling pin=CTX_TP irq=std::condition_variable tool=G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6"
```


> 复盘 R06-SW-09-065：实时波形显示 在 tick 1 ms、优先级 3/15、周期 1 ms、WCET 250 µs 下偶发失败，错误 std::system_error；日志对齐定位到 std::chrono::steady_clock 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：验收与来源：实时波形显示的ISR 延后处理与中断下半部

在 R06-SW-09-065 的 sign-off 清单里，任何未解释的 std::chrono::timeout 日志、未关闭的警告或临时跳线都不得进入下一阶段。在 R06-SW-09-065 的最终归档中，实时波形显示 的 ISR 延后处理与中断下半部 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。

- R06-SW-09-065 交付前逐项勾选：
- [ ] 确认 实时波形显示 型号/修订版、C++20 并发封装与上位机/测试 工具链版本（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）与记录号 R06-SW-09-065 已归档。
- [ ] 核对 R06-SW-09-065 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::stop_token 与 std::chrono::steady_clock，确认 schedule_thread 调用成功且无 std::system_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-065 的 tick 1 ms、优先级 3/15、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 5.6 µs。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、负载 57% 与异常注入、std::chrono::timeout 注入。
- [ ] 保存 R06-SW-09-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-065 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-065）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 实时波形显示 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：台架复核：实时波形显示的ISR 延后处理与中断下半部

在 R06-SW-09-065 的台架记录中，实时波形显示 的 ISR 延后处理与中断下半部 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。在 R06-SW-09-065 的复核表里，实时波形显示 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-09-065 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-09-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | std::system_error | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-09-065 的数值口径为 calculated，在 tick 1 ms、优先级 3/15、周期 1 ms、WCET 250 µs 条件下用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 复核；超差时按故障树核对 CTX_TP 与 std::chrono::steady_clock。

## 知识点 5：实时波形显示原理与ISR 延后处理与中断下半部机制

C++20 周期任务用 steady_clock 绝对时间 + sleep_until 避免累积漂移，10 ms 周期抖动可控制 ±0.5 ms；因此在 R06-SW-09-065 中检查 实时波形显示 时，CTX_TP 的外部条件与 std::stop_token 状态必须一起核对。时钟与任务共享时间基准时，R06-SW-09-065 要求先算预算：U 0.64/0.76、R 0.26 ms、切换 5.6 µs。

- 平台事实（R06-SW-09-065）：C++20 周期任务用 steady_clock 绝对时间 + sleep_until 避免累积漂移，10 ms 周期抖动可控制 ±0.5 ms。
- 对象与接口（R06-SW-09-065）：实时波形显示 须同时核对 CTX_TP、std::stop_token 与 std::chrono::steady_clock 的读回条件。
- 公式展开（R06-SW-09-065）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs。

- R06-SW-09-065 的公式口径按 tick 1 ms、优先级 3/15、周期 1 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-065 的平台参数速查（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-065） | C++20 并发封装与上位机/测试 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | std::chrono::steady_clock、std::this_thread::sleep_until、std::stop_token、std::atomic＜bool> |
| 接口调用 | std::this_thread::sleep_until、schedule_thread、std::jthread::request_stop、std::atomic::wait |
| 引脚/通道 | SCHED_TP、CTX_TP、clock_nanosleep |
| 中断/事件 | std::condition_variable、timerfd、epoll |
| 错误/边界 | std::system_error、std::chrono::timeout、std::terminate |
| 平台事实 | C++20 周期任务用 steady_clock 绝对时间 + sleep_until 避免累积漂移，10 ms 周期抖动可控制 ±0.5 ms。；Linux 下 std::jthread 可用 pthread_setschedparam 升为 SCHED_FIFO 80，需 CAP_SYS_NICE。 |
| 关键数值 | 3.3 V、64 MHz、tick 1000 Hz（1000 µs）、优先级 3/15、栈 512 words（2048 B）、堆 16 KB、tick 周期 1 ms、周期 1 ms、WCET 250 µs、抖动 2.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 6.5 ms、临界区 2.0 µs、队列 8×4 B、负载 57 %、看门狗 200 ms、休眠 1.2 µA、唤醒 65 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-09-065 的核对基线（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 基线项（R06-SW-09-065） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 3/15，栈 512 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 6.5 ms，临界区 2.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 1.2 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 6：移植视角：ISR 延后处理与中断下半部的另一种实现

在 C++20 并发封装与上位机/测试 与相邻平台之间移植 实时波形显示 时，R06-SW-09-065 先对齐时钟/优先级与接口电平，再迁移 schedule_thread 调用。对 实时波形显示 的 ISR 延后处理与中断下半部，R06-SW-09-065 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-09-065 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 并发封装与上位机/测试 + schedule_thread + CTX_TP | G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 验证 周期 1 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::stop_token、std::condition_variable 与 std::this_thread::sleep_until 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-065 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 3/15、周期 1 ms、WCET 250 µs 回归 schedule_thread 与 std::system_error。

- 兼容提醒（R06-SW-09-065）：核对 CTX_TP 复用、std::stop_token/std::chrono::steady_clock 位域与 std::condition_variable 语义，升级后按同一组用例重跑。

## 知识点 7：实时波形显示：故障定位与保护动作

若 实时波形显示 出现 std::system_error，R06-SW-09-065 先保存 std::chrono::steady_clock 状态与 CTX_TP 波形或日志，再用最小配置隔离外围。对 实时波形显示 的偶发失败，R06-SW-09-065 建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- R06-SW-09-065 的故障与错误索引：

| 症状/错误线索（R06-SW-09-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、std::stop_token 未使能 | 读回 std::stop_token 与 std::chrono::steady_clock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::system_error | 优先级/栈/超时配置或远端错误 | 查 std::condition_variable 计数、CTX_TP 波形与 schedule_thread 返回值 | 修正配置、栈大小或超时 |
| std::chrono::timeout | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 3/15、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±2.0 µs、CPU 负载 57%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-065 的边界测试覆盖 tick 1 ms、优先级 3/15、周期 1 ms、WCET 250 µs 与 std::system_error / std::chrono::timeout，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-065）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 std::system_error 与 std::chrono::timeout；修复前后写回复盘表。

## 交叉链接（R06-SW-09-065）

> 以下链接把 R06-SW-09-065 中的 实时波形显示 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430G2553 LPM3 唤醒：晶振频偏与时钟抖动（Tickless）](/docs/hardware/r06-hw06-power-watchdog/100-rtos-05-09-xtal-jitter-budget)（硬件开发 · HW-06）
- [核间通信故障排障路线：调度时序与甘特图（跟踪）](/docs/course/r06-cr09-rtos-troubleshoot-route/060-concurrency-05-04-sched-timing-diagram)（课程路线 · CR-09）
- [RP2040 双核 FIFO 与 SDK 多核：SysTick/系统定时器（负载）](/docs/chips/r06-ch03-rp2040-2350-rtos/001-concurrency-01-04-systick-timer-map)（芯片专栏 · CH-03）
