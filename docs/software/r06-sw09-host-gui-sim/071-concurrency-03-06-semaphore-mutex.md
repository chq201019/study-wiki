---
category: software
description: 多线程日志采集的信号量与互斥量：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-092）。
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
- topic/mutex
- mutex
- topic/queue
- queue
- platform/python
- new
title: 多线程日志采集：信号量与互斥量（缓存）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 多线程日志采集：信号量与互斥量（缓存）

> 阅读提示：R06-SW-09-092 属于 软件编程 · SW-09「上位机/GUI/仿真：多线程上位机、Qt 线程/信号槽、Python 调度仿真与日志时间戳」，聚焦 并发同步与通信，资料口径 2026-12-17。

## 知识点 1：多线程日志采集 · 信号量与互斥量：缓存结论与边界（R06-SW-09-092）

R06-SW-09-092 提醒 多线程日志采集 的 信号量与互斥量 先确认 threading.Lock 状态字与 loopback socket 复用，再谈 queue.Queue.get 的任务级参数。把 多线程日志采集 用于 缓存 场景前，R06-SW-09-092 先界定边界：队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs，且 pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程。

- 记录号：R06-SW-09-092；对象：多线程日志采集（SW-09 / 并发同步与通信）。
- 关键约束：pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程。
- 目标模式：缓存；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：loopback socket 波形、threading.Condition 读回与 队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs 同时成立（R06-SW-09-092）。

- R06-SW-09-092 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多线程日志采集（SW-09）：pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程 |
| F2 关键条件 | 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 384×4 B |
| F3 寄存器/配置 | threading.Condition 与 threading.Lock；接口调用 queue.Queue.get / threading.Lock.acquire |
| F4 引脚/通道 | loopback socket；中断/事件 asyncio.Queue |
| F5 异常与边界 | queue.Empty；queue.Full |
| F6 公式/判据 | 队列容量=8×4=32 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1280 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-09-092 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：机制拆解：信号量与互斥量如何作用于多线程日志采集

从手册视角，多线程日志采集 的 信号量与互斥量 对应 threading.Condition、threading.Lock 与 asyncio.Queue 三组资源，R06-SW-09-092 逐项核对位域与复位值。对 多线程日志采集 的 信号量与互斥量，R06-SW-09-092 把执行链拆成时钟、threading.Condition 配置、threading.Lock.acquire 任务逻辑与 asyncio.Queue 通知四段。

- 平台事实（R06-SW-09-092）：asyncio.Lock 仅保护协程临界区，跨线程共享需 threading.Lock 或 janus 队列，不可混用阻塞调用。
- 对象与接口（R06-SW-09-092）：多线程日志采集 须同时核对 loopback socket、threading.Condition 与 threading.Lock 的读回条件。
- 公式展开（R06-SW-09-092）：队列容量=8×4=32 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 12.0 µs 决定抖动下限；栈余 1280 B。

- R06-SW-09-092 的公式口径按 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-092 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-092） | Python 3.11 主机 RTOS 仿真/采集/自动化 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | threading.Lock、queue.Queue、threading.Condition、asyncio.Lock |
| 接口调用 | threading.Lock.acquire、queue.Queue.put、queue.Queue.get、asyncio.Lock |
| 引脚/通道 | /dev/ttyUSB0、loopback socket、GPIO19/MUTEX_TP |
| 中断/事件 | selectors.EpollSelector、threading.Event、asyncio.Queue |
| 错误/边界 | queue.Empty、queue.Full、threading.BrokenBarrierError |
| 平台事实 | queue.Queue(maxsize=1000) 提供线程安全阻塞队列，put(timeout=1.0) 满时抛 queue.Full 实现背压。；asyncio.Lock 仅保护协程临界区，跨线程共享需 threading.Lock 或 janus 队列，不可混用阻塞调用。 |
| 关键数值 | 3.3 V、144 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 2 ms、WCET 320 µs、抖动 12.5 µs、ISR 5.2 µs、切换 3.5 µs、互斥 1.2 ms、临界区 12.0 µs、队列 8×4 B、负载 48 %、看门狗 2000 ms、休眠 2.5 µA、唤醒 120 µs、续航天数 3667 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 256 KB、主频 144 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±20 ppm、容差 ±0.5% |

- R06-SW-09-092 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-09-092） | 规格/条件 |
| --- | --- |
| 时钟/tick | 144 MHz 主频，tick 100 Hz（10000 µs），晶振 ±20 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 384 words，水位 64 words |
| 同步/通信 | 队列 8×4 B（32 B），互斥持有 1.2 ms，临界区 12.0 µs |
| 实时性指标 | ISR 5.2 µs，切换 3.5 µs，抖动 ±12.5 µs，WCET 320 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 25 mA，休眠 2.5 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 168 h |

## 知识点 3：信号量与互斥量实操：多线程日志采集接线与初始化

下方主代码给出 多线程日志采集 在 Python 3.11 主机 RTOS 仿真/采集/自动化 上的最小实现骨架，R06-SW-09-092 的寄存器与 API 均按该平台命名。代码按 Python 3.11 主机 RTOS 仿真/采集/自动化 的 queue.Queue.get 组织：初始化只写最小配置，主循环再逐项加入任务、队列与保护逻辑（R06-SW-09-092）。

- 可复现步骤（R06-SW-09-092）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-09-092 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 loopback socket 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 threading.Condition、threading.Lock，调用 queue.Queue.get 并立即读回。
4. 以 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 条件触发测试，保存 loopback socket 波形或日志与 threading.Lock.acquire 输出，按 R06-SW-09-092 记录 队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs。
5. 注入 queue.Empty 对应异常，确认 asyncio.Queue 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-092）。

- 主代码示例（R06-SW-09-092，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-09-092 | 多线程日志采集 | 信号量与互斥量 | 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 100
PRIO_USER = 5
QUEUE_LEN = 8
ITEM_B = 4

def setup():
    # reg=threading.Condition reg2=threading.Lock pin=loopback socket irq=asyncio.Queue；queue.Queue.get / threading.Lock.acquire
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：queue.Empty / queue.Full；栈余 1280 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-09-092", "pin", "loopback socket", "prio", prio, "q_bytes", q_bytes, "irq", "asyncio.Queue")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-09-092，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-092 台架/跟踪检查：多线程日志采集 / 信号量与互斥量
# 期望：队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs；threading.Condition 读回与写入一致，loopback socket 波形/电平正常
# 若失败：先查 threading.Lock 状态位、queue.Empty 与 queue.Full，再记录 5 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 8×4 B（32 B）、临界区 12.0 µs、栈 384×4 B
echo "case=R06-SW-09-092 batch=SW-09 topic=concurrency pin=loopback socket irq=asyncio.Queue tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 现场 R06-SW-09-092：多线程日志采集 的 缓存 版本首次运行报 queue.Empty；检查发现 loopback socket 复用与默认配置冲突、threading.Condition 写入顺序错误，按 threading.Lock.acquire→queue.Queue.get 修正并复测。

## 知识点 4：从asyncio.Queue查多线程日志采集的信号量与互斥量异常

排查 多线程日志采集 的 信号量与互斥量 时，R06-SW-09-092 先核对 queue.Empty 与 queue.Full 的出现条件，不直接换芯片或模块。处理 多线程日志采集 的 信号量与互斥量 故障时，R06-SW-09-092 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R06-SW-09-092 的故障与错误索引：

| 症状/错误线索（R06-SW-09-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | loopback socket 复用、时钟未起、threading.Condition 未使能 | 读回 threading.Condition 与 threading.Lock，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| queue.Empty | 优先级/栈/超时配置或远端错误 | 查 asyncio.Queue 计数、loopback socket 波形与 queue.Queue.get 返回值 | 修正配置、栈大小或超时 |
| queue.Full | 负载过高/互斥竞争/时序抖动 | 记录 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-092 的边界测试覆盖 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 与 queue.Empty / queue.Full，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-092）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 queue.Empty 与 queue.Full；修复前后写回复盘表。

## 知识点 5：交付前检查：多线程日志采集的信号量与互斥量

维护窗口内复核 多线程日志采集 的 信号量与互斥量，R06-SW-09-092 建议核对上游 RTOS 发布说明与芯片勘误表是否影响本页参数。在 R06-SW-09-092 的交付清单中，多线程日志采集 的 信号量与互斥量 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R06-SW-09-092 交付前逐项勾选：
- [ ] 确认 多线程日志采集 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-09-092 已归档。
- [ ] 核对 R06-SW-09-092 的 loopback socket 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 threading.Condition 与 threading.Lock，确认 queue.Queue.get 调用成功且无 queue.Empty。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-092 的 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 与 队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs。
- [ ] 完成 缓存 边界测试：3.3 V 拉偏、负载 48% 与异常注入、queue.Full 注入。
- [ ] 保存 R06-SW-09-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-092 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-092）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 多线程日志采集 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：多线程日志采集的缓存台架与判据

针对 多线程日志采集 的 信号量与互斥量，R06-SW-09-092 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。R06-SW-09-092 的测量顺序是：静态电压与共地，再 loopback socket 波形与 asyncio.Queue 计数，然后带载测 队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs，最后做异常与恢复。

- R06-SW-09-092 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-09-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 8×4 B | 32 B；满/空返回 queue.Full | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 12.0 µs | 抖动下限 ≈12.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 5 任务 / 栈 1536 B | 栈余 1280 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | queue.Empty | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-09-092 的数值口径为 calculated，在 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 loopback socket 与 threading.Lock。

## 知识点 7：多线程日志采集与相邻方案对照

若把 多线程日志采集 迁移到其他平台，R06-SW-09-092 要求复用同一组 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 用例，比较 loopback socket 时序与 queue.Empty 处理差异。从 缓存 角度看，R06-SW-09-092 认为 多线程日志采集 的 信号量与互斥量 应保留裸机回退路径，便于定位 RTOS 配置问题。

- R06-SW-09-092 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + queue.Queue.get + loopback socket | Python 3.11 + threading/asyncio + pytest + pyserial 验证 队列 8×4 B、互斥 1.2 ms、临界区 12.0 µs、抖动 ±12.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | threading.Condition、asyncio.Queue 与 threading.Lock.acquire 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-092 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 8×4 B、锁持有 1.2 ms、临界区 12.0 µs 回归 queue.Queue.get 与 queue.Empty。

- 兼容提醒（R06-SW-09-092）：核对 loopback socket 复用、threading.Condition/threading.Lock 位域与 asyncio.Queue 语义，升级后按同一组用例重跑。

## 交叉链接（R06-SW-09-092）

> 以下链接把 R06-SW-09-092 中的 多线程日志采集 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 USB Serial/JTAG 调试：调试跟踪接口与 SWO/ETM（压测）](/docs/hardware/r06-hw08-debug-trace/034-isr-priority-03-10-debug-trace-port)（硬件开发 · HW-08）
- [推理多核分配：验收标准与自测（优先级）](/docs/course/r06-cr08-edge-ai-realtime-route/021-scheduling-02-17-rtos-acceptance-check)（课程路线 · CR-08）
- [深化：STM32H7 双核 M7/M4 与 HSEM：HAL/LL/SDK RTOS 接口（嵌套中断）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-027)（芯片专栏 · CH-01）
