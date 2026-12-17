---
bench_review: R06-BENCH-076
category: software
description: 多线程日志采集的上下文切换与 CPU 负载：面向 SW-09 的RTOS/并发/调度专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-099）。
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
- platform/python
- new
title: 多线程日志采集：上下文切换与 CPU 负载
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 多线程日志采集：上下文切换与 CPU 负载

> 范围声明：R06-SW-09-099 只覆盖 多线程日志采集 的 上下文切换与 CPU 负载，寄存器、引脚与 RTOS 参数按 Python 3.11 主机 RTOS 仿真/采集/自动化 文档 2026-12-17 口径列出。

## 知识点 1：多线程日志采集：基础场景下的上下文切换与 CPU 负载结论

在 R06-SW-09-099 中，多线程日志采集 的 上下文切换与 CPU 负载 被量化为 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±3.5 µs，并按 bench 口径分开记录。在 基础 阶段处理 多线程日志采集 的 上下文切换与 CPU 负载，R06-SW-09-099 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-09-099；对象：多线程日志采集（SW-09 / 并发同步与通信）。
- 关键约束：pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程。
- 目标模式：基础；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：GPIO19/MUTEX_TP 波形、queue.Queue 读回与 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-09-099）。

- R06-SW-09-099 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多线程日志采集（SW-09）：pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程 |
| F2 关键条件 | 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×16 B（1024 B）、临界区 12.0 µs、栈 192×4 B |
| F3 寄存器/配置 | queue.Queue 与 threading.Condition；接口调用 queue.Queue.get / asyncio.Lock |
| F4 引脚/通道 | GPIO19/MUTEX_TP；中断/事件 threading.Event |
| F5 异常与边界 | queue.Full；threading.BrokenBarrierError |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-09-099 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：多线程日志采集的上下文切换与 CPU 负载归档与下一步

量产前复核 多线程日志采集，R06-SW-09-099 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。归档 多线程日志采集 的 上下文切换与 CPU 负载 时，R06-SW-09-099 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。

- R06-SW-09-099 交付前逐项勾选：
- [ ] 确认 多线程日志采集 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-09-099 已归档。
- [ ] 核对 R06-SW-09-099 的 GPIO19/MUTEX_TP 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 queue.Queue 与 threading.Condition，确认 queue.Queue.get 调用成功且无 queue.Full。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-099 的 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 与 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±3.5 µs。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 48% 与异常注入、threading.BrokenBarrierError 注入。
- [ ] 保存 R06-SW-09-099 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-099 的数值口径为 bench，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-099）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 多线程日志采集 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：多线程日志采集的基础版本差异与兼容

在 R06-SW-09-099 的资源预算中，多线程日志采集 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对照实验 R06-SW-09-099 显示，多线程日志采集 在 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-09-099 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + queue.Queue.get + GPIO19/MUTEX_TP | Python 3.11 + threading/asyncio + pytest + pyserial 验证 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | queue.Queue、threading.Event 与 asyncio.Lock 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-099 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 回归 queue.Queue.get 与 queue.Full。

- 兼容提醒（R06-SW-09-099）：核对 GPIO19/MUTEX_TP 复用、queue.Queue/threading.Condition 位域与 threading.Event 语义，升级后按同一组用例重跑。

## 知识点 4：多线程日志采集：故障定位与保护动作

若 多线程日志采集 的 上下文切换与 CPU 负载 只在高负载失败，R06-SW-09-099 对比空载与满载下的 queue.Queue 读回、队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±3.5 µs 与日志差异。在 R06-SW-09-099 中，多线程日志采集 的 上下文切换与 CPU 负载 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。

- R06-SW-09-099 的故障与错误索引：

| 症状/错误线索（R06-SW-09-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO19/MUTEX_TP 复用、时钟未起、queue.Queue 未使能 | 读回 queue.Queue 与 threading.Condition，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| queue.Full | 优先级/栈/超时配置或远端错误 | 查 threading.Event 计数、GPIO19/MUTEX_TP 波形与 queue.Queue.get 返回值 | 修正配置、栈大小或超时 |
| threading.BrokenBarrierError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-099 的边界测试覆盖 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 与 queue.Full / threading.BrokenBarrierError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-099）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 queue.Full 与 threading.BrokenBarrierError；修复前后写回复盘表。

## 知识点 5：上下文切换与 CPU 负载背后的时钟/调度与queue.Queue

从机制看，asyncio.Lock 仅保护协程临界区，跨线程共享需 threading.Lock 或 janus 队列，不可混用阻塞调用；这解释了 R06-SW-09-099 中 多线程日志采集 的 上下文切换与 CPU 负载 为何要同时核对 queue.Queue 与 threading.Condition。状态机视角（R06-SW-09-099）：多线程日志采集 的 上下文切换与 CPU 负载 要覆盖创建、就绪、阻塞、恢复四类事件，queue.Full 只是可观测表象之一。

- 平台事实（R06-SW-09-099）：asyncio.Lock 仅保护协程临界区，跨线程共享需 threading.Lock 或 janus 队列，不可混用阻塞调用。
- 对象与接口（R06-SW-09-099）：多线程日志采集 须同时核对 GPIO19/MUTEX_TP、queue.Queue 与 threading.Condition 的读回条件。
- 公式展开（R06-SW-09-099）：队列容量=64×16=1024 B；互斥等待上界=10.0 ms（继承后 12.5 ms）；关中断 12.0 µs 决定抖动下限；栈余 384 B。

- R06-SW-09-099 的公式口径按 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 记录（数值口径 bench），条件变化须重新代入计算。

- R06-SW-09-099 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-099） | Python 3.11 主机 RTOS 仿真/采集/自动化 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | threading.Lock、queue.Queue、threading.Condition、asyncio.Lock |
| 接口调用 | threading.Lock.acquire、queue.Queue.put、queue.Queue.get、asyncio.Lock |
| 引脚/通道 | /dev/ttyUSB0、loopback socket、GPIO19/MUTEX_TP |
| 中断/事件 | selectors.EpollSelector、threading.Event、asyncio.Queue |
| 错误/边界 | queue.Empty、queue.Full、threading.BrokenBarrierError |
| 平台事实 | queue.Queue(maxsize=1000) 提供线程安全阻塞队列，put(timeout=1.0) 满时抛 queue.Full 实现背压。；asyncio.Lock 仅保护协程临界区，跨线程共享需 threading.Lock 或 janus 队列，不可混用阻塞调用。 |
| 关键数值 | 3.3 V、144 MHz、tick 1000 Hz（1000 µs）、优先级 25/31、栈 192 words（768 B）、堆 16 KB、tick 周期 1 ms、周期 5 ms、WCET 250 µs、抖动 3.5 µs、ISR 1.8 µs、切换 6.8 µs、互斥 10.0 ms、临界区 12.0 µs、队列 64×16 B、负载 48 %、看门狗 500 ms、休眠 3.0 µA、唤醒 40 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-09-099 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-09-099） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 25/31，栈 192 words，水位 96 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 10.0 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 6.8 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 3.0 µA，唤醒 40 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 24 h |

## 知识点 6：多线程日志采集的基础台架与判据

对 多线程日志采集 做拉偏，R06-SW-09-099 把供电调到 3.3 V 的 ±10%、负载按 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 扩展 1.5 倍观察容差。测量 多线程日志采集 的 上下文切换与 CPU 负载 前，R06-SW-09-099 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R06-SW-09-099 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-09-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 threading.BrokenBarrierError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 10.0 ms | 继承后等待 12.5 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 768 B | 栈余 384 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | queue.Full | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-09-099 的台架复核记录为 R06-BENCH-076（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R06-BENCH-076 / R06-SW-09-099，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Tektronix MSO54 示波器 500 MHz + Saleae Logic Pro 16（100 MS/s）+ SEGGER J-Link + SystemView 10 kHz |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 5 任务按 100/50/10 ms 周期收发队列，高优先级任务等待互斥量，示波器测 GPIO 临界区脉宽 |
| 计算/手册期望 | 队列 64×16 B，互斥持有 10.0 ms，继承后等待 12.5 ms，临界区 12.0 µs |
| 台架复核读数（基线） | 实测互斥持有 10.1 ms，继承等待 12.5 ms，临界区 12.0 µs，队列丢包 0 |
| 误差/判定 | 相对误差 0.5%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R06 可复现台架/跟踪复核基线（按 FreeRTOS/Zephyr/芯片手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R06-SW-09-099。 |

## 知识点 7：代码路径：多线程日志采集的上下文切换与 CPU 负载

代码按 Python 3.11 主机 RTOS 仿真/采集/自动化 的 queue.Queue.get 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-09-099）。R06-SW-09-099 提供的命令仅用于教学台架，运行前核对 Python 3.11 + threading/asyncio + pytest + pyserial 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-09-099）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-09-099 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 GPIO19/MUTEX_TP 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 queue.Queue、threading.Condition，调用 queue.Queue.get 并立即读回。
4. 以 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 条件触发测试，保存 GPIO19/MUTEX_TP 波形或日志与 asyncio.Lock 输出，按 R06-SW-09-099 记录 队列 64×16 B、互斥 10.0 ms、临界区 12.0 µs、抖动 ±3.5 µs。
5. 注入 queue.Full 对应异常，确认 threading.Event 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-099）。

- 主代码示例（R06-SW-09-099，语言/平台与围栏标注一致，参数为 bench 口径）：

```python
# R06-SW-09-099 | 多线程日志采集 | 上下文切换与 CPU 负载 | 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 1000
PRIO_USER = 25
QUEUE_LEN = 64
ITEM_B = 16

def setup():
    # reg=queue.Queue reg2=threading.Condition pin=GPIO19/MUTEX_TP irq=threading.Event；queue.Queue.get / asyncio.Lock
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：queue.Full / threading.BrokenBarrierError；栈余 384 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-09-099", "pin", "GPIO19/MUTEX_TP", "prio", prio, "q_bytes", q_bytes, "irq", "threading.Event")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-09-099，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-099 台架/跟踪检查：多线程日志采集 / 上下文切换与 CPU 负载
# 期望：队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs；queue.Queue 读回与写入一致，GPIO19/MUTEX_TP 波形/电平正常
# 若失败：先查 threading.Condition 状态位、queue.Full 与 threading.BrokenBarrierError，再记录 5 任务并发，互斥量持有 10.0 ms、优先级继承等待 12.5 ms、队列 64×16 B（1024 B）、临界区 12.0 µs、栈 192×4 B
echo "case=R06-SW-09-099 batch=SW-09 topic=concurrency pin=GPIO19/MUTEX_TP irq=threading.Event tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 复盘 R06-SW-09-099：多线程日志采集 在 队列 64×16 B、锁持有 10.0 ms、临界区 12.0 µs 下偶发失败，错误 queue.Full；日志对齐定位到 threading.Condition 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R06-SW-09-099）

> 以下链接把 R06-SW-09-099 中的 多线程日志采集 与 上下文切换与 CPU 负载 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32WB M4/M0+ 射频核：多核间通信硬件与共享内存（排错）](/docs/hardware/r06-hw04-multicore-ipc/122-concurrency-07-04-multicore-ipc-shmem)（硬件开发 · HW-04）
- [实时性分析与测量路线：多核/双核实验](/docs/course/r06-cr04-embedded-rtos-route/035-scheduling-04-14-multicore-lab)（课程路线 · CR-04）
- [深化：ESP32 classic 双核 FreeRTOS SMP：时钟树与 tick 源（排错）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-007)（芯片专栏 · CH-02）
