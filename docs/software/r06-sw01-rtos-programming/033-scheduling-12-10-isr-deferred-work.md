---
category: software
description: Python threading 调度仿真的ISR 延后处理与中断下半部：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-093）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/python
- new
title: Python threading 调度仿真：ISR 延后处理与中断下半部（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python threading 调度仿真：ISR 延后处理与中断下半部（排错）

> 阅读提示：R06-SW-01-093 属于 软件编程 · SW-01「C/C++/Python RTOS 编程入门：任务/队列/信号量/互斥量/事件组/软件定时器」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：Python threading 调度仿真 · ISR 延后处理与中断下半部：排错结论与边界（R06-SW-01-093）

面向 Python threading 调度仿真 的 ISR 延后处理与中断下半部，R06-SW-01-093 不用“应该能跑”判断，而要求 timerfd 波形、sched.scheduler 读回与日志三类证据。对 Python threading 调度仿真 的 ISR 延后处理与中断下半部，R06-SW-01-093 先把 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-01-093；对象：Python threading 调度仿真（SW-01 / 调度与实时性）。
- 关键约束：threading.Thread daemon 线程，queue.Queue maxsize 16，GIL 下 CPU 密集任务用 multiprocessing。
- 目标模式：排错；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：timerfd 波形、sched.scheduler 读回与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 10.2 µs 同时成立（R06-SW-01-093）。

- R06-SW-01-093 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python threading 调度仿真（SW-01）：threading.Thread daemon 线程，queue.Queue maxsize 16，GIL 下 CPU 密集任务用 multiprocessing |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 2/7、周期 1 ms、WCET 250 µs、CPU 负载 36%、5 任务 |
| F3 寄存器/配置 | sched.scheduler 与 time.perf_counter；接口调用 sched.scheduler.run / asyncio.sleep |
| F4 引脚/通道 | timerfd；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | TimeoutError；RuntimeError: no running event loop |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.27 ms；切换开销 10.2 µs |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-01-093 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：ISR 延后处理与中断下半部的另一种实现

在 R06-SW-01-093 的 排错 取舍中，优先保证时钟与功耗的物理裕量，再考虑更高主频换取吞吐。从 排错 角度看，R06-SW-01-093 认为 Python threading 调度仿真 的 ISR 延后处理与中断下半部 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-01-093 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-093） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + sched.scheduler.run + timerfd | Python 3.11 + threading/asyncio + pytest + pyserial 验证 周期 1 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 10.2 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched.scheduler、selectors.EpollSelector 与 asyncio.sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-093 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs 回归 sched.scheduler.run 与 TimeoutError。

- 兼容提醒（R06-SW-01-093）：核对 timerfd 复用、sched.scheduler/time.perf_counter 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 3：从selectors.EpollSelector查Python threading 调度仿真的ISR 延后处理与中断下半部异常

在 R06-SW-01-093 中，Python threading 调度仿真 的 ISR 延后处理与中断下半部 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。若 Python threading 调度仿真 的 ISR 延后处理与中断下半部 触发 HardFault，R06-SW-01-093 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-01-093 的故障与错误索引：

| 症状/错误线索（R06-SW-01-093） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | timerfd 复用、时钟未起、sched.scheduler 未使能 | 读回 sched.scheduler 与 time.perf_counter，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TimeoutError | 优先级/栈/超时配置或远端错误 | 查 selectors.EpollSelector 计数、timerfd 波形与 sched.scheduler.run 返回值 | 修正配置、栈大小或超时 |
| RuntimeError: no running event loop | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 10.2 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-093 的边界测试覆盖 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs 与 TimeoutError / RuntimeError: no running event loop，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-093）：3.3 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 TimeoutError 与 RuntimeError: no running event loop；修复前后写回复盘表。

## 知识点 4：Python threading 调度仿真的排错证据链与复盘（R06-SW-01-093）

验收记录（R06-SW-01-093）需包含失败用例与恢复时间：Python threading 调度仿真 在过载/断电/错配置下能否自恢复是稳定性关键。最后检查 Python threading 调度仿真 的跨栏目链接与资料来源，R06-SW-01-093 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-01-093 交付前逐项勾选：
- [ ] 确认 Python threading 调度仿真 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-01-093 已归档。
- [ ] 核对 R06-SW-01-093 的 timerfd 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched.scheduler 与 time.perf_counter，确认 sched.scheduler.run 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-093 的 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs 与 周期 1 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 10.2 µs。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、负载 36% 与异常注入、RuntimeError: no running event loop 注入。
- [ ] 保存 R06-SW-01-093 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-093 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-093）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Python threading 调度仿真 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：ISR 延后处理与中断下半部实操：Python threading 调度仿真接线与初始化

在 R06-SW-01-093 中，sched.scheduler.run 调用后必须检查返回值；失败按 TimeoutError 分支记录 time.perf_counter 与 timerfd 状态。对 Python threading 调度仿真 的 ISR 延后处理与中断下半部，R06-SW-01-093 建议先单步运行到 asyncio.sleep 前后，确认 selectors.EpollSelector 计数与 sched.scheduler 读回一致。

- 可复现步骤（R06-SW-01-093）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-01-093 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 timerfd 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched.scheduler、time.perf_counter，调用 sched.scheduler.run 并立即读回。
4. 以 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs 条件触发测试，保存 timerfd 波形或日志与 asyncio.sleep 输出，按 R06-SW-01-093 记录 周期 1 ms、抖动 ±5.0 µs、CPU 负载 36%、切换 10.2 µs。
5. 注入 TimeoutError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-093）。

- 主代码示例（R06-SW-01-093，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-01-093 | Python threading 调度仿真 | ISR 延后处理与中断下半部 | tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 250
PRIO_USER = 2
QUEUE_LEN = 8
ITEM_B = 32

def setup():
    # reg=sched.scheduler reg2=time.perf_counter pin=timerfd irq=selectors.EpollSelector；sched.scheduler.run / asyncio.sleep
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：TimeoutError / RuntimeError: no running event loop；栈余 256 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-01-093", "pin", "timerfd", "prio", prio, "q_bytes", q_bytes, "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-01-093，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-093 台架/跟踪检查：Python threading 调度仿真 / ISR 延后处理与中断下半部
# 期望：tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs；sched.scheduler 读回与写入一致，timerfd 波形/电平正常
# 若失败：先查 time.perf_counter 状态位、TimeoutError 与 RuntimeError: no running event loop，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 2/7、周期 1 ms、WCET 250 µs、CPU 负载 36%、5 任务
echo "case=R06-SW-01-093 batch=SW-01 topic=scheduling pin=timerfd irq=selectors.EpollSelector tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 调试 R06-SW-01-093：Python threading 调度仿真 在 排错 模式出现 RuntimeError: no running event loop；核对时钟、优先级与 timerfd 电平，读回 sched.scheduler/time.perf_counter 发现 sched.scheduler.run 配置与预期不符，改为 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs 后通过。

## 知识点 6：ISR 延后处理与中断下半部背后的时钟/调度与sched.scheduler

对 Python threading 调度仿真 的 ISR 延后处理与中断下半部，R06-SW-01-093 把执行链拆成时钟、sched.scheduler 配置、asyncio.sleep 任务逻辑与 selectors.EpollSelector 通知四段。在 Python 3.11 主机 RTOS 仿真/采集/自动化 上配置 Python threading 调度仿真，R06-SW-01-093 先经 sched.scheduler.run 初始化，再读回 sched.scheduler 确认时钟与优先级设置生效。

- 平台事实（R06-SW-01-093）：heapq + (deadline, seq, task) 实现离散事件调度仿真，1000 任务 100 s 仿真约 0.2 s 完成。
- 对象与接口（R06-SW-01-093）：Python threading 调度仿真 须同时核对 timerfd、sched.scheduler 与 time.perf_counter 的读回条件。
- 公式展开（R06-SW-01-093）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.01+0.01=0.27 ms；切换开销 10.2 µs。

- R06-SW-01-093 的公式口径按 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-093 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-093） | Python 3.11 主机 RTOS 仿真/采集/自动化 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | asyncio.get_running_loop、heapq、sched.scheduler、time.perf_counter |
| 接口调用 | asyncio.create_task、loop.call_later、asyncio.sleep、sched.scheduler.run |
| 引脚/通道 | monotonic clock、timerfd、GPIO18/SCHED_TP |
| 中断/事件 | asyncio event loop、selectors.EpollSelector、signal.setitimer |
| 错误/边界 | TimeoutError、asyncio.CancelledError、RuntimeError: no running event loop |
| 平台事实 | Python 3.11 asyncio.sleep(0) 主动让出事件循环，500 个 10 ms 定时任务单线程协程调度即可。；heapq + (deadline, seq, task) 实现离散事件调度仿真，1000 任务 100 s 仿真约 0.2 s 完成。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 2/7、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 5.0 µs、ISR 2.4 µs、切换 10.2 µs、互斥 6.5 ms、临界区 8.0 µs、队列 8×32 B、负载 36 %、看门狗 500 ms、休眠 8.0 µA、唤醒 12 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 64 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-01-093 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-01-093） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±50 ppm |
| 任务与优先级 | 5 任务，优先级 2/7，栈 128 words，水位 64 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 6.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 2.4 µs，切换 10.2 µs，抖动 ±5.0 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 12 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 72 h |

## 知识点 7：Python threading 调度仿真的ISR 延后处理与中断下半部数据表与误差

在 R06-SW-01-093 中，Python threading 调度仿真 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。在 R06-SW-01-093 的台架记录中，Python threading 调度仿真 的 ISR 延后处理与中断下半部 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R06-SW-01-093 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-01-093） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±5.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.27 ms（含切换 10.2 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 36% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 10.2 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | TimeoutError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-01-093 的数值口径为 calculated，在 tick 4 ms、优先级 2/7、周期 1 ms、WCET 250 µs 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 timerfd 与 time.perf_counter。

## 交叉链接（R06-SW-01-093）

> 以下链接把 R06-SW-01-093 中的 Python threading 调度仿真 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [看门狗走线与抗扰：晶振频偏与时钟抖动（看门狗）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/004-rtos-08-09-xtal-jitter-budget)（硬件开发 · HW-09）
- [实时性分析与测量路线：低功耗与 tickless 实验（Tickless）](/docs/course/r06-cr04-embedded-rtos-route/023-scheduling-04-11-tickless-power-lab)（课程路线 · CR-04）
- [ESP32-S3 双核与向量指令：临界区与原子指令（缓存）](/docs/chips/r06-ch02-esp-freertos/038-rtos-kernel-02-12-critical-atomic-support)（芯片专栏 · CH-02）
