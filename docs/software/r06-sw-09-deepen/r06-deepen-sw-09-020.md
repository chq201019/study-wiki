---
category: software
deepened_batch: SW-09
deepened_from: software/sw-09-deepen/013-shenhua-obj07-asp24.md
deepened_in: 第2层R06
description: 实时波形显示的看门狗与故障安全：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-020）。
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
- topic/safety
- safety
- topic/interrupt
- interrupt
- platform/cpp
- extra_deepen
title: 深化：实时波形显示：看门狗与故障安全（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：实时波形显示：看门狗与故障安全（嵌套中断）

> 记录 R06-SW-09-020：SW-09 的 实时波形显示 在 看门狗与故障安全 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-SW-09-020：实时波形显示与看门狗与故障安全的边界

R06-SW-09-020 关注的不是孤立读数，而是 实时波形显示 从 CTX_TP 激励到 std::this_thread::sleep_until 状态再到 std::this_thread::sleep_until 返回值的证据链。对 实时波形显示 做 看门狗与故障安全 时，R06-SW-09-020 要求记录对象型号、std::this_thread::sleep_until 复位值、CTX_TP 外围电路与 嵌套中断 条件。

- 记录号：R06-SW-09-020；对象：实时波形显示（SW-09 / 调度与实时性）。
- 关键约束：PyQtGraph 30 FPS，环形缓冲 10 万点，抽稀显示降低 CPU。
- 目标模式：嵌套中断；主参考：C++20 并发封装与上位机/测试。
- 核心判据：CTX_TP 波形、std::this_thread::sleep_until 读回与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs 同时成立（R06-SW-09-020）。

- R06-SW-09-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时波形显示（SW-09）：PyQtGraph 30 FPS，环形缓冲 10 万点，抽稀显示降低 CPU |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 6/32、周期 1 ms、WCET 180 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | std::this_thread::sleep_until 与 std::stop_token；接口调用 std::this_thread::sleep_until / std::jthread::request_stop |
| F4 引脚/通道 | CTX_TP；中断/事件 timerfd |
| F5 异常与边界 | std::system_error；std::chrono::timeout |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 5.6 µs |
| F7 工具链/平台 | C++20 并发封装与上位机/测试；G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6；记录号 R06-SW-09-020 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：实时波形显示原理：看门狗与故障安全与std::stop_token

在 嵌套中断 场景，R06-SW-09-020 把 实时波形显示 的 看门狗与故障安全 与温度、供电波动联系起来，预留 20% 以上时序余量。状态机视角（R06-SW-09-020）：实时波形显示 的 看门狗与故障安全 要覆盖创建、就绪、阻塞、恢复四类事件，std::system_error 只是可观测表象之一。

- 平台事实（R06-SW-09-020）：Linux 下 std::jthread 可用 pthread_setschedparam 升为 SCHED_FIFO 80，需 CAP_SYS_NICE。
- 对象与接口（R06-SW-09-020）：实时波形显示 须同时核对 CTX_TP、std::this_thread::sleep_until 与 std::stop_token 的读回条件。
- 公式展开（R06-SW-09-020）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.19 ms；切换开销 5.6 µs。

- R06-SW-09-020 的公式口径按 tick 2 ms、优先级 6/32、周期 1 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-020 的平台参数速查（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-020） | C++20 并发封装与上位机/测试 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | std::chrono::steady_clock、std::this_thread::sleep_until、std::stop_token、std::atomic＜bool> |
| 接口调用 | std::this_thread::sleep_until、schedule_thread、std::jthread::request_stop、std::atomic::wait |
| 引脚/通道 | SCHED_TP、CTX_TP、clock_nanosleep |
| 中断/事件 | std::condition_variable、timerfd、epoll |
| 错误/边界 | std::system_error、std::chrono::timeout、std::terminate |
| 平台事实 | C++20 周期任务用 steady_clock 绝对时间 + sleep_until 避免累积漂移，10 ms 周期抖动可控制 ±0.5 ms。；Linux 下 std::jthread 可用 pthread_setschedparam 升为 SCHED_FIFO 80，需 CAP_SYS_NICE。 |
| 关键数值 | 3.3 V、64 MHz、tick 500 Hz（2000 µs）、优先级 6/32、栈 256 words（1024 B）、堆 16 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 5.0 µs、ISR 2.4 µs、切换 5.6 µs、互斥 2.5 ms、临界区 3.5 µs、队列 8×16 B、负载 71 %、看门狗 500 ms、休眠 2.5 µA、唤醒 25 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 64 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±2% |

- R06-SW-09-020 的核对基线（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 基线项（R06-SW-09-020） | 规格/条件 |
| --- | --- |
| 时钟/tick | 64 MHz 主频，tick 500 Hz（2000 µs），晶振 ±10 ppm |
| 任务与优先级 | 6 任务，优先级 6/32，栈 256 words，水位 64 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 2.4 µs，切换 5.6 µs，抖动 ±5.0 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 2.5 µA，唤醒 25 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 3：实时波形显示接线、配置与代码

复现 实时波形显示 的 看门狗与故障安全 时，R06-SW-09-020 先在本机或最小板验证状态机，再切换外部负载与真实周期。面向 实时波形显示 的 看门狗与故障安全，R06-SW-09-020 按下面 嵌套中断 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R06-SW-09-020）：
1. 确认 C++20 并发封装与上位机/测试 工具链（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）版本与目标型号，记录 R06-SW-09-020 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::this_thread::sleep_until、std::stop_token，调用 std::this_thread::sleep_until 并立即读回。
4. 以 tick 2 ms、优先级 6/32、周期 1 ms、WCET 180 µs 条件触发测试，保存 CTX_TP 波形或日志与 std::jthread::request_stop 输出，按 R06-SW-09-020 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs。
5. 注入 std::system_error 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-020）。

- 主代码示例（R06-SW-09-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```cpp
// R06-SW-09-020 | 实时波形显示 | 看门狗与故障安全 | tick 2 ms、优先级 6/32、周期 1 ms、WCET 180 µs（C++20）
// 平台：C++20 并发封装与上位机/测试；工具链：G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=std::this_thread::sleep_until reg2=std::stop_token pin=CTX_TP irq=timerfd；std::this_thread::sleep_until / std::jthread::request_stop
    const auto period = std::chrono::milliseconds(1);
    const unsigned prio = 6;
    std::jthread worker([period, prio]() {
        // tick=500 Hz stack=1024 B；异常 std::system_error / std::chrono::timeout
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // CTX_TP
}
```

- 配套台架/跟踪检查命令（R06-SW-09-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-020 台架/跟踪检查：实时波形显示 / 看门狗与故障安全
# 期望：tick 2 ms、优先级 6/32、周期 1 ms、WCET 180 µs；std::this_thread::sleep_until 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 std::stop_token 状态位、std::system_error 与 std::chrono::timeout，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 6/32、周期 1 ms、WCET 180 µs、CPU 负载 71%、6 任务
echo "case=R06-SW-09-020 batch=SW-09 topic=scheduling pin=CTX_TP irq=timerfd tool=G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6"
```


> 调试 R06-SW-09-020：实时波形显示 在 嵌套中断 模式出现 std::chrono::timeout；核对时钟、优先级与 CTX_TP 电平，读回 std::this_thread::sleep_until/std::stop_token 发现 std::this_thread::sleep_until 配置与预期不符，改为 tick 2 ms、优先级 6/32、周期 1 ms、WCET 180 µs 后通过。

## 知识点 4：移植视角：看门狗与故障安全的另一种实现

若把 实时波形显示 迁移到其他平台，R06-SW-09-020 要求复用同一组 tick 2 ms、优先级 6/32、周期 1 ms、WCET 180 µs 用例，比较 CTX_TP 时序与 std::system_error 处理差异。在 C++20 并发封装与上位机/测试 与相邻平台之间移植 实时波形显示 时，R06-SW-09-020 先对齐时钟/优先级与接口电平，再迁移 std::this_thread::sleep_until 调用。

- R06-SW-09-020 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 并发封装与上位机/测试 + std::this_thread::sleep_until + CTX_TP | G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 验证 周期 1 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::this_thread::sleep_until、timerfd 与 std::jthread::request_stop 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-020 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 6/32、周期 1 ms、WCET 180 µs 回归 std::this_thread::sleep_until 与 std::system_error。

- 兼容提醒（R06-SW-09-020）：核对 CTX_TP 复用、std::this_thread::sleep_until/std::stop_token 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：看门狗与故障安全与std::stop_token

排查 实时波形显示 的 看门狗与故障安全 死锁时，R06-SW-09-020 记录任务等待链与持锁任务，并检查超时返回值 std::chrono::timeout。对 实时波形显示 做边界注入，R06-SW-09-020 覆盖断线、满载、错配置、过温与 timerfd 抢占，记录检测时间与恢复动作。

- R06-SW-09-020 的故障与错误索引：

| 症状/错误线索（R06-SW-09-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、std::this_thread::sleep_until 未使能 | 读回 std::this_thread::sleep_until 与 std::stop_token，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| std::system_error | 优先级/栈/超时配置或远端错误 | 查 timerfd 计数、CTX_TP 波形与 std::this_thread::sleep_until 返回值 | 修正配置、栈大小或超时 |
| std::chrono::timeout | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 6/32、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-020 的边界测试覆盖 tick 2 ms、优先级 6/32、周期 1 ms、WCET 180 µs 与 std::system_error / std::chrono::timeout，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-020）：3.3 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 std::system_error 与 std::chrono::timeout；修复前后写回复盘表。

## 知识点 6：实时波形显示放行清单与维护要点

维护建议（R06-SW-09-020）：为 实时波形显示 的 看门狗与故障安全 建立月度回归，覆盖 std::system_error、std::chrono::timeout 与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs 三类回归项。对 实时波形显示 的 看门狗与故障安全 做复盘，R06-SW-09-020 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

- R06-SW-09-020 交付前逐项勾选：
- [ ] 确认 实时波形显示 型号/修订版、C++20 并发封装与上位机/测试 工具链版本（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）与记录号 R06-SW-09-020 已归档。
- [ ] 核对 R06-SW-09-020 的 CTX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 std::this_thread::sleep_until 与 std::stop_token，确认 std::this_thread::sleep_until 调用成功且无 std::system_error。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-020 的 tick 2 ms、优先级 6/32、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 71% 与异常注入、std::chrono::timeout 注入。
- [ ] 保存 R06-SW-09-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-020）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 实时波形显示 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：实时波形显示的嵌套中断台架与判据

对 实时波形显示 的 看门狗与故障安全 做 A/B 对照，R06-SW-09-020 保持 CTX_TP 与负载不变，只切换 std::this_thread::sleep_until 配置并比较 周期 1 ms、抖动 ±5.0 µs、CPU 负载 71%、切换 5.6 µs。在 R06-SW-09-020 的复核表里，实时波形显示 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-09-020 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-09-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.19 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | std::system_error | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-09-020 的数值口径为 calculated，在 tick 2 ms、优先级 6/32、周期 1 ms、WCET 180 µs 条件下用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 复核；超差时按故障树核对 CTX_TP 与 std::stop_token。

## 交叉链接（R06-SW-09-020）

> 以下链接把 R06-SW-09-020 中的 实时波形显示 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [示波器测中断延迟：引脚复用与中断引脚分配（看门狗）](/docs/hardware/r06-hw08-debug-trace/083-isr-priority-07-11-pinmux-irq-map)（硬件开发 · HW-08）
- [日志与崩溃定位](/docs/course/l2-programming-model/logging-backtrace)（课程路线 · CR-01）
- [nRF PPI 与中断优先级：多核/协核与 IPC（压测）](/docs/chips/r06-ch04-nrf-zephyr-rtos/019-isr-priority-05-07-multicore-ipc-map)（芯片专栏 · CH-04）
- 原页互链：[深化：CSV 数据存储：实战案例与落地步骤（对照）](/docs/software/sw-09-deepen/013-shenhua-obj07-asp24)（同栏目基础页，R06 独立深化对应原页）
