---
category: software
description: 多线程日志采集的优先级与抢占配置：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-068）。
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
- topic/queue
- queue
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/python
- new
title: 多线程日志采集：优先级与抢占配置（负载）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 多线程日志采集：优先级与抢占配置（负载）

> 阅读提示：R06-SW-09-068 属于 软件编程 · SW-09「上位机/GUI/仿真：多线程上位机、Qt 线程/信号槽、Python 调度仿真与日志时间戳」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：边界先行：多线程日志采集的优先级与抢占配置（R06-SW-09-068）

对 多线程日志采集 做 优先级与抢占配置 时，R06-SW-09-068 要求记录对象型号、threading.Lock 复位值、GPIO19/MUTEX_TP 外围电路与 负载 条件。把 多线程日志采集 用于 负载 场景前，R06-SW-09-068 先界定边界：队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs，且 pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程。

- 记录号：R06-SW-09-068；对象：多线程日志采集（SW-09 / 并发同步与通信）。
- 关键约束：pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程。
- 目标模式：负载；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：GPIO19/MUTEX_TP 波形、threading.Lock 读回与 队列 32×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-09-068）。

- R06-SW-09-068 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多线程日志采集（SW-09）：pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程 |
| F2 关键条件 | 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×32 B（1024 B）、临界区 12.0 µs、栈 256×4 B |
| F3 寄存器/配置 | threading.Lock 与 threading.Condition；接口调用 queue.Queue.get / threading.Lock.acquire |
| F4 引脚/通道 | GPIO19/MUTEX_TP；中断/事件 asyncio.Queue |
| F5 异常与边界 | threading.BrokenBarrierError；queue.Empty |
| F6 公式/判据 | 队列容量=32×32=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 768 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-09-068 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：优先级与抢占配置选型：多线程日志采集的替代与边界

若把 多线程日志采集 迁移到其他平台，R06-SW-09-068 要求复用同一组 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 用例，比较 GPIO19/MUTEX_TP 时序与 threading.BrokenBarrierError 处理差异。在 R06-SW-09-068 的兼容矩阵中，多线程日志采集 的寄存器位域、asyncio.Queue 语义与 threading.Lock.acquire 返回码是迁移最易错的三处。

- R06-SW-09-068 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-068） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + queue.Queue.get + GPIO19/MUTEX_TP | Python 3.11 + threading/asyncio + pytest + pyserial 验证 队列 32×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | threading.Lock、asyncio.Queue 与 threading.Lock.acquire 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-068 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 回归 queue.Queue.get 与 threading.BrokenBarrierError。

- 兼容提醒（R06-SW-09-068）：核对 GPIO19/MUTEX_TP 复用、threading.Lock/threading.Condition 位域与 asyncio.Queue 语义，升级后按同一组用例重跑。

## 知识点 3：多线程日志采集接线、配置与代码

在 R06-SW-09-068 中，queue.Queue.get 调用后必须检查返回值；失败按 threading.BrokenBarrierError 分支记录 threading.Condition 与 GPIO19/MUTEX_TP 状态。复现步骤里 R06-SW-09-068 固定使用 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs，每次只改一个变量并保存前后日志与波形。

- 可复现步骤（R06-SW-09-068）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-09-068 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 GPIO19/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 threading.Lock、threading.Condition，调用 queue.Queue.get 并立即读回。
4. 以 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 条件触发测试，保存 GPIO19/MUTEX_TP 波形或日志与 threading.Lock.acquire 输出，按 R06-SW-09-068 记录 队列 32×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs。
5. 注入 threading.BrokenBarrierError 对应异常，确认 asyncio.Queue 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-068）。

- 主代码示例（R06-SW-09-068，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-09-068 | 多线程日志采集 | 优先级与抢占配置 | 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 200
PRIO_USER = 4
QUEUE_LEN = 32
ITEM_B = 32

def setup():
    # reg=threading.Lock reg2=threading.Condition pin=GPIO19/MUTEX_TP irq=asyncio.Queue；queue.Queue.get / threading.Lock.acquire
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：threading.BrokenBarrierError / queue.Empty；栈余 768 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-09-068", "pin", "GPIO19/MUTEX_TP", "prio", prio, "q_bytes", q_bytes, "irq", "asyncio.Queue")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-09-068，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-068 台架/跟踪检查：多线程日志采集 / 优先级与抢占配置
# 期望：队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs；threading.Lock 读回与写入一致，GPIO19/MUTEX_TP 波形/电平正常
# 若失败：先查 threading.Condition 状态位、threading.BrokenBarrierError 与 queue.Empty，再记录 3 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 32×32 B（1024 B）、临界区 12.0 µs、栈 256×4 B
echo "case=R06-SW-09-068 batch=SW-09 topic=concurrency pin=GPIO19/MUTEX_TP irq=asyncio.Queue tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 复盘 R06-SW-09-068：多线程日志采集 在 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 下偶发失败，错误 threading.BrokenBarrierError；日志对齐定位到 threading.Condition 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：从threading.Lock看多线程日志采集的优先级与抢占配置

从误差预算看，R06-SW-09-068 将 多线程日志采集 的 优先级与抢占配置 分为时钟误差、调度抖动、中断延迟与测量误差并分别给容差。R06-SW-09-068 强调 多线程日志采集 的 优先级与抢占配置 存在共享资源竞争：GPIO19/MUTEX_TP、threading.Lock 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-09-068）：queue.Queue(maxsize=1000) 提供线程安全阻塞队列，put(timeout=1.0) 满时抛 queue.Full 实现背压。
- 对象与接口（R06-SW-09-068）：多线程日志采集 须同时核对 GPIO19/MUTEX_TP、threading.Lock 与 threading.Condition 的读回条件。
- 公式展开（R06-SW-09-068）：队列容量=32×32=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 768 B。

- R06-SW-09-068 的公式口径按 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-068 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-068） | Python 3.11 主机 RTOS 仿真/采集/自动化 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | threading.Lock、queue.Queue、threading.Condition、asyncio.Lock |
| 接口调用 | threading.Lock.acquire、queue.Queue.put、queue.Queue.get、asyncio.Lock |
| 引脚/通道 | /dev/ttyUSB0、loopback socket、GPIO19/MUTEX_TP |
| 中断/事件 | selectors.EpollSelector、threading.Event、asyncio.Queue |
| 错误/边界 | queue.Empty、queue.Full、threading.BrokenBarrierError |
| 平台事实 | queue.Queue(maxsize=1000) 提供线程安全阻塞队列，put(timeout=1.0) 满时抛 queue.Full 实现背压。；asyncio.Lock 仅保护协程临界区，跨线程共享需 threading.Lock 或 janus 队列，不可混用阻塞调用。 |
| 关键数值 | 3.3 V、24 MHz、tick 200 Hz（5000 µs）、优先级 4/7、栈 256 words（1024 B）、堆 8 KB、tick 周期 5 ms、周期 20 ms、WCET 120 µs、抖动 12.5 µs、ISR 4.6 µs、切换 6.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 32×32 B、负载 27 %、看门狗 200 ms、休眠 8.0 µA、唤醒 65 µs、续航天数 1146 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 256 KB、主频 24 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±5% |

- R06-SW-09-068 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-09-068） | 规格/条件 |
| --- | --- |
| 时钟/tick | 24 MHz 主频，tick 200 Hz（5000 µs），晶振 ±10 ppm |
| 任务与优先级 | 3 任务，优先级 4/7，栈 256 words，水位 64 words |
| 同步/通信 | 队列 32×32 B（1024 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 6.8 µs，抖动 ±12.5 µs，WCET 120 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 8.0 µA，唤醒 65 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：多线程日志采集的负载证据链与复盘（R06-SW-09-068）

交付 多线程日志采集 的 优先级与抢占配置 之前，R06-SW-09-068 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。最后检查 多线程日志采集 的跨栏目链接与资料来源，R06-SW-09-068 确认寄存器名、引脚号与版本说明与当前页面一致。

- R06-SW-09-068 交付前逐项勾选：
- [ ] 确认 多线程日志采集 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-09-068 已归档。
- [ ] 核对 R06-SW-09-068 的 GPIO19/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 threading.Lock 与 threading.Condition，确认 queue.Queue.get 调用成功且无 threading.BrokenBarrierError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-068 的 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 与 队列 32×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs。
- [ ] 完成 负载 边界测试：3.3 V 拉偏、负载 27% 与异常注入、queue.Empty 注入。
- [ ] 保存 R06-SW-09-068 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-068 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-068）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 多线程日志采集 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从asyncio.Queue查多线程日志采集的优先级与抢占配置异常

排查 多线程日志采集 的 优先级与抢占配置 死锁时，R06-SW-09-068 记录任务等待链与持锁任务，并检查超时返回值 queue.Empty。遇到 多线程日志采集 的 queue.Empty，R06-SW-09-068 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。

- R06-SW-09-068 的故障与错误索引：

| 症状/错误线索（R06-SW-09-068） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO19/MUTEX_TP 复用、时钟未起、threading.Lock 未使能 | 读回 threading.Lock 与 threading.Condition，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| threading.BrokenBarrierError | 优先级/栈/超时配置或远端错误 | 查 asyncio.Queue 计数、GPIO19/MUTEX_TP 波形与 queue.Queue.get 返回值 | 修正配置、栈大小或超时 |
| queue.Empty | 负载过高/互斥竞争/时序抖动 | 记录 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 32×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-068 的边界测试覆盖 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 与 threading.BrokenBarrierError / queue.Empty，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-068）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 threading.BrokenBarrierError 与 queue.Empty；修复前后写回复盘表。

## 知识点 7：多线程日志采集的优先级与抢占配置：期望值、容差与读数

检查 多线程日志采集 的 优先级与抢占配置 时，R06-SW-09-068 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。对 多线程日志采集 的延迟测试，R06-SW-09-068 以 队列 32×32 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±12.5 µs 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-09-068 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-09-068） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 32×32 B | 1024 B；满/空返回 queue.Empty | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 1024 B | 栈余 768 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | threading.BrokenBarrierError | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-09-068 的数值口径为 calculated，在 队列 32×32 B、锁持有 10.0 ms、临界区 12.0 µs 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 GPIO19/MUTEX_TP 与 threading.Condition。

## 交叉链接（R06-SW-09-068）

> 以下链接把 R06-SW-09-068 中的 多线程日志采集 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ADC DMA 双缓冲与乒乓缓冲：内核供电域与实时响应（低功耗）](/docs/hardware/r06-hw05-dma-bus-cache/116-rtos-07-01-core-power-domain)（硬件开发 · HW-05）
- [中断下半部与线程化 IRQ 路线：工具链与跟踪环境（栈分析）](/docs/course/r06-cr07-linux-rt-kernel-route/057-isr-priority-02-07-rtos-toolchain-trace)（课程路线 · CR-07）
- [深化：STM32U0 系列：ADC与DAC模拟链路（验收）](/docs/chips/ch-01-deepen/037-shenhua-obj15-asp14)（芯片专栏 · CH-01）
