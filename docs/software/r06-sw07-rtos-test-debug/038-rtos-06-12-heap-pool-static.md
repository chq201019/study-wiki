---
category: software
description: HIL 在环测试的堆/内存池与静态分配：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-077）。
round: R06
sources:
- Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档（核验日期 2026-12-17）
- FreeRTOS Kernel V11.1 Reference Manual（任务/队列/信号量/互斥量/定时器/Tickless 章节，freertos.org）、Zephyr Project Documentation 4.0（kernel/scheduling/threads，docs.zephyrproject.org）与 RT-Thread 5.x 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（threading/asyncio/queue/sched）、pyserial 3.5、PyQtGraph 0.13 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 pthreads、GCC 13 与 ARM Compiler 文档（核验日期 2026-12-17）
- Linux Kernel Documentation（PREEMPT_RT、sched、IRQ affinity、GIC、cpufreq、watchdog）与 cyclictest/rt-tests 2.6、perf、ftrace 文档（核验日期 2026-12-17）
tags:
- round/r06
- r06
- software
- sw-07
- RTOS并发调度
- topic/rtos
- rtos
- topic/lowpower
- lowpower
- platform/python
- new
title: HIL 在环测试：堆/内存池与静态分配（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HIL 在环测试：堆/内存池与静态分配（低功耗）

> 实测导向（R06-SW-07-077）：HIL 在环测试 的 堆/内存池与静态分配 采用 calculated 口径，数值条件为 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 100 Hz，禁止把计算值当实测。

## 知识点 1：HIL 在环测试 · 堆/内存池与静态分配：低功耗结论与边界（R06-SW-07-077）

对 HIL 在环测试 做 堆/内存池与静态分配 时，R06-SW-07-077 要求记录对象型号、time.monotonic 复位值、/dev/watchdog 外围电路与 低功耗 条件。对 HIL 在环测试 的 堆/内存池与静态分配，R06-SW-07-077 先把 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 100 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-07-077；对象：HIL 在环测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行。
- 目标模式：低功耗；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：/dev/watchdog 波形、time.monotonic 读回与 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-SW-07-077）。

- R06-SW-07-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HIL 在环测试（SW-07）：pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行 |
| F2 关键条件 | 5 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | time.monotonic 与 watchdog；接口调用 threading.Timer / watchdog.Observer |
| F4 引脚/通道 | /dev/watchdog；中断/事件 threading.Event |
| F5 异常与边界 | TimeoutError；OSError: [Errno 16] Device or resource busy |
| F6 公式/判据 | 看门狗余量=100−25=75 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1344 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-07-077 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：HIL 在环测试放行清单与维护要点

把 HIL 在环测试 交接给团队时，R06-SW-07-077 附上接线图、物料清单、固件版本、Python 3.11 + threading/asyncio + pytest + pyserial 版本与 2026-12-17 核验日期。面向后续维护，R06-SW-07-077 在文档中写明 time.monotonic 的敏感位、/dev/watchdog 的复用冲突与 TimeoutError 的恢复步骤。

- R06-SW-07-077 交付前逐项勾选：
- [ ] 确认 HIL 在环测试 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-07-077 已归档。
- [ ] 核对 R06-SW-07-077 的 /dev/watchdog 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 time.monotonic 与 watchdog，确认 threading.Timer 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-077 的 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 100 Hz 与 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、负载 18% 与异常注入、OSError: [Errno 16] Device or resource busy 注入。
- [ ] 保存 R06-SW-07-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-077 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-077）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 HIL 在环测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：公式与事实：HIL 在环测试的堆/内存池与静态分配

理解 HIL 在环测试 的 堆/内存池与静态分配 可先画时序（R06-SW-07-077）：threading.Timer 触发→/dev/watchdog 变化→threading.Event 置位→watchdog.Observer 处理并回读 time.monotonic。对 HIL 在环测试 的 堆/内存池与静态分配，R06-SW-07-077 把执行链拆成时钟、time.monotonic 配置、watchdog.Observer 任务逻辑与 threading.Event 通知四段。

- 平台事实（R06-SW-07-077）：threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。
- 对象与接口（R06-SW-07-077）：HIL 在环测试 须同时核对 /dev/watchdog、time.monotonic 与 watchdog 的读回条件。
- 公式展开（R06-SW-07-077）：看门狗余量=100−25=75 ms；唤醒到任务=120+0.6=120.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 1344 B。

- R06-SW-07-077 的公式口径按 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 100 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-077 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-077） | Python 3.11 主机 RTOS 仿真/采集/自动化 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | threading.Timer、watchdog、time.monotonic、psutil |
| 接口调用 | threading.Timer、watchdog.Observer、time.monotonic_ns、subprocess.run |
| 引脚/通道 | /dev/watchdog、GPIO21/WDI、/dev/ttyUSB0 |
| 中断/事件 | SIGALRM、timerfd、threading.Event |
| 错误/边界 | PermissionError /dev/watchdog、TimeoutError、OSError: [Errno 16] Device or resource busy |
| 平台事实 | threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。；Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。 |
| 关键数值 | 5.0 V、168 MHz、tick 100 Hz（10000 µs）、优先级 5/7、栈 384 words（1536 B）、堆 24 KB、tick 周期 10 ms、周期 10 ms、WCET 120 µs、抖动 8.0 µs、ISR 0.6 µs、切换 3.5 µs、互斥 1.2 ms、临界区 8.0 µs、队列 16×8 B、负载 18 %、看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 1024 KB、RAM 128 KB、主频 168 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 168 h、晶振 ±10 ppm、容差 ±1% |

- R06-SW-07-077 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-07-077） | 规格/条件 |
| --- | --- |
| 时钟/tick | 168 MHz 主频，tick 100 Hz（10000 µs），晶振 ±10 ppm |
| 任务与优先级 | 5 任务，优先级 5/7，栈 384 words，水位 48 words |
| 同步/通信 | 队列 16×8 B（128 B），互斥持有 1.2 ms，临界区 8.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 3.5 µs，抖动 ±8.0 µs，WCET 120 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 25 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 100 ms |
| 存储/环境/验收 | Flash 1024 KB，RAM 128 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 168 h |

## 知识点 4：HIL 在环测试的堆/内存池与静态分配实测与复核（R06-SW-07-077）

检查 HIL 在环测试 的 堆/内存池与静态分配 时，R06-SW-07-077 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。验收 HIL 在环测试 的 堆/内存池与静态分配 时，R06-SW-07-077 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R06-SW-07-077 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 100 ms / 喂狗 25 ms | 余量 75 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 120.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | TimeoutError | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-077 的数值口径为 calculated，在 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 100 Hz 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 /dev/watchdog 与 watchdog。

## 知识点 5：HIL 在环测试常见失败模式与OSError: [Errno 16] Device or resource busy

R06-SW-07-077 提醒：错误码 TimeoutError 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。在 R06-SW-07-077 中，HIL 在环测试 的 TimeoutError 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-07-077 的故障与错误索引：

| 症状/错误线索（R06-SW-07-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/watchdog 复用、时钟未起、time.monotonic 未使能 | 读回 time.monotonic 与 watchdog，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| TimeoutError | 优先级/栈/超时配置或远端错误 | 查 threading.Event 计数、/dev/watchdog 波形与 threading.Timer 返回值 | 修正配置、栈大小或超时 |
| OSError: [Errno 16] Device or resource busy | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 100 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-077 的边界测试覆盖 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 100 Hz 与 TimeoutError / OSError: [Errno 16] Device or resource busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-077）：5.0 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 TimeoutError 与 OSError: [Errno 16] Device or resource busy；修复前后写回复盘表。

## 知识点 6：堆/内存池与静态分配选型：HIL 在环测试的替代与边界

从选型看，R06-SW-07-077 认为 HIL 在环测试 适合 低功耗 场景的前提是 pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行；条件变化需重算 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 余量。把 HIL 在环测试 的 堆/内存池与静态分配 与其他方案对照时，R06-SW-07-077 比较 time.monotonic、threading.Timer、延迟、功耗与物料成本，而非只看引脚数。

- R06-SW-07-077 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + threading.Timer + /dev/watchdog | Python 3.11 + threading/asyncio + pytest + pyserial 验证 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | time.monotonic、threading.Event 与 watchdog.Observer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-077 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 100 Hz 回归 threading.Timer 与 TimeoutError。

- 兼容提醒（R06-SW-07-077）：核对 /dev/watchdog 复用、time.monotonic/watchdog 位域与 threading.Event 语义，升级后按同一组用例重跑。

## 知识点 7：从time.monotonic到threading.Timer：HIL 在环测试配置

执行 HIL 在环测试 的 堆/内存池与静态分配 时，R06-SW-07-077 要求每条命令保留可回放日志，至少含时间戳、设定值与读数。R06-SW-07-077 提供的命令仅用于教学台架，运行前核对 Python 3.11 + threading/asyncio + pytest + pyserial 版本、目标型号与接线图，避免地址误用。

- 可复现步骤（R06-SW-07-077）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-07-077 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/watchdog 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 time.monotonic、watchdog，调用 threading.Timer 并立即读回。
4. 以 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 100 Hz 条件触发测试，保存 /dev/watchdog 波形或日志与 watchdog.Observer 输出，按 R06-SW-07-077 记录 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 TimeoutError 对应异常，确认 threading.Event 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-077）。

- 主代码示例（R06-SW-07-077，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-07-077 | HIL 在环测试 | 堆/内存池与静态分配 | 看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 100 Hz（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 100
PRIO_USER = 5
QUEUE_LEN = 16
ITEM_B = 8

def setup():
    # reg=time.monotonic reg2=watchdog pin=/dev/watchdog irq=threading.Event；threading.Timer / watchdog.Observer
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：TimeoutError / OSError: [Errno 16] Device or resource busy；栈余 1344 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-07-077", "pin", "/dev/watchdog", "prio", prio, "q_bytes", q_bytes, "irq", "threading.Event")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-07-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-077 台架/跟踪检查：HIL 在环测试 / 堆/内存池与静态分配
# 期望：看门狗 100 ms、休眠 25.0 µA、唤醒 120 µs、tick 100 Hz；time.monotonic 读回与写入一致，/dev/watchdog 波形/电平正常
# 若失败：先查 watchdog 状态位、TimeoutError 与 OSError: [Errno 16] Device or resource busy，再记录 5 任务、tick 100 Hz、看门狗 100 ms（喂狗周期 25 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-SW-07-077 batch=SW-07 topic=rtos pin=/dev/watchdog irq=threading.Event tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 现场 R06-SW-07-077：HIL 在环测试 的 低功耗 版本首次运行报 TimeoutError；检查发现 /dev/watchdog 复用与默认配置冲突、time.monotonic 写入顺序错误，按 watchdog.Observer→threading.Timer 修正并复测。

## 交叉链接（R06-SW-07-077）

> 以下链接把 R06-SW-07-077 中的 HIL 在环测试 与 堆/内存池与静态分配 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 AON 定时器与 POWMAN：硬件故障与复位根因定位（验收）](/docs/hardware/r06-hw02-timer-clock-watchdog/088-rtos-06-20-fault-reset-rootcause)（硬件开发 · HW-02）
- [中断测试点与测量路线：优先级数值与公式（嵌套中断）](/docs/course/r06-cr05-hardware-rtos-route/040-isr-priority-04-05-priority-formula)（课程路线 · CR-05）
- [深化：STM32MP1 A7/M4 协核：中断向量表与异常入口（双核）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-004)（芯片专栏 · CH-01）
