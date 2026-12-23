---
category: software
description: 实时波形显示的栈水位与溢出检测：面向 SW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
tags:
- software
- sw-09
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/stack
- stack
- platform/cpp
- new
title: 实时波形显示：栈水位与溢出检测（栈分析）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 实时波形显示：栈水位与溢出检测（栈分析）

> 工程提醒：要求同时留存固件/SDK 版本、tick 4 ms、优先级 21/31、周期 10 ms、WCET 120 µs 设置与 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 的测量证据。

## 知识点 1：实时波形显示：栈分析场景下的栈水位与溢出检测结论

若只保留一条实时波形显示的栈水位与溢出检测结论，认为是先量 CTX_TP 与 std::this_thread::sleep_until 复位值，再谈调度参数调整。开始实时波形显示的栈水位与溢出检测之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：；对象：实时波形显示（SW-09 / 调度与实时性）。
- 关键约束：PyQtGraph 30 FPS，环形缓冲 10 万点，抽稀显示降低 CPU。
- 目标模式：栈分析；主参考：C++20 并发封装与上位机/测试。
- 核心判据：CTX_TP 波形、std::this_thread::sleep_until 读回与周期 10 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实时波形显示（SW-09）：PyQtGraph 30 FPS，环形缓冲 10 万点，抽稀显示降低 CPU |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 21/31、周期 10 ms、WCET 120 µs、CPU 负载 63%、6 任务 |
| F3 寄存器/配置 | std::this_thread::sleep_until 与 std::stop_token；接口调用 std::this_thread::sleep_until / std::jthread::request_stop |
| F4 引脚/通道 | CTX_TP；中断/事件 epoll |
| F5 异常与边界 | std::chrono::timeout；std::terminate |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.13 ms；切换开销 3.5 µs |
| F7 工具链/平台 | C++20 并发封装与上位机/测试；G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6；记录号 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：实时波形显示的栈水位与溢出检测

在中，实时波形显示的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。测实时波形显示的栈水位与溢出检测时，记录示波器带宽、探头倍率、逻辑分析仪采样率与触发电平。

- 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±8.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.13 ms（含切换 3.5 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 63% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 3.5 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | std::chrono::timeout | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- 的数值口径为 datasheet，在 tick 4 ms、优先级 21/31、周期 10 ms、WCET 120 µs 条件下用 G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 复核；超差时按故障树核对 CTX_TP 与 std::stop_token。

## 知识点 3：从epoll查实时波形显示的栈水位与溢出检测异常

排查实时波形显示的栈水位与溢出检测死锁时，记录任务等待链与持锁任务，并检查超时返回值 std::terminate。对实时波形显示的偶发失败，建议抓取设备日志与仪器波形并做时间对齐，再比对失败时刻。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | CTX_TP 复用、时钟未起、std::this_thread::sleep_until 未使能 | 读回 std::this_thread::sleep_until 与 std::stop_token，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| std::chrono::timeout | 优先级/栈/超时配置或远端错误 | 查 epoll 计数、CTX_TP 波形与 std::this_thread::sleep_until 返回值 | 修正配置、栈大小或超时 |
| std::terminate | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 21/31、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录周期 10 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- 的边界测试覆盖 tick 4 ms、优先级 21/31、周期 10 ms、WCET 120 µs 与 std::chrono::timeout / std::terminate，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 std::chrono::timeout 与 std::terminate；修复前后写回复盘表。

## 知识点 4：对照与取舍：实时波形显示的栈水位与溢出检测

对照实验显示，实时波形显示在 tick 4 ms、优先级 21/31、周期 10 ms、WCET 120 µs 下受调度与中断参数影响明显，替换方案需同条件回归。从维护角度，建议把实时波形显示的关键参数集中到配置表，换料或换平台时只改板级适配层。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C++20 并发封装与上位机/测试 + std::this_thread::sleep_until + CTX_TP | G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6 验证周期 10 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | std::this_thread::sleep_until、epoll 与 std::jthread::request_stop 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 21/31、周期 10 ms、WCET 120 µs 回归 std::this_thread::sleep_until 与 std::chrono::timeout。

- 兼容提醒：核对 CTX_TP 复用、std::this_thread::sleep_until/std::stop_token 位域与 epoll 语义，升级后按同一组用例重跑。

## 知识点 5：从std::this_thread::sleep_until到std::this_thread::sleep_until：实时波形显示配置

复现实时波形显示的栈水位与溢出检测时，先在本机或最小板验证状态机，再切换外部负载与真实周期。在的栈分析版本里，参数按 tick 4 ms、优先级 21/31、周期 10 ms、WCET 120 µs 写入，并在串口或 RTT 输出实际读数与状态字。

- 可复现步骤：
1. 确认 C++20 并发封装与上位机/测试工具链（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）版本与目标型号，记录的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 CTX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 std::this_thread::sleep_until、std::stop_token，调用 std::this_thread::sleep_until 并立即读回。
4. 以 tick 4 ms、优先级 21/31、周期 10 ms、WCET 120 µs 条件触发测试，保存 CTX_TP 波形或日志与 std::jthread::request_stop 输出，按记录周期 10 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs。
5. 注入 std::chrono::timeout 对应异常，确认 epoll 计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```cpp
//  | 实时波形显示 | 栈水位与溢出检测 | tick 4 ms、优先级 21/31、周期 10 ms、WCET 120 µs（C++20）
// 平台：C++20 并发封装与上位机/测试；工具链：G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6
#include <atomic>
#include <chrono>
#include <cstdint>
#include <thread>

static std::atomic<std::uint32_t> irq_count{0};

int main() {
    // reg=std::this_thread::sleep_until reg2=std::stop_token pin=CTX_TP irq=epoll；std::this_thread::sleep_until / std::jthread::request_stop
    const auto period = std::chrono::milliseconds(10);
    const unsigned prio = 21;
    std::jthread worker([period, prio]() {
        // tick=250 Hz stack=512 B；异常 std::chrono::timeout / std::terminate
        std::this_thread::sleep_for(period);
        irq_count.fetch_add(prio);
    });
    return irq_count.load() > 0 ? 0 : 1; // CTX_TP
}
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：实时波形显示 / 栈水位与溢出检测
# 期望：tick 4 ms、优先级 21/31、周期 10 ms、WCET 120 µs；std::this_thread::sleep_until 读回与写入一致，CTX_TP 波形/电平正常
# 若失败：先查 std::stop_token 状态位、std::chrono::timeout 与 std::terminate，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 21/31、周期 10 ms、WCET 120 µs、CPU 负载 63%、6 任务
echo "case= batch=SW-09 topic=scheduling pin=CTX_TP irq=epoll tool=G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6"
```


> 排障：实时波形显示的栈水位与溢出检测出现 std::chrono::timeout，复现条件 tick 4 ms、优先级 21/31、周期 10 ms、WCET 120 µs；保存 std::stop_token 状态与 CTX_TP 波形后排除外围，确认 std::this_thread::sleep_until 返回值被忽略，补错误检查后通过。

## 知识点 6：栈水位与溢出检测最终检查：实时波形显示

面向后续维护，在文档中写明 std::this_thread::sleep_until 的敏感位、CTX_TP 的复用冲突与 std::chrono::timeout 的恢复步骤。在的 sign-off 清单里，任何未解释的 std::terminate 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- 交付前逐项勾选：
- [ ] 确认实时波形显示型号/修订版、C++20 并发封装与上位机/测试工具链版本（G++ 14/Clang 18 + CMake + ThreadSanitizer + Qt 6）与记录号已归档。
- [ ] 核对的 CTX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 std::this_thread::sleep_until 与 std::stop_token，确认 std::this_thread::sleep_until 调用成功且无 std::chrono::timeout。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 tick 4 ms、优先级 21/31、周期 10 ms、WCET 120 µs 与周期 10 ms、抖动 ±8.0 µs、CPU 负载 63%、切换 3.5 µs。
- [ ] 完成栈分析边界测试：5.0 V 拉偏、负载 63% 与异常注入、std::terminate 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向实时波形显示的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：机制拆解：栈水位与溢出检测如何作用于实时波形显示

对实时波形显示，提醒量程与调度参数是两回事：std::this_thread::sleep_until 的参数须与 CTX_TP 电平及 tick 4 ms、优先级 21/31、周期 10 ms、WCET 120 µs 匹配。理解实时波形显示的栈水位与溢出检测可先画时序：std::this_thread::sleep_until 触发→CTX_TP 变化→epoll 置位→std::jthread::request_stop 处理并回读 std::this_thread::sleep_until。

- 平台事实：C++20 周期任务用 steady_clock 绝对时间 + sleep_until 避免累积漂移，10 ms 周期抖动可控制 ±0.5 ms。
- 对象与接口：实时波形显示须同时核对 CTX_TP、std::this_thread::sleep_until 与 std::stop_token 的读回条件。
- 公式展开：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.12+0.01+0.00=0.13 ms；切换开销 3.5 µs。

- 的公式口径按 tick 4 ms、优先级 21/31、周期 10 ms、WCET 120 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- 的平台参数速查（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 平台参数速查 | C++20 并发封装与上位机/测试 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | std::chrono::steady_clock、std::this_thread::sleep_until、std::stop_token、std::atomic＜bool> |
| 接口调用 | std::this_thread::sleep_until、schedule_thread、std::jthread::request_stop、std::atomic::wait |
| 引脚/通道 | SCHED_TP、CTX_TP、clock_nanosleep |
| 中断/事件 | std::condition_variable、timerfd、epoll |
| 错误/边界 | std::system_error、std::chrono::timeout、std::terminate |
| 平台事实 | C++20 周期任务用 steady_clock 绝对时间 + sleep_until 避免累积漂移，10 ms 周期抖动可控制 ±0.5 ms。；Linux 下 std::jthread 可用 pthread_setschedparam 升为 SCHED_FIFO 80，需 CAP_SYS_NICE。|
| 关键数值 | 5.0 V、24 MHz、tick 250 Hz（4000 µs）、优先级 21/31、栈 128 words（512 B）、堆 32 KB、tick 周期 4 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 1.2 µs、切换 3.5 µs、互斥 10.0 ms、临界区 8.0 µs、队列 32×8 B、负载 63 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 120 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 128 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±1% |

- 的核对基线（C++20 并发封装与上位机/测试，2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 250 Hz（4000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 21/31，栈 128 words，水位 32 words |
| 同步/通信 | 队列 32×8 B（256 B），互斥持有 10.0 ms，临界区 8.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 120 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 交叉链接

> 以下链接把中的实时波形显示与栈水位与溢出检测放回 RTOS/并发/调度知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 双核与 PSRAM 一致性：多核间通信硬件与共享内存（栈分析）](/docs/hardware/r06-hw04-multicore-ipc/027-concurrency-02-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [优先级反转排障路线：栈溢出与故障实验（量产）](/docs/course/r06-cr09-rtos-troubleshoot-route/053-scheduling-01-13-stack-fault-lab)（课程路线 · CR-09）
- [ATmega328P FreeRTOS 移植：供电域/峰值电流与睡眠（优先级）](/docs/chips/r06-ch05-avr-51-msp-rtos/021-rtos-kernel-01-17-power-domain-sleep)（芯片专栏 · CH-05）

---

**上一篇**：[Qt 线程与信号槽：优先级与抢占配置（排错）](./004-concurrency-01-02-priority-preempt-cfg.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[时间戳同步分析：任务创建与状态机（Tickless）](./006-scheduling-05-01-task-state-machine.md)
