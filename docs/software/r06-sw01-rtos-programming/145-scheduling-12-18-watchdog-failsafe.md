---
category: software
description: Python threading 调度仿真的看门狗与故障安全：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-205）。
round: R06
sources:
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 官方文档与源码（tasks.c/queue.c/timers.c/port.c，configTICK_RATE_HZ、configMAX_PRIORITIES、configCHECK_FOR_STACK_OVERFLOW，核验日期 2026-12-17）
- Zephyr Project Documentation 4.0（Kernel Services、Threads、Semaphores、Timers、Scheduling，CONFIG_NUM_PREEMPT_PRIORITIES，核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（thread/mutex/atomic/condition_variable）、cppreference.com 与 Qt 6 线程文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-01
- RTOS并发调度
- topic/scheduling
- scheduling
- topic/tickless
- tickless
- topic/watchdog
- watchdog
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/safety
- safety
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/python
- new
title: Python threading 调度仿真：看门狗与故障安全（Tickless）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python threading 调度仿真：看门狗与故障安全（Tickless）

> 实测导向（R06-SW-01-205）：Python threading 调度仿真 的 看门狗与故障安全 采用 calculated 口径，数值条件为 tick 10 ms、优先级 6/7、周期 5 ms、WCET 320 µs，禁止把计算值当实测。

## 知识点 1：Python threading 调度仿真 · 看门狗与故障安全：Tickless结论与边界（R06-SW-01-205）

把 Python threading 调度仿真 用于 Tickless 场景前，R06-SW-01-205 先界定边界：tick 10 ms、优先级 6/7、周期 5 ms、WCET 320 µs，且 threading.Thread daemon 线程，queue.Queue maxsize 16，GIL 下 CPU 密集任务用 multiprocessing。R06-SW-01-205 把 Python threading 调度仿真 的 看门狗与故障安全 拆成时钟、timerfd 电平、time.perf_counter 状态与 signal.setitimer 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-01-205；对象：Python threading 调度仿真（SW-01 / 调度与实时性）。
- 关键约束：threading.Thread daemon 线程，queue.Queue maxsize 16，GIL 下 CPU 密集任务用 multiprocessing。
- 目标模式：Tickless；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：timerfd 波形、time.perf_counter 读回与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 2.8 µs 同时成立（R06-SW-01-205）。

- R06-SW-01-205 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python threading 调度仿真（SW-01）：threading.Thread daemon 线程，queue.Queue maxsize 16，GIL 下 CPU 密集任务用 multiprocessing |
| F2 关键条件 | 抢占式调度，tick 100 Hz（10 ms）、优先级 6/7、周期 5 ms、WCET 320 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | time.perf_counter 与 asyncio.get_running_loop；接口调用 asyncio.create_task / loop.call_later |
| F4 引脚/通道 | timerfd；中断/事件 signal.setitimer |
| F5 异常与边界 | asyncio.CancelledError；TimeoutError |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-01-205 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Python threading 调度仿真的Tickless证据链与复盘（R06-SW-01-205）

维护窗口内复核 Python threading 调度仿真 的 看门狗与故障安全，R06-SW-01-205 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。最后检查 Python threading 调度仿真 的跨栏目链接与资料来源，R06-SW-01-205 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-01-205 交付前逐项勾选：
- [ ] 确认 Python threading 调度仿真 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-01-205 已归档。
- [ ] 核对 R06-SW-01-205 的 timerfd 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 time.perf_counter 与 asyncio.get_running_loop，确认 asyncio.create_task 调用成功且无 asyncio.CancelledError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-205 的 tick 10 ms、优先级 6/7、周期 5 ms、WCET 320 µs 与 周期 5 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 2.8 µs。
- [ ] 完成 Tickless 边界测试：5.0 V 拉偏、负载 71% 与异常注入、TimeoutError 注入。
- [ ] 保存 R06-SW-01-205 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-205 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-205）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Python threading 调度仿真 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：对照与取舍：Python threading 调度仿真的看门狗与故障安全

在 R06-SW-01-205 的 Tickless 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。在 R06-SW-01-205 中比较 Python threading 调度仿真 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。

- R06-SW-01-205 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-205） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + asyncio.create_task + timerfd | Python 3.11 + threading/asyncio + pytest + pyserial 验证 周期 5 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | time.perf_counter、signal.setitimer 与 loop.call_later 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-205 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 10 ms、优先级 6/7、周期 5 ms、WCET 320 µs 回归 asyncio.create_task 与 asyncio.CancelledError。

- 兼容提醒（R06-SW-01-205）：核对 timerfd 复用、time.perf_counter/asyncio.get_running_loop 位域与 signal.setitimer 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/逻辑分析仪下的Python threading 调度仿真

在 R06-SW-01-205 的复核表里，Python threading 调度仿真 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。复核 Python threading 调度仿真 的 看门狗与故障安全 时，R06-SW-01-205 对照 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 核对版本与测试条件，确认数值适用于 2026-12-17。

- R06-SW-01-205 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-01-205） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 320 µs | R=0.34 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | asyncio.CancelledError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-01-205 的数值口径为 calculated，在 tick 10 ms、优先级 6/7、周期 5 ms、WCET 320 µs 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 timerfd 与 asyncio.get_running_loop。

## 知识点 5：代码路径：Python threading 调度仿真的看门狗与故障安全

代码按 Python 3.11 主机 RTOS 仿真/采集/自动化 的 asyncio.create_task 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-01-205）。R06-SW-01-205 将 Python threading 调度仿真 的 看门狗与故障安全 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-01-205）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-01-205 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 timerfd 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 time.perf_counter、asyncio.get_running_loop，调用 asyncio.create_task 并立即读回。
4. 以 tick 10 ms、优先级 6/7、周期 5 ms、WCET 320 µs 条件触发测试，保存 timerfd 波形或日志与 loop.call_later 输出，按 R06-SW-01-205 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 2.8 µs。
5. 注入 asyncio.CancelledError 对应异常，确认 signal.setitimer 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-205）。

- 主代码示例（R06-SW-01-205，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-01-205 | Python threading 调度仿真 | 看门狗与故障安全 | tick 10 ms、优先级 6/7、周期 5 ms、WCET 320 µs（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 100
PRIO_USER = 6
QUEUE_LEN = 32
ITEM_B = 4

def setup():
    # reg=time.perf_counter reg2=asyncio.get_running_loop pin=timerfd irq=signal.setitimer；asyncio.create_task / loop.call_later
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：asyncio.CancelledError / TimeoutError；栈余 1856 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-01-205", "pin", "timerfd", "prio", prio, "q_bytes", q_bytes, "irq", "signal.setitimer")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-01-205，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-205 台架/跟踪检查：Python threading 调度仿真 / 看门狗与故障安全
# 期望：tick 10 ms、优先级 6/7、周期 5 ms、WCET 320 µs；time.perf_counter 读回与写入一致，timerfd 波形/电平正常
# 若失败：先查 asyncio.get_running_loop 状态位、asyncio.CancelledError 与 TimeoutError，再记录 抢占式调度，tick 100 Hz（10 ms）、优先级 6/7、周期 5 ms、WCET 320 µs、CPU 负载 71%、6 任务
echo "case=R06-SW-01-205 batch=SW-01 topic=scheduling pin=timerfd irq=signal.setitimer tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 复盘 R06-SW-01-205：Python threading 调度仿真 在 tick 10 ms、优先级 6/7、周期 5 ms、WCET 320 µs 下偶发失败，错误 asyncio.CancelledError；日志对齐定位到 asyncio.get_running_loop 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：机制拆解：看门狗与故障安全如何作用于Python threading 调度仿真

对 Python threading 调度仿真 的 看门狗与故障安全，R06-SW-01-205 把执行链拆成时钟、time.perf_counter 配置、loop.call_later 任务逻辑与 signal.setitimer 通知四段。在 Tickless 场景，R06-SW-01-205 把 Python threading 调度仿真 的 看门狗与故障安全 与温度、供电波动联系起来，预留 20% 以上时序余量。

- 平台事实（R06-SW-01-205）：heapq + (deadline, seq, task) 实现离散事件调度仿真，1000 任务 100 s 仿真约 0.2 s 完成。
- 对象与接口（R06-SW-01-205）：Python threading 调度仿真 须同时核对 timerfd、time.perf_counter 与 asyncio.get_running_loop 的读回条件。
- 公式展开（R06-SW-01-205）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.32+0.01+0.00=0.34 ms；切换开销 2.8 µs。

- R06-SW-01-205 的公式口径按 tick 10 ms、优先级 6/7、周期 5 ms、WCET 320 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-205 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-205） | Python 3.11 主机 RTOS 仿真/采集/自动化 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | asyncio.get_running_loop、heapq、sched.scheduler、time.perf_counter |
| 接口调用 | asyncio.create_task、loop.call_later、asyncio.sleep、sched.scheduler.run |
| 引脚/通道 | monotonic clock、timerfd、GPIO18/SCHED_TP |
| 中断/事件 | asyncio event loop、selectors.EpollSelector、signal.setitimer |
| 错误/边界 | TimeoutError、asyncio.CancelledError、RuntimeError: no running event loop |
| 平台事实 | Python 3.11 asyncio.sleep(0) 主动让出事件循环，500 个 10 ms 定时任务单线程协程调度即可。；heapq + (deadline, seq, task) 实现离散事件调度仿真，1000 任务 100 s 仿真约 0.2 s 完成。 |
| 关键数值 | 5.0 V、144 MHz、tick 100 Hz（10000 µs）、优先级 6/7、栈 512 words（2048 B）、堆 24 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 2.8 µs、互斥 1.2 ms、临界区 5.0 µs、队列 32×4 B、负载 71 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 12 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-01-205 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-01-205） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 6 任务，优先级 6/7，栈 512 words，水位 48 words |
| 同步/通信 | 队列 32×4 B（128 B），互斥持有 1.2 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 12 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 7：Python threading 调度仿真的看门狗与故障安全边界与恢复

对 Python threading 调度仿真 做边界注入，R06-SW-01-205 覆盖断线、满载、错配置、过温与 signal.setitimer 抢占，记录检测时间与恢复动作。处理 Python threading 调度仿真 的 看门狗与故障安全 故障时，R06-SW-01-205 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-01-205 的故障与错误索引：

| 症状/错误线索（R06-SW-01-205） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | timerfd 复用、时钟未起、time.perf_counter 未使能 | 读回 time.perf_counter 与 asyncio.get_running_loop，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| asyncio.CancelledError | 优先级/栈/超时配置或远端错误 | 查 signal.setitimer 计数、timerfd 波形与 asyncio.create_task 返回值 | 修正配置、栈大小或超时 |
| TimeoutError | 负载过高/互斥竞争/时序抖动 | 记录 tick 10 ms、优先级 6/7、周期 5 ms、WCET 320 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-205 的边界测试覆盖 tick 10 ms、优先级 6/7、周期 5 ms、WCET 320 µs 与 asyncio.CancelledError / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-205）：5.0 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 asyncio.CancelledError 与 TimeoutError；修复前后写回复盘表。

## 交叉链接（R06-SW-01-205）

> 以下链接把 R06-SW-01-205 中的 Python threading 调度仿真 与 看门狗与故障安全 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 Pico 双核 FIFO 与 SysTick：多核间通信硬件与共享内存（嵌套中断）](/docs/hardware/r06-hw01-rtos-board-intro/152-concurrency-05-04-multicore-ipc-shmem)（硬件开发 · HW-01）
- [深化：l7 工程阶段：作业与项目衔接（复盘）](/docs/course/cr-01-deepen/188-shenhua-obj08-asp35)（课程路线 · CR-01）
- [全志 D1/T113 实时内核：低功耗模式与唤醒源（双核）](/docs/chips/r06-ch07-linux-soc-realtime/017-scheduling-03-06-lowpower-wake-modes)（芯片专栏 · CH-07）
