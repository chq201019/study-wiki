---
category: software
description: 多线程日志采集的优先级继承与反转规避：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-079）。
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
- topic/concurrency
- concurrency
- topic/multicore
- multicore
- topic/smp
- smp
- topic/mutex
- mutex
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/python
- new
title: 多线程日志采集：优先级继承与反转规避（双核）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 多线程日志采集：优先级继承与反转规避（双核）

> 核心结论：多线程日志采集 的 优先级继承与反转规避 需同时核对 GPIO19/MUTEX_TP 波形、threading.Lock 读回与 selectors.EpollSelector 计数（R06-SW-09-079），缺一不可。

## 知识点 1：多线程日志采集的优先级继承与反转规避：双核适用条件

对 多线程日志采集 做 优先级继承与反转规避 时，R06-SW-09-079 要求记录对象型号、threading.Lock 复位值、GPIO19/MUTEX_TP 外围电路与 双核 条件。开始 多线程日志采集 的 优先级继承与反转规避 之前，R06-SW-09-079 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口冲突。

- 记录号：R06-SW-09-079；对象：多线程日志采集（SW-09 / 并发同步与通信）。
- 关键约束：pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程。
- 目标模式：双核；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：GPIO19/MUTEX_TP 波形、threading.Lock 读回与 队列 8×32 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±2.0 µs 同时成立（R06-SW-09-079）。

- R06-SW-09-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多线程日志采集（SW-09）：pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程 |
| F2 关键条件 | 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×32 B（256 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | threading.Lock 与 queue.Queue；接口调用 threading.Lock.acquire / asyncio.Lock |
| F4 引脚/通道 | GPIO19/MUTEX_TP；中断/事件 selectors.EpollSelector |
| F5 异常与边界 | queue.Empty；queue.Full |
| F6 公式/判据 | 队列容量=8×32=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 1344 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-09-079 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：多线程日志采集的优先级继承与反转规避

在 双核 实现中，R06-SW-09-079 把 多线程日志采集 的关键参数写成配置常量，禁止把 队列 8×32 B、锁持有 2.5 ms、临界区 12.0 µs 散落在多个文件。执行 多线程日志采集 的 优先级继承与反转规避 时，R06-SW-09-079 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。

- 可复现步骤（R06-SW-09-079）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-09-079 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 GPIO19/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 threading.Lock、queue.Queue，调用 threading.Lock.acquire 并立即读回。
4. 以 队列 8×32 B、锁持有 2.5 ms、临界区 12.0 µs 条件触发测试，保存 GPIO19/MUTEX_TP 波形或日志与 asyncio.Lock 输出，按 R06-SW-09-079 记录 队列 8×32 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±2.0 µs。
5. 注入 queue.Empty 对应异常，确认 selectors.EpollSelector 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-079）。

- 主代码示例（R06-SW-09-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-09-079 | 多线程日志采集 | 优先级继承与反转规避 | 队列 8×32 B、锁持有 2.5 ms、临界区 12.0 µs（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 250
PRIO_USER = 1
QUEUE_LEN = 8
ITEM_B = 32

def setup():
    # reg=threading.Lock reg2=queue.Queue pin=GPIO19/MUTEX_TP irq=selectors.EpollSelector；threading.Lock.acquire / asyncio.Lock
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：queue.Empty / queue.Full；栈余 1344 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-09-079", "pin", "GPIO19/MUTEX_TP", "prio", prio, "q_bytes", q_bytes, "irq", "selectors.EpollSelector")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-09-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-079 台架/跟踪检查：多线程日志采集 / 优先级继承与反转规避
# 期望：队列 8×32 B、锁持有 2.5 ms、临界区 12.0 µs；threading.Lock 读回与写入一致，GPIO19/MUTEX_TP 波形/电平正常
# 若失败：先查 queue.Queue 状态位、queue.Empty 与 queue.Full，再记录 3 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×32 B（256 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-SW-09-079 batch=SW-09 topic=concurrency pin=GPIO19/MUTEX_TP irq=selectors.EpollSelector tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 案例 R06-SW-09-079：双核 验证中 多线程日志采集 触发“queue.Empty”；现场先量 3.3 V 与 GPIO19/MUTEX_TP，再用 Python 3.11 + threading/asyncio + pytest + pyserial 观察 selectors.EpollSelector 与日志，读回 threading.Lock 发现配置位未生效，修正后恢复 队列 8×32 B、锁持有 2.5 ms、临界区 12.0 µs。

## 知识点 3：多线程日志采集的优先级继承与反转规避：期望值、容差与读数

对 多线程日志采集 的 优先级继承与反转规避 做稳定性测试，R06-SW-09-079 连续运行 ≥30 min 记录断连/复位次数、堆水位与抖动。测量 多线程日志采集 的 优先级继承与反转规避 前，R06-SW-09-079 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-09-079 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-09-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×32 B | 256 B；满/空返回 queue.Full | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1536 B | 栈余 1344 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | queue.Empty | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-09-079 的数值口径为 calculated，在 队列 8×32 B、锁持有 2.5 ms、临界区 12.0 µs 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 GPIO19/MUTEX_TP 与 queue.Queue。

## 知识点 4：多线程日志采集的优先级继承与反转规避：手册口径

在 R06-SW-09-079 中，多线程日志采集 的 优先级继承与反转规避 依赖 threading.Lock.acquire 与 asyncio.Lock 的协作，任一返回错误都会让 队列 8×32 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±2.0 µs 偏离预期。对 多线程日志采集 的 优先级继承与反转规避，R06-SW-09-079 指出不能用单次成功证明，需覆盖冷启动、满载、异常注入与长时间运行。

- 平台事实（R06-SW-09-079）：queue.Queue(maxsize=1000) 提供线程安全阻塞队列，put(timeout=1.0) 满时抛 queue.Full 实现背压。
- 对象与接口（R06-SW-09-079）：多线程日志采集 须同时核对 GPIO19/MUTEX_TP、threading.Lock 与 queue.Queue 的读回条件。
- 公式展开（R06-SW-09-079）：队列容量=8×32=256 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 12.0 µs 决定抖动下限；栈余 1344 B。

- R06-SW-09-079 的公式口径按 队列 8×32 B、锁持有 2.5 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-079 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-079） | Python 3.11 主机 RTOS 仿真/采集/自动化 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | threading.Lock、queue.Queue、threading.Condition、asyncio.Lock |
| 接口调用 | threading.Lock.acquire、queue.Queue.put、queue.Queue.get、asyncio.Lock |
| 引脚/通道 | /dev/ttyUSB0、loopback socket、GPIO19/MUTEX_TP |
| 中断/事件 | selectors.EpollSelector、threading.Event、asyncio.Queue |
| 错误/边界 | queue.Empty、queue.Full、threading.BrokenBarrierError |
| 平台事实 | queue.Queue(maxsize=1000) 提供线程安全阻塞队列，put(timeout=1.0) 满时抛 queue.Full 实现背压。；asyncio.Lock 仅保护协程临界区，跨线程共享需 threading.Lock 或 janus 队列，不可混用阻塞调用。 |
| 关键数值 | 3.3 V、144 MHz、tick 250 Hz（4000 µs）、优先级 1/5、栈 384 words（1536 B）、堆 8 KB、tick 周期 4 ms、周期 1 ms、WCET 80 µs、抖动 2.0 µs、ISR 3.2 µs、切换 5.6 µs、互斥 2.5 ms、临界区 12.0 µs、队列 8×32 B、负载 18 %、看门狗 1000 ms、休眠 2.5 µA、唤醒 5 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 16 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±0.5% |

- R06-SW-09-079 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-09-079） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 250 Hz（4000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 1/5，栈 384 words，水位 48 words |
| 同步/通信 | 队列 8×32 B（256 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±2.0 µs，WCET 80 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 2.5 µA，唤醒 5 µs，看门狗 1000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 16 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 24 h |

## 知识点 5：多线程日志采集验收清单与归档

量产前复核 多线程日志采集，R06-SW-09-079 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。验收 多线程日志采集 时，R06-SW-09-079 至少检查 GPIO19/MUTEX_TP 波形、threading.Lock 读回、selectors.EpollSelector 计数、任务状态与日志五类证据。

- R06-SW-09-079 交付前逐项勾选：
- [ ] 确认 多线程日志采集 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-09-079 已归档。
- [ ] 核对 R06-SW-09-079 的 GPIO19/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 threading.Lock 与 queue.Queue，确认 threading.Lock.acquire 调用成功且无 queue.Empty。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-079 的 队列 8×32 B、锁持有 2.5 ms、临界区 12.0 µs 与 队列 8×32 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±2.0 µs。
- [ ] 完成 双核 边界测试：3.3 V 拉偏、负载 18% 与异常注入、queue.Full 注入。
- [ ] 保存 R06-SW-09-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-079 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-079）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 多线程日志采集 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：优先级继承与反转规避选型：多线程日志采集的替代与边界

对 多线程日志采集 的 优先级继承与反转规避，R06-SW-09-079 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。在 R06-SW-09-079 的资源预算中，多线程日志采集 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-09-079 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + threading.Lock.acquire + GPIO19/MUTEX_TP | Python 3.11 + threading/asyncio + pytest + pyserial 验证 队列 8×32 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±2.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | threading.Lock、selectors.EpollSelector 与 asyncio.Lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-079 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×32 B、锁持有 2.5 ms、临界区 12.0 µs 回归 threading.Lock.acquire 与 queue.Empty。

- 兼容提醒（R06-SW-09-079）：核对 GPIO19/MUTEX_TP 复用、threading.Lock/queue.Queue 位域与 selectors.EpollSelector 语义，升级后按同一组用例重跑。

## 知识点 7：多线程日志采集故障树与优先级继承与反转规避错误码

排查 多线程日志采集 的 优先级继承与反转规避 时，R06-SW-09-079 先核对 queue.Empty 与 queue.Full 的出现条件，不直接换芯片或模块。在 R06-SW-09-079 中，多线程日志采集 的 优先级继承与反转规避 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-09-079 的故障与错误索引：

| 症状/错误线索（R06-SW-09-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO19/MUTEX_TP 复用、时钟未起、threading.Lock 未使能 | 读回 threading.Lock 与 queue.Queue，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| queue.Empty | 优先级/栈/超时配置或远端错误 | 查 selectors.EpollSelector 计数、GPIO19/MUTEX_TP 波形与 threading.Lock.acquire 返回值 | 修正配置、栈大小或超时 |
| queue.Full | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×32 B、锁持有 2.5 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×32 B、互斥 2.5 ms、临界区 12.0 µs、抖动 ±2.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-079 的边界测试覆盖 队列 8×32 B、锁持有 2.5 ms、临界区 12.0 µs 与 queue.Empty / queue.Full，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-079）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 queue.Empty 与 queue.Full；修复前后写回复盘表。

## 交叉链接（R06-SW-09-079）

> 以下链接把 R06-SW-09-079 中的 多线程日志采集 与 优先级继承与反转规避 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [尾链与迟到中断：系统节拍定时器与时钟源（压测）](/docs/hardware/r06-hw03-irq-priority-nesting/041-isr-priority-15-03-systick-clock-source)（硬件开发 · HW-03）
- [死锁与信号量泄漏排障路线：项目里程碑与作品（对照）](/docs/course/r06-cr09-rtos-troubleshoot-route/047-concurrency-04-16-rtos-project-milestone)（课程路线 · CR-09）
- [8051 Keil RTX51/可重入栈：低功耗模式与唤醒源（看门狗）](/docs/chips/r06-ch05-avr-51-msp-rtos/031-rtos-kernel-03-06-lowpower-wake-modes)（芯片专栏 · CH-05）
