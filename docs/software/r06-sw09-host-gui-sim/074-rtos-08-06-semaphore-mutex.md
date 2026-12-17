---
category: software
description: 自动化测试上位机的信号量与互斥量：面向 SW-09 的RTOS/并发/调度专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R06-SW-09-095）。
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
- topic/mutex
- mutex
- platform/python
- new
title: 自动化测试上位机：信号量与互斥量
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 自动化测试上位机：信号量与互斥量

> 工程提醒：R06-SW-09-095 要求同时留存固件/SDK 版本、看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 设置与 Python 3.11 + threading/asyncio + pytest + pyserial 的测量证据。

## 知识点 1：信号量与互斥量落点：自动化测试上位机判定口径

R06-SW-09-095 对 自动化测试上位机 的验收条件固定为 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz，并绑定 Python 3.11 主机 RTOS 仿真/采集/自动化 与 2026-12-17 资料版本。对 自动化测试上位机 的 信号量与互斥量，R06-SW-09-095 先把 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R06-SW-09-095；对象：自动化测试上位机（SW-09 / RTOS 任务/低功耗/看门狗）。
- 关键约束：pytest + pyserial 发命令断言响应 ＜200 ms，生成 HTML 报告。
- 目标模式：基础；主参考：Python 3.11 主机 RTOS 仿真/采集/自动化。
- 核心判据：GPIO21/WDI 波形、psutil 读回与 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 同时成立（R06-SW-09-095）。

- R06-SW-09-095 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 自动化测试上位机（SW-09）：pytest + pyserial 发命令断言响应 ＜200 ms，生成 HTML 报告 |
| F2 关键条件 | 3 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 48 words |
| F3 寄存器/配置 | psutil 与 time.monotonic；接口调用 subprocess.run / threading.Timer |
| F4 引脚/通道 | GPIO21/WDI；中断/事件 timerfd |
| F5 异常与边界 | TimeoutError；PermissionError /dev/watchdog |
| F6 公式/判据 | 看门狗余量=2000−500=1500 ms；唤醒到任务=65+0.6=65.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B |
| F7 工具链/平台 | Python 3.11 主机 RTOS 仿真/采集/自动化；Python 3.11 + threading/asyncio + pytest + pyserial；记录号 R06-SW-09-095 |
| F8 资料与版本 | Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：自动化测试上位机的信号量与互斥量：期望值、容差与读数

针对 自动化测试上位机 的 信号量与互斥量，R06-SW-09-095 建议保存失败现场的波形与日志，因为成功路径常掩盖边界条件。为了让第二个人复现 R06-SW-09-095，每次调整只改一个变量，并保存调整前后 GPIO21/WDI 波形、psutil 读回与日志。

- R06-SW-09-095 的测量/复核表（RTOS 任务/低功耗/看门狗，环境 25±2°C）：

| 测量项（R06-SW-09-095） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 看门狗 | 2000 ms / 喂狗 500 ms | 余量 1500 ms | 注入阻塞可复位 | GPIO + 复位源寄存器 |
| 休眠电流 | 25.0 µA | 平均 25.0 µA | 偏差 ＜10% | 电流探头/源表 |
| 唤醒延迟 | 65 µs | 到任务 65.6 µs | ＜200 µs | GPIO 唤醒 + 示波器 |
| 续航估算 | CR2032 220 mAh | ≈367 天 | 留 30% 余量 | 1000 次唤醒统计 |
| 边界/异常 | TimeoutError | 唤醒失败/误复位可检出 | 恢复后日志完整 | 停时钟/注入阻塞 |

- R06-SW-09-095 的数值口径为 calculated，在 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 条件下用 Python 3.11 + threading/asyncio + pytest + pyserial 复核；超差时按故障树核对 GPIO21/WDI 与 time.monotonic。

## 知识点 3：信号量与互斥量背后的时钟/调度与psutil

若把 自动化测试上位机 的 信号量与互斥量 写成初始化序列，R06-SW-09-095 的顺序是：开时钟→配引脚→设优先级→使能中断→启动调度。理解 自动化测试上位机 的 信号量与互斥量 可先画时序（R06-SW-09-095）：subprocess.run 触发→GPIO21/WDI 变化→timerfd 置位→threading.Timer 处理并回读 psutil。

- 平台事实（R06-SW-09-095）：threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。
- 对象与接口（R06-SW-09-095）：自动化测试上位机 须同时核对 GPIO21/WDI、psutil 与 time.monotonic 的读回条件。
- 公式展开（R06-SW-09-095）：看门狗余量=2000−500=1500 ms；唤醒到任务=65+0.6=65.6 µs；CR2032 220 mAh 续航≈367 天@25.0 µA；栈余 576 B。

- R06-SW-09-095 的公式口径按 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 记录（数值口径 calculated），条件变化须重新代入计算。

- R06-SW-09-095 的平台参数速查（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 平台参数速查（R06-SW-09-095） | Python 3.11 主机 RTOS 仿真/采集/自动化 · RTOS 任务/低功耗/看门狗 |
| --- | --- |
| 寄存器/配置 | threading.Timer、watchdog、time.monotonic、psutil |
| 接口调用 | threading.Timer、watchdog.Observer、time.monotonic_ns、subprocess.run |
| 引脚/通道 | /dev/watchdog、GPIO21/WDI、/dev/ttyUSB0 |
| 中断/事件 | SIGALRM、timerfd、threading.Event |
| 错误/边界 | PermissionError /dev/watchdog、TimeoutError、OSError: [Errno 16] Device or resource busy |
| 平台事实 | threading.Timer(0.1, cb) 创建一次性延迟回调，周期任务用循环 + wait(event, timeout) 可优雅停止。；Linux /dev/watchdog 同一时刻只允许一个进程打开，需 root 权限，写任意字节喂狗，ioctl 可设超时。 |
| 关键数值 | 3.3 V、48 MHz、tick 200 Hz（5000 µs）、优先级 2/5、栈 192 words（768 B）、堆 32 KB、tick 周期 5 ms、周期 5 ms、WCET 420 µs、抖动 3.5 µs、ISR 0.6 µs、切换 10.2 µs、互斥 4.0 ms、临界区 2.0 µs、队列 16×32 B、负载 27 %、看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、续航天数 367 天 |
| 术语缩写 | RTOS、ISR、DMA、MPU、SMP、RTT、CSV、GPIO、UART、SPI、PWM、ADC、HAL、SDK、API、RTC、WDT、PLL、WCET、CPU、NVIC、SysTick、PendSV、FIFO、HSEM |
| 资源/环境 | Flash 256 KB、RAM 32 KB、主频 48 MHz、波特率 115200 bps、温度 −40°C 至 85°C、ESD 2 kV、老化 24 h、晶振 ±50 ppm、容差 ±5% |

- R06-SW-09-095 的核对基线（Python 3.11 主机 RTOS 仿真/采集/自动化，2026-12-17 资料口径）：

| 基线项（R06-SW-09-095） | 规格/条件 |
| --- | --- |
| 时钟/tick | 48 MHz 主频，tick 200 Hz（5000 µs），晶振 ±50 ppm |
| 任务与优先级 | 3 任务，优先级 2/5，栈 192 words，水位 48 words |
| 同步/通信 | 队列 16×32 B（512 B），互斥持有 4.0 ms，临界区 2.0 µs |
| 实时性指标 | ISR 0.6 µs，切换 10.2 µs，抖动 ±3.5 µs，WCET 420 µs |
| 供电/低功耗 | 3.3 V ±5%，峰值 12 mA，休眠 25.0 µA，唤醒 65 µs，看门狗 2000 ms |
| 存储/环境/验收 | Flash 256 KB，RAM 32 KB，25±2°C，连续采样 1000 次误差 ≤5%，老化 24 h |

## 知识点 4：自动化测试上位机的基础实现与代码

R06-SW-09-095 提供的命令仅用于教学台架，运行前核对 Python 3.11 + threading/asyncio + pytest + pyserial 版本、目标型号与接线图，避免地址误用。为避免把配置错误误判为硬件故障，R06-SW-09-095 先用 Python 3.11 + threading/asyncio + pytest + pyserial 检查时钟、复位与引脚复用，再看 GPIO21/WDI 波形。

- 可复现步骤（R06-SW-09-095）：
1. 确认 Python 3.11 主机 RTOS 仿真/采集/自动化 工具链（Python 3.11 + threading/asyncio + pytest + pyserial）版本与目标型号，记录 R06-SW-09-095 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 GPIO21/WDI 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚→优先级/队列→使能中断→启动调度”顺序写入 psutil、time.monotonic，调用 subprocess.run 并立即读回。
4. 以 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 条件触发测试，保存 GPIO21/WDI 波形或日志与 threading.Timer 输出，按 R06-SW-09-095 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
5. 注入 TimeoutError 对应异常，确认 timerfd 计数、恢复动作与恢复时间符合本页故障树（R06-SW-09-095）。

- 主代码示例（R06-SW-09-095，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R06-SW-09-095 | 自动化测试上位机 | 信号量与互斥量 | 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz（Python 3.11）
# 平台：Python 3.11 主机 RTOS 仿真/采集/自动化；工具链：Python 3.11 + threading/asyncio + pytest + pyserial
import threading
import time

TICK_HZ = 200
PRIO_USER = 2
QUEUE_LEN = 16
ITEM_B = 32

def setup():
    # reg=psutil reg2=time.monotonic pin=GPIO21/WDI irq=timerfd；subprocess.run / threading.Timer
    tick_ms = 1000.0 / TICK_HZ
    # 失败分支：TimeoutError / PermissionError /dev/watchdog；栈余 576 B
    return tick_ms, PRIO_USER, QUEUE_LEN * ITEM_B

def main():
    tick_ms, prio, q_bytes = setup()
    ev = threading.Event()
    t = threading.Thread(target=lambda: (time.sleep(tick_ms / 1000.0), ev.set()), daemon=True)
    t.start()
    ev.wait(timeout=100 / 1000.0)
    print("R06-SW-09-095", "pin", "GPIO21/WDI", "prio", prio, "q_bytes", q_bytes, "irq", "timerfd")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R06-SW-09-095，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R06-SW-09-095 台架/跟踪检查：自动化测试上位机 / 信号量与互斥量
# 期望：看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz；psutil 读回与写入一致，GPIO21/WDI 波形/电平正常
# 若失败：先查 time.monotonic 状态位、TimeoutError 与 PermissionError /dev/watchdog，再记录 3 任务、tick 200 Hz、看门狗 2000 ms（喂狗周期 500 ms）、休眠 25.0 µA、唤醒 65 µs、栈水位 48 words
echo "case=R06-SW-09-095 batch=SW-09 topic=rtos pin=GPIO21/WDI irq=timerfd tool=Python 3.11 + threading/asyncio + pytest + pyserial"
```


> 案例 R06-SW-09-095：基础 验证中 自动化测试上位机 触发“TimeoutError”；现场先量 3.3 V 与 GPIO21/WDI，再用 Python 3.11 + threading/asyncio + pytest + pyserial 观察 timerfd 与日志，读回 psutil 发现配置位未生效，修正后恢复 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz。

## 知识点 5：自动化测试上位机的信号量与互斥量归档与下一步

放行前（R06-SW-09-095）确认 自动化测试上位机 的 信号量与互斥量 在冷启动 100 次中无失败，且看门狗与栈水位记录完整。完成 自动化测试上位机 的 信号量与互斥量 后，R06-SW-09-095 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R06-SW-09-095 交付前逐项勾选：
- [ ] 确认 自动化测试上位机 型号/修订版、Python 3.11 主机 RTOS 仿真/采集/自动化 工具链版本（Python 3.11 + threading/asyncio + pytest + pyserial）与记录号 R06-SW-09-095 已归档。
- [ ] 核对 R06-SW-09-095 的 GPIO21/WDI 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 psutil 与 time.monotonic，确认 subprocess.run 调用成功且无 TimeoutError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R06-SW-09-095 的 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 与 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、负载 27% 与异常注入、PermissionError /dev/watchdog 注入。
- [ ] 保存 R06-SW-09-095 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R06-SW-09-095 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、RTOS 文档与勘误表复核。

- 资料与版本口径（R06-SW-09-095）：Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准；寄存器、引脚、RTOS 参数均为面向 自动化测试上位机 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：移植视角：信号量与互斥量的另一种实现

若将 自动化测试上位机 用于量产，R06-SW-09-095 提醒评估替代料引脚兼容、RTOS 版本支持周期与长期供货。在 R06-SW-09-095 的资源预算中，自动化测试上位机 的 RAM/Flash 占用、栈与堆余量需与相邻平台按同一口径核算。

- R06-SW-09-095 的跨平台与替代方案对照：

| 对照维度（R06-SW-09-095） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Python 3.11 主机 RTOS 仿真/采集/自动化 + subprocess.run + GPIO21/WDI | Python 3.11 + threading/asyncio + pytest + pyserial 验证 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA |
| 裸机前后台方案 | super-loop + 状态机（无任务栈与调度开销） | 抖动受主循环阻塞影响，扩展性差 |
| 软件定时器/协作方案 | 软件定时器或 asyncio 协作调度（省中断但非抢占） | 受调度延迟与长任务阻塞影响 |
| 移植注意 | psutil、timerfd 与 threading.Timer 语义不同 | 用板级抽象层隔离并回归同一组用例 |

- R06-SW-09-095 所引 Python 3.11 官方文档；ISO/IEC 14882:2020 C++ 标准 以 2026-12-17 核验；升级 SDK 或更换修订版后用 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 回归 subprocess.run 与 TimeoutError。

- 兼容提醒（R06-SW-09-095）：核对 GPIO21/WDI 复用、psutil/time.monotonic 位域与 timerfd 语义，升级后按同一组用例重跑。

## 知识点 7：自动化测试上位机的信号量与互斥量边界与恢复

对 自动化测试上位机 的 信号量与互斥量 看门狗复位，R06-SW-09-095 保存复位源寄存器与心跳位图，定位未喂狗的任务。在 R06-SW-09-095 中，自动化测试上位机 的 TimeoutError 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。

- R06-SW-09-095 的故障与错误索引：

| 症状/错误线索（R06-SW-09-095） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/任务不跑 | GPIO21/WDI 复用、时钟未起、psutil 未使能 | 读回 psutil 与 time.monotonic，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| TimeoutError | 优先级/栈/超时配置或远端错误 | 查 timerfd 计数、GPIO21/WDI 波形与 subprocess.run 返回值 | 修正配置、栈大小或超时 |
| PermissionError /dev/watchdog | 负载过高/互斥竞争/时序抖动 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 与日志时间戳 | 调优先级、队列深度与临界区 |
| 偶发抖动/复位 | 中断延迟/看门狗/供电跌落/栈溢出 | 记录 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、平均电流 25.0 µA 与 30 min 稳定性 | 加去耦、开栈检测、改喂狗策略 |

- R06-SW-09-095 的边界测试覆盖 看门狗 2000 ms、休眠 25.0 µA、唤醒 65 µs、tick 200 Hz 与 TimeoutError / PermissionError /dev/watchdog，每次只改一个变量并保留前后证据。

- 边界清单（R06-SW-09-095）：3.3 V ±10%、25°C 至高温、负载 27% 与脉冲过载、异常 TimeoutError 与 PermissionError /dev/watchdog；修复前后写回复盘表。

## 交叉链接（R06-SW-09-095）

> 以下链接把 R06-SW-09-095 中的 自动化测试上位机 与 信号量与互斥量 放回 RTOS/并发/调度 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [空闲钩子测 CPU 负载：硬件故障与复位根因定位（低功耗）](/docs/hardware/r06-hw08-debug-trace/108-scheduling-10-20-fault-reset-rootcause)（硬件开发 · HW-08）
- [深化：l4 外设级实时控制专题：测量仪器与判据（多任务）](/docs/course/r06-cr-01-deepen/r06-deepen-cr-01-045)（课程路线 · CR-01）
- [深化：STM32 NVIC 分组与 RTOS 配置：实测基线与验收（缓存）](/docs/chips/r06-ch-01-deepen/r06-deepen-ch-01-017)（芯片专栏 · CH-01）
