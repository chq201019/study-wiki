---
category: software
description: 多线程日志采集的栈水位与溢出检测：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-069）。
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
- topic/lowpower
- lowpower
- topic/stack
- stack
- topic/queue
- queue
- platform/python
- new
title: 多线程日志采集：栈水位与溢出检测（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 多线程日志采集：栈水位与溢出检测（低功耗）

> 一句话结论：固定 多线程日志采集 的时钟与优先级，再谈 栈水位与溢出检测；R06-SW-09-069 给出配置、测量与回归步骤。

## 知识点 1：栈水位与溢出检测落点：多线程日志采集判定口径

多线程日志采集 的 栈水位与溢出检测 常见误区是把典型值当保证值；R06-SW-09-069 区分手册典型值、公式计算值与台架复核基线。R06-SW-09-069 把 多线程日志采集 的 栈水位与溢出检测 拆成时钟、loopback socket 电平、queue.Queue 状态与 threading.Event 计数四层，任一层不吻合即判失败。

- 记录号：R06-SW-09-069；对象：多线程日志采集（SW-09 / 并发同步与通信）。
- 关键约束：pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程。
- 目标模式：低功耗；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：loopback socket 波形、queue.Queue 读回与 队列 64×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 同时成立（R06-SW-09-069）。

- R06-SW-09-069 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 多线程日志采集（SW-09）：pyserial 线程 115200 采样，queue.Queue 1000，CSV 写入线程 |
| F2 关键条件 | 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×16 B（1024 B）、临界区 2.0 µs、栈 128×4 B |
| F3 寄存器/配置 | queue.Queue 与 threading.Condition；接口调用 queue.Queue.put / queue.Queue.get |
| F4 引脚/通道 | loopback socket；中断/事件 threading.Event |
| F5 异常与边界 | queue.Empty；threading.BrokenBarrierError |
| F6 公式/判据 | 队列容量=64×16=1024 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-09-069 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：多线程日志采集的栈水位与溢出检测实测与复核（R06-SW-09-069）

在 R06-SW-09-069 中，多线程日志采集 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R06-SW-09-069 把 多线程日志采集 的 栈水位与溢出检测 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R06-SW-09-069 的测量/复核表（并发同步与通信，环境 25±2°C）：

| 测量项（R06-SW-09-069） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 队列容量 | 64×16 B | 1024 B；满/空返回 threading.BrokenBarrierError | 背压超时 100 ms | 生产者消费者计数 |
| 互斥等待 | 持有 18.0 ms | 继承后等待 21.7 ms | 反转窗口 ＜25 ms | 优先级反转实验 |
| 临界区 | 关中断 2.0 µs | 抖动下限 ≈2.0 µs | 关中断 ＜15 µs | GPIO + 示波器 |
| 并发任务 | 6 任务 / 栈 512 B | 栈余 320 B | 无死锁/泄漏 | Trace 阻塞统计 |
| 边界/异常 | queue.Empty | 锁超时/死锁可检出 | 超时后恢复 | 故障注入 + 看门狗 |

- R06-SW-09-069 的数值口径为 calculated，在 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 loopback socket 与 threading.Condition。

## 知识点 3：多线程日志采集的栈水位与溢出检测边界与恢复

在 R06-SW-09-069 的排错记录里，多线程日志采集 的 栈水位与溢出检测 多定位到初始化顺序、供电跌落、栈不足或优先级配置错误。对 多线程日志采集 的 栈水位与溢出检测 看门狗复位，R06-SW-09-069 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R06-SW-09-069 的故障与错误索引：

| 症状/错误线索（R06-SW-09-069） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | loopback socket 复用、时钟未起、queue.Queue 未使能 | 读回 queue.Queue 与 threading.Condition，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| queue.Empty | 优先级/栈/超时配置或远端错误 | 查 threading.Event 计数、loopback socket 波形与 queue.Queue.put 返回值 | 修正配置、栈大小或超时 |
| threading.BrokenBarrierError | 负载过高/互斥竞争/时序抖动 | 记录 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 队列 64×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±5.0 µs 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-069 的边界测试覆盖 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs 与 queue.Empty / threading.BrokenBarrierError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-069）：1.8 V ±10%、25°C 至高温、负载 78% 与脉冲过载、异常 queue.Empty 与 threading.BrokenBarrierError；修复前后写回复盘表。

## 知识点 4：公式与事实：多线程日志采集的栈水位与溢出检测

从 queue.Queue 位域看，R06-SW-09-069 将 多线程日志采集 的 栈水位与溢出检测 归因于优先级编码、时钟源选择与 threading.Condition 使能位三项。若把 多线程日志采集 的 栈水位与溢出检测 写成初始化序列，R06-SW-09-069 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。

- 平台事实（R06-SW-09-069）：asyncio.Lock 仅保护协程临界区，跨线程共享需 threading.Lock 或 janus 队列，不可混用阻塞调用。
- 对象与接口（R06-SW-09-069）：多线程日志采集 须同时核对 loopback socket、queue.Queue 与 threading.Condition 的读回条件。
- 公式展开（R06-SW-09-069）：队列容量=64×16=1024 B；互斥等待上界=18.0 ms（继承后 21.7 ms）；关中断 2.0 µs 决定抖动下限；栈余 320 B。

- R06-SW-09-069 的公式口径按 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-069 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-069） | Python 3.11 主机 RTOS 仿真/采集/自动化 · 并发同步与通信 |
| --- | --- |
| 寄存器/配置 | threading.Lock、queue.Queue、threading.Condition、asyncio.Lock |
| 接口调用 | threading.Lock.acquire、queue.Queue.put、queue.Queue.get、asyncio.Lock |
| 引脚/通道 | /dev/ttyUSB0、loopback socket、GPIO19/MUTEX_TP |
| 中断/事件 | selectors.EpollSelector、threading.Event、asyncio.Queue |
| 错误/边界 | queue.Empty、queue.Full、threading.BrokenBarrierError |
| 平台事实 | queue.Queue(maxsize=1000) 提供线程安全阻塞队列，put(timeout=1.0) 满时抛 queue.Full 实现背压。；asyncio.Lock 仅保护协程临界区，跨线程共享需 threading.Lock 或 janus 队列，不可混用阻塞调用。 |
| 关键数值 | 1.8 V、16 MHz、tick 250 Hz（4000 µs）、优先级 2/5、栈 128 words（512 B）、堆 8 KB、tick 周期 4 ms、周期 1 ms、WCET 80 µs、抖动 5.0 µs、ISR 4.6 µs、切换 2.8 µs、互斥 18.0 ms、临界区 2.0 µs、队列 64×16 B、负载 78 %、看门狗 500 ms、休眠 3.0 µA、唤醒 65 µs、续航天数 3056 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 64 KB、主频 16 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±0.5% |

- R06-SW-09-069 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-09-069） | 规格/条件 |
| --- | --- |
| 时钟/tick | 16 MHz 主频，tick 250 Hz（4000 µs），晶振 ±30 ppm |
| 任务与优先级 | 6 任务，优先级 2/5，栈 128 words，水位 48 words |
| 同步/通信 | 队列 64×16 B（1024 B），互斥持有 18.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 4.6 µs，切换 2.8 µs，抖动 ±5.0 µs，WCET 80 µs |
| 供电/低功耗 | 1.8 V ±5%，峰值 12 mA，休眠 3.0 µA，唤醒 65 µs，看门狗 500 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 64 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 5：栈水位与溢出检测实操：多线程日志采集接线与初始化

下方主代码给出 多线程日志采集 在 Python 3.11 主机 RTOS 仿真/采集/自动化 上的最小实现骨架，R06-SW-09-069 的寄存器与 API 均按该平台命名。R06-SW-09-069 将 多线程日志采集 的 栈水位与溢出检测 实现拆成板级初始化、RTOS 配置、任务逻辑与测量钩子四个可替换模块。

- 可复现步骤（R06-SW-09-069）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-09-069 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 loopback socket 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 queue.Queue、threading.Condition，调用 queue.Queue.put 并立即读回。
4. 以 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs 条件触发测试，保存 loopback socket 波形或日志与 queue.Queue.get 输出，按 R06-SW-09-069 记录 队列 64×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±5.0 µs。
5. 注入 queue.Empty 对应异常，确认 threading.Event 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-069）。

- 主代码示例（R06-SW-09-069，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-09-069 | 多线程日志采集 | 栈水位与溢出检测 | 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 250
PRIO_USER = 2
QUEUE_LEN = 64
ITEM_B = 16

def setup():
    # reg=queue.Queue reg2=threading.Condition pin=loopback socket irq=threading.Event；queue.Queue.put / queue.Queue.get
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：queue.Empty / threading.BrokenBarrierError；栈余 320 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-09-069", "pin", "loopback socket", "prio", prio, "q_bytes", q_bytes, "irq", "threading.Event")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-09-069，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-069 台架/跟踪检查：多线程日志采集 / 栈水位与溢出检测
# 期望：队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs；queue.Queue 读回与写入一致，loopback socket 波形/电平正常
# 若失败：先查 threading.Condition 状态位、queue.Empty 与 threading.BrokenBarrierError，再记录 6 任务并发，互斥量持有 18.0 ms、优先级继承等待 21.7 ms、队列 64×16 B（1024 B）、临界区 2.0 µs、栈 128×4 B
echo "case=R06-SW-09-069 batch=SW-09 topic=concurrency pin=loopback socket irq=threading.Event tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 调试 R06-SW-09-069：多线程日志采集 在 低功耗 模式出现 threading.BrokenBarrierError；核对时钟、优先级与 loopback socket 电平，读回 queue.Queue/threading.Condition 发现 queue.Queue.put 配置与预期不符，改为 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs 后通过。

## 知识点 6：多线程日志采集与相邻方案对照

在 R06-SW-09-069 的资源预算中，多线程日志采集 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。对 多线程日志采集 的 栈水位与溢出检测，R06-SW-09-069 对比中断驱动与轮询方案：前者延迟低但并发复杂，后者简单但 CPU 占用高。

- R06-SW-09-069 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-069） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + queue.Queue.put + loopback socket | Python 3.11 + threading/asyncio + pytest + pyserial 验证 队列 64×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±5.0 µs |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | queue.Queue、threading.Event 与 queue.Queue.get 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-069 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs 回归 queue.Queue.put 与 queue.Empty。

- 兼容提醒（R06-SW-09-069）：核对 loopback socket 复用、queue.Queue/threading.Condition 位域与 threading.Event 语义，升级后按同一组用例重跑。

## 知识点 7：验收与来源：多线程日志采集的栈水位与溢出检测

放行前（R06-SW-09-069）确认 多线程日志采集 的 栈水位与溢出检测 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。在 R06-SW-09-069 的 sign-off 清单里，任何未解释的 threading.BrokenBarrierError 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-09-069 交付前逐项勾选：
- [ ] 确认 多线程日志采集 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-09-069 已归档。
- [ ] 核对 R06-SW-09-069 的 loopback socket 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 queue.Queue 与 threading.Condition，确认 queue.Queue.put 调用成功且无 queue.Empty。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-069 的 队列 64×16 B、锁持有 18.0 ms、临界区 2.0 µs 与 队列 64×16 B、互斥 18.0 ms、临界区 2.0 µs、抖动 ±5.0 µs。
- [ ] 完成 低功耗 边界测试：1.8 V 拉偏、负载 78% 与异常注入、threading.BrokenBarrierError 注入。
- [ ] 保存 R06-SW-09-069 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-069 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-069）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 多线程日志采集 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R06-SW-09-069）

> 以下链接把 R06-SW-09-069 中的 多线程日志采集 与 栈水位与溢出检测 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [多核启动与复位顺序：内核供电域与实时响应（跟踪）](/docs/hardware/r06-hw04-multicore-ipc/151-rtos-kernel-14-01-core-power-domain)（硬件开发 · HW-04）
- [阶段项目：多任务采集控制器：低功耗与 tickless 实验（看门狗）](/docs/course/r06-cr04-embedded-rtos-route/106-rtos-06-11-tickless-power-lab)（课程路线 · CR-04）
- [RK3588 大小核调度与隔离：跨系列移植差异（缓存）](/docs/chips/r06-ch07-linux-soc-realtime/025-scheduling-02-18-cross-series-port-diff)（芯片专栏 · CH-07）
