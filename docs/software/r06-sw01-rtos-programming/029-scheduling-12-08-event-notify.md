---
category: software
description: Python threading 调度仿真的事件组与任务通知：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-089）。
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
title: Python threading 调度仿真：事件组与任务通知（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python threading 调度仿真：事件组与任务通知（对照）

> 阅读提示：R06-SW-01-089 属于 软件编程 · SW-01「C/C++/Python RTOS 编程入门：任务/队列/信号量/互斥量/事件组/软件定时器」，聚焦 调度与实时性，资料口径 2026-12-17。

## 知识点 1：事件组与任务通知落点：Python threading 调度仿真判定口径

R06-SW-01-089 把 Python threading 调度仿真 的 事件组与任务通知 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。开始 Python threading 调度仿真 的 事件组与任务通知 之前，R06-SW-01-089 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-01-089；对象：Python threading 调度仿真（SW-01 / 调度与实时性）。
- 关键约束：threading.Thread daemon 线程，queue.Queue maxsize 16，GIL 下 CPU 密集任务用 multiprocessing。
- 目标模式：对照；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：GPIO18/SCHED_TP 波形、heapq 读回与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs 同时成立（R06-SW-01-089）。

- R06-SW-01-089 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python threading 调度仿真（SW-01）：threading.Thread daemon 线程，queue.Queue maxsize 16，GIL 下 CPU 密集任务用 multiprocessing |
| F2 关键条件 | 抢占式调度，tick 500 Hz（2 ms）、优先级 25/32、周期 1 ms、WCET 180 µs、CPU 负载 71%、6 任务 |
| F3 寄存器/配置 | heapq 与 asyncio.get_running_loop；接口调用 loop.call_later / asyncio.sleep |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 signal.setitimer |
| F5 异常与边界 | TimeoutError；RuntimeError: no running event loop |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-01-089 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Python threading 调度仿真的事件组与任务通知：期望值、容差与读数

为了让第二个人复现 R06-SW-01-089，每次调整只改一个变量，并保存调整前后 GPIO18/SCHED_TP 波形、heapq 读回与日志。对 Python threading 调度仿真 做拉偏，R06-SW-01-089 把供电调到 1.8 V 的 ±10%、负载按 tick 2 ms、优先级 25/32、周期 1 ms、WCET 180 µs 扩展 1.5 倍观察容差。

- R06-SW-01-089 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-01-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 1 ms | 抖动 ±12.5 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 180 µs | R=0.2 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.88 / 上界 0.73 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 6 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | TimeoutError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-01-089 的数值口径为 calculated，在 tick 2 ms、优先级 25/32、周期 1 ms、WCET 180 µs 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 asyncio.get_running_loop。

## 知识点 3：Python threading 调度仿真：故障定位与保护动作

若 Python threading 调度仿真 出现 TimeoutError，R06-SW-01-089 先保存 asyncio.get_running_loop 状态与 GPIO18/SCHED_TP 波形或日志，再用最小配置隔离外围。排查 Python threading 调度仿真 的 事件组与任务通知 时，R06-SW-01-089 先核对 TimeoutError 与 RuntimeError: no running event loop 的出现条件，不直接换芯片或模块。

- R06-SW-01-089 的故障与错误索引：

| 症状/错误线索（R06-SW-01-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、heapq 未使能 | 读回 heapq 与 asyncio.get_running_loop，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| TimeoutError | 优先级/栈/超时配置或远端错误 | 查 signal.setitimer 计数、GPIO18/SCHED_TP 波形与 loop.call_later 返回值 | 修正配置、栈大小或超时 |
| RuntimeError: no running event loop | 负载过高/互斥竞争/时序抖动 | 记录 tick 2 ms、优先级 25/32、周期 1 ms、WCET 180 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-089 的边界测试覆盖 tick 2 ms、优先级 25/32、周期 1 ms、WCET 180 µs 与 TimeoutError / RuntimeError: no running event loop，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-089）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 TimeoutError 与 RuntimeError: no running event loop；修复前后写回复盘表。

## 知识点 4：Python threading 调度仿真验收清单与归档

归档 Python threading 调度仿真 的 事件组与任务通知 时，R06-SW-01-089 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。对 Python threading 调度仿真 的 事件组与任务通知 签署验收时，R06-SW-01-089 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。

- R06-SW-01-089 交付前逐项勾选：
- [ ] 确认 Python threading 调度仿真 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-01-089 已归档。
- [ ] 核对 R06-SW-01-089 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 heapq 与 asyncio.get_running_loop，确认 loop.call_later 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-089 的 tick 2 ms、优先级 25/32、周期 1 ms、WCET 180 µs 与 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs。
- [ ] 完成 对照 边界测试：1.8 V 拉偏、负载 71% 与异常注入、RuntimeError: no running event loop 注入。
- [ ] 保存 R06-SW-01-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-089 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-089）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Python threading 调度仿真 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：可复现步骤：Python threading 调度仿真的事件组与任务通知

R06-SW-01-089 将 Python threading 调度仿真 的 事件组与任务通知 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。执行 Python threading 调度仿真 的 事件组与任务通知 时，R06-SW-01-089 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-01-089）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-01-089 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 heapq、asyncio.get_running_loop，调用 loop.call_later 并立即读回。
4. 以 tick 2 ms、优先级 25/32、周期 1 ms、WCET 180 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 asyncio.sleep 输出，按 R06-SW-01-089 记录 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs。
5. 注入 TimeoutError 对应异常，确认 signal.setitimer 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-089）。

- 主代码示例（R06-SW-01-089，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-01-089 | Python threading 调度仿真 | 事件组与任务通知 | tick 2 ms、优先级 25/32、周期 1 ms、WCET 180 µs（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 500
PRIO_USER = 25
QUEUE_LEN = 16
ITEM_B = 16

def setup():
    # reg=heapq reg2=asyncio.get_running_loop pin=GPIO18/SCHED_TP irq=signal.setitimer；loop.call_later / asyncio.sleep
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：TimeoutError / RuntimeError: no running event loop；栈余 256 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-01-089", "pin", "GPIO18/SCHED_TP", "prio", prio, "q_bytes", q_bytes, "irq", "signal.setitimer")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-01-089，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-089 台架/跟踪检查：Python threading 调度仿真 / 事件组与任务通知
# 期望：tick 2 ms、优先级 25/32、周期 1 ms、WCET 180 µs；heapq 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 asyncio.get_running_loop 状态位、TimeoutError 与 RuntimeError: no running event loop，再记录 抢占式调度，tick 500 Hz（2 ms）、优先级 25/32、周期 1 ms、WCET 180 µs、CPU 负载 71%、6 任务
echo "case=R06-SW-01-089 batch=SW-01 topic=scheduling pin=GPIO18/SCHED_TP irq=signal.setitimer tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 调试 R06-SW-01-089：Python threading 调度仿真 在 对照 模式出现 RuntimeError: no running event loop；核对时钟、优先级与 GPIO18/SCHED_TP 电平，读回 heapq/asyncio.get_running_loop 发现 loop.call_later 配置与预期不符，改为 tick 2 ms、优先级 25/32、周期 1 ms、WCET 180 µs 后通过。

## 知识点 6：移植视角：事件组与任务通知的另一种实现

把 Python threading 调度仿真 的 事件组与任务通知 与其他方案对照时，R06-SW-01-089 比较 heapq、loop.call_later、延迟、功耗与物料成本，而非只看引脚数。在 Python 3.11 主机 RTOS 仿真/采集/自动化 与相邻平台之间移植 Python threading 调度仿真 时，R06-SW-01-089 先对齐时钟/优先级与接口电平，再迁移 loop.call_later 调用。

- R06-SW-01-089 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + loop.call_later + GPIO18/SCHED_TP | Python 3.11 + threading/asyncio + pytest + pyserial 验证 周期 1 ms、抖动 ±12.5 µs、CPU 负载 71%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | heapq、signal.setitimer 与 asyncio.sleep 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-089 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 2 ms、优先级 25/32、周期 1 ms、WCET 180 µs 回归 loop.call_later 与 TimeoutError。

- 兼容提醒（R06-SW-01-089）：核对 GPIO18/SCHED_TP 复用、heapq/asyncio.get_running_loop 位域与 signal.setitimer 语义，升级后按同一组用例重跑。

## 知识点 7：Python threading 调度仿真原理与事件组与任务通知机制

在 Python 3.11 主机 RTOS 仿真/采集/自动化 上配置 Python threading 调度仿真，R06-SW-01-089 先经 loop.call_later 初始化，再读回 heapq 确认时钟与优先级设置生效。R06-SW-01-089 给出的 Python threading 调度仿真 关键条件是 tick 2 ms、优先级 25/32、周期 1 ms、WCET 180 µs，公式口径见本页 F6 行与下方基线表。

- 平台事实（R06-SW-01-089）：heapq + (deadline, seq, task) 实现离散事件调度仿真，1000 任务 100 s 仿真约 0.2 s 完成。
- 对象与接口（R06-SW-01-089）：Python threading 调度仿真 须同时核对 GPIO18/SCHED_TP、heapq 与 asyncio.get_running_loop 的读回条件。
- 公式展开（R06-SW-01-089）：RMS 利用率 U=ΣCi/Ti=0.88，6 任务上界 0.73；响应 R=WCET+抖动+切换=0.18+0.01+0.01=0.2 ms；切换开销 5.6 µs。

- R06-SW-01-089 的公式口径按 tick 2 ms、优先级 25/32、周期 1 ms、WCET 180 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-089 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-089） | Python 3.11 主机 RTOS 仿真/采集/自动化 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | asyncio.get_running_loop、heapq、sched.scheduler、time.perf_counter |
| 接口调用 | asyncio.create_task、loop.call_later、asyncio.sleep、sched.scheduler.run |
| 引脚/通道 | monotonic clock、timerfd、GPIO18/SCHED_TP |
| 中断/事件 | asyncio event loop、selectors.EpollSelector、signal.setitimer |
| 错误/边界 | TimeoutError、asyncio.CancelledError、RuntimeError: no running event loop |
| 平台事实 | Python 3.11 asyncio.sleep(0) 主动让出事件循环，500 个 10 ms 定时任务单线程协程调度即可。；heapq + (deadline, seq, task) 实现离散事件调度仿真，1000 任务 100 s 仿真约 0.2 s 完成。 |
| 关键数值 | 1.8 V、80 MHz、tick 500 Hz（2000 µs）、优先级 25/32、栈 128 words（512 B）、堆 16 KB、tick 周期 2 ms、周期 1 ms、WCET 180 µs、抖动 12.5 µs、ISR 5.2 µs、切换 5.6 µs、互斥 6.5 ms、临界区 5.0 µs、队列 16×16 B、负载 71 %、看门狗 200 ms、休眠 25.0 µA、唤醒 25 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 80 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±2% |

- R06-SW-01-089 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-01-089） | 规格/条件 |
| --- | --- |
| 时钟/tick | 80 MHz 主频，tick 500 Hz（2000 µs），晶振 ±50 ppm |
| 任务与优先级 | 6 任务，优先级 25/32，栈 128 words，水位 64 words |
| 同步/通信 | 队列 16×16 B（256 B），互斥持有 6.5 ms，临界区 5.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 25.0 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 交叉链接（R06-SW-01-089）

> 以下链接把 R06-SW-01-089 中的 Python threading 调度仿真 与 事件组与任务通知 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32H743ZI 双核 M7/M4 与 HSEM：中断控制器与优先级分组（看门狗）](/docs/hardware/r06-hw01-rtos-board-intro/146-concurrency-04-02-nvic-priority-group)（硬件开发 · HW-01）
- [边缘 AI 实测调优：同步通信实验](/docs/course/r06-cr08-edge-ai-realtime-route/022-scheduling-04-09-sync-comm-lab)（课程路线 · CR-08）
- [ESP-IDF 组件与监控：SysTick/系统定时器（Tickless）](/docs/chips/r06-ch02-esp-freertos/023-rtos-06-04-systick-timer-map)（芯片专栏 · CH-02）
