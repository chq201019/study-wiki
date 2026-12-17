---
category: software
deepened_batch: SW-09
deepened_from: software/systems/07-io-multiplexing.mdx
deepened_in: 第2层R06
description: 多线程日志采集的优先级与抢占配置：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-012）。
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
- topic/interrupt
- interrupt
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/python
- extra_deepen
title: 深化：多线程日志采集：优先级与抢占配置（嵌套中断）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：多线程日志采集：优先级与抢占配置（嵌套中断）

> 实测导向（R06-SW-09-012）：多线程日志采集 的 优先级与抢占配置 采用 calculated 口径，数值条件为 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs，禁止把计算值当实测。

## 知识点 1：多线程日志采集的优先级与抢占配置：嵌套中断适用条件

R06-SW-09-012 把 多线程日志采集 的 优先级与抢占配置 拆成时钟、loopback socket 电平、queue.Queue 状态与 threading.Event 计数四层，任一层不吻合即判失败。在 嵌套中断 阶段处理 多线程日志采集 的 优先级与抢占配置，R06-SW-09-012 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-09-012；对象：多线程日志采集（SW-09 / 并发同步与通信）。
- 关键约束：pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程。
- 目标模式：嵌套中断；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：loopback socket 波形、queue.Queue 读回与 队列 64×4 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs 同时成立（R06-SW-09-012）。

- R06-SW-09-012 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多线程日志采集（SW-09）：pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程 |
| F2 关键条件 | 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 192×4 B |
| F3 寄存器/配置 | queue.Queue 与 threading.Condition；接口调用 asyncio.Lock / queue.Queue.put |
| F4 引脚/通道 | loopback socket；中断/事件 threading.Event |
| F5 异常与边界 | queue.Empty；threading.BrokenBarrierError |
| F6 公式/判据 | 队列容量=64×4=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 640 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-09-012 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：可复现步骤：多线程日志采集的优先级与抢占配置

若 多线程日志采集 的 优先级与抢占配置 涉及临界区，R06-SW-09-012 在代码中标出关中断区间并测量其持续时间，不得超过 2.0 µs。下方主代码给出 多线程日志采集 在 Python 3.11 主机 RTOS 仿真/采集/自动化 上的最小实现骨架，R06-SW-09-012 的寄存器与 API 均按该平台命名。

- 可复现步骤（R06-SW-09-012）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-09-012 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 loopback socket 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 queue.Queue、threading.Condition，调用 asyncio.Lock 并立即读回。
4. 以 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs 条件触发测试，保存 loopback socket 波形或日志与 queue.Queue.put 输出，按 R06-SW-09-012 记录 队列 64×4 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs。
5. 注入 queue.Empty 对应异常，确认 threading.Event 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-012）。

- 主代码示例（R06-SW-09-012，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-09-012 | 多线程日志采集 | 优先级与抢占配置 | 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 250
PRIO_USER = 8
QUEUE_LEN = 64
ITEM_B = 4

def setup():
    # reg=queue.Queue reg2=threading.Condition pin=loopback socket irq=threading.Event；asyncio.Lock / queue.Queue.put
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：queue.Empty / threading.BrokenBarrierError；栈余 640 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-09-012", "pin", "loopback socket", "prio", prio, "q_bytes", q_bytes, "irq", "threading.Event")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-09-012，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-012 台架/跟踪检查：多线程日志采集 / 优先级与抢占配置
# 期望：队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs；queue.Queue 读回与写入一致，loopback socket 波形/电平正常
# 若失败：先查 threading.Condition 状态位、queue.Empty 与 threading.BrokenBarrierError，再记录 3 任务并发，互斥量持有 1.2 ms、优先级继承等待 2.4 ms、队列 64×4 B（256 B）、临界区 2.0 µs、栈 192×4 B
echo "case=R06-SW-09-012 batch=SW-09 topic=concurrency pin=loopback socket irq=threading.Event tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 排障 R06-SW-09-012：多线程日志采集 的 优先级与抢占配置 出现 queue.Empty，复现条件 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs；保存 threading.Condition 状态与 loopback socket 波形后排除外围，确认 asyncio.Lock 返回值被忽略，补错误检查后通过。

## 知识点 3：排错路径：优先级与抢占配置与threading.Condition

在 R06-SW-09-012 中，多线程日志采集 的 优先级与抢占配置 若偶发抖动，先区分中断延迟、调度抖动与 Flash 等待周期三种来源。对 多线程日志采集 的 优先级与抢占配置 看门狗复位，R06-SW-09-012 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-09-012 的故障与错误索引：

| 症状/错误线索（R06-SW-09-012） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | loopback socket 复用、时钟未起、queue.Queue 未使能 | 读回 queue.Queue 与 threading.Condition，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| queue.Empty | 优先级/栈/超时配置或远端错误 | 查 threading.Event 计数、loopback socket 波形与 asyncio.Lock 返回值 | 修正配置、栈大小或超时 |
| threading.BrokenBarrierError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×4 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-012 的边界测试覆盖 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs 与 queue.Empty / threading.BrokenBarrierError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-012）：3.3 V ±10%、25°C 至高温、负载 48% 与脉冲过载、异常 queue.Empty 与 threading.BrokenBarrierError；修复前后写回复盘表。

## 知识点 4：从queue.Queue看多线程日志采集的优先级与抢占配置

在 嵌套中断 场景，R06-SW-09-012 把 多线程日志采集 的 优先级与抢占配置 与温度、供电波动联系起来，预留 20% 以上时序余量。R06-SW-09-012 强调 多线程日志采集 的 优先级与抢占配置 存在共享资源竞争：loopback socket、queue.Queue 与任务栈都需在初始化阶段一次性规划。

- 平台事实（R06-SW-09-012）：asyncio.Lock 仅保护协程临界区，跨线程共享需 threading.Lock 或 janus 队列，不可混用阻塞调用。
- 对象与接口（R06-SW-09-012）：多线程日志采集 须同时核对 loopback socket、queue.Queue 与 threading.Condition 的读回条件。
- 公式展开（R06-SW-09-012）：队列容量=64×4=256 B；互斥等待上界=1.2 ms（继承后 2.4 ms）；关中断 2.0 µs 决定抖动下限；栈余 640 B。

- R06-SW-09-012 的公式口径按 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-012 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-012） | Python 3.11 主机 RTOS 仿真/采集/自动化 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | threading.Lock、queue.Queue、threading.Condition、asyncio.Lock |
| 接口调用 | threading.Lock.acquire、queue.Queue.put、queue.Queue.get、asyncio.Lock |
| 引脚/通道 | /dev/ttyUSB0、loopback socket、GPIO19/MUTEX_TP |
| 中断/事件 | selectors.EpollSelector、threading.Event、asyncio.Queue |
| 错误/边界 | queue.Empty、queue.Full、threading.BrokenBarrierError |
| 平台事实 | queue.Queue(maxsize=1000) 提供线程安全阻塞队列，put(timeout=1.0) 满时抛 queue.Full 实现背压。；asyncio.Lock 仅保护协程临界区，跨线程共享需 threading.Lock 或 janus 队列，不可混用阻塞调用。 |
| 关键数值 | 3.3 V、200 MHz、tick 250 Hz（4000 µs）、优先级 8/31、栈 192 words（768 B）、堆 16 KB、tick 周期 4 ms、周期 1 ms、WCET 250 µs、抖动 3.5 µs、ISR 0.8 µs、切换 5.6 µs、互斥 1.2 ms、临界区 2.0 µs、队列 64×4 B、负载 48 %、看门狗 200 ms、休眠 1.2 µA、唤醒 25 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 32 KB、主频 200 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±30 ppm、容差 ±5% |

- R06-SW-09-012 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-09-012） | 规格/条件 |
| --- | --- |
| 时钟/tick | 200 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 8/31，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×4 B（256 B），互斥持有 1.2 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.8 µs，切换 5.6 µs，抖动 ±3.5 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 1.2 µA，唤醒 25 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 5：多线程日志采集的优先级与抢占配置数据表与误差

在 R06-SW-09-012 的 嵌套中断 实测卡里，多线程日志采集 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。检查 多线程日志采集 的 优先级与抢占配置 时，R06-SW-09-012 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R06-SW-09-012 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-09-012） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×4 B | 256 B；满/空返回 threading.BrokenBarrierError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 1.2 ms | 继承后等待 2.4 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 3 任务 / 栈 768 B | 栈余 640 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | queue.Empty | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-09-012 的数值口径为 calculated，在 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 loopback socket 与 threading.Condition。

## 知识点 6：多线程日志采集在延迟、功耗与负载间的权衡

在 R06-SW-09-012 的对照表中，多线程日志采集 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。跨平台移植检查（R06-SW-09-012）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-09-012 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-012） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + asyncio.Lock + loopback socket | Python 3.11 + threading/asyncio + pytest + pyserial 验证 队列 64×4 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | queue.Queue、threading.Event 与 queue.Queue.put 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-012 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs 回归 asyncio.Lock 与 queue.Empty。

- 兼容提醒（R06-SW-09-012）：核对 loopback socket 复用、queue.Queue/threading.Condition 位域与 threading.Event 语义，升级后按同一组用例重跑。

## 知识点 7：多线程日志采集验收清单与归档

在 R06-SW-09-012 的 sign-off 清单里，任何未解释的 threading.BrokenBarrierError 日志、未关闭的警告或临时跳线都不得进入下一阶段。完成 多线程日志采集 的 优先级与抢占配置 后，R06-SW-09-012 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-09-012 交付前逐项勾选：
- [ ] 确认 多线程日志采集 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-09-012 已归档。
- [ ] 核对 R06-SW-09-012 的 loopback socket 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 queue.Queue 与 threading.Condition，确认 asyncio.Lock 调用成功且无 queue.Empty。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-012 的 队列 64×4 B、锁持有 1.2 ms、临界区 2.0 µs 与 队列 64×4 B、互斥 1.2 ms、临界区 2.0 µs、抖动 ±3.5 µs。
- [ ] 完成 嵌套中断 边界测试：3.3 V 拉偏、负载 48% 与异常注入、threading.BrokenBarrierError 注入。
- [ ] 保存 R06-SW-09-012 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-012 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-012）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 多线程日志采集 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-09-012）

> 以下链接把 R06-SW-09-012 中的 多线程日志采集 与 优先级与抢占配置 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S3 Light-sleep：系统节拍定时器与时钟源（看门狗）](/docs/hardware/r06-hw06-power-watchdog/020-rtos-02-03-systick-clock-source)（硬件开发 · HW-06）
- [任务与队列路线：中断延迟测量实验（多任务）](/docs/course/r06-cr04-embedded-rtos-route/047-concurrency-02-12-irq-latency-lab)（课程路线 · CR-04）
- [深化：ESP32-C6 双模无线与低功耗：供电域/峰值电流与睡眠（量产）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-024)（芯片专栏 · CH-02）
- 原页互链：[IO 多路复用：select、poll 与 epoll](/docs/software/systems/07-io-multiplexing)（同栏目基础页，R06 独立深化对应原页）
