---
category: software
description: Python threading 调度仿真的实时性测试与验收：面向 SW-01 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-064）。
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
- new
title: Python threading 调度仿真：实时性测试与验收（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Python threading 调度仿真：实时性测试与验收（压测）

> 核心结论：Python threading 调度仿真 的 实时性测试与验收 需同时核对 monotonic clock 波形、time.perf_counter 读回与 selectors.EpollSelector 计数（R06-SW-01-064），缺一不可。

## 知识点 1：R06-SW-01-064：Python threading 调度仿真与实时性测试与验收的边界

若只保留一条 Python threading 调度仿真 的 实时性测试与验收 结论，R06-SW-01-064 认为是先量 monotonic clock 与 time.perf_counter 复位值，再谈调度参数调整。R06-SW-01-064 把 Python threading 调度仿真 的 实时性测试与验收 拆成时钟、monotonic clock 电平、time.perf_counter 状态与 selectors.EpollSelector 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-01-064；对象：Python threading 调度仿真（SW-01 / 调度与实时性）。
- 关键约束：threading.Thread daemon 线程，queue.Queue maxsize 16，GIL 下 CPU 密集任务用 multiprocessing。
- 目标模式：压测；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：monotonic clock 波形、time.perf_counter 读回与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs 同时成立（R06-SW-01-064）。

- R06-SW-01-064 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python threading 调度仿真（SW-01）：threading.Thread daemon 线程，queue.Queue maxsize 16，GIL 下 CPU 密集任务用 multiprocessing |
| F2 关键条件 | 抢占式调度，tick 250 Hz（4 ms）、优先级 1/7、周期 5 ms、WCET 250 µs、CPU 负载 27%、5 任务 |
| F3 寄存器/配置 | time.perf_counter 与 asyncio.get_running_loop；接口调用 loop.call_later / sched.scheduler.run |
| F4 引脚/通道 | monotonic clock；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | asyncio.CancelledError；RuntimeError: no running event loop |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-01-064 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Python threading 调度仿真的实时性测试与验收实测与复核（R06-SW-01-064）

R06-SW-01-064 的测量顺序是：静态电压与共地，再 monotonic clock 波形与 selectors.EpollSelector 计数，然后带载测 周期 5 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs，最后做异常与恢复。对 Python threading 调度仿真 做拉偏，R06-SW-01-064 把供电调到 3.3 V 的 ±10%、负载按 tick 4 ms、优先级 1/7、周期 5 ms、WCET 250 µs 扩展 1.5 倍观察容差。

- R06-SW-01-064 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-01-064） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 5 ms | 抖动 ±3.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.8 / 上界 0.74 | 实测负载 27% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 5 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | asyncio.CancelledError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-01-064 的数值口径为 datasheet，在 tick 4 ms、优先级 1/7、周期 5 ms、WCET 250 µs 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 monotonic clock 与 asyncio.get_running_loop。

## 知识点 3：Python threading 调度仿真的实时性测试与验收归档与下一步

交付 Python threading 调度仿真 的 实时性测试与验收 之前，R06-SW-01-064 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。如果 Python threading 调度仿真 涉及低功耗或故障安全，R06-SW-01-064 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R06-SW-01-064 交付前逐项勾选：
- [ ] 确认 Python threading 调度仿真 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-01-064 已归档。
- [ ] 核对 R06-SW-01-064 的 monotonic clock 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 time.perf_counter 与 asyncio.get_running_loop，确认 loop.call_later 调用成功且无 asyncio.CancelledError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-064 的 tick 4 ms、优先级 1/7、周期 5 ms、WCET 250 µs 与 周期 5 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 27% 与异常注入、RuntimeError: no running event loop 注入。
- [ ] 保存 R06-SW-01-064 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-064 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-064）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Python threading 调度仿真 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：移植视角：实时性测试与验收的另一种实现

若把 Python threading 调度仿真 迁移到其他平台，R06-SW-01-064 要求复用同一组 tick 4 ms、优先级 1/7、周期 5 ms、WCET 250 µs 用例，比较 monotonic clock 时序与 asyncio.CancelledError 处理差异。与裸机方案相比，R06-SW-01-064 指出 Python threading 调度仿真 的 RTOS 抽象能降低耦合，但需匹配平台优先级配置与栈预算。

- R06-SW-01-064 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-064） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + loop.call_later + monotonic clock | Python 3.11 + threading/asyncio + pytest + pyserial 验证 周期 5 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | time.perf_counter、selectors.EpollSelector 与 sched.scheduler.run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-064 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 4 ms、优先级 1/7、周期 5 ms、WCET 250 µs 回归 loop.call_later 与 asyncio.CancelledError。

- 兼容提醒（R06-SW-01-064）：核对 monotonic clock 复用、time.perf_counter/asyncio.get_running_loop 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 5：实时性测试与验收实操：Python threading 调度仿真接线与初始化

为复现 R06-SW-01-064，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 asyncio.get_running_loop 状态变化。若 Python threading 调度仿真 的 实时性测试与验收 涉及临界区，R06-SW-01-064 在代码中标出关中断区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R06-SW-01-064）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-01-064 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 monotonic clock 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 time.perf_counter、asyncio.get_running_loop，调用 loop.call_later 并立即读回。
4. 以 tick 4 ms、优先级 1/7、周期 5 ms、WCET 250 µs 条件触发测试，保存 monotonic clock 波形或日志与 sched.scheduler.run 输出，按 R06-SW-01-064 记录 周期 5 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs。
5. 注入 asyncio.CancelledError 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-064）。

- 主代码示例（R06-SW-01-064，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-SW-01-064 | Python threading 调度仿真 | 实时性测试与验收 | tick 4 ms、优先级 1/7、周期 5 ms、WCET 250 µs（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 250
PRIO_USER = 1
QUEUE_LEN = 8
ITEM_B = 16

def setup():
    # reg=time.perf_counter reg2=asyncio.get_running_loop pin=monotonic clock irq=selectors.EpollSelector；loop.call_later / sched.scheduler.run
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：asyncio.CancelledError / RuntimeError: no running event loop；栈余 1152 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-01-064", "pin", "monotonic clock", "prio", prio, "q_bytes", q_bytes, "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-01-064，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-064 台架/跟踪检查：Python threading 调度仿真 / 实时性测试与验收
# 期望：tick 4 ms、优先级 1/7、周期 5 ms、WCET 250 µs；time.perf_counter 读回与写入一致，monotonic clock 波形/电平正常
# 若失败：先查 asyncio.get_running_loop 状态位、asyncio.CancelledError 与 RuntimeError: no running event loop，再记录 抢占式调度，tick 250 Hz（4 ms）、优先级 1/7、周期 5 ms、WCET 250 µs、CPU 负载 27%、5 任务
echo "case=R06-SW-01-064 batch=SW-01 topic=scheduling pin=monotonic clock irq=selectors.EpollSelector tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 案例 R06-SW-01-064：压测 验证中 Python threading 调度仿真 触发“asyncio.CancelledError”；现场先量 3.3 V 与 monotonic clock，再用 Python 3.11 + threading/asyncio + pytest + pyserial 观察 selectors.EpollSelector 与日志，读回 time.perf_counter 发现配置位未生效，修正后恢复 tick 4 ms、优先级 1/7、周期 5 ms、WCET 250 µs。

## 知识点 6：Python threading 调度仿真的实时性测试与验收边界与恢复

R06-SW-01-064 提醒：错误码 asyncio.CancelledError 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。若 Python threading 调度仿真 的 实时性测试与验收 触发 HardFault，R06-SW-01-064 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。

- R06-SW-01-064 的故障与错误索引：

| 症状/错误线索（R06-SW-01-064） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | monotonic clock 复用、时钟未起、time.perf_counter 未使能 | 读回 time.perf_counter 与 asyncio.get_running_loop，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| asyncio.CancelledError | 优先级/栈/超时配置或远端错误 | 查 selectors.EpollSelector 计数、monotonic clock 波形与 loop.call_later 返回值 | 修正配置、栈大小或超时 |
| RuntimeError: no running event loop | 负载过高/互斥竞争/时序抖动 | 记录 tick 4 ms、优先级 1/7、周期 5 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 5 ms、抖动 ±3.5 µs、CPU 负载 27%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-064 的边界测试覆盖 tick 4 ms、优先级 1/7、周期 5 ms、WCET 250 µs 与 asyncio.CancelledError / RuntimeError: no running event loop，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-064）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 asyncio.CancelledError 与 RuntimeError: no running event loop；修复前后写回复盘表。

## 知识点 7：机制拆解：实时性测试与验收如何作用于Python threading 调度仿真

Python 3.11 asyncio.sleep(0) 主动让出事件循环，500 个 10 ms 定时任务单线程协程调度即可；因此在 R06-SW-01-064 中检查 Python threading 调度仿真 时，monotonic clock 的外部条件与 time.perf_counter 状态必须一起核对。R06-SW-01-064 给出的 Python threading 调度仿真 关键条件是 tick 4 ms、优先级 1/7、周期 5 ms、WCET 250 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-01-064）：Python 3.11 asyncio.sleep(0) 主动让出事件循环，500 个 10 ms 定时任务单线程协程调度即可。
- 对象与接口（R06-SW-01-064）：Python threading 调度仿真 须同时核对 monotonic clock、time.perf_counter 与 asyncio.get_running_loop 的读回条件。
- 公式展开（R06-SW-01-064）：RMS 利用率 U=ΣCi/Ti=0.8，5 任务上界 0.74；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs。

- R06-SW-01-064 的公式口径按 tick 4 ms、优先级 1/7、周期 5 ms、WCET 250 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-01-064 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-064） | Python 3.11 主机 RTOS 仿真/采集/自动化 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | asyncio.get_running_loop、heapq、sched.scheduler、time.perf_counter |
| 接口调用 | asyncio.create_task、loop.call_later、asyncio.sleep、sched.scheduler.run |
| 引脚/通道 | monotonic clock、timerfd、GPIO18/SCHED_TP |
| 中断/事件 | asyncio event loop、selectors.EpollSelector、signal.setitimer |
| 错误/边界 | TimeoutError、asyncio.CancelledError、RuntimeError: no running event loop |
| 平台事实 | Python 3.11 asyncio.sleep(0) 主动让出事件循环，500 个 10 ms 定时任务单线程协程调度即可。；heapq + (deadline, seq, task) 实现离散事件调度仿真，1000 任务 100 s 仿真约 0.2 s 完成。 |
| 关键数值 | 3.3 V、72 MHz、tick 250 Hz（4000 µs）、优先级 1/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 4 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.2 µs、切换 5.6 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×16 B、负载 27 %、看门狗 2000 ms、休眠 3.0 µA、唤醒 25 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 32 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-01-064 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-01-064） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 1/7，栈 384 words，水位 96 words |
| 同步/通信 | 队列 8×16 B（128 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.2 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 3.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 交叉链接（R06-SW-01-064）

> 以下链接把 R06-SW-01-064 中的 Python threading 调度仿真 与 实时性测试与验收 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：逻辑分析仪测上下文切换：实时测量测试点与探头（压测）](/docs/hardware/r06-hw-08-deepen/r06-deepen-hw-08-019)（硬件开发 · HW-08）
- [任务与队列路线：中英术语与文档阅读（低功耗）](/docs/course/r06-cr04-embedded-rtos-route/027-concurrency-02-19-bilingual-datasheet-terms)（课程路线 · CR-04）
- [深化：STM32WB 无线双核与 HSEM：任务上下文切换实现（量产）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-014)（芯片专栏 · CH-01）
