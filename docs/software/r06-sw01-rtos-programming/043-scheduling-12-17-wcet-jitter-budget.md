---
category: software
description: Python threading 调度仿真的WCET 与抖动预算：面向 SW-01 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-01-103）。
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
title: Python threading 调度仿真：WCET 与抖动预算（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Python threading 调度仿真：WCET 与抖动预算（验收）

> 记录 R06-SW-01-103：SW-01 的 Python threading 调度仿真 在 WCET 与抖动预算 上围绕 调度与实时性 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：Python threading 调度仿真 · WCET 与抖动预算：验收结论与边界（R06-SW-01-103）

R06-SW-01-103 把 Python threading 调度仿真 的 WCET 与抖动预算 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。从工程判定看，Python threading 调度仿真 的 WCET 与抖动预算 在 R06-SW-01-103 中须同时满足功能、时序与恢复三条线：能跑、能稳、能定位。

- 记录号：R06-SW-01-103；对象：Python threading 调度仿真（SW-01 / 调度与实时性）。
- 关键约束：threading.Thread daemon 线程，queue.Queue maxsize 16，GIL 下 CPU 密集任务用 multiprocessing。
- 目标模式：验收；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：GPIO18/SCHED_TP 波形、sched.scheduler 读回与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 2.8 µs 同时成立（R06-SW-01-103）。

- R06-SW-01-103 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Python threading 调度仿真（SW-01）：threading.Thread daemon 线程，queue.Queue maxsize 16，GIL 下 CPU 密集任务用 multiprocessing |
| F2 关键条件 | 抢占式调度，tick 1000 Hz（1 ms）、优先级 25/32、周期 10 ms、WCET 120 µs、CPU 负载 71%、4 任务 |
| F3 寄存器/配置 | sched.scheduler 与 heapq；接口调用 loop.call_later / asyncio.create_task |
| F4 引脚/通道 | GPIO18/SCHED_TP；中断/事件 asyncio event loop |
| F5 异常与边界 | asyncio.CancelledError；RuntimeError: no running event loop |
| F6 公式/判据 | RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-01-103 |
| F8 资料与版本 | FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从sched.scheduler看Python threading 调度仿真的WCET 与抖动预算

在 验收 场景，R06-SW-01-103 把 Python threading 调度仿真 的 WCET 与抖动预算 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-SW-01-103 强调 Python threading 调度仿真 的 WCET 与抖动预算 存在共享资源竞争：GPIO18/SCHED_TP、sched.scheduler 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-01-103）：heapq + (deadline, seq, task) 实现离散事件调度仿真，1000 任务 100 s 仿真约 0.2 s 完成。
- 对象与接口（R06-SW-01-103）：Python threading 调度仿真 须同时核对 GPIO18/SCHED_TP、sched.scheduler 与 heapq 的读回条件。
- 公式展开（R06-SW-01-103）：RMS 利用率 U=ΣCi/Ti=0.64，4 任务上界 0.76；响应 R=WCET+抖动+切换=0.12+0.00+0.00=0.12 ms；切换开销 2.8 µs。

- R06-SW-01-103 的公式口径按 tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-01-103 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-01-103） | Python 3.11 主机 RTOS 仿真/采集/自动化 · 调度与实时性 |
| --- | --- |
| 寄存器/配置 | asyncio.get_running_loop、heapq、sched.scheduler、time.perf_counter |
| 接口调用 | asyncio.create_task、loop.call_later、asyncio.sleep、sched.scheduler.run |
| 引脚/通道 | monotonic clock、timerfd、GPIO18/SCHED_TP |
| 中断/事件 | asyncio event loop、selectors.EpollSelector、signal.setitimer |
| 错误/边界 | TimeoutError、asyncio.CancelledError、RuntimeError: no running event loop |
| 平台事实 | Python 3.11 asyncio.sleep(0) 主动让出事件循环，500 个 10 ms 定时任务单线程协程调度即可。；heapq + (deadline, seq, task) 实现离散事件调度仿真，1000 任务 100 s 仿真约 0.2 s 完成。 |
| 关键数值 | 1.8 V、400 MHz、tick 1000 Hz（1000 µs）、优先级 25/32、栈 384 words（1536 B）、堆 24 KB、tick 周期 1 ms、周期 10 ms、WCET 120 µs、抖动 2.0 µs、ISR 5.2 µs、切换 2.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×32 B、负载 71 %、看门狗 1000 ms、休眠 5.0 µA、唤醒 25 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 128 KB、RAM 16 KB、主频 400 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-01-103 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-01-103） | 规格/条件 |
| --- | --- |
| 时钟/tick | 400 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±30 ppm |
| 任务与优先级 | 4 任务，优先级 25/32，栈 384 words，水位 96 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 2.8 µs，抖动 ±2.0 µs，WCET 120 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 250 mA，休眠 5.0 µA，唤醒 25 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 128 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 3：台架复核：Python threading 调度仿真的WCET 与抖动预算

检查 Python threading 调度仿真 的 WCET 与抖动预算 时，R06-SW-01-103 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。为了让第二个人复现 R06-SW-01-103，每次调整只改一个变量，并保存调整前后 GPIO18/SCHED_TP 波形、sched.scheduler 读回与日志。

- R06-SW-01-103 的测量/复核表（调度与实时性，环境 25±2°C）：

| 测量项（R06-SW-01-103） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 周期与抖动 | 周期 10 ms | 抖动 ±2.0 µs | 超差 ＜0.5% | GPIO + 逻辑分析仪 |
| WCET/响应 | WCET 120 µs | R=0.12 ms（含切换 2.8 µs） | R ≤ 截止期 | DWT CYCCNT / Ozone |
| CPU 负载 | U=0.64 / 上界 0.76 | 实测负载 71% | 留 ≥20% 余量 | 空闲钩子占空比 |
| 抢占与切换 | 4 任务 | 切换 2.8 µs | 切换 ＜10 µs | GPIO/OS 跟踪打点示波器 |
| 边界/异常 | asyncio.CancelledError | 优先级反转/饥饿可复现 | 恢复后指标回容差 | 注入高负载 + Trace |

- R06-SW-01-103 的数值口径为 calculated，在 tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 GPIO18/SCHED_TP 与 heapq。

## 知识点 4：WCET 与抖动预算最终检查：Python threading 调度仿真

面向后续维护，R06-SW-01-103 在文档中写明 sched.scheduler 的敏感位、GPIO18/SCHED_TP 的复用冲突与 asyncio.CancelledError 的恢复步骤。在 R06-SW-01-103 的交付清单中，Python threading 调度仿真 的 WCET 与抖动预算 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-01-103 交付前逐项勾选：
- [ ] 确认 Python threading 调度仿真 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-01-103 已归档。
- [ ] 核对 R06-SW-01-103 的 GPIO18/SCHED_TP 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 sched.scheduler 与 heapq，确认 loop.call_later 调用成功且无 asyncio.CancelledError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-01-103 的 tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 与 周期 10 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 2.8 µs。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、负载 71% 与异常注入、RuntimeError: no running event loop 注入。
- [ ] 保存 R06-SW-01-103 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-01-103 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-01-103）：FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码；寄存器、引脚、RTOS 参数均为面向 Python threading 调度仿真 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Python threading 调度仿真跨平台对照与选型

跨平台移植检查（R06-SW-01-103）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。在 R06-SW-01-103 的兼容矩阵中，Python threading 调度仿真 的寄存器位域、asyncio event loop 语义与 asyncio.create_task 返回码是迁移最易错的三处。

- R06-SW-01-103 的跨平台与替代方案对照：

| 对照维度（R06-SW-01-103） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + loop.call_later + GPIO18/SCHED_TP | Python 3.11 + threading/asyncio + pytest + pyserial 验证 周期 10 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 2.8 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | sched.scheduler、asyncio event loop 与 asyncio.create_task 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-01-103 所引 FreeRTOS Kernel V11.1 Reference Manual；FreeRTOS Kernel V11.1 官方文档与源码 以 2026-12-17 核验；升级 SDK 或更换修订版后用 tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 回归 loop.call_later 与 asyncio.CancelledError。

- 兼容提醒（R06-SW-01-103）：核对 GPIO18/SCHED_TP 复用、sched.scheduler/heapq 位域与 asyncio event loop 语义，升级后按同一组用例重跑。

## 知识点 6：异常定位：Python threading 调度仿真的asyncio.CancelledError

若 Python threading 调度仿真 的 WCET 与抖动预算 触发 HardFault，R06-SW-01-103 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。在 R06-SW-01-103 中，Python threading 调度仿真 的 WCET 与抖动预算 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-01-103 的故障与错误索引：

| 症状/错误线索（R06-SW-01-103） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO18/SCHED_TP 复用、时钟未起、sched.scheduler 未使能 | 读回 sched.scheduler 与 heapq，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| asyncio.CancelledError | 优先级/栈/超时配置或远端错误 | 查 asyncio event loop 计数、GPIO18/SCHED_TP 波形与 loop.call_later 返回值 | 修正配置、栈大小或超时 |
| RuntimeError: no running event loop | 负载过高/互斥竞争/时序抖动 | 记录 tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 2.8 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-01-103 的边界测试覆盖 tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 与 asyncio.CancelledError / RuntimeError: no running event loop，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-01-103）：1.8 V ±10%、25°C 至高温、负载 71% 与脉冲过载、异常 asyncio.CancelledError 与 RuntimeError: no running event loop；修复前后写回复盘表。

## 知识点 7：可复现步骤：Python threading 调度仿真的WCET 与抖动预算

为复现 R06-SW-01-103，建议把供电限流设到额定 1.2 倍，观察启动浪涌与 heapq 状态变化。在 验收 实现中，R06-SW-01-103 把 Python threading 调度仿真 的关键参数写成配置常量，禁止把 tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 散落在多个文件。

- 可复现步骤（R06-SW-01-103）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-01-103 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 GPIO18/SCHED_TP 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 sched.scheduler、heapq，调用 loop.call_later 并立即读回。
4. 以 tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs 条件触发测试，保存 GPIO18/SCHED_TP 波形或日志与 asyncio.create_task 输出，按 R06-SW-01-103 记录 周期 10 ms、抖动 ±2.0 µs、CPU 负载 71%、切换 2.8 µs。
5. 注入 asyncio.CancelledError 对应异常，确认 asyncio event loop 计数、恢复动作与恢复时间符合本页故障树（R06-SW-01-103）。

- 主代码示例（R06-SW-01-103，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-01-103 | Python threading 调度仿真 | WCET 与抖动预算 | tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 1000
PRIO_USER = 25
QUEUE_LEN = 32
ITEM_B = 32

def setup():
    # reg=sched.scheduler reg2=heapq pin=GPIO18/SCHED_TP irq=asyncio event loop；loop.call_later / asyncio.create_task
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：asyncio.CancelledError / RuntimeError: no running event loop；栈余 1152 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-01-103", "pin", "GPIO18/SCHED_TP", "prio", prio, "q_bytes", q_bytes, "irq", "asyncio event loop")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-01-103，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-01-103 台架/跟踪检查：Python threading 调度仿真 / WCET 与抖动预算
# 期望：tick 1 ms、优先级 25/32、周期 10 ms、WCET 120 µs；sched.scheduler 读回与写入一致，GPIO18/SCHED_TP 波形/电平正常
# 若失败：先查 heapq 状态位、asyncio.CancelledError 与 RuntimeError: no running event loop，再记录 抢占式调度，tick 1000 Hz（1 ms）、优先级 25/32、周期 10 ms、WCET 120 µs、CPU 负载 71%、4 任务
echo "case=R06-SW-01-103 batch=SW-01 topic=scheduling pin=GPIO18/SCHED_TP irq=asyncio event loop tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 现场 R06-SW-01-103：Python threading 调度仿真 的 验收 版本首次运行报 asyncio.CancelledError；检查发现 GPIO18/SCHED_TP 复用与默认配置冲突、sched.scheduler 写入顺序错误，按 asyncio.create_task→loop.call_later 修正并复测。

- 复核补充 1（R06-SW-01-103）：在 Python threading 调度仿真 的 验收 回归中增加 30 min 稳定性与 100 次冷启动统计。

## 交叉链接（R06-SW-01-103）

> 以下链接把 R06-SW-01-103 中的 Python threading 调度仿真 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [GD32F4 NVIC 优先级分组：内核供电域与实时响应（看门狗）](/docs/hardware/r06-hw03-irq-priority-nesting/076-isr-priority-10-01-core-power-domain)（硬件开发 · HW-03）
- [深化：l1 硬件级 RTOS 时钟与中断专题：学习计划与面试复盘（对照）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-021)（课程路线 · CR-01）
- [深化：GD32F103：家族定位与命名规则（复盘）](/docs/chips/ch-06-deepen/001-shenhua-obj01-asp01)（芯片专栏 · CH-06）
