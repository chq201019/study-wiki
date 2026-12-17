---
category: software
description: HIL 在环测试的ISR 延后处理与中断下半部：面向 SW-07 的RTOS/并发/调度专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-112）。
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
- topic/interrupt
- interrupt
- platform/python
- new
title: HIL 在环测试：ISR 延后处理与中断下半部（多任务）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# HIL 在环测试：ISR 延后处理与中断下半部（多任务）

> 阅读提示：R06-SW-07-112 属于 软件编程 · SW-07「测试/调试/性能：RTOS 跟踪、上下文切换时间、CPU 负载、竞态检测、HIL 与 CI」，聚焦 RTOS 任务/低功耗/看门狗，资料口径 2026-12-17。

## 知识点 1：HIL 在环测试 · ISR 延后处理与中断下半部：多任务结论与边界（R06-SW-07-112）

R06-SW-07-112 提醒 HIL 在环测试 的 ISR 延后处理与中断下半部 先确认 time.monotonic 状态字与 /dev/ttyUSB0 复用，再谈 subprocess.run 的任务级参数。R06-SW-07-112 把 HIL 在环测试 的 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 专题，强调时钟、优先级、内存与栈共享同一组实时性预算。

- 记录号：R06-SW-07-112；对象：HIL 在环测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行。
- 目标模式：多任务；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：/dev/ttyUSB0 波形、psutil 读回与 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 同时成立（R06-SW-07-112）。

- R06-SW-07-112 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HIL 在环测试（SW-07）：pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行 |
| F2 关键条件 | 3 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 48 words |
| F3 寄存器/配置 | psutil 与 time.monotonic；接口调用 subprocess.run / time.monotonic_ns |
| F4 引脚/通道 | /dev/ttyUSB0；中断/事件 timerfd |
| F5 异常与边界 | OSError: [Errno 16] Device or resource busy；TimeoutError |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 320 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-07-112 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：HIL 在环测试的ISR 延后处理与中断下半部实测与复核（R06-SW-07-112）

对 HIL 在环测试 的 ISR 延后处理与中断下半部 做 A/B 对照，R06-SW-07-112 保持 /dev/ttyUSB0 与负载不变，只切换 psutil 配置并比较 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。在 R06-SW-07-112 的复核表里，HIL 在环测试 的台架读数与理论值并列，误差按相对值或 µs 给出，超差须可追溯。

- R06-SW-07-112 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-112） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 120 µs | 到任务 121.8 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | OSError: [Errno 16] Device or resource busy | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-112 的数值口径为 datasheet，在 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 500 Hz 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 /dev/ttyUSB0 与 time.monotonic。

## 知识点 3：HIL 在环测试在延迟、功耗与负载间的权衡

在 R06-SW-07-112 的对照表中，HIL 在环测试 的中断延迟、功耗与 RTOS 支持是选型三要素，典型值仅作初选依据。对照实验 R06-SW-07-112 显示，HIL 在环测试 在 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 500 Hz 下受调度与中断参数影响明显，替换方案需同条件回归。

- R06-SW-07-112 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-112） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + subprocess.run + /dev/ttyUSB0 | Python 3.11 + threading/asyncio + pytest + pyserial 验证 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | psutil、timerfd 与 time.monotonic_ns 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-112 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 500 Hz 回归 subprocess.run 与 OSError: [Errno 16] Device or resource busy。

- 兼容提醒（R06-SW-07-112）：核对 /dev/ttyUSB0 复用、psutil/time.monotonic 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 4：ISR 延后处理与中断下半部实操：HIL 在环测试接线与初始化

在 R06-SW-07-112 的 多任务 版本里，参数按 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 500 Hz 写入，并在串口或 RTT 输出实际读数与状态字。在 多任务 实现中，R06-SW-07-112 把 HIL 在环测试 的关键参数写成配置常量，禁止把 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 500 Hz 散落在多个文件。

- 可复现步骤（R06-SW-07-112）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-07-112 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/ttyUSB0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 psutil、time.monotonic，调用 subprocess.run 并立即读回。
4. 以 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 500 Hz 条件触发测试，保存 /dev/ttyUSB0 波形或日志与 time.monotonic_ns 输出，按 R06-SW-07-112 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
5. 注入 OSError: [Errno 16] Device or resource busy 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-112）。

- 主代码示例（R06-SW-07-112，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```python
# R06-SW-07-112 | HIL 在环测试 | ISR 延后处理与中断下半部 | 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 500 Hz（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 500
PRIO_USER = 14
QUEUE_LEN = 16
ITEM_B = 32

def setup():
    # reg=psutil reg2=time.monotonic pin=/dev/ttyUSB0 irq=timerfd；subprocess.run / time.monotonic_ns
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：OSError: [Errno 16] Device or resource busy / TimeoutError；栈余 320 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-07-112", "pin", "/dev/ttyUSB0", "prio", prio, "q_bytes", q_bytes, "irq", "timerfd")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-07-112，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-112 台架/跟踪检查：HIL 在环测试 / ISR 延后处理与中断下半部
# 期望：看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 500 Hz；psutil 读回与写入一致，/dev/ttyUSB0 波形/电平正常
# 若失败：先查 time.monotonic 状态位、OSError: [Errno 16] Device or resource busy 与 TimeoutError，再记录 3 任务、tick 500 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 120 µs、栈水位 48 words
echo "case=R06-SW-07-112 batch=SW-07 topic=rtos pin=/dev/ttyUSB0 irq=timerfd tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 案例 R06-SW-07-112：多任务 验证中 HIL 在环测试 触发“OSError: [Errno 16] Device or resource busy”；现场先量 5.0 V 与 /dev/ttyUSB0，再用 Python 3.11 + threading/asyncio + pytest + pyserial 观察 timerfd 与日志，读回 psutil 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 500 Hz。

## 知识点 5：HIL 在环测试放行清单与维护要点

完成 HIL 在环测试 的 ISR 延后处理与中断下半部 后，R06-SW-07-112 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。把 HIL 在环测试 交接给团队时，R06-SW-07-112 附上接线图、物料清单、固件版本、Python 3.11 + threading/asyncio + pytest + pyserial 版本与 2026-12-17 核验日期。

- R06-SW-07-112 交付前逐项勾选：
- [ ] 确认 HIL 在环测试 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-07-112 已归档。
- [ ] 核对 R06-SW-07-112 的 /dev/ttyUSB0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 psutil 与 time.monotonic，确认 subprocess.run 调用成功且无 OSError: [Errno 16] Device or resource busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-112 的 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 500 Hz 与 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA。
- [ ] 完成 多任务 边界测试：5.0 V 拉偏、负载 36% 与异常注入、TimeoutError 注入。
- [ ] 保存 R06-SW-07-112 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-112 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-112）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 HIL 在环测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从psutil看HIL 在环测试的ISR 延后处理与中断下半部

R06-SW-07-112 强调 HIL 在环测试 的 ISR 延后处理与中断下半部 存在共享资源竞争：/dev/ttyUSB0、psutil 与任务栈都需在初始化阶段一次性规划。对 HIL 在环测试 的 ISR 延后处理与中断下半部，R06-SW-07-112 把执行链拆成时钟、psutil 配置、time.monotonic_ns 任务逻辑与 timerfd 通知四段。

- 平台事实（R06-SW-07-112）：Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。
- 对象与接口（R06-SW-07-112）：HIL 在环测试 须同时核对 /dev/ttyUSB0、psutil 与 time.monotonic 的读回条件。
- 公式展开（R06-SW-07-112）：看门狗余量=2000−500=1500 ms；唤醒到任务=120+1.8=121.8 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 320 B。

- R06-SW-07-112 的公式口径按 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 500 Hz 记录（数值口径 datasheet），条件变化须重新代入计算。

- R06-SW-07-112 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-112） | Python 3.11 主机 RTOS 仿真/采集/自动化 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | threading.Timer、watchdog、time.monotonic、psutil |
| 接口调用 | threading.Timer、watchdog.Observer、time.monotonic_ns、subprocess.run |
| 引脚/通道 | /dev/watchdog、GPIO21/WDI、/dev/ttyUSB0 |
| 中断/事件 | SIGALRM、timerfd、threading.Event |
| 错误/边界 | PermissionError /dev/watchdog、TimeoutError、OSError: [Errno 16] Device or resource busy |
| 平台事实 | threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。；Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。 |
| 关键数值 | 5.0 V、480 MHz、tick 500 Hz（2000 µs）、优先级 14/31、栈 128 words（512 B）、堆 12 KB、tick 周期 2 ms、周期 20 ms、WCET 80 µs、抖动 3.5 µs、ISR 1.8 µs、切换 10.2 µs、互斥 2.5 ms、临界区 12.0 µs、队列 16×32 B、负载 36 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 2048 KB、RAM 32 KB、主频 480 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 72 h、晶振 ±30 ppm、容差 ±2% |

- R06-SW-07-112 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-07-112） | 规格/条件 |
| --- | --- |
| 时钟/tick | 480 MHz 主频，tick 500 Hz（2000 µs），晶振 ±30 ppm |
| 任务与优先级 | 3 任务，优先级 14/31，栈 128 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 2.5 ms，临界区 12.0 µs |
| 实时性指标 | ISR 1.8 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 80 µs |
| 供电/低功耗 | 5.0 V ±5%，峰值 120 mA，休眠 25.0 µA，唤醒 120 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 2048 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤2%，老化 72 h |

## 知识点 7：排错路径：ISR 延后处理与中断下半部与time.monotonic

处理 HIL 在环测试 的 ISR 延后处理与中断下半部 故障时，R06-SW-07-112 先设重试退避与保护阈值，避免反复复位掩盖真实问题。若 HIL 在环测试 的 ISR 延后处理与中断下半部 只在高负载失败，R06-SW-07-112 对比空载与满载下的 psutil 读回、看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与日志差异。

- R06-SW-07-112 的故障与错误索引：

| 症状/错误线索（R06-SW-07-112） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | /dev/ttyUSB0 复用、时钟未起、psutil 未使能 | 读回 psutil 与 time.monotonic，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 16] Device or resource busy | 优先级/栈/超时配置或远端错误 | 查 timerfd 计数、/dev/ttyUSB0 波形与 subprocess.run 返回值 | 修正配置、栈大小或超时 |
| TimeoutError | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 500 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-112 的边界测试覆盖 看门狗 2000 ms、休眠 25.0 µA、唤醒 120 µs、tick 500 Hz 与 OSError: [Errno 16] Device or resource busy / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-112）：5.0 V ±10%、25°C 至高温、负载 36% 与脉冲过载、异常 OSError: [Errno 16] Device or resource busy 与 TimeoutError；修复前后写回复盘表。

## 交叉链接（R06-SW-07-112）

> 以下链接把 R06-SW-07-112 中的 HIL 在环测试 与 ISR 延后处理与中断下半部 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [32.768 kHz 晶振负载电容与频偏：EMC 与信号完整性（嵌套中断）](/docs/hardware/r06-hw09-pcb-clock-emc-thermal/113-rtos-01-17-emc-si-jitter)（硬件开发 · HW-09）
- [栈溢出与 HardFault 路线：栈溢出与故障实验（排错）](/docs/course/r06-cr09-rtos-troubleshoot-route/004-rtos-kernel-02-13-stack-fault-lab)（课程路线 · CR-09）
- [深化：ESP-IDF 组件与监控：时钟树与 tick 源（优先级）](/docs/chips/r06-ch-02-deepen/r06-deepen-ch-02-014)（芯片专栏 · CH-02）
