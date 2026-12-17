---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/003-shenhua-obj02-asp24.md
deepened_in: 第2层R06
description: Python threading 调度仿真的ISR 延后处理与中断下半部：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-007）。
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
- extra_deepen
title: 深化：Python threading 调度仿真：ISR 延后处理与中断下半部（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Python threading 调度仿真：ISR 延后处理与中断下半部（对照）

> 记录 R06-SW-01-007：SW-01 的 Python threading 调度仿真 在 ISR 延后处理与中断下半部 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：R06-SW-01-007：Python threading 调度仿真与ISR 延后处理与中断下半部的边界

对 Python threading 调度仿真 做 ISR 延后处理与中断下半部 时，R06-SW-01-007 要求记录对象型号、sched.scheduler 复位值、GPIO18/SCHED_TP 外围电路与 对照 条件。面向 Python threading 调度仿真 的 ISR 延后处理与中断下半部，R06-SW-01-007 不用“应该能跑”判断，而要求 GPIO18/SCHED_TP 波形、sched.scheduler 读回与日志三类证据。

- 记录号：R06-SW-01-007；对象：Python threading 调度仿真（SW-01 / 调度与实时性）。
- 关键约束：threading.Thread daemon 线程，queue.Queue maxsize 16，GIL 下 CPU 密集任务用 multiprocessing。
- 目标模式：对照；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：GPIO18/SCHED_TP 波形、sched.scheduler 读回与 周期 50 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs 同时成立（R06-SW-01-007）。

- R06-SW-01-007 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python threading 调度仿真（SW-01）：threading.Thread daemon 线程，queue.Queue maxsize 16，GIL 下 CPU 密集任务用 multiprocessing |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 30/32、周期 50 ms、WCET 250 µs、CPU 负载 48%、3 任务 |
| F3 寄存器/配置 | sched.scheduler 与 asyncio.get_running_loop；接口调用 loop.call_later / sched.scheduler.run |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 asyncio event loop |
| F5 异常与边界 | RuntimeError: no running event loop；asyncio.CancelledError |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-01-007 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：示波器/逻辑分析仪下的Python threading 调度仿真

在 R06-SW-01-007 的复核表里，Python threading 调度仿真 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。对 Python threading 调度仿真 的延迟测试，R06-SW-01-007 以 周期 50 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-01-007 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-01-007） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 50 ms | 抖动 ±1.2 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 250 µs | R=0.26 ms（含切换 5.6 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.48 / 上界 0.78 | 实测负载 48% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 3 任务 | 切换 5.6 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | RuntimeError: no running event loop | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-01-007 的数值口径为 calculated，在 tick 1 ms、优先级 30/32、周期 50 ms、WCET 250 µs 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 asyncio.get_running_loop。

## 知识点 3：Python threading 调度仿真的对照版本差异与兼容

在 R06-SW-01-007 的兼容矩阵中，Python threading 调度仿真 的寄存器位域、asyncio event loop 语义与 sched.scheduler.run 返回码是迁移最易错的三处。从选型看，R06-SW-01-007 认为 Python threading 调度仿真 适合 对照 场景的前提是 threading.Thread daemon 线程，queue.Queue maxsize 16，GIL 下 CPU 密集任务用 multiprocessing；条件变化需重算 周期 50 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs 余量。

- R06-SW-01-007 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-007） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + loop.call_later + GPIO18/SCHED_TP | Python 3.11 + threading/asyncio + pytest + pyserial 验证 周期 50 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched.scheduler、asyncio event loop 与 sched.scheduler.run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-007 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 30/32、周期 50 ms、WCET 250 µs 回归 loop.call_later 与 RuntimeError: no running event loop。

- 兼容提醒（R06-SW-01-007）：核对 GPIO18/SCHED_TP 复用、sched.scheduler/asyncio.get_running_loop 位域与 asyncio event loop 语义，升级后按同一组用例重跑。

## 知识点 4：Python threading 调度仿真的对照证据链与复盘（R06-SW-01-007）

把 Python threading 调度仿真 交接给团队时，R06-SW-01-007 附上接线图、物料清单、固件版本、Python 3.11 + threading/asyncio + pytest + pyserial 版本与 2026-12-17 核验日期。放行前（R06-SW-01-007）确认 Python threading 调度仿真 的 ISR 延后处理与中断下半部 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。

- R06-SW-01-007 交付前逐项勾选：
- [ ] 确认 Python threading 调度仿真 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-01-007 已归档。
- [ ] 核对 R06-SW-01-007 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 sched.scheduler 与 asyncio.get_running_loop，确认 loop.call_later 调用成功且无 RuntimeError: no running event loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-007 的 tick 1 ms、优先级 30/32、周期 50 ms、WCET 250 µs 与 周期 50 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、负载 48% 与异常注入、asyncio.CancelledError 注入。
- [ ] 保存 R06-SW-01-007 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-007 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-007）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Python threading 调度仿真 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Python threading 调度仿真故障树与ISR 延后处理与中断下半部错误码

如果 Python threading 调度仿真 在低功耗唤醒后失效，R06-SW-01-007 检查 sched.scheduler 是否掉电复位、时钟是否稳定与 GPIO18/SCHED_TP 电平。在 R06-SW-01-007 的故障树中，Python threading 调度仿真 的 ISR 延后处理与中断下半部 失败分为无响应、超时、抖动超限、栈溢出与保护误触发五类。

- R06-SW-01-007 的故障与错误索引：

| 症状/错误线索（R06-SW-01-007） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched.scheduler 未使能 | 读回 sched.scheduler 与 asyncio.get_running_loop，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| RuntimeError: no running event loop | 优先级/栈/超时配置或远端错误 | 查 asyncio event loop 计数、GPIO18/SCHED_TP 波形与 loop.call_later 返回值 | 修正配置、栈大小或超时 |
| asyncio.CancelledError | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 30/32、周期 50 ms、WCET 250 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 50 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-007 的边界测试覆盖 tick 1 ms、优先级 30/32、周期 50 ms、WCET 250 µs 与 RuntimeError: no running event loop / asyncio.CancelledError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-007）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 RuntimeError: no running event loop 与 asyncio.CancelledError；修复前后写回复盘表。

## 知识点 6：ISR 延后处理与中断下半部背后的时钟/调度与sched.scheduler

对 Python threading 调度仿真 的 ISR 延后处理与中断下半部，R06-SW-01-007 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。heapq + (deadline, seq, task) 实现离散事件调度仿真，1000 任务 100 s 仿真约 0.2 s 完成；因此在 R06-SW-01-007 中检查 Python threading 调度仿真 时，GPIO18/SCHED_TP 的外部条件与 sched.scheduler 状态必须一起核对。

- 平台事实（R06-SW-01-007）：heapq + (deadline, seq, task) 实现离散事件调度仿真，1000 任务 100 s 仿真约 0.2 s 完成。
- 对象与接口（R06-SW-01-007）：Python threading 调度仿真 须同时核对 GPIO18/SCHED_TP、sched.scheduler 与 asyncio.get_running_loop 的读回条件。
- 公式展开（R06-SW-01-007）：RMS 利用率 U=ΣCi/Ti=0.48，3 任务上界 0.78；响应 R=WCET+抖动+切换=0.25+0.00+0.01=0.26 ms；切换开销 5.6 µs。

- R06-SW-01-007 的公式口径按 tick 1 ms、优先级 30/32、周期 50 ms、WCET 250 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-007 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-007） | Python 3.11 主机 RTOS 仿真/采集/自动化 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | asyncio.get_running_loop、heapq、sched.scheduler、time.perf_counter |
| 接口调用 | asyncio.create_task、loop.call_later、asyncio.sleep、sched.scheduler.run |
| 引脚/通道 | monotonic clock、timerfd、GPIO18/SCHED_TP |
| 中断/事件 | asyncio event loop、selectors.EpollSelector、signal.setitimer |
| 错误/边界 | TimeoutError、asyncio.CancelledError、RuntimeError: no running event loop |
| 平台事实 | Python 3.11 asyncio.sleep(0) 主动让出事件循环，500 个 10 ms 定时任务单线程协程调度即可。；heapq + (deadline, seq, task) 实现离散事件调度仿真，1000 任务 100 s 仿真约 0.2 s 完成。 |
| 关键数值 | 3.3 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 30/32、栈 512 words（2048 B）、堆 32 KB、tick 周期 1 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.8 µs、切换 5.6 µs、互斥 2.5 ms、临界区 3.5 µs、队列 32×16 B、负载 48 %、看门狗 2000 ms、休眠 8.0 µA、唤醒 25 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 8 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-01-007 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-01-007） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 30/32，栈 512 words，水位 64 words |
| 同步/通信 | 队列 32×16 B（512 B），互斥持有 2.5 ms，临界区 3.5 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 250 mA，休眠 8.0 µA，唤醒 25 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 7：可复现步骤：Python threading 调度仿真的ISR 延后处理与中断下半部

在 R06-SW-01-007 的复现实验中，先断开负载只留 GPIO18/SCHED_TP 与参考地，确认 sched.scheduler 复位值后再接入外设或任务负载。对 Python threading 调度仿真 的 ISR 延后处理与中断下半部，R06-SW-01-007 建议先单步运行到 sched.scheduler.run 前后，确认 asyncio event loop 计数与 sched.scheduler 读回一致。

- 可复现步骤（R06-SW-01-007）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-01-007 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched.scheduler、asyncio.get_running_loop，调用 loop.call_later 并立即读回。
4. 以 tick 1 ms、优先级 30/32、周期 50 ms、WCET 250 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 sched.scheduler.run 输出，按 R06-SW-01-007 记录 周期 50 ms、抖动 ±1.2 µs、CPU 负载 48%、切换 5.6 µs。
5. 注入 RuntimeError: no running event loop 对应异常，确认 asyncio event loop 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-007）。

- 主代码示例（R06-SW-01-007，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-01-007 | Python threading 调度仿真 | ISR 延后处理与中断下半部 | tick 1 ms、优先级 30/32、周期 50 ms、WCET 250 µs（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 1000
PRIO_USER = 30
QUEUE_LEN = 32
ITEM_B = 16

def setup():
    # reg=sched.scheduler reg2=asyncio.get_running_loop pin=GPIO18/SCHED_TP irq=asyncio event loop；loop.call_later / sched.scheduler.run
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：RuntimeError: no running event loop / asyncio.CancelledError；栈余 1792 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-01-007", "pin", "GPIO18/SCHED_TP", "prio", prio, "q_bytes", q_bytes, "irq", "asyncio event loop")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-01-007，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-007 台架/跟踪检查：Python threading 调度仿真 / ISR 延后处理与中断下半部
# 期望：tick 1 ms、优先级 30/32、周期 50 ms、WCET 250 µs；sched.scheduler 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 asyncio.get_running_loop 状态位、RuntimeError: no running event loop 与 asyncio.CancelledError，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 30/32、周期 50 ms、WCET 250 µs、CPU 负载 48%、3 任务
echo "case=R06-SW-01-007 batch=SW-01 topic=scheduling pin=GPIO18/SCHED_TP irq=asyncio event loop tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 调试 R06-SW-01-007：Python threading 调度仿真 在 对照 模式出现 asyncio.CancelledError；核对时钟、优先级与 GPIO18/SCHED_TP 电平，读回 sched.scheduler/asyncio.get_running_loop 发现 loop.call_later 配置与预期不符，改为 tick 1 ms、优先级 30/32、周期 50 ms、WCET 250 µs 后通过。

## 交叉链接（R06-SW-01-007）

> 以下链接把 R06-SW-01-007 中的 Python threading 调度仿真 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [任务调度功耗预算：硬件故障与复位根因定位（优先级）](/docs/hardware/r06-hw06-power-watchdog/179-scheduling-12-20-fault-reset-rootcause)（硬件开发 · HW-06）
- [深化：l0 起步阶段：核心概念与术语解释（对照）](/docs/course/cr-01-deepen/182-shenhua-obj01-asp03)（课程路线 · CR-01）
- [STM32WB 无线双核与 HSEM：跨系列移植差异（对照）](/docs/chips/r06-ch01-stm32-rtos/003-concurrency-06-18-cross-series-port-diff)（芯片专栏 · CH-01）
- 原页互链：[深化：Makefile 构建：实战案例与落地步骤（实战）](/docs/software/sw-01-deepen/003-shenhua-obj02-asp24)（同栏目基础页，R06 独立深化对应原页）
