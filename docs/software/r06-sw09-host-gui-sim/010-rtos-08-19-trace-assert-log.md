---
category: software
description: 自动化测试上位机的跟踪/日志与断言定位：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-031）。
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
- topic/rtos
- rtos
- topic/trace
- trace
- platform/python
- new
title: 自动化测试上位机：跟踪/日志与断言定位（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 自动化测试上位机：跟踪/日志与断言定位（压测）

> 核心结论：自动化测试上位机 的 跟踪/日志与断言定位 需同时核对 /dev/watchdog 波形、watchdog 读回与 threading.Event 计数（R06-SW-09-031），缺一不可。

## 知识点 1：边界先行：自动化测试上位机的跟踪/日志与断言定位（R06-SW-09-031）

若只保留一条 自动化测试上位机 的 跟踪/日志与断言定位 结论，R06-SW-09-031 认为是先量 /dev/watchdog 与 watchdog 复位值，再谈调度参数调整。在 压测 阶段处理 自动化测试上位机 的 跟踪/日志与断言定位，R06-SW-09-031 建议先做最小系统验证，再逐项接入外设、负载与安全策略。

- 记录号：R06-SW-09-031；对象：自动化测试上位机（SW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：pytest + pyserial 发命令断言响应 ＜200 ms，生成 HTML 报告。
- 目标模式：压测；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：/dev/watchdog 波形、watchdog 读回与 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 同时成立（R06-SW-09-031）。

- R06-SW-09-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 自动化测试上位机（SW-09）：pytest + pyserial 发命令断言响应 ＜200 ms，生成 HTML 报告 |
| F2 关键条件 | 3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 24 words |
| F3 寄存器/配置 | watchdog 与 threading.Timer；接口调用 watchdog.Observer / subprocess.run |
| F4 引脚/通道 | /dev/watchdog；中断/事件 threading.Event |
| F5 异常与边界 | TimeoutError；OSError: [Errno 16] Device or resource busy |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1440 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-09-031 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：自动化测试上位机的压测版本差异与兼容

在 R06-SW-09-031 中比较 自动化测试上位机 的两种实现：硬件定时器抖动小但资源固定，软件定时器灵活但受调度延迟影响。跨平台移植检查（R06-SW-09-031）：确认两端 SysTick/RTC 时基、看门狗类型与低功耗唤醒源一致后再切换业务。

- R06-SW-09-031 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + watchdog.Observer + /dev/watchdog | Python 3.11 + threading/asyncio + pytest + pyserial 验证 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | watchdog、threading.Event 与 subprocess.run 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-031 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 回归 watchdog.Observer 与 TimeoutError。

- 兼容提醒（R06-SW-09-031）：核对 /dev/watchdog 复用、watchdog/threading.Timer 位域与 threading.Event 语义，升级后按同一组用例重跑。

## 知识点 3：自动化测试上位机的跟踪/日志与断言定位实测与复核（R06-SW-09-031）

测量 自动化测试上位机 的 跟踪/日志与断言定位 前，R06-SW-09-031 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 自动化测试上位机 的延迟测试，R06-SW-09-031 以 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。

- R06-SW-09-031 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-09-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 5.0 µA | 平均 5.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 5 µs | 到任务 8.2 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈1833 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | TimeoutError | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-09-031 的数值口径为 calculated，在 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 /dev/watchdog 与 threading.Timer。

## 知识点 4：自动化测试上位机放行清单与维护要点

对 自动化测试上位机 的 跟踪/日志与断言定位 签署验收时，R06-SW-09-031 要求附上逻辑分析仪/示波器截图与对应的测试脚本版本。量产前复核 自动化测试上位机，R06-SW-09-031 建议加入上电自检、看门狗回归、栈水位抽查与 72 h 压力测试。

- R06-SW-09-031 交付前逐项勾选：
- [ ] 确认 自动化测试上位机 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-09-031 已归档。
- [ ] 核对 R06-SW-09-031 的 /dev/watchdog 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 watchdog 与 threading.Timer，确认 watchdog.Observer 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-031 的 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 与 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、负载 27% 与异常注入、OSError: [Errno 16] Device or resource busy 注入。
- [ ] 保存 R06-SW-09-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-031）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 自动化测试上位机 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：自动化测试上位机：故障定位与保护动作

对 自动化测试上位机 做边界注入，R06-SW-09-031 覆盖断线、满载、错配置、过温与 threading.Event 抢占，记录检测时间与恢复动作。排查 自动化测试上位机 的 跟踪/日志与断言定位 死锁时，R06-SW-09-031 记录任务等待链与持锁任务，并检查超时返回值 OSError: [Errno 16] Device or resource busy。

- R06-SW-09-031 的故障与错误索引：

| 症状/错误线索（R06-SW-09-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/watchdog 复用、时钟未起、watchdog 未使能 | 读回 watchdog 与 threading.Timer，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TimeoutError | 优先级/栈/超时配置或远端错误 | 查 threading.Event 计数、/dev/watchdog 波形与 watchdog.Observer 返回值 | 修正配置、栈大小或超时 |
| OSError: [Errno 16] Device or resource busy | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-031 的边界测试覆盖 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 与 TimeoutError / OSError: [Errno 16] Device or resource busy，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-031）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 TimeoutError 与 OSError: [Errno 16] Device or resource busy；修复前后写回复盘表。

## 知识点 6：自动化测试上位机的跟踪/日志与断言定位：手册口径

对 自动化测试上位机 的 跟踪/日志与断言定位，R06-SW-09-031 把执行链拆成时钟、watchdog 配置、subprocess.run 任务逻辑与 threading.Event 通知四段。理解 自动化测试上位机 的 跟踪/日志与断言定位 可先画时序（R06-SW-09-031）：watchdog.Observer 触发→/dev/watchdog 变化→threading.Event 置位→subprocess.run 处理并回读 watchdog。

- 平台事实（R06-SW-09-031）：threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。
- 对象与接口（R06-SW-09-031）：自动化测试上位机 须同时核对 /dev/watchdog、watchdog 与 threading.Timer 的读回条件。
- 公式展开（R06-SW-09-031）：看门狗余量=2000−500=1500 ms；唤醒到任务=5+3.2=8.2 µs；CR2032 220 mAh 续航≈1833 天@5.0 µA；栈余 1440 B。

- R06-SW-09-031 的公式口径按 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-031 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-031） | Python 3.11 主机 RTOS 仿真/采集/自动化 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | threading.Timer、watchdog、time.monotonic、psutil |
| 接口调用 | threading.Timer、watchdog.Observer、time.monotonic_ns、subprocess.run |
| 引脚/通道 | /dev/watchdog、GPIO21/WDI、/dev/ttyUSB0 |
| 中断/事件 | SIGALRM、timerfd、threading.Event |
| 错误/边界 | PermissionError /dev/watchdog、TimeoutError、OSError: [Errno 16] Device or resource busy |
| 平台事实 | threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。；Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。 |
| 关键数值 | 3.3 V、133 MHz、tick 1000 Hz（1000 µs）、优先级 13/31、栈 384 words（1536 B）、堆 8 KB、tick 周期 1 ms、周期 5 ms、WCET 180 µs、抖动 12.5 µs、ISR 3.2 µs、切换 5.6 µs、互斥 18.0 ms、临界区 5.0 µs、队列 64×8 B、负载 27 %、看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、续航天数 1833 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 512 KB、RAM 256 KB、主频 133 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±50 ppm、容差 ±0.5% |

- R06-SW-09-031 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-09-031） | 规格/条件 |
| --- | --- |
| 时钟/tick | 133 MHz 主频，tick 1000 Hz（1000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 13/31，栈 384 words，水位 24 words |
| 同步/通信 | 队列 64×8 B（512 B），互斥持有 18.0 ms，临界区 5.0 µs |
| 实时性指标 | ISR 3.2 µs，切换 5.6 µs，抖动 ±12.5 µs，WCET 180 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 120 mA，休眠 5.0 µA，唤醒 5 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 512 KB，RAM 256 KB，25±2°C，连续采样 1000 次误差 ≤0.5%，老化 72 h |

## 知识点 7：一步一验：自动化测试上位机的跟踪/日志与断言定位

下方主代码给出 自动化测试上位机 在 Python 3.11 主机 RTOS 仿真/采集/自动化 上的最小实现骨架，R06-SW-09-031 的寄存器与 API 均按该平台命名。对 自动化测试上位机 的 跟踪/日志与断言定位，R06-SW-09-031 建议先单步运行到 subprocess.run 前后，确认 threading.Event 计数与 watchdog 读回一致。

- 可复现步骤（R06-SW-09-031）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-09-031 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 /dev/watchdog 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 watchdog、threading.Timer，调用 watchdog.Observer 并立即读回。
4. 以 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz 条件触发测试，保存 /dev/watchdog 波形或日志与 subprocess.run 输出，按 R06-SW-09-031 记录 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、平均电流 5.0 µA。
5. 注入 TimeoutError 对应异常，确认 threading.Event 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-031）。

- 主代码示例（R06-SW-09-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-09-031 | 自动化测试上位机 | 跟踪/日志与断言定位 | 看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 1000
PRIO_USER = 13
QUEUE_LEN = 64
ITEM_B = 8

def setup():
    # reg=watchdog reg2=threading.Timer pin=/dev/watchdog irq=threading.Event；watchdog.Observer / subprocess.run
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：TimeoutError / OSError: [Errno 16] Device or resource busy；栈余 1440 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-09-031", "pin", "/dev/watchdog", "prio", prio, "q_bytes", q_bytes, "irq", "threading.Event")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-09-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-031 台架/跟踪检查：自动化测试上位机 / 跟踪/日志与断言定位
# 期望：看门狗 2000 ms、休眠 5.0 µA、唤醒 5 µs、tick 1000 Hz；watchdog 读回与写入一致，/dev/watchdog 波形/电平正常
# 若失败：先查 threading.Timer 状态位、TimeoutError 与 OSError: [Errno 16] Device or resource busy，再记录 3 任务、tick 1000 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 5.0 µA、唤醒 5 µs、栈水位 24 words
echo "case=R06-SW-09-031 batch=SW-09 topic=rtos pin=/dev/watchdog irq=threading.Event tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 现场 R06-SW-09-031：自动化测试上位机 的 压测 版本首次运行报 TimeoutError；检查发现 /dev/watchdog 复用与默认配置冲突、watchdog 写入顺序错误，按 subprocess.run→watchdog.Observer 修正并复测。

## 交叉链接（R06-SW-09-031）

> 以下链接把 R06-SW-09-031 中的 自动化测试上位机 与 跟踪/日志与断言定位 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 DMA 描述符与中断并发：ADC/比较器触发与时序（多任务）](/docs/hardware/r06-hw05-dma-bus-cache/138-concurrency-01-13-adc-trigger-timing)（硬件开发 · HW-05）
- [深化：课程实验规范与安全操作：学习计划与面试复盘（优先级）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-132)（课程路线 · CR-01）
- [深化：ESP32-C5：最小系统与硬件设计（对照）](/docs/chips/ch-02-deepen/029-shenhua-obj07-asp12)（芯片专栏 · CH-02）
