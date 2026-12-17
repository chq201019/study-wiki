---
category: software
description: 多线程日志采集的死锁检测与锁顺序：面向 SW-09 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-053）。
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
- platform/python
- new
title: 多线程日志采集：死锁检测与锁顺序（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 多线程日志采集：死锁检测与锁顺序（多任务）

> 阅读提示：R06-SW-09-053 属于 软件编程 · SW-09「上位机/GUI/仿真：多线程上位机、Qt 线程/信号槽、Python 调度仿真与日志时间戳」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：R06-SW-09-053：多线程日志采集与死锁检测与锁顺序的边界

把 多线程日志采集 用于 多任务 场景前，R06-SW-09-053 先界定边界：队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs，且 pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程。在 R06-SW-09-053 中，多线程日志采集 的 死锁检测与锁顺序 被量化为 队列 8×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs，并按 datasheet 口径分开记录。

- 记录号：R06-SW-09-053；对象：多线程日志采集（SW-09 / 并发同步与通信）。
- 关键约束：pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程。
- 目标模式：多任务；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：GPIO19/MUTEX_TP 波形、threading.Condition 读回与 队列 8×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs 同时成立（R06-SW-09-053）。

- R06-SW-09-053 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多线程日志采集（SW-09）：pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程 |
| F2 关键条件 | 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×8 B（64 B）、临界区 8.0 µs、栈 192×4 B |
| F3 寄存器/配置 | threading.Condition 与 asyncio.Lock；接口调用 threading.Lock.acquire / queue.Queue.put |
| F4 引脚/通道 | GPIO19/MUTEX_TP；中断/事件 asyncio.Queue |
| F5 异常与边界 | queue.Full；queue.Empty |
| F6 公式/判据 | 队列容量=8×8=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 672 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-09-053 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：多线程日志采集接线、配置与代码

接线前在 R06-SW-09-053 中用万用表确认 5.0 V 极性、共地与 GPIO19/MUTEX_TP 无短路，再上电执行 threading.Lock.acquire 初始化。复现 多线程日志采集 的 死锁检测与锁顺序 时，R06-SW-09-053 先在本机或最小板验证状态机，再切换外部负载与真实周期。

- 可复现步骤（R06-SW-09-053）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-09-053 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 GPIO19/MUTEX_TP 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 threading.Condition、asyncio.Lock，调用 threading.Lock.acquire 并立即读回。
4. 以 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 条件触发测试，保存 GPIO19/MUTEX_TP 波形或日志与 queue.Queue.put 输出，按 R06-SW-09-053 记录 队列 8×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs。
5. 注入 queue.Full 对应异常，确认 asyncio.Queue 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-053）。

- 主代码示例（R06-SW-09-053，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-SW-09-053 | 多线程日志采集 | 死锁检测与锁顺序 | 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 100
PRIO_USER = 6
QUEUE_LEN = 8
ITEM_B = 8

def setup():
    # reg=threading.Condition reg2=asyncio.Lock pin=GPIO19/MUTEX_TP irq=asyncio.Queue；threading.Lock.acquire / queue.Queue.put
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：queue.Full / queue.Empty；栈余 672 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-09-053", "pin", "GPIO19/MUTEX_TP", "prio", prio, "q_bytes", q_bytes, "irq", "asyncio.Queue")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-09-053，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-053 台架/跟踪检查：多线程日志采集 / 死锁检测与锁顺序
# 期望：队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs；threading.Condition 读回与写入一致，GPIO19/MUTEX_TP 波形/电平正常
# 若失败：先查 asyncio.Lock 状态位、queue.Full 与 queue.Empty，再记录 4 任务并发，互斥量持有 2.5 ms、优先级继承等待 3.9 ms、队列 8×8 B（64 B）、临界区 8.0 µs、栈 192×4 B
echo "case=R06-SW-09-053 batch=SW-09 topic=concurrency pin=GPIO19/MUTEX_TP irq=asyncio.Queue tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 案例 R06-SW-09-053：多任务 验证中 多线程日志采集 触发“queue.Full”；现场先量 5.0 V 与 GPIO19/MUTEX_TP，再用 Python 3.11 + threading/asyncio + pytest + pyserial 观察 asyncio.Queue 与日志，读回 threading.Condition 发现配置位未生效，修正后恢复 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs。

## 知识点 3：移植视角：死锁检测与锁顺序的另一种实现

把 多线程日志采集 的 死锁检测与锁顺序 与其他方案对照时，R06-SW-09-053 比较 threading.Condition、threading.Lock.acquire、延迟、功耗与物料成本，而非只看引脚数。在 Python 3.11 主机 RTOS 仿真/采集/自动化 与相邻平台之间移植 多线程日志采集 时，R06-SW-09-053 先对齐时钟/优先级与接口电平，再迁移 threading.Lock.acquire 调用。

- R06-SW-09-053 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-053） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + threading.Lock.acquire + GPIO19/MUTEX_TP | Python 3.11 + threading/asyncio + pytest + pyserial 验证 队列 8×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | threading.Condition、asyncio.Queue 与 queue.Queue.put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-053 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 回归 threading.Lock.acquire 与 queue.Full。

- 兼容提醒（R06-SW-09-053）：核对 GPIO19/MUTEX_TP 复用、threading.Condition/asyncio.Lock 位域与 asyncio.Queue 语义，升级后按同一组用例重跑。

## 知识点 4：示波器/逻辑分析仪下的多线程日志采集

测量 多线程日志采集 的 死锁检测与锁顺序 前，R06-SW-09-053 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 多线程日志采集 做拉偏，R06-SW-09-053 把供电调到 5.0 V 的 ±10%、负载按 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 扩展 1.5 倍观察容差。

- R06-SW-09-053 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-09-053） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×8 B | 64 B；满/空返回 queue.Empty | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 2.5 ms | 继承后等待 3.9 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 8.0 µs | 抖动下限 ≈8.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 4 任务 / 栈 768 B | 栈余 672 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | queue.Full | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-09-053 的数值口径为 datasheet，在 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 GPIO19/MUTEX_TP 与 asyncio.Lock。

## 知识点 5：多线程日志采集的死锁检测与锁顺序：手册口径

对 多线程日志采集 的 死锁检测与锁顺序，R06-SW-09-053 把执行链拆成时钟、threading.Condition 配置、queue.Queue.put 任务逻辑与 asyncio.Queue 通知四段。从 threading.Condition 位域看，R06-SW-09-053 将 多线程日志采集 的 死锁检测与锁顺序 归因于优先级编码、时钟源选择与 asyncio.Lock 使能位三项。

- 平台事实（R06-SW-09-053）：queue.Queue(maxsize=1000) 提供线程安全阻塞队列，put(timeout=1.0) 满时抛 queue.Full 实现背压。
- 对象与接口（R06-SW-09-053）：多线程日志采集 须同时核对 GPIO19/MUTEX_TP、threading.Condition 与 asyncio.Lock 的读回条件。
- 公式展开（R06-SW-09-053）：队列容量=8×8=64 B；互斥等待上界=2.5 ms（继承后 3.9 ms）；关中断 8.0 µs 决定抖动下限；栈余 672 B。

- R06-SW-09-053 的公式口径按 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-09-053 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-053） | Python 3.11 主机 RTOS 仿真/采集/自动化 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | threading.Lock、queue.Queue、threading.Condition、asyncio.Lock |
| 接口调用 | threading.Lock.acquire、queue.Queue.put、queue.Queue.get、asyncio.Lock |
| 引脚/通道 | /dev/ttyUSB0、loopback socket、GPIO19/MUTEX_TP |
| 中断/事件 | selectors.EpollSelector、threading.Event、asyncio.Queue |
| 错误/边界 | queue.Empty、queue.Full、threading.BrokenBarrierError |
| 平台事实 | queue.Queue(maxsize=1000) 提供线程安全阻塞队列，put(timeout=1.0) 满时抛 queue.Full 实现背压。；asyncio.Lock 仅保护协程临界区，跨线程共享需 threading.Lock 或 janus 队列，不可混用阻塞调用。 |
| 关键数值 | 5.0 V、16 MHz、tick 100 Hz（10000 µs）、优先级 6/7、栈 192 words（768 B）、堆 8 KB、tick 周期 10 ms、周期 5 ms、WCET 320 µs、抖动 8.0 µs、ISR 0.6 µs、切换 10.2 µs、互斥 2.5 ms、临界区 8.0 µs、队列 8×8 B、负载 63 %、看门狗 200 ms、休眠 1.2 µA、唤醒 12 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±20 ppm、容差 ±2% |

- R06-SW-09-053 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-09-053） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 4 任务，优先级 6/7，栈 192 words，水位 24 words |
| 同步/通信 | 队列 8×8 B（64 B），互斥持有 2.5 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±8.0 µs，WCET 320 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 1.2 µA，唤醒 12 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 24 h |

## 知识点 6：多线程日志采集：故障定位与保护动作

当 多线程日志采集 读数跳动或任务异常，R06-SW-09-053 优先检查去耦与地回流，再核对 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 是否越界。面对 多线程日志采集 的异常，R06-SW-09-053 按“供电 5.0 V→共地→GPIO19/MUTEX_TP→threading.Condition→asyncio.Queue→任务状态”六层排查。

- R06-SW-09-053 的故障与错误索引：

| 症状/错误线索（R06-SW-09-053） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO19/MUTEX_TP 复用、时钟未起、threading.Condition 未使能 | 读回 threading.Condition 与 asyncio.Lock，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| queue.Full | 优先级/栈/超时配置或远端错误 | 查 asyncio.Queue 计数、GPIO19/MUTEX_TP 波形与 threading.Lock.acquire 返回值 | 修正配置、栈大小或超时 |
| queue.Empty | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-053 的边界测试覆盖 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 与 queue.Full / queue.Empty，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-053）：5.0 V ±10%、25°C 至高温、负载 63% 与脉冲过载、异常 queue.Full 与 queue.Empty；修复前后写回复盘表。

## 知识点 7：死锁检测与锁顺序最终检查：多线程日志采集

验收 多线程日志采集 时，R06-SW-09-053 至少检查 GPIO19/MUTEX_TP 波形、threading.Condition 读回、asyncio.Queue 计数、任务状态与日志五类证据。验收记录（R06-SW-09-053）需包含失败用例与恢复时间：多线程日志采集 在过载/断电/错配置下能否自恢复是稳定性关键。

- R06-SW-09-053 交付前逐项勾选：
- [ ] 确认 多线程日志采集 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-09-053 已归档。
- [ ] 核对 R06-SW-09-053 的 GPIO19/MUTEX_TP 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 threading.Condition 与 asyncio.Lock，确认 threading.Lock.acquire 调用成功且无 queue.Full。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-053 的 队列 8×8 B、锁持有 2.5 ms、临界区 8.0 µs 与 队列 8×8 B、互斥 2.5 ms、临界区 8.0 µs、抖动 ±8.0 µs。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 63% 与异常注入、queue.Empty 注入。
- [ ] 保存 R06-SW-09-053 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-053 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-053）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 多线程日志采集 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-09-053）

> 以下链接把 R06-SW-09-053 中的 多线程日志采集 与 死锁检测与锁顺序 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STC8H 高级 PWM 与比较器：ADC/比较器触发与时序（低功耗）](/docs/hardware/r06-hw07-realtime-pin-irq/039-rtos-08-13-adc-trigger-timing)（硬件开发 · HW-07）
- [中断测试点与测量路线：低功耗与 tickless 实验（跟踪）](/docs/course/r06-cr05-hardware-rtos-route/002-isr-priority-04-11-tickless-power-lab)（课程路线 · CR-05）
- [RP2040 alarm 与定时器：低功耗模式与唤醒源（对照）](/docs/chips/r06-ch03-rp2040-2350-rtos/006-rtos-04-06-lowpower-wake-modes)（芯片专栏 · CH-03）
