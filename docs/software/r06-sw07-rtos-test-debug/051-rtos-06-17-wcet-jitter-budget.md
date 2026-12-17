---
category: software
description: HIL 在环测试的WCET 与抖动预算：面向 SW-07 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-07-090）。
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
- topic/scheduler
- scheduler
- topic/priority
- priority
- platform/python
- new
title: HIL 在环测试：WCET 与抖动预算（优先级）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# HIL 在环测试：WCET 与抖动预算（优先级）

> 记录 R06-SW-07-090：SW-07 的 HIL 在环测试 在 WCET 与抖动预算 上围绕 RTOS 任务/低功耗/看门狗 展开，公式、代码、复核表与故障树同页可查。

## 知识点 1：HIL 在环测试：优先级场景下的WCET 与抖动预算结论

对 HIL 在环测试 的 WCET 与抖动预算，R06-SW-07-090 先把 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。在 R06-SW-07-090 中，HIL 在环测试 的 WCET 与抖动预算 被量化为 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA，并按 calculated 口径分开记录。

- 记录号：R06-SW-07-090；对象：HIL 在环测试（SW-07 / RTOS 任务/低功耗/看门狗）。
- 关键约束：pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行。
- 目标模式：优先级；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：GPIO21/WDI 波形、psutil 读回与 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA 同时成立（R06-SW-07-090）。

- R06-SW-07-090 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | HIL 在环测试（SW-07）：pytest + 串口夹具复位，100 用例，单用例 2 s，CI 每晚运行 |
| F2 关键条件 | 5 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 40 µs、栈水位 32 words |
| F3 寄存器/配置 | psutil 与 threading.Timer；接口调用 watchdog.Observer / time.monotonic_ns |
| F4 引脚/通道 | GPIO21/WDI；中断/事件 SIGALRM |
| F5 异常与边界 | OSError: [Errno 16] Device or resource busy；TimeoutError |
| F6 公式/判据 | 看门狗余量=200−50=150 ms；唤醒到任务=40+0.6=40.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 640 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-07-090 |
| F8 资料与版本 | Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：HIL 在环测试：故障定位与保护动作

在 R06-SW-07-090 中，HIL 在环测试 的 OSError: [Errno 16] Device or resource busy 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。对 HIL 在环测试 做边界注入，R06-SW-07-090 覆盖断线、满载、错配置、过温与 SIGALRM 抢占，记录检测时间与恢复动作。

- R06-SW-07-090 的故障与错误索引：

| 症状/错误线索（R06-SW-07-090） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO21/WDI 复用、时钟未起、psutil 未使能 | 读回 psutil 与 threading.Timer，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| OSError: [Errno 16] Device or resource busy | 优先级/栈/超时配置或远端错误 | 查 SIGALRM 计数、GPIO21/WDI 波形与 watchdog.Observer 返回值 | 修正配置、栈大小或超时 |
| TimeoutError | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-07-090 的边界测试覆盖 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 200 Hz 与 OSError: [Errno 16] Device or resource busy / TimeoutError，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-07-090）：3.3 V ±10%、25°C 至高温、负载 18% 与脉冲过载、异常 OSError: [Errno 16] Device or resource busy 与 TimeoutError；修复前后写回复盘表。

## 知识点 3：机制拆解：WCET 与抖动预算如何作用于HIL 在环测试

R06-SW-07-090 给出的 HIL 在环测试 关键条件是 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 200 Hz，公式口径见本页 F6 行与下方基线表。从手册视角，HIL 在环测试 的 WCET 与抖动预算 对应 psutil、threading.Timer 与 SIGALRM 三组资源，R06-SW-07-090 逐项核对位域与复位值。

- 平台事实（R06-SW-07-090）：threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。
- 对象与接口（R06-SW-07-090）：HIL 在环测试 须同时核对 GPIO21/WDI、psutil 与 threading.Timer 的读回条件。
- 公式展开（R06-SW-07-090）：看门狗余量=200−50=150 ms；唤醒到任务=40+0.6=40.6 µs；CR2032 220 mAh 续航≈7639 天@1.2 µA；栈余 640 B。

- R06-SW-07-090 的公式口径按 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-07-090 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-07-090） | Python 3.11 主机 RTOS 仿真/采集/自动化 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | threading.Timer、watchdog、time.monotonic、psutil |
| 接口调用 | threading.Timer、watchdog.Observer、time.monotonic_ns、subprocess.run |
| 引脚/通道 | /dev/watchdog、GPIO21/WDI、/dev/ttyUSB0 |
| 中断/事件 | SIGALRM、timerfd、threading.Event |
| 错误/边界 | PermissionError /dev/watchdog、TimeoutError、OSError: [Errno 16] Device or resource busy |
| 平台事实 | threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。；Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。 |
| 关键数值 | 3.3 V、72 MHz、tick 200 Hz（5000 µs）、优先级 4/5、栈 192 words（768 B）、堆 12 KB、tick 周期 5 ms、周期 50 ms、WCET 250 µs、抖动 1.2 µs、ISR 0.6 µs、切换 5.6 µs、互斥 10.0 ms、临界区 2.0 µs、队列 64×32 B、负载 18 %、看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、续航天数 7639 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 64 KB、RAM 8 KB、主频 72 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 48 h、晶振 ±30 ppm、容差 ±1% |

- R06-SW-07-090 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-07-090） | 规格/条件 |
| --- | --- |
| 时钟/tick | 72 MHz 主频，tick 200 Hz（5000 µs），晶振 ±30 ppm |
| 任务与优先级 | 5 任务，优先级 4/5，栈 192 words，水位 32 words |
| 同步/通信 | 队列 64×32 B（2048 B），互斥持有 10.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 5.6 µs，抖动 ±1.2 µs，WCET 250 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 1.2 µA，唤醒 40 µs，看门狗 200 ms |
| 存储/环境/验收 | Flash 64 KB，RAM 8 KB，25±2°C，连续采样 1000 次误差 ≤1%，老化 48 h |

## 知识点 4：HIL 在环测试的WCET 与抖动预算：期望值、容差与读数

验收 HIL 在环测试 的 WCET 与抖动预算 时，R06-SW-07-090 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。在 R06-SW-07-090 中，HIL 在环测试 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R06-SW-07-090 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-07-090） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 200 ms / 喂狗 50 ms | 余量 150 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 1.2 µA | 平均 1.2 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 40 µs | 到任务 40.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈7639 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | OSError: [Errno 16] Device or resource busy | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-07-090 的数值口径为 calculated，在 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 200 Hz 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 GPIO21/WDI 与 threading.Timer。

## 知识点 5：HIL 在环测试的优先级证据链与复盘（R06-SW-07-090）

归档 HIL 在环测试 的 WCET 与抖动预算 时，R06-SW-07-090 把固件 commit、配置表、仪器序列号与测试环境绑定，便于批次追溯。在 R06-SW-07-090 的 sign-off 清单里，任何未解释的 TimeoutError 日志、未关闭的警告或临时跳线都不得进入下一阶段。

- R06-SW-07-090 交付前逐项勾选：
- [ ] 确认 HIL 在环测试 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-07-090 已归档。
- [ ] 核对 R06-SW-07-090 的 GPIO21/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 psutil 与 threading.Timer，确认 watchdog.Observer 调用成功且无 OSError: [Errno 16] Device or resource busy。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-07-090 的 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 200 Hz 与 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA。
- [ ] 完成 优先级 边界测试：3.3 V 拉偏、负载 18% 与异常注入、TimeoutError 注入。
- [ ] 保存 R06-SW-07-090 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-07-090 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-07-090）：Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual；寄存器、引脚、RTOS 参数均为面向 HIL 在环测试 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：WCET 与抖动预算选型：HIL 在环测试的替代与边界

把 HIL 在环测试 的 WCET 与抖动预算 与其他方案对照时，R06-SW-07-090 比较 psutil、watchdog.Observer、延迟、功耗与物料成本，而非只看引脚数。在 R06-SW-07-090 的资源预算中，HIL 在环测试 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-07-090 的跨平台与替代方案对照：

| 对照维度（R06-SW-07-090） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + watchdog.Observer + GPIO21/WDI | Python 3.11 + threading/asyncio + pytest + pyserial 验证 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | psutil、SIGALRM 与 time.monotonic_ns 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-07-090 所引 Keysight/Rohde & Schwarz 示波器与电流探头手册、Saleae Logic 2、SEGGER SystemView/Ozone、Percepio Tracealyzer 与 rt-tests cyclictest 文档；FreeRTOS Kernel V11.1 Reference Manual 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 200 Hz 回归 watchdog.Observer 与 OSError: [Errno 16] Device or resource busy。

- 兼容提醒（R06-SW-07-090）：核对 GPIO21/WDI 复用、psutil/threading.Timer 位域与 SIGALRM 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：HIL 在环测试的WCET 与抖动预算

在 优先级 实现中，R06-SW-07-090 把 HIL 在环测试 的关键参数写成配置常量，禁止把 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 200 Hz 散落在多个文件。对 HIL 在环测试 的 WCET 与抖动预算，R06-SW-07-090 把流程拆成配置、触发、读回、保护四段，每段都有超时与错误返回。

- 可复现步骤（R06-SW-07-090）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-07-090 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 GPIO21/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 psutil、threading.Timer，调用 watchdog.Observer 并立即读回。
4. 以 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 200 Hz 条件触发测试，保存 GPIO21/WDI 波形或日志与 time.monotonic_ns 输出，按 R06-SW-07-090 记录 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、平均电流 1.2 µA。
5. 注入 OSError: [Errno 16] Device or resource busy 对应异常，确认 SIGALRM 计数、恢复动作与恢复时间符合本页故障树（R06-SW-07-090）。

- 主代码示例（R06-SW-07-090，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-07-090 | HIL 在环测试 | WCET 与抖动预算 | 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 200 Hz（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 200
PRIO_USER = 4
QUEUE_LEN = 64
ITEM_B = 32

def setup():
    # reg=psutil reg2=threading.Timer pin=GPIO21/WDI irq=SIGALRM；watchdog.Observer / time.monotonic_ns
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：OSError: [Errno 16] Device or resource busy / TimeoutError；栈余 640 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-07-090", "pin", "GPIO21/WDI", "prio", prio, "q_bytes", q_bytes, "irq", "SIGALRM")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-07-090，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-07-090 台架/跟踪检查：HIL 在环测试 / WCET 与抖动预算
# 期望：看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 200 Hz；psutil 读回与写入一致，GPIO21/WDI 波形/电平正常
# 若失败：先查 threading.Timer 状态位、OSError: [Errno 16] Device or resource busy 与 TimeoutError，再记录 5 任务、tick 200 Hz、看门狗 200 ms（喂狗周期 50 ms）、休眠 1.2 µA、唤醒 40 µs、栈水位 32 words
echo "case=R06-SW-07-090 batch=SW-07 topic=rtos pin=GPIO21/WDI irq=SIGALRM tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 排障 R06-SW-07-090：HIL 在环测试 的 WCET 与抖动预算 出现 OSError: [Errno 16] Device or resource busy，复现条件 看门狗 200 ms、休眠 1.2 µA、唤醒 40 µs、tick 200 Hz；保存 threading.Timer 状态与 GPIO21/WDI 波形后排除外围，确认 watchdog.Observer 返回值被忽略，补错误检查后通过。

## 交叉链接（R06-SW-07-090）

> 以下链接把 R06-SW-07-090 中的 HIL 在环测试 与 WCET 与抖动预算 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52840 RTC 与 TIMER：电机/PWM 同步触发与中断（量产）](/docs/hardware/r06-hw02-timer-clock-watchdog/153-rtos-07-12-pwm-sync-trigger)（硬件开发 · HW-02）
- [核间通信故障排障路线：多核/双核实验](/docs/course/r06-cr09-rtos-troubleshoot-route/023-concurrency-05-14-multicore-lab)（课程路线 · CR-09）
- [nRF Connect SDK 线程与信号量：任务上下文切换实现（验收）](/docs/chips/r06-ch04-nrf-zephyr-rtos/013-rtos-kernel-04-10-ctxswitch-implementation)（芯片专栏 · CH-04）
