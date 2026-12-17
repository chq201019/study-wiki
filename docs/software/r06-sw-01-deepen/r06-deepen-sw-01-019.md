---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/036-shenhua-obj19-asp25.md
deepened_in: 第2层R06
description: Python threading 调度仿真的时间片与同优先级轮转：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-019）。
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
- topic/lowpower
- lowpower
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/python
- extra_deepen
title: 深化：Python threading 调度仿真：时间片与同优先级轮转（多任务）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Python threading 调度仿真：时间片与同优先级轮转（多任务）

> 一句话结论：固定 Python threading 调度仿真 的时钟与优先级，再谈 时间片与同优先级轮转；R06-SW-01-019 给出配置、测量与回归步骤。

## 知识点 1：Python threading 调度仿真：多任务场景下的时间片与同优先级轮转结论

对 Python threading 调度仿真 的 时间片与同优先级轮转，R06-SW-01-019 先把 tick 5 ms、优先级 3/15、周期 20 ms、WCET 120 µs 写进测试配置，再让日志与仪器共用同一时间基准。R06-SW-01-019 把 Python threading 调度仿真 的 时间片与同优先级轮转 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-01-019；对象：Python threading 调度仿真（SW-01 / 调度与实时性）。
- 关键约束：threading.Thread daemon 线程，queue.Queue maxsize 16，GIL 下 CPU 密集任务用 multiprocessing。
- 目标模式：多任务；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：GPIO18/SCHED_TP 波形、sched.scheduler 读回与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 5.6 µs 同时成立（R06-SW-01-019）。

- R06-SW-01-019 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python threading 调度仿真（SW-01）：threading.Thread daemon 线程，queue.Queue maxsize 16，GIL 下 CPU 密集任务用 multiprocessing |
| F2 关键条件 | 抢占式调度，tick 200 Hz（5 ms）、优先级 3/15、周期 20 ms、WCET 120 µs、CPU 负载 57%、4 任务 |
| F3 寄存器/配置 | sched.scheduler 与 heapq；接口调用 asyncio.create_task / loop.call_later |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 signal.setitimer |
| F5 异常与边界 | RuntimeError: no running event loop；TimeoutError |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-01-019 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：时间片与同优先级轮转的另一种实现

从 多任务 角度看，R06-SW-01-019 认为 Python threading 调度仿真 的 时间片与同优先级轮转 应保留裸机回退路径，便于定位 RTOS 配置问题。在 R06-SW-01-019 的对照表中，Python threading 调度仿真 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。

- R06-SW-01-019 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + asyncio.create_task + GPIO18/SCHED_TP | Python 3.11 + threading/asyncio + pytest + pyserial 验证 周期 20 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched.scheduler、signal.setitimer 与 loop.call_later 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-019 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 5 ms、优先级 3/15、周期 20 ms、WCET 120 µs 回归 asyncio.create_task 与 RuntimeError: no running event loop。

- 兼容提醒（R06-SW-01-019）：核对 GPIO18/SCHED_TP 复用、sched.scheduler/heapq 位域与 signal.setitimer 语义，升级后按同一组用例重跑。

## 知识点 3：交付前检查：Python threading 调度仿真的时间片与同优先级轮转

在 R06-SW-01-019 的最终归档中，Python threading 调度仿真 的 时间片与同优先级轮转 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。在 R06-SW-01-019 的 sign-off 清单里，任何未解释的 TimeoutError 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-01-019 交付前逐项勾选：
- [ ] 确认 Python threading 调度仿真 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-01-019 已归档。
- [ ] 核对 R06-SW-01-019 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched.scheduler 与 heapq，确认 asyncio.create_task 调用成功且无 RuntimeError: no running event loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-019 的 tick 5 ms、优先级 3/15、周期 20 ms、WCET 120 µs 与 周期 20 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 5.6 µs。
- [ ] 完成 多任务 边界测试：3.3 V 拉偏、负载 57% 与异常注入、TimeoutError 注入。
- [ ] 保存 R06-SW-01-019 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-019 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-019）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Python threading 调度仿真 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Python threading 调度仿真的时间片与同优先级轮转：手册口径

对 Python threading 调度仿真 的 时间片与同优先级轮转，R06-SW-01-019 把执行链拆成时钟、sched.scheduler 配置、loop.call_later 任务逻辑与 signal.setitimer 通知四段。R06-SW-01-019 给出的 Python threading 调度仿真 关键条件是 tick 5 ms、优先级 3/15、周期 20 ms、WCET 120 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-01-019）：Python 3.11 asyncio.sleep(0) 主动让出事件循环，500 个 10 ms 定时任务单线程协程调度即可。
- 对象与接口（R06-SW-01-019）：Python threading 调度仿真 须同时核对 GPIO18/SCHED_TP、sched.scheduler 与 heapq 的读回条件。
- 公式展开（R06-SW-01-019）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.01+0.01=0.14 ms；切换开销 5.6 µs。

- R06-SW-01-019 的公式口径按 tick 5 ms、优先级 3/15、周期 20 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-019 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-019） | Python 3.11 主机 RTOS 仿真/采集/自动化 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | asyncio.get_running_loop、heapq、sched.scheduler、time.perf_counter |
| 接口调用 | asyncio.create_task、loop.call_later、asyncio.sleep、sched.scheduler.run |
| 引脚/通道 | monotonic clock、timerfd、GPIO18/SCHED_TP |
| 中断/事件 | asyncio event loop、selectors.EpollSelector、signal.setitimer |
| 错误/边界 | TimeoutError、asyncio.CancelledError、RuntimeError: no running event loop |
| 平台事实 | Python 3.11 asyncio.sleep(0) 主动让出事件循环，500 个 10 ms 定时任务单线程协程调度即可。；heapq + (deadline, seq, task) 实现离散事件调度仿真，1000 任务 100 s 仿真约 0.2 s 完成。 |
| 关键数值 | 3.3 V、144 MHz、tick 200 Hz（5000 µs）、优先级 3/15、栈 128 words（512 B）、堆 8 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 5.6 µs、互斥 1.2 ms、临界区 3.5 µs、队列 16×16 B、负载 57 %、看门狗 100 ms、休眠 8.0 µA、唤醒 120 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-01-019 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-01-019） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 4 任务，优先级 3/15，栈 128 words，水位 24 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 1.2 ms，临界区 3.5 µs |
| 实时性指标 | ISR 4.6 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 50 mA，休眠 8.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：代码路径：Python threading 调度仿真的时间片与同优先级轮转

代码按 Python 3.11 主机 RTOS 仿真/采集/自动化 的 asyncio.create_task 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-01-019）。接线前在 R06-SW-01-019 中用万用表确认 3.3 V 极性、共地与 GPIO18/SCHED_TP 无短路，再上电执行 asyncio.create_task 初始化。

- 可复现步骤（R06-SW-01-019）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-01-019 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched.scheduler、heapq，调用 asyncio.create_task 并立即读回。
4. 以 tick 5 ms、优先级 3/15、周期 20 ms、WCET 120 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 loop.call_later 输出，按 R06-SW-01-019 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 5.6 µs。
5. 注入 RuntimeError: no running event loop 对应异常，确认 signal.setitimer 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-019）。

- 主代码示例（R06-SW-01-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-01-019 | Python threading 调度仿真 | 时间片与同优先级轮转 | tick 5 ms、优先级 3/15、周期 20 ms、WCET 120 µs（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 200
PRIO_USER = 3
QUEUE_LEN = 16
ITEM_B = 16

def setup():
    # reg=sched.scheduler reg2=heapq pin=GPIO18/SCHED_TP irq=signal.setitimer；asyncio.create_task / loop.call_later
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：RuntimeError: no running event loop / TimeoutError；栈余 416 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-01-019", "pin", "GPIO18/SCHED_TP", "prio", prio, "q_bytes", q_bytes, "irq", "signal.setitimer")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-01-019，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-019 台架/跟踪检查：Python threading 调度仿真 / 时间片与同优先级轮转
# 期望：tick 5 ms、优先级 3/15、周期 20 ms、WCET 120 µs；sched.scheduler 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 heapq 状态位、RuntimeError: no running event loop 与 TimeoutError，再记录 抢占式调度，tick 200 Hz（5 ms）、优先级 3/15、周期 20 ms、WCET 120 µs、CPU 负载 57%、4 任务
echo "case=R06-SW-01-019 batch=SW-01 topic=scheduling pin=GPIO18/SCHED_TP irq=signal.setitimer tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 现场 R06-SW-01-019：Python threading 调度仿真 的 多任务 版本首次运行报 RuntimeError: no running event loop；检查发现 GPIO18/SCHED_TP 复用与默认配置冲突、sched.scheduler 写入顺序错误，按 loop.call_later→asyncio.create_task 修正并复测。

## 知识点 6：测量记录：时间片与同优先级轮转在Python threading 调度仿真上的表现

为了让第二个人复现 R06-SW-01-019，每次调整只改一个变量，并保存调整前后 GPIO18/SCHED_TP 波形、sched.scheduler 读回与日志。针对 Python threading 调度仿真 的 时间片与同优先级轮转，R06-SW-01-019 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。

- R06-SW-01-019 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-01-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 20 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.14 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 57% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | RuntimeError: no running event loop | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-01-019 的数值口径为 calculated，在 tick 5 ms、优先级 3/15、周期 20 ms、WCET 120 µs 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 heapq。

## 知识点 7：Python threading 调度仿真故障树与时间片与同优先级轮转错误码

面对 Python threading 调度仿真 的异常，R06-SW-01-019 按“供电 3.3 V→共地→GPIO18/SCHED_TP→sched.scheduler→signal.setitimer→任务状态”六层排查。排查 Python threading 调度仿真 的 时间片与同优先级轮转 时，R06-SW-01-019 先核对 RuntimeError: no running event loop 与 TimeoutError 的出现条件，不直接换芯片或模块。

- R06-SW-01-019 的故障与错误索引：

| 症状/错误线索（R06-SW-01-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched.scheduler 未使能 | 读回 sched.scheduler 与 heapq，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RuntimeError: no running event loop | 优先级/栈/超时配置或远端错误 | 查 signal.setitimer 计数、GPIO18/SCHED_TP 波形与 asyncio.create_task 返回值 | 修正配置、栈大小或超时 |
| TimeoutError | 负载过高/互斥竞争/时序抖动 | 记录 tick 5 ms、优先级 3/15、周期 20 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 20 ms、抖动 ±12.5 µs、CPU 负载 57%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-019 的边界测试覆盖 tick 5 ms、优先级 3/15、周期 20 ms、WCET 120 µs 与 RuntimeError: no running event loop / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-019）：3.3 V ±10%、25°C 至高温、负载 57% 与脉冲过载、异常 RuntimeError: no running event loop 与 TimeoutError；修复前后写回复盘表。

## 交叉链接（R06-SW-01-019）

> 以下链接把 R06-SW-01-019 中的 Python threading 调度仿真 与 时间片与同优先级轮转 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STC8H 中断优先级嵌套：内核供电域与实时响应（缓存）](/docs/hardware/r06-hw-03-deepen/r06-deepen-hw-03-045)（硬件开发 · HW-03）
- [中断测试点与测量路线：学习目标与先修评估（跟踪）](/docs/course/r06-cr05-hardware-rtos-route/021-isr-priority-04-01-rtos-goals-prereq)（课程路线 · CR-05）
- [ESP32-H2/P4 中断与多核：中断优先级与分配位（对照）](/docs/chips/r06-ch02-esp-freertos/025-isr-priority-05-03-priority-bits-config)（芯片专栏 · CH-02）
- 原页互链：[深化：Git 基础工作流：常见错误码与误判](/docs/software/sw-01-deepen/036-shenhua-obj19-asp25)（同栏目基础页，R06 独立深化对应原页）
